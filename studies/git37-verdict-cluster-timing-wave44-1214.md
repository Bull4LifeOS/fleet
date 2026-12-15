# git37 verdict-cluster-timing-wave44 1214: verdict cluster timing inside the wave-44 batch (git clock 2026-12-14T22:58:34-55Z, 9 landings, 21 s; hub window NIC)

Study date: 2026-12-15

Slug: `git37-verdict-cluster-timing-wave44-1214` · Seat: git37 · This row: `t_261214231243ec37b8` (SL-GOAL fill9 cycle460; allocation git37 verdict-cluster-timing-wave44; filed 2026-12-14T23:12:43Z, tier D) · Scope: the 9 rows that emptied seats git2, git22, git29, git36, git37, git38, git42, git43, git50 in the wave-44 batch — how the verdicts cluster in time on the git clock (per-row measurable), why the hub-clock verdict window is NIC for this wave, the lander cadence versus the filing spread, the inter-batch rhythm against waves 43/45/46, and the sensitivity of the cluster to an unfiltered `--all` read. Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git37-verdict-cluster-timing-wave44-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `studies/git37-verdict-cluster-timing-wave44-1214.md` absent; no `*wave44*` file exists in `studies/` (glob measured 2026-12-15 = 0), so this is the first wave-44 study of this facet in-clone. The pre-existing harness `opencode.json` modification (present before this row's first edit) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-44 batch (the 9 seats git2,22,29,36,37,38,42,43,50 emptied and refilled by SL-GOAL fill9 cycle460), how are the verdicts clustered in time — one cluster or several, span, cadence, median/max gap, where the long gap sits, whether a tight cluster proves the seats finished together, the inter-batch rhythm, and which clocks are measurable versus NIC? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, gaps <=120 s) and the two-clocks discipline are owned by `studies/lander-wave-batching-1210.md` (2026-12-11); the two-stage land→hub read (land squashes, then hub verdicts, leg between) is owned by `studies/git31-verdict-cluster-timing-wave47-1214.md` (2026-12-15), which prices the posting leg on waves 46/47. Gap owned here: wave-44 is the inverse case — the git-clock land cluster is fully measurable per-row (9/9 squashes, ancestors of HEAD), while no hub verdict window for wave-44 is relayed in the brief or anywhere in-clone, so the hub leg is NIC and must not be imputed from the neighbour legs [137,240] s (waves 43/45). The sibling facets of this same fill9 cycle460 batch (git2 refill latency, git22 claimed→land, git29/git50 fix→landed, git36 fix recovery, git38/git43 ordering, git42 HELP escape) are cited gap-only, not duplicated.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `9f8ddf0` (2026-12-14T19:29:08-05:00 = 2026-12-15T00:29:08Z). Tier M: `git log --all` + `git merge-base --is-ancestor`. Wave-44 land set = the 9 squash commits 2026-12-14T22:58:34Z (git43 `ab90245`) through 22:58:55Z (git22 `a57b216`), one per allocation seat, ancestors of HEAD 9/9, author==committer 9/9, row id in subject 9/9. Tier B: this brief (row `t_261214231243ec37b8`, fill9 cycle460) — 9 emptied seats git2,22,29,36,37,38,42,43,50, probe claimed27/todo20/blocked15, scoped landed >=1869; no hub verdict window is stated in it. Tier D: row-id filing decode (chars 2-14 as YYMMDDHHMMSS UTC). Tier NIC: wave-44 hub verdict window and per-row hub seconds (`burst/supervisor.py:102-106` `notes_of` drops the event `at`), per-row land↔verdict pairing, and 9/9 carrier branch tips (no ref names any wave-44 row id in this clone).
- **PLAN:** (1) stand-down above; (2) fix the wave-44 land set by seat-match (brief allocation seats) + ancestor filter + squash subject, and price the unfiltered-read sensitivity (precursor snapshot 101 s before); (3) tabulate land cluster rows (seat, hash, row id, filed tier D, land tier M) and burst stats; (4) prove the hub window NIC (no window in brief; repo grep for wave44 / 2026-12-14T23:0x hub stamps = 0 usable hits; 0 commits in 23:00-23:03Z); (5) neighbour legs and inter-batch rhythm on both clocks where relayed; (6) cross-wave git-clock condensation table; (7) ranked recipe with deciding numbers; (8) brief CHECK + freshness + full suite via the checker; (9) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question / method (row sets + time fields + bands) / results table (n + medians/rates) / ranked recipe with deciding numbers / limits + unscanned scope all present with named seats and measured timestamps; `git status` shows only this study file; full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds only `study_freshness_check.py`), so per in-tree precedent the embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

## Question

For the nine rows the brief lists as the wave-44 seats emptied by landing and refilled at fill9 cycle460 (git2, git22, git29, git36, git37, git38, git42, git43, git50) — how are those verdicts clustered in time: one cluster or several, how wide, how fast per verdict, where does the long gap sit, does the tight cluster prove the nine seats finished together, what rhythm separates wave-44 from waves 43 and 45, and which clocks are measurable here versus NIC? A "verdict" here is the kit's own note vocabulary — READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, read 2026-12-15). A git commit exists iff the row LANDED, so the git clock times LANDED verdicts; the hub clock times the same verdicts a posting leg later (`studies/git31-verdict-cluster-timing-wave47-1214.md`, 2026-12-15). For wave-44 the git stage is measured per-row and the hub stage is NIC — the inverse of waves 46/47, where the hub window was relayed and the git stage had to be reconstructed. All times UTC.

Bands, fixed before results (2026-12-15): cluster = maximal run whose successive gaps are all <=120 s (the `studies/lander-wave-batching-1210.md` rule, 2026-12-11); big cluster = n>=3; condensation = span/(n-1) seconds per item; rate = n/span; CV = population standard deviation / mean of the gap list (git clock only, where per-row times exist); max-gap position = argmax gap index / (n_gaps-1); inter-batch gap = previous land-cluster start to this land-cluster start (and end-to-start as a cross-check). Bands are applied only where per-row times exist; the hub window for wave-44 gets no band application at all because it is NIC.

## Method

Row sets and clocks, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Wave-44 land set (tier M, primary):** the squash commits naming exactly the brief's 9 allocation seats, in `git log --all`, ancestors of HEAD `9f8ddf0`, author==committer 9/9 so committer time is the lander's squash time (checked, not assumed): git43 `ab90245` 22:58:34Z, git42 `76d44b7` 22:58:36Z, git29 `320f550` 22:58:38Z, git50 `f58f86b` 22:58:40Z, git37 `4a7237b` 22:58:42Z, git36 `510d8fe` 22:58:44Z, git2 `fe25e2b` 22:58:47Z, git38 `c6df5cc` 22:58:52Z, git22 `a57b216` 22:58:55Z (all 2026-12-14). Span 21 s. The seat match to the brief is the cohort reconstruction, labelled as such (the same reconstruction used for wave-45 at `studies/git12-claimed-to-land-cycle-time-wave45-1214.md`, 2026-12-14); it is not a hub join.
- **Unfiltered-read sensitivity (tier M):** the nearest `--all` commit before the train is `f521b0d` 2026-12-14T22:56:53Z (101 s before the first squash), an "agent left these changes uncommitted" snapshot, not an ancestor of HEAD, naming no allocation seat. The nearest after the train is `eff35f6` 23:04:40Z, also a non-ancestor snapshot. Both are excluded by the ancestor + seat-match filter; their effect if included is priced in Limits.
- **Wave-44 hub verdict window (tier NIC):** the brief for this row (`t_261214231243ec37b8`) states no hub LANDED window for wave-44; repo-wide grep for `wave44` returns only two in-clone mentions, both stating the wave-44 window is not in evidence (`studies/git14-help-escape-resolution-rate-wave45-1214.md:161`, `studies/git15-seat-claim-age-distribution-wave45-1214.md:180`, both 2026-12-14). `git rev-list --all --since=2026-12-14T23:00:00Z --until=2026-12-14T23:03:00Z --count` = 0 (measured 2026-12-15), so no commit sits in the plausible neighbour-leg window either. Hub window, per-row hub seconds, hub order and the wave-44 posting leg are therefore NIC, never imputed from neighbour legs.
- **Neighbour waves (tier M land / tier B hub):** wave-43 seat-matched train 22:44:21-22:45:23Z (n=15; hub 22:47:40-48:12Z, `studies/git20-pulse-release-outcomes-wave43-1214.md:4`, 2026-12-14); wave-45 train 23:13:45-23:14:46Z (n=12; hub 23:17:13-45Z, `studies/git12-claimed-to-land-cycle-time-wave45-1214.md:50-54`, 2026-12-14); wave-46 train 23:28:52-29:23Z (n=11; hub 23:31:55-32:20Z, `studies/git31-verdict-cluster-timing-wave47-1214.md:71`, 2026-12-15); wave-47 train 23:58:39-54Z (n=5; hub 2026-12-15T00:01:17-26Z, same source `:70`). Neighbours are used only for rhythm and leg-band comparison; no wave-44 number is borrowed from them.
- **Filed time (tier D):** row-id decode, chars 2-14 as YYMMDDHHMMSS UTC, for the 9 landed rows and for this row. Used only to price the filing spread the land cluster compresses, not for a cycle-time claim (git22's allocation).
- **Carrier tips (tier NIC, 0/9):** `git for-each-ref` names none of the 9 wave-44 row ids in this clone (measured 2026-12-15), so no builder-tip arrival spread exists here; the filed spread is the substitute lower bound and is labelled tier D, not a tip time.
- **Tier NIC:** per-row hub verdict seconds (`burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`, re-read 2026-12-15); per-row land↔verdict pairing; the wave-44 posting leg; 9/9 carrier tips; any board export (none in clone).

Derived fields: land-cluster gap = successive squash difference; span = last minus first; condensation = span/(n-1); rate = n/span; CV = pstdev/mean; posting leg (neighbours only) = [last land -> first verdict, first land -> last verdict]; inter-batch gap = land-start to land-start. The hub window gets no derived field for wave-44.

## Results

### Wave-44 land cluster (tier M, measured 2026-12-15, HEAD `9f8ddf0`)

| # | Seat | Hash | Row id | Filed (tier D) | Land squash (tier M, UTC) |
|---|---|---|---|---|---|
| 1 | git43 | `ab90245` | `t_261214201152e2fc7c` | 2026-12-14T20:11:52Z | 2026-12-14T22:58:34Z |
| 2 | git42 | `76d44b7` | `t_261214185634a2649a` | 2026-12-14T18:56:34Z | 2026-12-14T22:58:36Z |
| 3 | git29 | `320f550` | `t_2612141933353ecb27` | 2026-12-14T19:33:35Z | 2026-12-14T22:58:38Z |
| 4 | git50 | `f58f86b` | `t_2612141843450a7883` | 2026-12-14T18:43:45Z | 2026-12-14T22:58:40Z |
| 5 | git37 | `4a7237b` | `t_261214184339f200a1` | 2026-12-14T18:43:39Z | 2026-12-14T22:58:42Z |
| 6 | git36 | `510d8fe` | `t_261214215146076a12` | 2026-12-14T21:51:46Z | 2026-12-14T22:58:44Z |
| 7 | git2 | `fe25e2b` | `t_2612142121409a366f` | 2026-12-14T21:21:40Z | 2026-12-14T22:58:47Z |
| 8 | git38 | `c6df5cc` | `t_261214221153bbac95` | 2026-12-14T22:11:53Z | 2026-12-14T22:58:52Z |
| 9 | git22 | `a57b216` | `t_26121418563361f354` | 2026-12-14T18:56:33Z | 2026-12-14T22:58:55Z |

Burst card: n=9, span 21 s, gaps in order 2, 2, 2, 2, 2, 3, 5, 3 s, median 2.0 s, mean 2.625 s, max 5 s, CV 0.378, condensation 2.625 s/commit, rate 0.429 commits/s. One cluster (<120 s). The max gap (5 s) is gap 7 of 8 (git2 -> git38), position 6/7 = 0.857 (tail). Five of eight gaps are exactly 2 s: the train runs at a metronome cadence with one tail hesitation.

### Wave-44 verdict window (hub clock)

| Field | Value | Tier |
|---|---|---|
| n (rows) | 9 | B (brief seats) + M (git train) |
| Hub window | NIC — no window relayed in brief or clone | - |
| Span / condensation / rate (hub) | NIC | - |
| Clusters at >120 s rule (hub) | unscanned | - |
| Posting leg land -> hub | NIC for wave-44 | - |

### The filing spread the cluster compresses (tier D -> tier M)

Filed times span 2026-12-14T18:43:39Z (git37) to 22:11:53Z (git38) = 12494 s (3 h 28 m 14 s). Filed->land legs range 2819 s (git38) to 15303 s (git37), median 12303 s. The 21 s land span is a 595x compression of the filing spread: cluster width measures the lander's posting cadence, not seat synchrony. This row itself (`t_261214231243ec37b8`, filed 23:12:43Z tier D) is 828 s after the train end — a post-wave-44 refill, excluded from the n=9 cohort.

### Neighbour posting legs (tier B/M, for band comparison only)

| Wave | Land cluster (tier M) | Hub verdict window (tier B) | Posting leg |
|---|---|---|---:|
| wave-43 | 22:44:21-22:45:23Z, n=15, 62 s | 22:47:40-48:12Z, n=15, 32 s | 137-231 s |
| wave-44 | 22:58:34-22:58:55Z, n=9, 21 s | NIC | NIC |
| wave-45 | 23:13:45-23:14:46Z, n=12, 61 s | 23:17:13-23:17:45Z, n=12, 32 s | 147-240 s |
| wave-46 | 23:28:52-23:29:23Z, n=11, 31 s | 23:31:55-23:32:20Z, n=11, 25 s | 152-208 s |
| wave-47 | 23:58:39-23:58:54Z, n=5, 15 s | 00:01:17-00:01:26Z, n=5, 9 s | 143-167 s |

Every neighbour leg bracket lies wholly above the 120 s break, so wherever both stages are readable the wave is two clusters. Wave-44's leg cannot be priced; the neighbour band [137,240] s is a prediction to test at the next freeze, not a wave-44 measurement.

### Cross-wave git-clock condensation (tier M trains)

| Wave | n | Git span | Median gap | Max gap | span/(n-1) | Source |
|---|---:|---:|---:|---:|---:|---|
| wave-43 | 15 | 62 s | 5.0 s | 8 s | 4.429 s/commit | this run (seat-matched train, §Method) |
| wave-44 | 9 | 21 s | 2.0 s | 5 s | **2.625 s/commit** | this file |
| wave-45 | 12 | 61 s | 4.0 s | 13 s | 5.545 s/commit | `studies/git12-claimed-to-land-cycle-time-wave45-1214.md:51` (2026-12-14) |
| wave-46 | 11 | 31 s | 3.0 s | 7 s | 3.100 s/commit | `studies/git31-verdict-cluster-timing-wave47-1214.md:71` (2026-12-15) |
| wave-47 | 5 | 15 s | 3.5 s | 5 s | 3.750 s/commit | `studies/git31-verdict-cluster-timing-wave47-1214.md:70` (2026-12-15) |

Wave-44 is the tightest git train of the five (2.625 s/commit, max gap 5 s), but n=9 gives only 8 gaps, so one gap moves the median by a full step; the ranking is descriptive, not a trend.

### Inter-batch rhythm (tier M land clock)

| Edge | Land-start to land-start | Previous end to this start |
|---|---:|---:|
| wave-43 (22:44:21Z) -> wave-44 (22:58:34Z) | 853 s (14.22 min) | 791 s |
| wave-44 (22:58:34Z) -> wave-45 (23:13:45Z) | 911 s (15.18 min) | 890 s |
| wave-45 (23:13:45Z) -> wave-46 (23:28:52Z) | 907 s (15.12 min) | 846 s |

Land-start cadence across the four consecutive trains is 853-911 s (~14-15 min): wave-44 sits inside the rhythm, not off it. This also dissolves the earlier two-wave bracket [29m01s, 30m05s] for wave-43->wave-45 (`studies/git15-seat-claim-age-distribution-wave45-1214.md:180`, 2026-12-14): with wave-44's train now measured in-clone, that bracket splits into 853 s + 911 s on the land clock (hub-clock edges remain tier B for waves 43/45 and NIC for wave-44).

## Findings

F1. **Wave-44 is one git-clock cluster of 9 in 21 s, at 2.625 s/commit, median gap 2.0 s, max 5 s in the tail.** Five of eight gaps are exactly 2 s; the single 5 s gap is the last-but-one (position 0.857). CV 0.378 is the lowest of the five trains in the table. Per-row gaps, median, max-gap position and CV are all computable here because the git stage is per-row readable — the case waves 46b/47 could not make on the hub clock.

F2. **The hub-clock stage of wave-44 is NIC, and that is the honest headline alongside F1.** No hub verdict window for wave-44 exists in the brief or in-clone (grep evidence §Method, 2026-12-15). Where neighbours are readable the hub stage is a second cluster 137-240 s later; for wave-44 neither the hub span nor the leg can be stated. Any wave-44 hub number quoted today would be imputed.

F3. **A tight cluster does not mean the seats finished together.** Filed times spread over 12494 s (3 h 28 m) and filed->land legs range 2819-15303 s (median 12303 s), while the land squashes occupy 21 s. The 21 s is the lander's cadence. Carrier-tip spread would widen the lower bound but is 0/9 readable here (§Limits).

F4. **The cluster exists only after the ancestor + seat-match filter.** The raw `--all` read puts a non-ancestor snapshot 101 s before the train (`f521b0d` 22:56:53Z), inside the 120 s break. Unfiltered, the "cluster" becomes n=10, span 122 s, max gap 101 s — a different answer manufactured by a snapshot that is not a landing. Filter first (ancestor of HEAD, squash subject, brief seat), then apply the 120 s rule.

F5. **Batch rhythm is ~14-15 min on the land clock across waves 43-46.** Land-start gaps 853, 911, 907 s. Wave-44 is a regular beat, and the wave-43->wave-45 hub bracket [29m01s, 30m05s] recorded on 2026-12-14 is now explained as two land-clock beats with the wave-44 train between them.

F6. **Wave-44 is the tightest measured git train (2.625 s/commit) on the smallest-but-one n (9).** With 8 gaps the median is fragile (one gap reclassification moves it); treat the condensation ranking as descriptive. The follow-up check is to re-price on the next wave at fixed n before claiming a cadence trend.

F7. **This row is a post-wave-44 refill, not part of the wave.** Filed 2026-12-14T23:12:43Z (tier D), 828 s after the train end and 62 s before the wave-45 train start (23:13:45Z). It is excluded from the n=9 cohort.

## Ranked recipe: verdict-cluster timing rule for waves with a readable git stage and NIC hub stage

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Filter first (ancestor + squash subject + brief seats), then read the git-clock cluster at the 120 s rule and quote n, span, median/max gap, CV and condensation; label the hub stage and leg NIC when no hub window is relayed.** Deciding numbers: wave-44 filtered = n=9, 22:58:34-55Z, span 21 s, gaps 2,2,2,2,2,3,5,3, median 2.0 s, max 5 s tail, CV 0.378, 2.625 s/commit; unfiltered precursor `f521b0d` at 101 s before inflates span to 122 s (measured 2026-12-15). | 5 | 5 | 5 | 4 | **4.85** |
| 2 | **Quote the hub cluster as n + span + span/(n-1) only when per-row hub seconds are NIC — and say NIC outright when not even the window is relayed.** Deciding numbers: neighbour hub windows 32 s (n=15, wave-43), 32 s (n=12, wave-45), 25 s (n=11, wave-46), 9 s (n=5, wave-47); wave-44 hub = NIC (`notes_of` drops `at`). | 4 | 5 | 5 | 4 | **4.45** |
| 3 | **Never infer seat synchrony from a tight cluster; report the filed (or tip) spread beside the span.** Deciding numbers: filed spread 12494 s (3 h 28 m 14 s) vs land span 21 s (595x); filed->land 2819-15303 s, median 12303 s (tier D/M, 2026-12-14/15). | 5 | 4 | 5 | 5 | **4.25** |
| 4 (REJECTED) | **Apply the 120 s rule to raw `git log --all` with no ancestor/seat filter.** Refuted: snapshot `f521b0d` (22:56:53Z, non-ancestor, no allocation seat) merges at 101 s and turns span 21 s into 122 s with max gap 101 s. | 1 | 5 | 5 | 1 | **2.80** |
| 5 (REJECTED) | **Impute the wave-44 hub window or posting leg from the neighbour band [137,240] s.** Refuted: no wave-44 hub stamp exists in brief or clone; the band is a testable prediction for the next freeze, not a measurement (exam class 4). | 1 | 1 | 5 | 1 | **1.80** |

Winner: rule 1. It is the only rule that reads the stage wave-44 actually exposes per-row (the git train), prices the filter that makes the cluster exist, and refuses the stage it cannot see. Rules 2-3 are its reporting companions. Measurable check for a follow-up row: on the next wave, search `git log --all` from 5 min before the first brief-named landing to 10 min after the train end, apply ancestor+seat filter before the 120 s rule, and re-check (a) the leg bracket against the neighbour [137,240] s band once a hub window is relayed, and (b) condensation at fixed n=9 before claiming the 2.625 s/commit cadence is a trend; if a filtered train shows a gap >120 s inside the brief seats, re-price rule 1.

## Limits / unscanned scope

- **Hub verdict window and posting leg for wave-44 are NIC.** No hub LANDED window for wave-44 is stated in this row's brief (2026-12-14) or anywhere in-clone (grep measured 2026-12-15). Neighbour legs [137,231] s (wave-43), [147,240] s (wave-45), [152,208] s (wave-46), [143,167] s (wave-47) are comparators only; the wave-44 leg is unscanned, and the [137,240] s band is a prediction, not a result.
- **Per-row hub seconds are NIC everywhere in this clone.** `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`; no board export is in this clone. Hub order, hub gaps and per-row hub condensation are unscanned for every wave in the tables.
- **Cohort reconstruction is by seat-match, not a hub join.** "Squash commits naming the brief's 9 seats, ancestors of HEAD" reconstructs the train; the brief does not pair rows to commits. A seat whose wave-44 row landed without a squash here, or a second commit for a seat inside the window, would be invisible — none was found (exactly one squash per seat, 9/9).
- **Unfiltered sensitivity is material.** Including non-ancestor snapshot `f521b0d` (2026-12-14T22:56:53Z, 101 s before the train) gives n=10, span 122 s, gaps [101,2,2,2,2,2,3,5,3], median 2.0 s, max 101 s. The filtered read is preferred because the snapshot is not a squash landing, not an ancestor, and names no allocation seat; the sensitivity is stated so the choice is auditable.
- **Carrier tips are 0/9.** No ref in this clone names any wave-44 row id (measured 2026-12-15), so builder-tip arrival times and tip->land legs are unscanned; the filed spread (tier D) is a lower bound on arrival spread, not a tip time.
- **Filed->land legs are tier D upper bounds on cycle time.** Row-id decode gives filing time, not claim time; claim instants are NIC. The median 12303 s is a filing->squash leg, not a claimed->landed leg (git22's allocation).
- **Small n.** n=9 / 8 gaps on one day (2026-12-14). Condensation and CV rankings against waves 43/45/46/47 mix n=5..15; no trend is claimed.
- **Wave-43 train start is seat-matched.** Its precursor `c414f46` (22:43:16Z, git6, non-ancestor, 65 s before the seat-matched train) is excluded by the same filter rule as wave-44's precursor; including it would give n=16, span 127 s. The 853 s rhythm edge uses the seat-matched start 22:44:21Z.
- **External lander unscanned.** The burst lander implementation is not in this repo; queue citations describe the in-repo pass only.
- **Sibling facets not duplicated.** git2 (refill latency), git22 (claimed->land), git29/git50 (fix->landed), git36 (fix recovery), git38/git43 (ordering), git42 (HELP escape) own their facets on this same batch at fill9 cycle460; this file owns only cluster timing.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit is restored before commit and is never staged.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py` (60-day tool/data class, 2-year method class): tool rows within 60 days of 2026-12-15; method rows within 2 years; proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_261214231243ec37b8` (SL-GOAL fill9 cycle460, allocation git37 verdict-cluster-timing-wave44): 9 seats emptied git2,22,29,36,37,38,42,43,50; probe claimed27/todo20/blocked15; doubles git1,3,4,8,9,10,11,13,14,16,19,21,24,27,34,40; scoped landed >=1869; no hub verdict window stated | 2026-12-14 | tool (board relay) | Batch seats, probe counts, NIC hub window |
| S2 | `git log --all` + `git merge-base --is-ancestor` at HEAD `9f8ddf0` (2026-12-15T00:29:08Z), measured 2026-12-15: wave-44 squashes `ab90245` git43 22:58:34Z, `76d44b7` git42 22:58:36Z, `320f550` git29 22:58:38Z, `f58f86b` git50 22:58:40Z, `4a7237b` git37 22:58:42Z, `510d8fe` git36 22:58:44Z, `fe25e2b` git2 22:58:47Z, `c6df5cc` git38 22:58:52Z, `a57b216` git22 22:58:55Z; ancestors 9/9; author==committer 9/9 | 2026-12-15 | tool (git measurement) | Land cluster rows, gaps, span, median, CV, condensation |
| S3 | `git log --all` precursors measured 2026-12-15: `f521b0d` 2026-12-14T22:56:53Z (101 s before train, non-ancestor snapshot), `eff35f6` 23:04:40Z (non-ancestor snapshot); `git rev-list --all --since=2026-12-14T23:00:00Z --until=2026-12-14T23:03:00Z --count` = 0 | 2026-12-15 | tool (git measurement) | Filter sensitivity, no commit in neighbour-leg window |
| S4 | `git for-each-ref` over all refs, measured 2026-12-15: 0 refs name any of the 9 wave-44 row ids | 2026-12-15 | tool (git measurement) | Carrier tips 0/9 NIC |
| S5 | Row-id decodes (tier D, chars 2-14 YYMMDDHHMMSS UTC), measured 2026-12-15: landed rows filed 18:43:39Z-22:11:53Z on 2026-12-14; this row filed 2026-12-14T23:12:43Z | 2026-12-15 | tool (decode) | Filing spread 12494 s, filed->land legs, own-row exclusion |
| S6 | `studies/git31-verdict-cluster-timing-wave47-1214.md:70-71,127-133` (wave-47 land 23:58:39-54Z n=5 span 15 s -> hub 00:01:17-26Z leg [143,167] s; wave-46 leg [152,208] s; two-stage rule), 2026-12-15 | 2026-12-15 | method | Two-stage read, neighbour legs 46/47, recipe form |
| S7 | `studies/git31-verdict-cluster-timing-wave46b-1214.md:51-75` (wave-46 hub window 23:31:55-32:20Z n=11 span 25 s; per-row hub NIC; git quiet span), 2026-12-14 | 2026-12-14 | method | NIC discipline predecessor, wave-46 hub comparator |
| S8 | `studies/git20-pulse-release-outcomes-wave43-1214.md:4,14` (wave-43 hub 22:47:40-48:12Z n=15 seats git1,3,4,8,10,11,18,20,21,26,30,35,39,45,48; 0 commits in hub window), 2026-12-14 | 2026-12-14 | method | Wave-43 hub window, leg comparator [137,231] s |
| S9 | `studies/git12-claimed-to-land-cycle-time-wave45-1214.md:50-54,62` (wave-45 hub 23:17:13-45Z n=12; git train 23:13:45-14:46Z span 61 s; leg bracket 147-240 s; cohort reconstruction by seat match), 2026-12-14 | 2026-12-14 | method | Wave-45 leg, reconstruction precedent |
| S10 | `studies/git15-seat-claim-age-distribution-wave45-1214.md:180` (wave-43->wave-45 bracket [29m01s, 30m05s] "spans the wave-44 landing (not in this clone's evidence)"), 2026-12-14, and `studies/git14-help-escape-resolution-rate-wave45-1214.md:161` (no wave-44 study in-clone) | 2026-12-14 | method | Wave-44 absence in-clone before this file; rhythm predecessor |
| S11 | `studies/lander-wave-batching-1210.md` (cluster = maximal run gaps <=120 s; break rule >120 s; squash author==committer caveat, converted to UTC), 2026-12-11 | 2026-12-11 | method | Cluster bands, committer-time caveat |
| S12 | `superleader/ready_note.py:96-103` (READY/LANDED/FIX kinds) and `burst/supervisor.py:102-106` (`notes_of` drops event `at`), read 2026-12-15 | 2026-12-15 | tool (code) | Verdict vocabulary; why per-row hub seconds are NIC |
| S13 | `tools/study_freshness_check.py` (60-day tool / 2-year method classes; `tools/test_study_door.py` absent, `ls tools/` this run), read 2026-12-15 | 2026-12-15 | tool | Dated-source discipline, form note |

Dated tally: S1-S13 = 13 dated sources, 2026-12-11 to 2026-12-15, all inside the 60-day tool class and 2-year method class at reference date 2026-12-15. Proven math flagged and excluded from the count: medians/means of gap lists; CV = population standard deviation / mean; condensation = span/(n-1); rate = n/span; filed-spread and leg arithmetic (853/911/907 s rhythm edges; 137-240 s neighbour leg brackets; 595x compression ratio); stdlib `datetime`/`statistics` recomputation this run.

## CHECK

Brief CHECK: `test -f studies/git37-verdict-cluster-timing-wave44-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-verdict-cluster-timing-wave44-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git37-verdict-cluster-timing-wave44-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Suite: `python3 -m pytest -q` in this worktree, measured by the checker sub-agent — pass count carried on this row's RESULT line.

Scope: this row's committed diff is only `studies/git37-verdict-cluster-timing-wave44-1214.md`; the pre-existing harness `opencode.json` modification is restored before commit and is never staged.

## FILES

studies/git37-verdict-cluster-timing-wave44-1214.md (new, only changed file)

---

*Study conducted 2026-12-15, reference date 2026-12-15.*
