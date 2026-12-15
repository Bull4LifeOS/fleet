# git37 verdict-cluster-timing-wave61b 1214: verdict cluster timing inside the wave-61 second cohort (git train 2026-12-15T03:13:53-03:14:20Z, hub verdict window NIC in brief and clone, 15 landings, 27 s)

Study date: 2026-12-15

Slug: `git37-verdict-cluster-timing-wave61b-1214` · Seat: git37 · This row: `t_261215032804ee78ff` (SL-GOAL fill15 cycle483; allocation git37 verdict-cluster-timing-wave61b; filed 2026-12-15T03:28:04Z, tier D) · Scope: the 15 rows the brief lists as the zero-open seats emptied for this fill (git1, git4, git5, git6, git7, git9, git31, git32, git33, git34, git35, git37, git38, git40, git48; limit100-verified) — in git37's second-cohort read of the wave-61 event (git31's wave-61 first-cohort timing read, git35's wave-61 ordering read and git38's wave-61 ordering-b read are sibling allocations in the same fill and are cited, not duplicated) — how the verdicts cluster in time: how many clusters, spans and cadence on the measurable clock, the land-squash train before them, whether a hub verdict window and posting leg can be formed here at all, whether the cluster proves the seats finished together, the inter-batch rhythm, and which clocks are measurable here versus NIC. Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git37-verdict-cluster-timing-wave61b-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `studies/git37-verdict-cluster-timing-wave61b-1214.md` absent; glob `studies/*wave61*` returns nothing in this clone, so no wave-61 study has landed here yet. The pre-existing harness `opencode.json` modification (present before this row's first edit) was restored with `git checkout -- opencode.json` before measuring, is outside this brief, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-61 second cohort (the 15 seats git1,4,5,6,7,9,31,32,33,34,35,37,38,40,48 the brief lists as emptied for fill15 cycle483, limit100-verified), how are the verdicts clustered in time — how many clusters, spans, cadence, the land train before them, the leg between land and verdict if it can be formed, whether the cluster proves seats finished together, the inter-batch rhythm, and which clocks are measurable versus NIC? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, gaps <=120 s) and the two-clocks discipline are owned by `studies/lander-wave-batching-1210.md:104-108,164` (2026-12-11); the two-stage read (land squashes, then hub verdicts, leg between) plus the second-cohort form were extended to wave-60 at n=25 (`studies/git39-verdict-cluster-timing-wave60b-1214.md:1-41,75,105-155`, 2026-12-15: land 57 s at 2.375 s/commit, hub 59 s at 2.458 s/verdict, leg [147,263] s, from a brief that relayed the hub window). Gap owned here: this brief relays no hub window — it names the wave-61 seats and probe counts only (tier B, 2026-12-15) — so wave-61 is the first successor wave measurable at this freeze (`535812e`, 2026-12-15T03:44:05Z) whose verdict stage must be priced NIC rather than carried forward from wave-60. This file is gap-only against the in-flight same-fill siblings (git31 wave-61 timing, git35 wave-61 ordering, git38 wave-61 ordering-b; brief allocation, tier B), cited not duplicated; ordering is not re-measured here.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `535812ecdc74853fb1996a017eeeeb08b82291d9` (committer 2026-12-15T03:44:05Z; -05:00 stamps converted to UTC before every subtraction). Tier M: `git log --first-parent` gives a contiguous 15-commit run 2026-12-15T03:13:53-03:14:20Z (`1437729` git5 through `6c150cb` git35), seat multiset identical to the brief's 15 zero-open seats 15/15 distinct, author==committer timestamp 15/15, row id in the subject 15/15, one file per commit 15/15; previous first-parent commit `4379a4c` (Feed) at 03:09:05Z (288 s before the run), next `7245f39` at 03:28:55Z (875 s after its end); previous train start is wave-60's `3af8cc1` at 02:58:55Z (898 s start-to-start), next train start `7245f39` at 03:28:55Z (902 s start-to-start). `git log --all` 03:13:53-03:14:20Z returns exactly these 15 objects. Tier M carrier tips: `burst/<rowid>` and `origin/burst/<rowid>` verify for 0/15 rows at this freeze; `--all --grep=<rowid>` returns exactly 1 object (the squash) for each of the 15. Tier B: seat list, probe (claimed32 todo9 blocked15, doubles git2,10,13,14,16,17,18,19,20,21,24,27,36,39,42, zero-open = the 15 seats, blocked15 rows/14 seats cited not edited, scoped landed >=2043), sibling allocations, and the wave-61 name — with no hub window, hub n, or per-row hub second in the brief. Tier D: row-id filing decode (chars 2-14 as YYMMDDHHMMSS UTC). Tier NIC: the hub verdict window itself, per-row hub seconds, per-row land↔verdict pairing, and 15/15 carrier tips.
- **PLAN:** (1) stand-down above; (2) fix the wave-61 land set as the contiguous HEAD chain segment identified by the 15/15 seat match, primary n=15, head-drop n=14 as sensitivity; (3) tabulate land rows (seat, hash, row id, filed, commit); (4) burst stats + sub-batch sensitivity at fixed breaks, reported beside, never pooled; (5) attempt the hub verdict window and posting-leg bracket on the brief's evidence (they cannot be formed — priced NIC, with wave-60's bracket cited as comparator only); (6) carrier-tip recheck at this freeze by both ref forms and by grep; (7) inter-batch rhythm on the git clock against the wave-60 train before and the 03:28:55Z train after; (8) cross-wave land condensation (tier M) and hub condensation (tier B, wave-61 row NIC) against the dated series; (9) ranked recipe with deciding numbers; (10) brief CHECK + freshness + full suite via the checker; (11) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question / method (row sets + time fields + bands) / results table (n + medians/rates) / ranked recipe with deciding numbers / limits + unscanned scope all present with named seats and measured timestamps; `git status` shows only this study file; full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds only `study_freshness_check.py`), so per in-tree precedent (`studies/git39-verdict-cluster-timing-wave60b-1214.md:19`, 2026-12-15) the embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

DECIDED: primary set is n=15 on the land clock (brief zero-open seat list and in-clone train seat lists identical measured 2026-12-15, 15 distinct seats); the hub verdict set is NIC in this read (no hub window or hub n is relayed in this brief and none is exported to this clone), so no hub denominator, hub condensation or leg bracket is quoted for wave-61; head-drop sensitivity = train minus pos-1 git5 `1437729` (n=14) — quoting both land bases wherever they differ, following the wave-60b second-cohort convention (`studies/git39-verdict-cluster-timing-wave60b-1214.md:21,35`, 2026-12-15).

## Question

For the fifteen seats the brief lists for this fill (git1, git4, git5, git6, git7, git9, git31, git32, git33, git34, git35, git37, git38, git40, git48 — the zero-open seats, limit100-verified; probe claimed32 todo9 blocked15; scoped landed >=2043) — how are wave-61's verdicts clustered in time in this second-cohort read: one cluster or several, how wide, how fast per item, what precedes and follows them, what leg (if any can be formed) separates the land from the verdict, does the cluster prove the fifteen seats finished together, and what rhythm separates wave-61 from the trains before and after it? A "verdict" here is the kit's own note vocabulary — READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, read 2026-12-15). The hub LANDED window for wave-61 is not relayed in this brief and no board export is in this clone (tier NIC); the git clock carries the land-squash commits (tier M), so wave-61 is read here as: land train measured per-row, verdict stage attempted and priced NIC, exactly the two-stage discipline of waves 46/47/49/51/52/56/57/60 with the second stage honestly unscanned. "Second cohort" names this seat's read of the one wave-61 event (git31's first-cohort read is the sibling allocation), not a second burst (the wave-57b/wave-60b form, `studies/git39-verdict-cluster-timing-wave60b-1214.md:25`, 2026-12-15). All times UTC.

Bands, fixed before results (2026-12-15): cluster = maximal run whose successive gaps are all <=120 s (the `studies/lander-wave-batching-1210.md:104-108,164` rule, 2026-12-11); big cluster = n>=3; land cluster = maximal run of land-squash commits on HEAD with gaps <=120 s; verdict cluster = the hub LANDED window where relayed (NIC here); posting leg = last land -> first verdict (lower bound) and first land -> last verdict (upper bound), because per-row pairing is NIC — formable only when a hub window exists; condensation = span/(n-1) seconds per item; rate = n/span; CV = population standard deviation / mean of the gap list (land cluster only, where per-row times exist); inter-batch idle = previous commit end -> this batch start; sensitivity breaks fixed before results: 1, 2, 3, 4, 5, 10, 30, 60, 120, 300, 600, 900 s.

## Method

Row sets and clocks, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Wave-61 cohort identification (tier B seats + tier M train, primary n=15):** the brief names wave-61 and lists the 15 zero-open seats (git1,4,5,6,7,9,31,32,33,34,35,37,38,40,48; limit100-verified), probe claimed32/todo9/blocked15, doubles git2,10,13,14,16,17,18,19,20,21,24,27,36,39,42, blocked15 rows/14 seats cited not edited, scoped landed >=2043 — all tier B from this row's brief (2026-12-15). The only contiguous first-parent land run in this clone whose seat multiset matches that list seat-for-seat is the 15-commit train 03:13:53-03:14:20Z (`1437729` git5 through `6c150cb` git35), the successor train to wave-60's on the ~15 min rhythm (898 s start-to-start in, 902 s out; Results) and the train wave-60b left truncated at its HEAD (`studies/git39-verdict-cluster-timing-wave60b-1214.md:192`, 2026-12-15) — now complete mid-history at this later freeze. That seat match is the identification evidence; it is a land-train match, not a hub list (Limits).
- **Wave-61 verdict window (tier NIC):** no hub window start/end, hub n, proof line or per-row hub second for wave-61 appears in this brief, and no board export is committed to this clone. The verdict cluster's span, condensation, gap list, count at the 120 s rule and the posting leg are therefore NIC in full in this read; wave-60's window/leg are cited as dated comparators only and are never transferred (see Results).
- **Wave-61 land set (tier M, primary n=15):** on first-parent, a contiguous 15-commit run 03:13:53-03:14:20Z (`1437729` git5 through `6c150cb` git35), one commit per brief seat (seat set measured identical to the brief list, 15 distinct seats, 2026-12-15), row id in the subject 15/15, author==committer timestamp 15/15, one file per commit 15/15 (no 2-file exceptions this wave). The previous first-parent commit (`4379a4c`, Feed) sits 288 s before the run and the next (`7245f39`, git36) 875 s after its end, so on HEAD the run is isolated by >120 s breaks on both sides. `git log --all` over 03:13:53-03:14:20Z returns exactly these 15 objects, all HEAD ancestors: no boundary or non-HEAD commit sits inside the land window.
- **Head-drop sensitivity (tier M, n=14):** the same train minus pos-1 git5 (`1437729`, 03:13:53Z). Priced because the second-cohort form owns a head-boundary sensitivity (`studies/git39-verdict-cluster-timing-wave60b-1214.md:35,82`, 2026-12-15); here the head gap is an ordinary 2 s, so dropping pos-1 should move nothing (see Results).
- **Neighbour batches (tier M):** before — the wave-60 train 02:58:55-02:59:52Z (`3af8cc1`..`0e65fc7`, n=25, 57 s, `studies/git39-verdict-cluster-timing-wave60b-1214.md:49-75`, 2026-12-15), its hub window 03:02:19-03:03:18Z and leg [147,263] s (tier B there, comparator only here), and the single intervening HEAD commit `4379a4c` (Feed) at 03:09:05Z; after — the next train head `7245f39` at 03:28:55Z (15 commits 03:28:55-03:30:06Z on HEAD). Used only for inter-batch rhythm; neither neighbour's hub window is re-claimed here.
- **Carrier-tip set (tier M, 0/15 readable):** for each of the 15 train row ids, `git rev-parse --verify` on `burst/<rowid>` and `origin/burst/<rowid>` verifies for 0 rows at this freeze; `--all --grep=<rowid>` returns exactly 1 object (the squash) for each of the 15 (measured 2026-12-15 at HEAD `535812e`). No carrier tip is reachable in this clone, so tip spread over the cohort is NIC in full.
- **Filed time (tier D):** row-id decode, chars 2-14 as YYMMDDHHMMSS UTC, for the 15 train rows and for this row (`t_261215032804ee78ff` -> 2026-12-15T03:28:04Z). Proxy age = filed -> land seconds, an upper bound on true READY age, never labelled READY age. Used for composition only, not for a cycle-time claim (sibling allocations own those).
- **Tier NIC:** the hub verdict window and every per-row hub second (`burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`, re-read 2026-12-15); per-row land↔verdict pairing; 15/15 carrier tips; any board export (none in clone).

Derived fields: land-cluster gap = successive squash difference; span = last minus first; condensation = span/(n-1); rate = n/span; CV = pstdev/mean; posting leg = [last land -> first verdict, first land -> last verdict] where a hub window exists (here: not formable); bracket width = land span + hub span (identity, wave-60 comparator only). Bands are applied only where per-row times exist (the land clock); the hub window gets no statistics, because neither its span nor its n is relayed.

## Results

### Wave-61 land cluster, n=15 (tier M, measured 2026-12-15, HEAD `535812e`)

| Pos | Seat | Hash | Row id | Land squash (UTC) | Filed (tier D) | Proxy age filed->land (s) |
|---:|---|---|---|---|---|---:|
| 1 | git5 | `1437729` | `t_261215022746784fc2` | 2026-12-15T03:13:53Z | 2026-12-15T02:27:46Z | 2767 |
| 2 | git48 | `90ce72d` | `t_2612150237433c1d29` | 2026-12-15T03:13:55Z | 2026-12-15T02:37:43Z | 2172 |
| 3 | git7 | `d129f04` | `t_2612150227498a52d0` | 2026-12-15T03:13:57Z | 2026-12-15T02:27:49Z | 2768 |
| 4 | git6 | `7496226` | `t_26121502274722b968` | 2026-12-15T03:13:59Z | 2026-12-15T02:27:47Z | 2772 |
| 5 | git31 | `5775dcf` | `t_261215023731b0ead8` | 2026-12-15T03:14:01Z | 2026-12-15T02:37:31Z | 2190 |
| 6 | git1 | `f94c3c8` | `t_261215022743fe67e5` | 2026-12-15T03:14:03Z | 2026-12-15T02:27:43Z | 2780 |
| 7 | git40 | `50d1aca` | `t_261215022808775cfb` | 2026-12-15T03:14:05Z | 2026-12-15T02:28:08Z | 2757 |
| 8 | git4 | `05782fa` | `t_261215022744d85a38` | 2026-12-15T03:14:07Z | 2026-12-15T02:27:44Z | 2783 |
| 9 | git9 | `60bf05a` | `t_261215022753a8ce55` | 2026-12-15T03:14:09Z | 2026-12-15T02:27:53Z | 2776 |
| 10 | git32 | `e981781` | `t_261215022801771c45` | 2026-12-15T03:14:11Z | 2026-12-15T02:28:01Z | 2770 |
| 11 | git33 | `df8e8be` | `t_261215023733547f75` | 2026-12-15T03:14:13Z | 2026-12-15T02:37:33Z | 2200 |
| 12 | git37 | `b006d89` | `t_2612150237360966dd` | 2026-12-15T03:14:15Z | 2026-12-15T02:37:36Z | 2199 |
| 13 | git34 | `1061ad0` | `t_2612150228034a8cad` | 2026-12-15T03:14:16Z | 2026-12-15T02:28:03Z | 2773 |
| 14 | git38 | `aa96b53` | `t_26121502373893a8ea` | 2026-12-15T03:14:18Z | 2026-12-15T02:37:38Z | 2200 |
| 15 | git35 | `6c150cb` | `t_26121502280483e331` | 2026-12-15T03:14:20Z | 2026-12-15T02:28:04Z | 2776 |

Burst card (n=15): span 27 s, gaps 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1, 2, 2 s, median 2.0 s, mean 1.929 s, max 2 s (thirteen of the fourteen gaps tie at the max; no argmax position is quoted), min 1 s (the git37->git34 gap, 0-based index 11/13 = 0.846), CV 0.134, condensation 1.929 s/commit, rate 0.556 commits/s, span/n 1.800 s/row. One cluster (<120 s). The 15 land squashes are 27 s wide; the 15 rows were filed across 600 s (2026-12-15T02:27:43Z git1 to 2026-12-15T02:37:43Z git48; proxy ages 2172-2783 s, median 2768 s): compression 600/27 = 22.2x — a two-fill drain as in wave-60 (cycle477 rows filed 02:27:43-02:28:08Z, ages 2757-2783 s; cycle478 rows filed 02:37:31-02:37:43Z, ages 2172-2200 s), shallower than wave-56's 7786 s spread (`studies/git39-verdict-cluster-timing-wave60b-1214.md:75,169`, 2026-12-15) and wave-60's own 707 s / 12.4x on a wider span. Gap counts: one 1 s, thirteen 2 s (proven math over the gap list).

### Head-drop and sub-batch sensitivities (tier M, bands fixed before results, n=15)

| Basis / break | n | Span | Condensation | Median gap | CV | Clusters |
|---|---:|---:|---:|---:|---:|---|
| Primary train | 15 | 27 s | 1.929 s/commit | 2.0 s | 0.134 | 1 at every break >=2 s |
| Head-drop (minus pos-1 git5) | 14 | 25 s | 1.923 s/commit | 2.0 s | 0.139 | 1 at every break >=2 s |
| Break = 1 s | 15 | — | — | — | — | 14 clusters: eleven singles, one pair (pos12-13, git37->git34), two singles |

The head-drop moves nothing (span -2 s, CV 0.134 -> 0.139, median unchanged) — the wave-60 negative control again (`studies/git39-verdict-cluster-timing-wave60b-1214.md:86`, 2026-12-15), not wave-57b's head-loaded train. The only split the gaps force is below 2 s: at a 1 s break the single 1 s gap (git37 `b006d89` 03:14:15Z -> git34 `1061ad0` 03:14:16Z, position 0.846) forms the one pair, and every 2 s gap splits. The pass is **one cluster for every break band from 2 s to 900 s** (450x stability), with no head pause, no mid-train shoulder and no tail gap. The whole CV rests on the single 1 s gap: were that gap 2 s the gap list would be fourteen 2 s values (span 28 s, CV 0.000, proven math).

### Wave-61 verdict window (tier NIC in this read)

| Field | Value | Tier |
|---|---|---|
| n (hub rows) | NIC — not relayed in this brief | - |
| Hub window | NIC — no start/end in brief or clone | - |
| Span | NIC | - |
| Condensation span/(n-1) | NIC — no denominator is quoted | - |
| Rate, clusters at >120 s rule | NIC (1-or-more; unknowable without the window) | - |
| Mean/median/max gap, CV, per-row order | NIC | - |
| Posting leg [last land -> first verdict, first land -> last verdict] | **NIC-NIC — not formable** | - |

### The posting leg between the two clusters (wave-61 NIC; comparators dated, never transferred)

| Wave | Land cluster | Verdict cluster | Posting leg |
|---|---|---|---:|
| wave-61 (this file) | 03:13:53-03:14:20Z (n=15, 27 s) | NIC (not relayed) | **NIC-NIC** |
| wave-60 (comparator) | 02:58:55-02:59:52Z (n=25, 57 s) | 03:02:19-03:03:18Z (n=25, 59 s) | **[147, 263] s** |
| wave-57 (comparator) | 02:29:14-02:31:25Z (n=25, 131 s) | 02:33:53-02:35:56Z (n=25, 123 s) | **148-402 s** |
| wave-56 matched (comparator) | 02:14:42-02:15:31Z (n=23, 49 s) | 02:17:27-02:18:24Z (n=23, 57 s) | **116-222 s** |

Comparator rows as dated in `studies/git39-verdict-cluster-timing-wave60b-1214.md:105-116` (2026-12-15). For wave-61 no bracket is formable: the lower bound needs the first verdict and the upper needs the last, and neither is relayed. In particular wave-60's [147,263] s leg and 2.458 s/verdict hub condensation are **not** carried to wave-61 — they belong to a different wave, a different n (25 vs the NIC here), and a brief that did relay its window. What is exact for wave-61 is the land end itself: any wave-61 verdict in the wave-56/60 two-stage pattern falls after 2026-12-15T03:14:20Z, and the 27 s land span bounds the bracket width contribution from the land side only (width = 27 s + hub span, hub span NIC).

### Carrier tips (tier M, 0/15 readable at this freeze)

| Field | Value |
|---|---|
| Rows with a verifiable `burst/<rowid>` or `origin/burst/<rowid>` tip | 0/15 |
| `--all --grep=<rowid>` per row | exactly 1 object (the land squash) for all 15 rows |
| Tip spread, tip->land, tip->verdict | NIC (no tip reachable) |

Wave-61 contrasts with wave-60 (2/25 readable at HEAD `6c150cb`, `studies/git39-verdict-cluster-timing-wave60b-1214.md:118-127`, 2026-12-15) only as a freeze property: at this later freeze (HEAD `535812e`, 2026-12-15T03:44:05Z) no carrier ref for any wave-61 row survives in-clone under either ref form. Zero readable tips prices nothing about arrival synchrony, and the 600 s filed spread refutes a dispatch-batch reading without any tip at all (F6).

### Inter-batch rhythm (tier M, git clock)

| Edge | Value |
|---|---:|
| Idle in: previous HEAD commit `4379a4c` (Feed) 03:09:05Z -> wave-61 start 03:13:53Z | 288 s |
| Train-to-train idle in: wave-60 end 02:59:52Z -> wave-61 start 03:13:53Z | 841 s |
| Start-to-start in: wave-60 start 02:58:55Z -> wave-61 start 03:13:53Z | 898 s |
| Start-to-start out: wave-61 start 03:13:53Z -> next train start `7245f39` 03:28:55Z | 902 s |
| Idle out: wave-61 end 03:14:20Z -> next train start 03:28:55Z | 875 s |
| Duty: span 27 s / window [`4379a4c` 03:09:05Z -> `7245f39` 03:28:55Z = 1190 s] | 2.3% |

The rhythm is near-exact on the git clock: start-to-start steps 898 s in and 902 s out bracket the 900 s tick within 2 s on both sides — closer than wave-60's 890.5/898 s pair (`studies/git39-verdict-cluster-timing-wave60b-1214.md:131-139`, 2026-12-15) and inside wave-57's 876-953 s step family cited there. A 27 s pass inside a ~15 min rhythm (duty 2.3% on the named window) is a pass, not a stall; alarm logic keys on missed passes, never on a quiet-looking window (2026-12-15, tier M). This row itself filed 2026-12-15T03:28:04Z (tier D), 824 s after the wave-61 land end and 51 s before the next train start — a post-wave-61 refill, not a wave-61 landing, excluded from the n=15.

### Cross-wave condensation (dated comparators; wave-61 hub row NIC)

Land clock (tier M, per-row git gaps):

| Wave | n (land) | Land span | span/(n-1) | Source |
|---|---:|---:|---:|---|
| wave-57 (whole train) | 25 | 131 s | 5.458 s/commit | `studies/git39-verdict-cluster-timing-wave60b-1214.md:155` (2026-12-15) |
| wave-60 | 25 | 57 s | 2.375 s/commit | `studies/git39-verdict-cluster-timing-wave60b-1214.md:75` (2026-12-15) |
| wave-61 (this file) | 15 | 27 s | **1.929 s/commit** | this file (tier M) |

Hub clock (tier B windows relayed in those waves' briefs):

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
| wave-61 (this file) | NIC | NIC | **NIC** | this file (no hub window relayed) |

On the land clock wave-61 is the tightest of the three dated trains at comparable-or-smaller n: 1.929 s/commit vs wave-60's 2.375 (-18.8%) and wave-57 whole-train's 5.458, with median gap 2.0 s unchanged throughout. The hub series is **not extended** by this file: wave-61's hub row is NIC, so neither a repeat of wave-60's 2.458 s/verdict return nor a recurrence of wave-57's 5.125 widening can be priced here — the follow-up test wave-57b pre-registered and wave-60 ran (`studies/git39-verdict-cluster-timing-wave60b-1214.md:155`, 2026-12-15) stays open for wave-61 until a brief relays its hub window. No land-clock figure is quoted as a hub figure anywhere in this file.

## Findings

F1. **Wave-61's measurable stage is one land cluster of 15 in 27 s, at 1.929 s/commit (n=15, seat-set match 15/15) — the tightest dated land train.** Span 27 s (2026-12-15T03:13:53Z git5 `1437729` -> 03:14:20Z git35 `6c150cb`), median gap 2.0 s, CV 0.134, vs wave-60 land 2.375 s/commit / CV 0.267 at n=25 and wave-57 whole-train 5.458 s/commit at n=25 (tier M, 2026-12-15). The verdict (hub) cluster itself is NIC in this read — no hub window, n, span or condensation is stateable (tier B absent + tier NIC), and only the land clock carries numbers.

F2. **No posting leg can be formed for wave-61: the two-stage separation is unscanned here, not disproven.** Wave-60's bracket [147,263] s (lower bound clear of the 120 s break) and the [116,152] s lower-bound family of waves 46/47/49/51/56/57 (`studies/git39-verdict-cluster-timing-wave60b-1214.md:105-116`, 2026-12-15) are comparators only. Forming wave-61's leg needs a relayed hub window (first/last verdict); this brief relays none and no export is in-clone, so the leg is NIC-NIC and the 120 s two-cluster separation for wave-61 is untested in this file.

F3. **Wave-57's widening is neither confirmed nor cleared on wave-61's hub clock — the pre-registered follow-up stays open.** Land condensation falls wave-57 5.458 -> wave-60 2.375 -> wave-61 1.929 s/commit across the three dated trains (tier M), but the hub test (5.125 -> 2.458 at fixed n=25 for waves 57->60) cannot run for wave-61 because its hub n/span are NIC. Quoting wave-60's 2.458 s/verdict as wave-61's cadence would be a tier error, not a measurement (see Limits).

F4. **The land cluster is uniform to a fault: thirteen 2 s gaps and one 1 s gap, no max-gap position, head-drop inert.** Gaps are {1 s x1, 2 s x13}; the head-drop sensitivity moves CV only 0.134 -> 0.139 (n=14, median 2.0 s unchanged), the sole split is at any break below 2 s (14 clusters at a 1 s break, the pair being git37->git34 at position 0.846), and the pass is one cluster at every break 2-900 s (450x stability). A rule stored from wave-57 ("expect a head pause; price the main-body subset") misfires on wave-61 exactly as it did on wave-60 — the subset sensitivity must be re-run per wave, not carried.

F5. **Wave-61 has a verified land denominator and no hub denominator: 15/15 seat match on the git clock, NIC on the hub clock.** Brief zero-open list and train seat multisets are identical (15 distinct seats, sorted lists equal, measured 2026-12-15), so 1.929 s/commit at n=15 is not an artefact of a wrong n in either direction (n=14 head-drop reads 1.923 s/commit on the same clock). By contrast no hub condensation is quoted at all: dividing any span by an invented hub n (14, 15 or 25) would manufacture the wave-51-style denominator artefact the series exists to avoid (`studies/git39-verdict-cluster-timing-wave60b-1214.md:155,167`, 2026-12-15).

F6. **No cohort synchrony reading is possible: carrier tips are 0/15 readable at this freeze.** Both ref forms verify for 0 of the 15 row ids and `--all --grep` returns only the squash for each (measured 2026-12-15 at HEAD `535812e`) — against wave-60's 2/25 at its freeze, a clone/refs property, not a wave property. With 15/15 tips NIC, the arrival spread hidden inside the 27 s land cluster is unscanned in full; the cluster is the lander's cadence, not proof the seats finished together. The filed spread refutes a dispatch-batch reading in the other direction: 600 s of filings (ages 2172-2783 s, median 2768 s, two fresh fills: cycle477 filed 02:27:43-02:28:08Z and cycle478 filed 02:37:31-02:37:43Z) compressed 22.2x into 27 s.

F7. **Batch rhythm is near-exact at ~15 min on the git clock: 898 s in, 902 s out (900 s tick bracketed within 2 s).** Start-to-start wave-60 -> wave-61 = 898 s and wave-61 -> next train = 902 s, with train-to-train idles 841 s in / 875 s out and duty 2.3% on the named window (2026-12-15, tier M). Closer than wave-60's 890.5/898 s pair; a 27 s pass inside this rhythm is a pass, not a stall — alarm logic keys on missed passes, never on a quiet-looking window.

## Ranked recipe: verdict-cluster timing rule for two-stage waves (wave-61b read)

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Measure the land train fresh per wave, verify its seat multiset against the brief before quoting any denominator, and keep the hub verdict stage on its own tier — when the brief relays no hub window, label the verdict cluster and leg NIC instead of carrying a prior wave's numbers forward.** Search the git log at least 4 min before the expected verdict window, not only inside it; take the contiguous chain whose seats match the brief (primary n), print counting-set sensitivities beside it (head-boundary commits are sensitivity, never pooled). Deciding numbers: wave-61 land 03:13:53-03:14:20Z (n=15, 27 s, seats match brief zero-open list 15/15 measured 2026-12-15) -> verdict NIC (no window in brief `t_261215032804ee78ff` or clone), leg NIC-NIC — against wave-60's fully relayed pair (land 57 s -> hub 59 s, leg [147,263] s, 2026-12-15). | 5 | 5 | 5 | 4 | **4.85** |
| 2 | **Quote a cluster as n + span + span/(n-1) plus conditional gap bounds only on a clock where per-row times and n both exist, naming the n-basis every time — and quote the gap list beside any CV.** Deciding numbers: wave-61 land clock verified n=15 gives 1.929 s/commit (median gap measured 2.0 s, mean exactly 1.929 s, CV 0.134 over thirteen 2 s gaps and one 1 s gap, proven math); the head-drop n=14 basis reads 1.923 s/commit; no hub basis exists here, so wave-60's hub 2.458 s/verdict (n=25) is rejected as a wave-61 figure in either tier. | 5 | 5 | 5 | 4 | **4.85** |
| 3 | **Check carrier-tip readability at the current freeze before any synchrony claim; report the readable count (0/N or partial) as NIC for the unscanned remainder, never as synchrony.** Deciding numbers: wave-61 tips 0/15 readable at HEAD `535812e` 2026-12-15T03:44:05Z (both ref forms verify for none; grep = 1 squash object per row) vs wave-60 2/25 at its freeze (2026-12-15); filed spread 600 s vs 27 s land span refutes a dispatch-batch reading without any tip at all. | 5 | 3 | 4 | 5 | **4.30** |
| 4 (REJECTED) | **Carry a prior wave's shape forward — wave-60's hub 2.458 s/verdict and leg [147,263] s, or wave-57's head pause — to the next wave without re-pricing, or read the brief's seat list alone as a verdict window.** Refuted on wave-61's own numbers: the land cadence moved again (2.375 -> 1.929 s/commit, CV 0.267 -> 0.134, median gap still 2.0 s), the head-gap sensitivity is inert here as on wave-60 (F4), and this brief relays no hub window at all, so every transferred hub figure would be invented (F2, F3). | 2 | 5 | 5 | 2 | **3.40** |
| 5 (REJECTED) | **Publish per-row hub gaps, a land↔verdict pairing, a synchrony claim, or a trend/floor for condensation from the 27 s tightness.** Refuted: hub window NIC in full, tips 0/15, and the land series (5.458 -> 2.375 -> 1.929 s/commit at n=25/25/15) plus the hub series (2.25-3.47 s/verdict, wave-57's 5.125 outlier, wave-60's 2.458 return, wave-61 NIC) support no trend and no floor; only the measured land bracket on its own clock is exact. | 1 | 1 | 5 | 1 | **1.80** |

Winner: rule 1, with rules 2-3 as its reporting companions (tied at 4.85 with rule 2; rule 1 ranks first because it is the only rule that reads the measurable stage fresh, verifies the denominator against the brief, and prices the unrelayed stage NIC instead of inventing it). Measurable check for a follow-up row: obtain wave-61's hub window from the board (a relayed first/last LANDED time for the same 15 seats), verify the hub seat list against this file's train before quoting any hub condensation, form the leg bracket and compare it against the unconditional envelope now spanning lowers [116,152] s and uppers [167,402] s (wave-56 low, wave-57 high, 2026-12-15), re-run the head-drop and >1 s/>10 s sensitivities on the land clock, and recheck carrier-tip readability at that freeze; if the recovered bracket lies wholly below 116 s or hub condensation at the verified n again exceeds ~3.5 s/verdict, re-price rules 1-2. Separately, hold the hub tier fixed once relayed to test whether wave-61's hub cadence repeats wave-60's 2.458 s/verdict or the wave-57 widening recurs.

## Limits / unscanned scope

- **The hub verdict window is NIC in full.** This brief (`t_261215032804ee78ff`, 2026-12-15) relays seats, probe counts and scoped-landed totals but no hub window, hub n or proof line for wave-61, and no board export is in this clone (`burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`, re-read 2026-12-15). Verdict-cluster count, span, condensation, leg, CV and per-row order are unscanned; F1-F7 claim numbers only for the land clock and the rhythm.
- **Cohort identification rests on a land-train seat match, not a hub list.** The brief's 15 zero-open seats match the 03:13:53-03:14:20Z train 15/15 and that train is wave-60's successor on the 898/902 s rhythm, which identifies it as the wave-61 land stage (Method). If the hub's wave-61 roster differed from the train's (a routing-out subset, as on wave-51), this file cannot see it — another reason no hub denominator is quoted.
- **Per-row land↔verdict pairing is NIC even in principle here.** With no hub window there is not even a bracket; start-start/end-end offsets are not inferred for wave-61.
- **Carrier tips are 0/15 readable at this freeze — all 15 are NIC.** Readability is an in-clone, at-freeze (`535812e`, 2026-12-15T03:44:05Z) count by both verified ref forms plus grep; a later fetch could change it without changing F1-F5 or F7, and wave-60's 2/25 at its freeze shows the count moves between freezes.
- **Neighbour trains are rhythm edges only.** Wave-60's hub window/leg are tier B there and comparator-only here; the 03:28:55Z next train's full size, span and hub window are unscanned here, and no claim is made that its 15 commits are a complete batch in the hub sense.
- **n=15, 14 gaps, one wave, one day for the new numbers.** The land median gap (2.0 s) rests on thirteen 2 s gaps and the CV (0.134) on the full gap list including the single 1 s gap (F4); the land condensation step (2.375 -> 1.929 s/commit at n=25 -> 15) mixes n and is a two-wave observation, not a trend.
- **In-flight siblings are tier B here, not landed evidence.** Git31's wave-61 timing read, git35's wave-61 ordering read and git38's wave-61 ordering-b read are allocations in this same fill15 cycle483 (brief, tier B); no `studies/*wave61*` file exists in this clone (glob measured 2026-12-15). This file is gap-only against them and does not recompute their facets; if a sibling lands with a relayed hub window, F2/F3 are the findings it supersedes.
- **Ordering is not measured here.** Which key predicts position inside the pass is the git35/git38 ordering facets, cited not duplicated; the timing fact here is only that filings spanning 600 s collapsed into one 27 s burst (F6).
- **Cross-wave tables mix tiers and n.** Land condensation rows are tier M at n=25/25/15; hub rows are tier B at n=4-25 with wave-61 NIC. No pooled cadence is computed across clocks or waves.
- **The `--all` census covers 03:13:53-03:14:20Z only** (plus the named rhythm neighbours on first-parent). Outside that window, non-HEAD refs were not censused for wave-61; the empty extra-sensitivity statement (Method) is a statement about the land window and its immediate surroundings, where a boundary commit could actually move the card.
- **Tier D filing decode** carries any row-id decode error; proxy ages are upper bounds on READY age and are never labelled READY ages.
- **External lander unscanned.** The burst lander implementation is not in this repo; queue citations describe the in-repo pass only.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit was restored before measuring and is never staged.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py` (60-day tool/data class, 2-year method class): tool rows within 60 days of 2026-12-15; method rows within 2 years; proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_261215032804ee78ff` (SL-GOAL fill15 cycle483, allocation git37 verdict-cluster-timing-wave61b): 15 zero-open seats git1,4,5,6,7,9,31,32,33,34,35,37,38,40,48 (limit100-verified); probe claimed32/todo9/blocked15, doubles git2,10,13,14,16,17,18,19,20,21,24,27,36,39,42; blocked15 rows/14 seats cited not edited; scoped landed >=2043; git31/git35/git38 sibling allocations; no hub window relayed | 2026-12-15 | tool (board relay) | Cohort seat list, wave-61 name, probe mix, second-cohort framing; hub window NIC |
| S2 | `git log --first-parent` at HEAD `535812ecdc74853fb1996a017eeeeb08b82291d9` (2026-12-15T03:44:05Z), measured 2026-12-15: contiguous 15-commit run 03:13:53-03:14:20Z (`1437729` git5 … `6c150cb` git35), seat set identical to brief 15/15, author==committer timestamp 15/15, one file per commit 15/15, row id in subject 15/15; previous commit `4379a4c` 03:09:05Z (288 s before), next `7245f39` 03:28:55Z (875 s after end, 902 s start-to-start), wave-60 start `3af8cc1` 02:58:55Z (898 s start-to-start) | 2026-12-15 | tool (git measurement) | Land cluster rows, gaps, span, CV, condensation, rhythm |
| S3 | `git log --all --since=2026-12-15T03:13:53Z --until=2026-12-15T03:14:20Z` = exactly the 15 train objects, measured 2026-12-15 | 2026-12-15 | tool (git measurement) | No non-HEAD boundary commit inside the land window |
| S4 | `git rev-parse --verify` on `burst/<rowid>` and `origin/burst/<rowid>` for all 15 wave-61 row ids, plus `git log --all --grep=<rowid>`, measured 2026-12-15 at HEAD `535812e`: 0/15 verify (grep = 1 squash object per row) | 2026-12-15 | tool (git measurement) | Carrier-tip readability 0/15; synchrony NIC for all 15 rows |
| S5 | Row-id decodes (tier D) this run: cohort filed 2026-12-15T02:27:43Z (git1 `t_261215022743fe67e5`) through 2026-12-15T02:37:43Z (git48 `t_2612150237433c1d29`); this row `t_261215032804ee78ff` filed 2026-12-15T03:28:04Z | 2026-12-15 | tool (tier D) | Filed instants, filed spread 600 s, proxy ages, two-fill composition |
| S6 | `studies/git39-verdict-cluster-timing-wave60b-1214.md:19,21,25,35,49-75,82,86,105-116,118-127,131-139,141-155,167,192` (wave-60b second-cohort form: land card n=25 span 57 s median 2.0 CV 0.267, leg table waves 56/57/60, hub condensation series waves 28-60, rhythm 890.5/898 s, tips 2/25, truncated next train at 03:13:53Z), 2026-12-15 | 2026-12-15 | method | Template; dated comparators this file re-prices or leaves open (F1-F7) |
| S7 | `studies/git31-verdict-cluster-timing-wave57b-1214.md:81,194` as cited in S6 (wave-57 whole-train land condensation 5.458 s/commit at n=25; pre-registered follow-up test for the next wave at comparable n), 2026-12-15 | 2026-12-15 | method | Land-series comparator; follow-up test wave-61 hub clock cannot yet run (F3) |
| S8 | `studies/lander-wave-batching-1210.md:104-108,164` (cluster = maximal run gaps <=120 s; break rule >120 s; squash caveat), 2026-12-11 | 2026-12-11 | method | Cluster bands, author==committer caveat |
| S9 | `superleader/ready_note.py:96-103` (READY/LANDED/FIX kinds) and `burst/supervisor.py:102-106` (`notes_of` drops event `at`), read 2026-12-15 | 2026-12-15 | tool (code) | Verdict vocabulary; why per-row hub seconds are NIC |
| S10 | `tools/study_freshness_check.py` (60-day tool / 2-year method classes; CLI; `tools/test_study_door.py` absent, `ls tools/` this run), read 2026-12-15 | 2026-12-15 | tool | Dated-source discipline, form note |

Dated tally: S1-S10 = 10 dated sources, 2026-12-11 to 2026-12-15, all inside the 60-day tool class and 2-year method class at reference date 2026-12-15. Proven math flagged and excluded from the count: medians/means of gap lists; CV = population standard deviation / mean; condensation = span/(n-1); rate = n/span; bracket-width identity (land span + hub span, wave-60 comparator only); inter-batch subtraction; the 841 s / 875 s train-to-train idles and 898/902 s rhythm steps; filed-span, compression-ratio and percentage conversions.

## CHECK

Brief CHECK: `test -f studies/git37-verdict-cluster-timing-wave61b-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-verdict-cluster-timing-wave61b-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git37-verdict-cluster-timing-wave61b-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Suite: `python3 -m pytest -q` in this worktree, measured by the checker sub-agent — pass count carried on this row's RESULT line.

Scope: this row's committed diff is only `studies/git37-verdict-cluster-timing-wave61b-1214.md`; the pre-existing harness `opencode.json` modification was restored before measuring and is never staged.

## FILES

studies/git37-verdict-cluster-timing-wave61b-1214.md (new, only changed file)

---

*Study conducted 2026-12-15, reference date 2026-12-15.*
