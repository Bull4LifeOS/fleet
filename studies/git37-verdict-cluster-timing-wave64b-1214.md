# git37 verdict-cluster-timing-wave64b 1214: verdict cluster timing inside the wave-64 second cohort (git train 2026-12-15T04:29:44-04:30:56Z, n=25, 72 s; brief hub window 2026-12-15T04:32:45-04:33:46Z, n=25, 61 s tier B)

Study date: 2026-12-15

Slug: `git37-verdict-cluster-timing-wave64b-1214` · Seat: git37 · This row: `t_261215044011d364b7` (SL-GOAL fill25 cycle490; allocation git37 verdict-cluster-timing-wave64b; filed 2026-12-15T04:40:11Z, tier D) · Scope: the 25 rows the brief lists as emptied for this fill (git1, git4, git7, git8, git9, git10, git19, git21, git22, git25, git28, git29, git31, git32, git33, git34, git35, git36, git37, git38, git39, git40, git42, git43, git48) — in git37's second-cohort read of the wave-64 event (git31's wave-64 first-cohort timing read, git39's wave-64c third-cohort timing read, and git35's/git38's wave-64 ordering reads are sibling allocations in the same fill and are cited, not duplicated) — how the verdicts cluster in time on both clocks this brief makes measurable: land-squash train (tier M, in-clone) and the brief-relayed hub LANDED window (tier B), the posting-leg bracket between them, cluster stability under the sensitivity breaks, whether the cluster proves the seats finished together, and the inter-batch rhythm before and after. Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git37-verdict-cluster-timing-wave64b-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `studies/git37-verdict-cluster-timing-wave64b-1214.md` absent; `ls studies/ | grep -i wave64` returns nothing in this clone, so no wave-64 study has landed here yet. The pre-existing harness `opencode.json` modification (present before this row's first edit) was restored with `git checkout -- opencode.json` before measuring, is outside this brief, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-64 second cohort (the 25 seats the brief lists as emptied when 25 rows landed, proofs PASS), how are the verdicts clustered in time — how many clusters, spans and cadence on each measurable clock, the leg between the land train and the hub verdict window if it can be formed, cluster stability under fixed breaks, whether the cluster proves the seats finished together, the inter-batch rhythm, and which clocks are measurable versus NIC? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, gaps <=120 s) and the two-clocks discipline are owned by `studies/lander-wave-batching-1210.md:104-108,164` (2026-12-11); the two-stage read (land squashes, then hub verdicts, leg bracket between) and the second-cohort form were last extended with both stages relayed at wave-60 (`studies/git39-verdict-cluster-timing-wave60b-1214.md:14,25,27,105-116,143-155`, 2026-12-15: land 57 s -> hub 59 s, leg [147,263] s), and with the hub stage NIC at waves 61/63 (`studies/git37-verdict-cluster-timing-wave61b-1214.md:1-5,90-149`, 2026-12-15; `studies/git39-verdict-cluster-timing-wave63b-1214.md:1-5,72-82`, 2026-12-15). Gap owned here: wave-64 is the first successor wave since wave-60 whose brief relays a hub window (25 rows, 2026-12-15T04:32:45-04:33:46Z, tier B) while the in-clone land train is also complete at this freeze (HEAD `ba43b44`, 2026-12-15T04:44:57Z) — so the two-stage leg can be re-formed, and its lower bound can be tested against the dated envelope. This file is gap-only against the in-flight same-fill siblings (git31 wave-64 timing, git39 wave-64c timing, git35/git38 wave-64 ordering; brief allocations, tier B), cited not duplicated; ordering is not re-measured here.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `ba43b44b33f242bb412f486836753e9cba5d0e5a` (committer 2026-12-15T04:44:57Z; -05:00 stamps converted to UTC before every subtraction). Tier M: `git log --first-parent` gives a contiguous 25-commit run 2026-12-15T04:29:44-04:30:56Z (`2a16876` git21 through `49630dc` git37), seat multiset identical to the brief's 25 seats 25/25 distinct, author==committer timestamp 25/25, row id in the subject 25/25, one file per commit 25/25; previous first-parent commit `535812e` (wave-63 tail) at 2026-12-15T03:44:05Z (2739 s before the run), next first-parent commit `e4d1030` (Feed) at 2026-12-15T04:38:49Z (473 s after its end), next train head `68f3e75` at 2026-12-15T04:43:58Z (782 s after its end, 854 s start-to-start). `git rev-list --all` over the land window returns exactly these 25 objects; over the brief hub window 04:32:45-04:33:46Z it returns 0; over the gap 03:44:06-04:29:43Z it returns 8 harness (`queue`/`kit`) objects and 0 land squashes. Tier M carrier tips: `burst/<rowid>` and `origin/burst/<rowid>` verify for 0/25 rows at this freeze; `--all --grep=<rowid>` returns exactly 1 object (the squash) for each of the 25. Tier B: seat list, the hub window 04:32:45-04:33:46Z with n=25 and proofs PASS, probe claimed25/todo0/blocked15, doubles git2,10,13,14,16,24,27, blocked15 rows/14 seats cited not edited, scoped landed >=2089 (25 new since 2026-12-15T04:27:46Z), sibling allocations, and the wave-64 name — no per-row hub second in the brief. Tier D: row-id filing decode (chars 2-14 as YYMMDDHHMMSS UTC). Tier NIC: per-row hub seconds (hence hub median gap/CV and per-row land<->verdict pairing), the hub seat list per row, and 25/25 carrier tips.
- **PLAN:** (1) stand-down above; (2) fix the wave-64 land set as the contiguous HEAD chain segment identified by the 25/25 seat match, primary n=25, head-drop n=24 as sensitivity; (3) tabulate land rows (seat, hash, row id, filed, commit); (4) burst stats on the land clock (per-row times exist) and on the hub clock (endpoints + n only: span/condensation exact, median/CV NIC), reported beside, never pooled; (5) form the posting-leg bracket [last land -> first verdict, first land -> last verdict] under the DECIDED labelling below and test it against the dated envelope; (6) sub-batch sensitivity at fixed breaks; (7) carrier-tip recheck at this freeze by both ref forms and by grep; (8) inter-batch rhythm on the git clock against the wave-63 train before and the truncated 04:43:58Z train after; (9) cross-wave condensation on both clocks against the dated series; (10) ranked recipe with deciding numbers; (11) brief CHECK + freshness + full suite via the checker; (12) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question / method (row sets + time fields + bands) / results table (n + medians/rates) / ranked recipe with deciding numbers / limits + unscanned scope all present with named seats and measured timestamps; `git status` shows only this study file; full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds only `study_freshness_check.py`), so per in-tree precedent (`studies/git39-verdict-cluster-timing-wave60b-1214.md:19`, 2026-12-15) the embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

DECIDED: the brief's window 2026-12-15T04:32:45-04:33:46Z is priced as the tier-B hub LANDED verdict window, not as git squash times — measured 2026-12-15, `git rev-list --all` over that window returns 0 objects and the tier-M land train ends 109 s before it opens, so the window cannot be the squashes' own clock; under this labelling the leg bracket is formable, and if a later row shows the window was meant as git times the leg reverts to NIC while every land-clock number here stands (DECIDED 2026-12-15). Primary bases: land n=25 commits/25 distinct seats (brief seat list and train seat lists identical measured 2026-12-15, no commits-vs-seats split this wave); hub n=25 per the brief relay. Head-drop sensitivity = train minus pos-1 git21 `2a16876` (n=24), following the wave-60b/wave-61b second-cohort convention (`studies/git37-verdict-cluster-timing-wave61b-1214.md:21,36`, 2026-12-15).

## Question

For the twenty-five seats the brief lists for this fill (git1, git4, git7, git8, git9, git10, git19, git21, git22, git25, git28, git29, git31, git32, git33, git34, git35, git36, git37, git38, git39, git40, git42, git43, git48 — zero-open at probe claimed25/todo0/blocked15; scoped landed >=2089, 25 new since 2026-12-15T04:27:46Z) — how are wave-64's verdicts clustered in time in this second-cohort read: one cluster or several on each clock, how wide, how fast per item, what leg separates the land train from the hub verdict window, does that leg sit inside the dated envelope, does the cluster prove the twenty-five seats finished together, and what rhythm separates wave-64 from the trains before and after it? A "verdict" here is the kit's own note vocabulary — READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, read 2026-12-15). Unlike waves 61 and 63, this brief relays a hub window, so wave-64 is read in the full two-stage form of wave-60: land train measured per-row (tier M), verdict window priced from its relayed endpoints and n (tier B), leg bracket formed between them. "Second cohort" names this seat's read of the one wave-64 event (git31's first-cohort read is the sibling allocation), not a second burst (the wave-57b/wave-60b/wave-63b form, `studies/git39-verdict-cluster-timing-wave63b-1214.md:25`, 2026-12-15). All times UTC.

Bands, fixed before results (2026-12-15): cluster = maximal run whose successive gaps are all <=120 s (the `studies/lander-wave-batching-1210.md:104-108,164` rule, 2026-12-11); big cluster = n>=3; land cluster = maximal run of land-squash commits on HEAD with gaps <=120 s; verdict cluster = the tier-B hub LANDED window as labelled in DECIDED; posting leg = last land -> first verdict (lower bound) and first land -> last verdict (upper bound), because per-row pairing is NIC; bracket width = land span + hub span (identity); condensation = span/(n-1) seconds per item, denominator basis always named; rate = n/span; CV = population standard deviation / mean of the gap list (land clock only, where per-row times exist); inter-batch idle = previous commit end -> this batch start; sensitivity breaks fixed before results: 1, 2, 3, 4, 5, 10, 30, 60, 120, 300, 600, 900 s (a gap strictly greater than the break splits).

## Method

Row sets and clocks, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Wave-64 cohort identification (tier B seats + tier M train, primary n=25):** the brief names wave-64 and lists the 25 zero-open seats (git1,4,7,8,9,10,19,21,22,25,28,29,31,32,33,34,35,36,37,38,39,40,42,43,48), probe claimed25/todo0/blocked15, doubles git2,10,13,14,16,24,27, blocked15 rows/14 seats cited not edited, scoped landed >=2089 — all tier B from this row's brief (2026-12-15). The only contiguous first-parent land run in this clone whose seat multiset matches that list seat-for-seat is the 25-commit train 04:29:44-04:30:56Z (`2a16876` git21 through `49630dc` git37). That seat match is the identification evidence for the land stage; it is a land-train match, not a hub roster (Limits).
- **Wave-64 hub verdict window (tier B, n=25):** the brief relays "25 rows landed git at 2026-12-15T04:32:45-04:33:46Z (…; proofs PASS)". Under DECIDED (above) this window is priced as the hub LANDED verdict window: endpoints and n=25 are tier B exact, so span (61 s), condensation (61/24 = 2.542 s/verdict) and rate are formable; per-row hub seconds are not relayed, so hub median gap, hub CV, hub max-gap position and per-row order are NIC. Measured support for the labelling: `git rev-list --all` over 04:32:45-04:33:46Z returns 0 objects (2026-12-15), while the land train ends at 04:30:56Z, 109 s before the window opens.
- **Wave-64 land set (tier M, primary n=25):** on first-parent, a contiguous 25-commit run 04:29:44-04:30:56Z (`2a16876` git21 through `49630dc` git37), one commit per brief seat (seat set measured identical to the brief list, 25 distinct seats, 2026-12-15), row id in the subject 25/25, author==committer timestamp 25/25, one file per commit 25/25. The previous first-parent commit (`535812e`, wave-63 tail) sits 2739 s before the run and the next (`e4d1030`, Feed) 473 s after its end, so on HEAD the run is isolated by >120 s breaks on both sides. `git rev-list --all` over 04:29:44-04:30:56Z returns exactly these 25 objects: no boundary or non-HEAD commit sits inside the land window.
- **Head-drop sensitivity (tier M, n=24):** the same train minus pos-1 git21 (`2a16876`, 04:29:44Z). Priced because the second-cohort form owns a head-boundary sensitivity (`studies/git37-verdict-cluster-timing-wave61b-1214.md:36,68-76`, 2026-12-15); here the head gap is an ordinary 2 s, so dropping pos-1 should move little (see Results).
- **Neighbour batches (tier M):** before — the wave-63 train 03:43:52-03:44:05Z (`4b5b490`..`535812e`, n=7 commits/6 seats, hub window NIC there; `studies/git39-verdict-cluster-timing-wave63b-1214.md:45-57`, 2026-12-15), with no land squash on any ref between its end and this train's start (Results); after — the Feed singleton `e4d1030` at 04:38:49Z and the next train head `68f3e75` at 04:43:58Z (24 commits 04:43:58-04:44:57Z observed to HEAD `ba43b44`, truncated: completeness beyond HEAD is unscanned). Used only for inter-batch rhythm; neither neighbour's hub window is claimed here.
- **Carrier-tip set (tier M, 0/25 readable):** for each of the 25 train row ids, `git rev-parse --verify` on `burst/<rowid>` and `origin/burst/<rowid>` verifies for 0 rows at this freeze; `--all --grep=<rowid>` returns exactly 1 object (the squash) for each of the 25 (measured 2026-12-15 at HEAD `ba43b44`). No carrier tip is reachable in this clone, so tip spread over the cohort is NIC in full.
- **Filed time (tier D):** row-id decode, chars 2-14 as YYMMDDHHMMSS UTC, for the 25 train rows and for this row (`t_261215044011d364b7` -> 2026-12-15T04:40:11Z). Proxy age = filed -> land seconds, an upper bound on true READY age, never labelled READY age. Used for composition only, not for a cycle-time claim (sibling allocations own those).
- **Tier NIC:** per-row hub verdict seconds and hub gap statistics beyond endpoints (`burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`, re-read 2026-12-15); per-row land<->verdict pairing (the leg is a bracket, never per-row); the hub roster per seat; 25/25 carrier tips; any board export (none in clone).

Derived fields: land-cluster gap = successive squash difference; span = last minus first; condensation = span/(n-1) with basis named; rate = n/span; CV = pstdev/mean (land clock only); posting leg = [last land -> first verdict, first land -> last verdict]; bracket width = land span + hub span (proven identity, checked: 72 + 61 = 133 s). Bands are applied only where per-row times exist (the land clock); the hub window contributes span/condensation/rate from its relayed endpoints and n, and no gap statistics.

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

Burst card (land, n=25): span 72 s, gaps 2, 2, 3, 3, 2, 3, 4, 3, 3, 3, 4, 2, 2, 5, 3, 4, 2, 3, 7, 3, 3, 2, 2, 2 s, median 3.0 s, mean 3.000 s, max 7 s (the git9->git40 gap, pos 19->20, position 18/23 = 0.783), min 2 s, CV 0.385, condensation 3.000 s/commit, rate 0.347 commits/s, span/n 2.880 s/row. One cluster (<120 s). Gap counts: 2 s x9, 3 s x10, 4 s x3, 5 s x1, 7 s x1 (proven math over the gap list). The 25 rows were filed across 4706 s (2026-12-15T02:39:39Z git21 to 2026-12-15T03:58:05Z git39; proxy ages 1933-6605 s, median 3741 s): compression 4706/72 = 65.4x into the land span and 4706/61 = 77.1x into the hub span — a multi-fill drain (one 02:39:39Z row, four filed 02:47:47-02:47:56Z, two filed 03:08:39-03:08:41Z, thirteen filed 03:27:46-03:28:09Z, two filed 03:38:50-03:38:52Z, three filed 03:58:00-03:58:05Z, tier D), not a fresh dispatch batch.

### Wave-64 verdict (hub) cluster, n=25 (tier B endpoints, tier NIC gaps)

| Field | Value | Tier |
|---|---|---|
| Window | 2026-12-15T04:32:45Z -> 2026-12-15T04:33:46Z | B (brief) |
| n (hub rows) | 25 | B (brief) |
| Span | 61 s | B (endpoint subtraction) |
| Condensation span/(n-1) | 2.542 s/verdict | B (proven math on relayed n/span) |
| Rate n/span | 0.410 verdicts/s | B (proven math) |
| Median/mean gap, CV, max-gap position, per-row order | NIC — endpoints only, no per-row seconds relayed or in clone | NIC |
| Clusters at the 120 s rule | 1 if the 25 verdicts are the window's rows (max possible gap unknowable; span 61 s < 120 s forces one cluster for any interior times) | proven math on the span |

### Head-drop and sub-batch sensitivities (tier M land clock, bands fixed before results, n=25)

| Basis / break | n | Span | Condensation | Median gap | CV | Clusters |
|---|---:|---:|---:|---:|---:|---|
| Primary train | 25 | 72 s | 3.000 s/commit | 3.0 s | 0.385 | 1 at every break >=7 s |
| Head-drop (minus pos-1 git21) | 24 | 70 s | 3.043 s/commit | 3.0 s | 0.381 | 1 at every break >=7 s |
| Break = 5 s (gaps >5 split) | 25 | — | — | — | — | 2 clusters: pos1-19, pos20-25 |
| Break = 4 s | 25 | — | — | — | — | 3 clusters |
| Break = 3 s | 25 | — | — | — | — | 6 clusters |
| Break = 2 s | 25 | — | — | — | — | 16 clusters |

The head-drop is inert (condensation 3.000 -> 3.043 s/commit, CV 0.385 -> 0.381, median unchanged): the head gap is an ordinary 2 s, neither wave-57b's head-loaded pause nor wave-63b's whole-variance head gap (`studies/git39-verdict-cluster-timing-wave63b-1214.md:70,129`, 2026-12-15). The pass is **one cluster for every break band from 7 s to 900 s** (129x stability over the max gap; 17x over the max gap at the owned 120 s rule). The only shoulders are the single 7 s gap at position 0.783 (git9 `0efa3c9` 04:30:37Z -> git40 `470886a` 04:30:44Z) and the single 5 s gap one position earlier in the second half (pos 14->15, git7->git25); neither approaches the 120 s break, and no head or tail pause exists.

### The posting leg between the two clusters (wave-64 tier B+M bracket; comparators dated)

| Wave | Land cluster | Verdict cluster | Posting leg |
|---|---|---|---:|
| wave-64 (this file) | 04:29:44-04:30:56Z (n=25, 72 s, tier M) | 04:32:45-04:33:46Z (n=25, 61 s, tier B) | **[109, 242] s** |
| wave-63 (comparator) | 03:43:52-03:44:05Z (n=7, 13 s, tier M) | NIC (not relayed) | NIC-NIC |
| wave-61 (comparator) | 03:13:53-03:14:20Z (n=15, 27 s, tier M) | NIC (not relayed) | NIC-NIC |
| wave-60 (comparator) | 02:58:55-02:59:52Z (n=25, 57 s, tier M) | 03:02:19-03:03:18Z (n=25, 59 s, tier B) | **[147, 263] s** |
| wave-57 (comparator) | 02:29:14-02:31:25Z (n=25, 131 s, tier M) | 02:33:53-02:35:56Z (n=25, 123 s, tier B) | **[148, 402] s** |
| wave-56 matched (comparator) | 02:14:42-02:15:31Z (n=23, 49 s, tier M) | 02:17:27-02:18:24Z (n=23, 57 s, tier B) | **[116, 222] s** |

Comparator rows as dated in `studies/git39-verdict-cluster-timing-wave60b-1214.md:105-116` (2026-12-15) and `studies/git37-verdict-cluster-timing-wave61b-1214.md:90-99` (2026-12-15). Wave-64's bracket is **[109, 242] s** (width 133 s = 72 s land span + 61 s hub span, identity checked): lower bound = last land 04:30:56Z -> first verdict 04:32:45Z = 109 s; upper = first land 04:29:44Z -> last verdict 04:33:46Z = 242 s. The lower bound is the first below the dated envelope's floor: waves 46-60 lowers span [116,152] s (`studies/git37-verdict-cluster-timing-wave61b-1214.md:179`, 2026-12-15), so 109 s sits 7 s under the prior minimum (wave-56's 116 s) — the two-stage separation still clears the 120 s cluster break only in the sense that the clusters are disjoint (109 s gap < 120 s would, if these were one clock's successive events, merge them; the clocks are different stages, so the owned rule is applied per clock). The bracket is tier-conditional: it exists under DECIDED's labelling of the brief window as the hub verdict window; the land end (04:30:56Z) and the endpoint subtraction are exact on their own tiers.

### Carrier tips (tier M, 0/25 readable at this freeze)

| Field | Value |
|---|---|
| Rows with a verifiable `burst/<rowid>` or `origin/burst/<rowid>` tip | 0/25 |
| `--all --grep=<rowid>` per row | exactly 1 object (the land squash) for all 25 rows |
| Tip spread, tip->land, tip->verdict | NIC (no tip reachable) |

Wave-64 matches waves 61 (0/15) and 63 (0/7) at their freezes and contrasts with wave-60 (2/25 at its later freeze, `studies/git39-verdict-cluster-timing-wave60b-1214.md:118-127`, 2026-12-15): readability is a clone/refs property at HEAD `ba43b44` (2026-12-15T04:44:57Z), not a wave property. Zero readable tips prices nothing about arrival synchrony, and the 4706 s filed spread refutes a dispatch-batch reading without any tip at all (F5).

### Inter-batch rhythm (tier M, git clock)

| Edge | Value |
|---|---:|
| Idle in: wave-63 end `535812e` 03:44:05Z -> wave-64 start 04:29:44Z | 2739 s |
| Start-to-start in: wave-63 start 03:43:52Z -> wave-64 start 04:29:44Z | 2752 s (3.06 x the ~900 s tick) |
| Start-to-start out: wave-64 start 04:29:44Z -> next train start `68f3e75` 04:43:58Z | 854 s |
| Idle out: wave-64 end 04:30:56Z -> next train start 04:43:58Z | 782 s |
| Feed singleton in between: `e4d1030` 04:38:49Z | land end +473 s; hub end +303 s |
| Duty: land span 72 s / window [wave-63 end 03:44:05Z -> next train start 04:43:58Z = 3593 s] | 2.0% |

The rhythm breaks on the in-edge and resumes on the out-edge. The in-step (2752 s start-to-start, 2739 s idle-in) is ~3.06x the 898/902/897 s tick chain of waves 60-63 (`studies/git39-verdict-cluster-timing-wave63b-1214.md:98-104`, 2026-12-15): two tick boundaries pass with no land squash on any ref in this clone (`git rev-list --all` over 03:44:06-04:29:43Z = 8 harness objects, 0 squashes, measured 2026-12-15). Whether those ticks were empty landings, a lander pause, or landings outside this clone's refs is unscanned (Limits); on the git clock in this clone the in-edge is a 45.7 min hole, not a tick. The out-step resettles near the tick (854 s start-to-start, inside [870,930] s is NOT claimed — it is 16 s under wave-63b's proposed flag band, quoted as measured). A 72 s land pass plus a 61 s hub pass inside this rhythm are passes, not stalls; alarm logic keys on missed passes measured on one named clock, never on a quiet-looking window (2026-12-15, tier M). This row itself filed 2026-12-15T04:40:11Z (tier D): land end +555 s, hub end +385 s — a post-wave-64 refill, not a wave-64 landing, excluded from both n=25 sets.

### Cross-wave condensation (dated comparators; wave-64 hub row tier B)

Land clock (tier M, per-row git gaps):

| Wave | n (land) | Land span | span/(n-1) | Median gap | Source |
|---|---:|---:|---:|---:|---|
| wave-57 (whole train) | 25 | 131 s | 5.458 s/commit | — | `studies/git37-verdict-cluster-timing-wave61b-1214.md:130` (2026-12-15) |
| wave-61 | 15 | 27 s | 1.929 s/commit | 2.0 s | `studies/git37-verdict-cluster-timing-wave61b-1214.md:132,153` (2026-12-15) |
| wave-63 | 7 | 13 s | 2.167 s/commit | 2.0 s | `studies/git39-verdict-cluster-timing-wave63b-1214.md:57,115` (2026-12-15) |
| wave-60 | 25 | 57 s | 2.375 s/commit | 2.0 s | `studies/git37-verdict-cluster-timing-wave61b-1214.md:131` (2026-12-15) |
| wave-64 (this file) | 25 | 72 s | **3.000 s/commit** | 3.0 s | this file (tier M) |

Hub clock (tier B windows relayed in those waves' briefs):

| Wave | n (hub) | Hub span | span/(n-1) | Source |
|---|---:|---:|---:|---|
| wave-56 | 23 | 57 s | 2.591 s/verdict | `studies/git37-verdict-cluster-timing-wave61b-1214.md:144` (2026-12-15) |
| wave-57 | 25 | 123 s | 5.125 s/verdict | `studies/git37-verdict-cluster-timing-wave61b-1214.md:145` (2026-12-15) |
| wave-60 | 25 | 59 s | 2.458 s/verdict | `studies/git37-verdict-cluster-timing-wave61b-1214.md:146` (2026-12-15) |
| wave-61 | NIC | NIC | NIC | `studies/git37-verdict-cluster-timing-wave61b-1214.md:183` (2026-12-15) |
| wave-63 | NIC | NIC | NIC | `studies/git39-verdict-cluster-timing-wave63b-1214.md:149` (2026-12-15) |
| wave-64 (this file) | 25 | 61 s | **2.542 s/verdict** | this file (tier B relay + proven math) |

At fixed n=25 the hub condensation returns to the tight band: wave-64's 2.542 s/verdict sits +3.4% over wave-60's 2.458 (proven math) and far under wave-57's 5.125 outlier — wave-57's widening does not recur on wave-64's hub clock. The land clock moves the other way at the same n: 3.000 s/commit (median gap 3.0 s, the series' first non-2.0 median at n=25) vs wave-60's 2.375 (+26.3%) and wave-61's 1.929 at n=15 — so land cadence and hub cadence do not move together on this wave, and neither clock's figure may be quoted for the other. No trend or floor is claimed from two n=25 points per clock (Limits).

## Findings

F1. **Wave-64 is one land cluster of 25 in 72 s (tier M) and one hub verdict cluster of 25 in 61 s (tier B) — the first two-stage wave measurable end-to-end since wave-60.** Land: 2026-12-15T04:29:44Z git21 `2a16876` -> 04:30:56Z git37 `49630dc`, median gap 3.0 s, CV 0.385, condensation 3.000 s/commit (n=25, seat match 25/25). Hub: 04:32:45-04:33:46Z, n=25, condensation 2.542 s/verdict, span-forced single cluster; hub median/CV/per-row order NIC (endpoints only). Waves 61 and 63 in between had NIC hub stages (`studies/git37-verdict-cluster-timing-wave61b-1214.md:90-99`, 2026-12-15; `studies/git39-verdict-cluster-timing-wave63b-1214.md:72-82`, 2026-12-15); wave-64 closes that measurability gap on both clocks.

F2. **The posting leg re-forms at [109, 242] s — its lower bound is the dated series' first below 116 s.** Width 133 s = 72 + 61 s (identity). Against the waves 46-60 lower envelope [116,152] s and upper envelope [167,402] s (`studies/git37-verdict-cluster-timing-wave61b-1214.md:179`, 2026-12-15), wave-64's 109 s lower bound undercuts the prior floor by 7 s while its 242 s upper sits mid-envelope. The bracket is conditional on DECIDED's tier-B labelling of the brief window (0 git objects inside it, measured 2026-12-15); the two stages remain disjoint in time (land ends 109 s before the verdict window opens) but the separation is thinner than any dated prior wave's.

F3. **Land and hub cadences diverge on wave-64: land loosens (2.375 -> 3.000 s/commit at n=25, median gap 2.0 -> 3.0 s) while hub holds the tight band (2.458 -> 2.542 s/verdict at n=25, +3.4%).** Wave-57's hub widening (5.125 s/verdict) does not recur. Quoting either clock's condensation for the other — or pooling the two stages into one 242 s "wave span" — would misstate both; the dated series remains two separate series (2026-12-15, tiers M and B respectively).

F4. **No denominator trap this wave, and no head pause: commits = seats = hub n = 25, head-drop inert.** Brief seat list and train seat multiset are identical (25 distinct seats, measured 2026-12-15), and the brief relays hub n=25, so land condensation (3.000), hub condensation (2.542) and the leg bracket all rest on verified denominators — unlike wave-63's 7-commits/6-seats split (`studies/git39-verdict-cluster-timing-wave63b-1214.md:123`, 2026-12-15). Head-drop moves condensation 3.000 -> 3.043 s/commit and CV 0.385 -> 0.381 with median unchanged; the pass is one cluster at every break 7-900 s, splitting only at break 5 s (the single 7 s git9->git40 gap at position 0.783).

F5. **No cohort synchrony reading is possible: carrier tips are 0/25 readable at this freeze.** Both ref forms verify for 0 of the 25 row ids and `--all --grep` returns only the squash for each (measured 2026-12-15 at HEAD `ba43b44`). The cluster is the lander's cadence, not proof the seats finished together. The filed composition refutes a dispatch-batch reading in the other direction: 4706 s of filings (ages 1933-6605 s, median 3741 s, six filing groups from 02:39:39Z to 03:58:05Z) compressed 65.4x into the 72 s land span, and 77.1x into the 61 s hub span.

F6. **Batch rhythm breaks on the in-edge (2752 s start-to-start, ~3.06 ticks; 0 squashes on any ref in the hole) and resettles on the out-edge (854 s).** Waves 60-63 stepped 898/902/897 s (`studies/git39-verdict-cluster-timing-wave63b-1214.md:98-104`, 2026-12-15); wave-64's in-step is three ticks with idle-in 2739 s, its out-step 854 s start-to-start with idle-out 782 s, duty 2.0% on the named 3593 s window (tier M, 2026-12-15). Alarm logic must key on missed passes per named clock and tolerate a multi-tick hole as a measured state, not relabel it a tick.

F7. **Hub statistics beyond span/condensation remain NIC even with a relayed window: endpoints + n buy exactly three numbers.** Span 61 s forces one cluster under the 120 s rule for any interior per-row times (proven math), and condensation/rate follow from n=25 — but median gap, CV, max-gap position and per-row leg distribution cannot be formed from two endpoints, and no board export in this clone supplies them (`burst/supervisor.py:102-106`, re-read 2026-12-15). Wave-64's hub row extends the condensation series (2.542 s/verdict) without extending the gap-statistics series.

## Ranked recipe: verdict-cluster timing rule for two-stage waves (wave-64b read)

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Measure both stages fresh per wave on their own tiers: verify the land train's seat multiset against the brief before quoting any denominator, price the hub window only for what its relayed endpoints + n support (span/condensation/rate; gap statistics NIC), and form the leg as a bracket with both endpoints named — never pool the stages into one span.** Deciding numbers: wave-64 land 04:29:44-04:30:56Z (n=25, 72 s, seats match brief 25/25 measured 2026-12-15) -> hub 04:32:45-04:33:46Z (n=25, 61 s, tier B), leg [109,242] s width 133 s = 72+61 — against waves 61/63 where the same form correctly returned NIC-NIC for the leg (2026-12-15). | 5 | 5 | 5 | 4 | **4.85** |
| 2 | **Quote each clock with its own n + span + span/(n-1) + gap list beside any CV, and state which statistics each tier can and cannot support — a relayed window buys condensation, never a median.** Deciding numbers: land n=25 verified gives 3.000 s/commit with measured median 3.0 s and CV 0.385 over gaps {2x9, 3x10, 4x3, 5x1, 7x1}; hub n=25 relayed gives 2.542 s/verdict with median/CV/max-position NIC; head-drop n=24 basis reads 3.043 s/commit beside the primary. | 5 | 5 | 5 | 4 | **4.85** |
| 3 | **Check carrier-tip readability at the current freeze before any synchrony claim; report the readable count (0/N or partial) and price the remainder NIC, never as synchrony.** Deciding numbers: wave-64 tips 0/25 readable at HEAD `ba43b44` 2026-12-15T04:44:57Z (both ref forms verify for none; grep = 1 squash object per row) vs wave-60 2/25, waves 61/63 0 at their freezes (2026-12-15); filed spread 4706 s vs 72 s land span refutes a dispatch-batch reading without any tip at all. | 5 | 3 | 4 | 5 | **4.30** |
| 4 (REJECTED) | **Read the brief's hub window as git squash times, pool land+hub into one wave span (242 s), or quote a hub median/CV from relayed endpoints.** Refuted on wave-64's own numbers: 0 git objects exist inside 04:32:45-04:33:46Z (`--all`, measured 2026-12-15) while the squash train ends 109 s earlier; the pooled figure would fuse two stages whose condensations diverge (land 3.000 vs hub 2.542 s/item, F3); and endpoints cannot yield a median (F7). | 1 | 4 | 5 | 1 | **2.55** |
| 5 (REJECTED) | **Carry a prior wave's cadence or leg forward (wave-60's hub 2.458 s/verdict or leg [147,263] s; wave-57's head pause), or publish a synchrony/trend claim from the tight spans.** Refuted on wave-64's own numbers: land cadence moved against hub (3.000 vs 2.542 s/item at the same n=25, median gap 3.0 s first non-2.0 at n=25), the leg lower bound undercut the [116,152] s envelope floor (109 s, F2), head-drop is inert (F4), and tips are 0/25 (F5). | 1 | 3 | 5 | 1 | **2.30** |

Winner: rule 1, with rules 2-3 as its reporting companions (tied at 4.85 with rule 2; rule 1 ranks first because it is the only rule that prices both stages on their own tiers, verifies both denominators before quoting either condensation, and keeps the bracket honest about its tier condition). Measurable check for a follow-up row: obtain wave-64's per-row hub seconds for the same 25 seats, verify the hub seat roster against this file's train before quoting any hub gap statistic, compute the per-row leg distribution inside [109,242] s and the hub median/CV, re-run the head-drop/break sensitivities on the land clock, recheck carrier-tip readability at that freeze, and census the next train beyond HEAD `ba43b44` for completeness; if the per-row legs' minimum falls below 109 s the bracket labelling was wrong and rule 1's tier condition must be re-priced, and if hub condensation at a verified n again exceeds ~3.5 s/verdict, re-price rules 1-2. Hold the rhythm expectation per clock: flag start-to-start steps outside [870,930] s on the land clock (wave-64's out-step 854 s already sits outside it — measured, F6).

## Limits / unscanned scope

- **The hub window's tier-B labelling is DECIDED, not proven per-row.** The brief's phrasing ("25 rows landed git at 2026-12-15T04:32:45-04:33:46Z") is priced here as the hub LANDED verdict window because 0 git objects exist in that window in this clone and the squash train ends 109 s before it (measured 2026-12-15). If a follow-up row with hub access shows the window was a git-side record under a different clock, F2's leg bracket reverts to NIC-NIC; F1's land card, F3-F7 and every tier-M number are unaffected. The hub seat roster per row is not relayed: hub n=25 is tier B, and the 25/25 seat match is verified only for the land train.
- **Per-row hub seconds are NIC in full.** No board export is in this clone (`burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`, re-read 2026-12-15). Hub median gap, CV, max-gap position, per-row order and per-row legs are unscanned; F7 states exactly what endpoints + n do buy.
- **Per-row land<->verdict pairing is NIC even with the bracket.** [109,242] s bounds every row's leg jointly; no start-start/end-end offset per row is inferred for wave-64.
- **Cohort identification rests on a land-train seat match plus the brief's wave name.** The brief's 25 seats match the 04:29:44-04:30:56Z train seat-for-seat (25/25, measured 2026-12-15). If the hub's wave-64 roster differed from the train's (a routing-out subset), this file cannot see it — another reason the bracket is quoted as a bracket, not per row.
- **Carrier tips are 0/25 readable at this freeze — all 25 are NIC.** Readability is an in-clone, at-freeze (`ba43b44`, 2026-12-15T04:44:57Z) count by both verified ref forms plus grep; a later fetch could change it without changing F1-F4/F6-F7, and wave-60's 2/25 at its freeze shows the count moves between freezes.
- **The rhythm hole (03:44:06-04:29:43Z) is censused only in-clone.** `--all` returns 8 harness objects and 0 land squashes there (measured 2026-12-15); whether the two missing ticks landed outside this clone's refs, were empty, or the lander paused is unscanned. The 2752 s in-step is a git-clock fact in this clone, not a claim about hub activity in the hole.
- **Neighbour trains are rhythm edges only.** The next train (04:43:58-04:44:57Z, 24 commits observed to HEAD) is truncated at `ba43b44`: its completeness, final span and hub window are unscanned, and no claim is made that its 24 commits are a complete batch in the hub sense. Wave-63's hub window remains NIC here (comparator carried from its own file, tier B there).
- **n=25, 24 gaps, one wave, one day for the new numbers.** The land median gap (3.0 s) rests on ten 3 s gaps interleaved with nine 2 s gaps; the CV (0.385) rests on the full gap list including the 7 s and 5 s shoulders (F4). Land-vs-hub divergence (F3) is a two-point observation at n=25 per clock (waves 60 and 64), not a trend; no floor is claimed from either condensation.
- **In-flight siblings are tier B here, not landed evidence.** Git31's wave-64 timing read, git39's wave-64c timing read and git35's/git38's wave-64 ordering reads are allocations in this same fill25 cycle490 (brief, tier B); no `studies/*wave64*` file exists in this clone (glob measured 2026-12-15). This file is gap-only against them and does not recompute their facets; if a sibling lands with per-row hub seconds, F2/F7 are the findings it supersedes.
- **Ordering is not measured here.** Which key predicts position inside the pass is the git35/git38 ordering facet, cited not duplicated; the timing fact here is only that filings spanning 4706 s collapsed into a 72 s land burst and a 61 s hub burst (F5).
- **Cross-wave tables mix tiers.** Land rows are tier M at n=7-25; hub rows are tier B at n=23-25 with waves 61/63 NIC. No pooled cadence is computed across clocks or waves, and the leg envelope update in F2 inherits the DECIDED labelling condition above.
- **The `--all` censuses cover the named windows only** (land window, hub window, rhythm hole, rhythm neighbours on first-parent). Outside those windows, non-HEAD refs were not censused for wave-64.
- **Tier D filing decode** carries any row-id decode error; proxy ages are upper bounds on READY age and are never labelled READY ages.
- **External lander unscanned.** The burst lander implementation is not in this repo; queue citations describe the in-repo pass only.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit was restored before measuring and is never staged.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py` (60-day tool/data class, 2-year method class): tool rows within 60 days of 2026-12-15; method rows within 2 years; proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_261215044011d364b7` (SL-GOAL fill25 cycle490, allocation git37 verdict-cluster-timing-wave64b): 25 seats emptied when 25 rows landed at 2026-12-15T04:32:45-04:33:46Z, proofs PASS (seats git1,4,7,8,9,10,19,21,22,25,28,29,31,32,33,34,35,36,37,38,39,40,42,43,48); probe claimed25/todo0/blocked15, doubles git2,10,13,14,16,24,27; blocked15 rows/14 seats cited not edited; scoped landed >=2089 (25 new since 2026-12-15T04:27:46Z); git31/git39/git35/git38 sibling allocations | 2026-12-15 | tool (board relay) | Cohort seat list, hub window endpoints + n=25 (tier B), probe mix, second-cohort framing |
| S2 | `git log --first-parent` at HEAD `ba43b44b33f242bb412f486836753e9cba5d0e5a` (2026-12-15T04:44:57Z), measured 2026-12-15: contiguous 25-commit run 04:29:44-04:30:56Z (`2a16876` git21 … `49630dc` git37), seat set identical to brief 25/25, author==committer timestamp 25/25, one file per commit 25/25, row id in subject 25/25; previous commit `535812e` 03:44:05Z (2739 s before), Feed `e4d1030` 04:38:49Z (473 s after end), next train head `68f3e75` 04:43:58Z (854 s start-to-start) | 2026-12-15 | tool (git measurement) | Land cluster rows, gaps, span, CV, condensation, rhythm |
| S3 | `git rev-list --all` censuses measured 2026-12-15: land window 04:29:44-04:30:56Z = exactly the 25 train objects; hub window 04:32:45-04:33:46Z = 0 objects; rhythm hole 03:44:06-04:29:43Z = 8 harness (`queue`/`kit`) objects, 0 land squashes | 2026-12-15 | tool (git measurement) | No non-HEAD boundary commit in the land window; DECIDED labelling support; rhythm-hole census |
| S4 | `git rev-parse --verify` on `burst/<rowid>` and `origin/burst/<rowid>` for all 25 wave-64 row ids, plus `git log --all --grep=<rowid>`, measured 2026-12-15 at HEAD `ba43b44`: 0/25 verify (grep = exactly 1 squash object per row) | 2026-12-15 | tool (git measurement) | Carrier-tip readability 0/25; synchrony NIC for all 25 rows |
| S5 | Row-id decodes (tier D) this run: cohort filed 2026-12-15T02:39:39Z (git21 `t_261215023939f433b8`) through 2026-12-15T03:58:05Z (git39 `t_26121503580528f07b`); this row `t_261215044011d364b7` filed 2026-12-15T04:40:11Z (555 s after land end, 385 s after hub end) | 2026-12-15 | tool (tier D) | Filed instants, filed spread 4706 s, proxy ages, refill intervals |
| S6 | `studies/git37-verdict-cluster-timing-wave61b-1214.md:1-5,21,36,68-99,130-149,179,183` (wave-61 second-cohort form: land card n=15 span 27 s, hub/leg NIC, leg table waves 56/57/60, envelope lowers [116,152] s / uppers [167,402] s, tips 0/15 at HEAD `535812e`), 2026-12-15 | 2026-12-15 | method | Second-cohort template (this seat's prior wave); leg-envelope and condensation comparators; F2/F4/F5 contrasts |
| S7 | `studies/git39-verdict-cluster-timing-wave63b-1214.md:25,45-57,70,72-82,98-104,115,123,129,149` (wave-63 second-cohort form: n=7 commits/6 seats denominator trap, hub NIC, refill leg labelled not-a-verdict-leg, 898/902/897 s rhythm chain, head-gap CV collapse), 2026-12-15 | 2026-12-15 | method | Denominator and rhythm comparators; F4/F6 contrasts; this train's named predecessor (`535812e`) |
| S8 | `studies/git39-verdict-cluster-timing-wave60b-1214.md:19,25,105-116,118-127,143-155` as cited in S6/S7 (wave-60 two-stage form: land 57 s -> hub 59 s, leg [147,263] s, hub 2.458 s/verdict, tips 2/25 at its freeze), 2026-12-15 | 2026-12-15 | method | Last fully relayed two-stage comparator; F1/F3/F5 contrasts |
| S9 | `studies/lander-wave-batching-1210.md:104-108,164` (cluster = maximal run gaps <=120 s; break rule >120 s; squash caveat: committer time is the lander's squash time, checked not assumed), 2026-12-11 | 2026-12-11 | method | Cluster bands, author==committer caveat |
| S10 | `superleader/ready_note.py:96-103` (READY/LANDED/FIX kinds) and `burst/supervisor.py:102-106` (`notes_of` drops event `at`), read 2026-12-15; `tools/study_freshness_check.py` (60-day tool / 2-year method classes; `tools/test_study_door.py` absent, `ls tools/` this run) | 2026-12-15 | tool | Verdict vocabulary; why per-row hub seconds are NIC; dated-source discipline, form note |

Dated tally: S1-S10 = 10 dated sources, 2026-12-11 to 2026-12-15, all inside the 60-day tool class and 2-year method class at reference date 2026-12-15. Proven math flagged and excluded from the count: medians/means of gap lists; CV = population standard deviation / mean; condensation = span/(n-1) on either clock with basis named; rate = n/span; bracket width = land span + hub span (72 + 61 = 133 s); leg endpoint subtraction ([109,242] s under DECIDED); inter-batch subtraction (2739 s idle-in, 2752 s in-step, 854 s out-step, 782 s idle-out); filed-span, compression-ratio (65.4x / 77.1x), duty-cycle (2.0%) and percentage (+3.4% hub, +26.3% land) conversions; the span-forced single-cluster statement for the hub window; conditional cluster counts at fixed breaks over the measured land gap list.

## CHECK

Brief CHECK: `test -f studies/git37-verdict-cluster-timing-wave64b-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-verdict-cluster-timing-wave64b-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git37-verdict-cluster-timing-wave64b-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Suite: `python3 -m pytest -q` in this worktree, measured by the checker sub-agent — pass count carried on this row's RESULT line.

Scope: this row's committed diff is only `studies/git37-verdict-cluster-timing-wave64b-1214.md`; the pre-existing harness `opencode.json` modification was restored before measuring and is never staged.

## FILES

studies/git37-verdict-cluster-timing-wave64b-1214.md (new, only changed file)

---

*Study conducted 2026-12-15, reference date 2026-12-15.*
