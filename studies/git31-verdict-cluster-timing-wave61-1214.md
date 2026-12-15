# git31 verdict-cluster-timing-wave61 1214: verdict cluster timing inside the wave-61 batch (land train 2026-12-15T03:13:53-03:14:20Z, n=15, 27 s; hub verdict window not relayed — NIC)

Study date: 2026-12-15

Slug: `git31-verdict-cluster-timing-wave61-1214` · Seat: git31 · This row: `t_2612150327561da363` (SL-GOAL fill15 cycle483; allocation git31 verdict-cluster-timing-wave61; filed 2026-12-15T03:27:56Z, tier D) · Scope: the 15 rows whose seats the brief lists as zero-open at probe (git1, git4, git5, git6, git7, git9, git31, git32, git33, git34, git35, git37, git38, git40, git48) — how the wave-61 verdicts cluster in time: how many clusters on the clock that is measurable here, their spans and cadence, the land-squash train before them, whether the tight train proves the fifteen seats finished together, the inter-batch rhythm, and which clocks are measurable versus NIC for this wave. Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git31-verdict-cluster-timing-wave61-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `studies/git31-verdict-cluster-timing-wave61-1214.md` absent; no `*wave61*` study exists in this clone at HEAD (all fifteen fill15-cycle483 wave-61 facets are allocation-only in the brief, gap-only here, not duplicated). The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-15) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-61 batch (15 seat-rows the brief lists zero-open at probe 2026-12-15T03:27:56Z, tier D), how are the verdicts clustered in time — how many clusters, spans, cadence, the land train before them, whether the tight cluster proves seats finished together, the inter-batch rhythm, and which clocks are measurable versus NIC? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, gaps <=120 s) is owned by `studies/lander-wave-batching-1210.md:104-108` (2026-12-11); the two-cluster read (land squashes, then hub verdicts, with the posting leg between, quoting the leg lower bound) was priced through wave-60 in `studies/git17-verdict-cluster-timing-wave60-1214.md:25,76-104,161-167` (2026-12-15; wave-60 land 57 s, hub 59 s at n=25, leg [147,263] s, lower bound inside [120,160] s). Gap owned here: wave-60's brief relayed a hub verdict window; this brief (cycle483, filed 2026-12-15T03:27:56Z) relays none for wave-61 — only a probe (claimed32/todo9/blocked15, zero-open = the 15 seats, scoped landed >=2043). So wave-61 tests the read with one stage missing: the land clock is fully measurable in-clone, the hub clock and the leg are NIC, and no window may be imputed from the [120,160] s band.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `535812e` (2026-12-15T03:44:05Z). Tier M: `git log --first-parent`. The wave-61 land train is the 15 consecutive first-parent main commits `1437729` git5 03:13:53Z through `6c150cb` git35 03:14:20Z, one per brief zero-open seat (set equality 15/15, DECIDED below), row id in the subject 15/15, author time == committer time 15/15. Carrier tips: 0/15 readable at HEAD by both ref forms (`refs/heads/burst/<row>`, `origin/burst/<row>`); `git log --all --grep=<row>` hits exactly 1 commit (the squash) 15/15. Tier B: probe counts and the zero-open seat list from this brief; no hub LANDED window is relayed. Tier D: row-id filing decode (chars 2-14 as YYMMDDHHMMSS UTC). Tier NIC: per-row hub seconds, the wave-61 hub window itself, per-row land<->verdict pairing, the posting leg, all 15 carrier tips.
- **PLAN:** (1) stand-down above; (2) fix the wave-61 land train by row id + first-parent consecutiveness and prove seat-set equality with the brief's zero-open list; (3) tabulate land train rows (seat, hash, row id, filed, land) and burst stats with break sensitivities at 1/2/3/5/120 s; (4) attempt the hub-window read and record it NIC with the brief evidence for its absence; (5) compute filed cohorts and synchrony spread; (6) carrier-tip readability at this freeze; (7) inter-batch rhythm on the land clock through wave-60, wave-61, and the two following trains; (8) ranked recipe with deciding numbers; (9) brief CHECK + freshness + full suite via the checker; (10) commit only this file by explicit path, restoring `opencode.json` first.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question / method (row sets + time fields + bands) / results table (n + medians/rates) / ranked recipe with deciding numbers / limits + unscanned scope all present with named seats and measured timestamps; `git status` shows only this study file; full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds `study_freshness_check.py` and no study-door test), so per in-tree precedent the embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

## Question

For the 15 rows the brief lists as zero-open at the cycle483 probe (filed 2026-12-15T03:27:56Z; seats git1, git4, git5, git6, git7, git9, git31, git32, git33, git34, git35, git37, git38, git40, git48) — how are those verdicts clustered in time: one cluster or several, how wide, how fast per verdict, what precedes and follows them, does the tight cluster prove the fifteen seats finished together, and what rhythm separates wave-61 from the trains before and after it? A "verdict" here is the kit's own note vocabulary — READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, read 2026-12-15). Unlike wave-60 (`studies/git17-verdict-cluster-timing-wave60-1214.md:31`, 2026-12-15), this brief relays no hub LANDED window for wave-61, so the verdict cluster itself is read only where a clock exists in-clone: the git land-squash train (tier M). All times UTC.

Bands, fixed before results (2026-12-15): cluster = maximal run whose successive gaps are all <=120 s (the `studies/lander-wave-batching-1210.md:104-108` rule, 2026-12-11); big cluster = n>=3; land cluster = maximal run of land-squash commits on main with gaps <=120 s; verdict cluster = the hub LANDED window where one is relayed (NIC here); posting leg = last land -> first verdict (lower bound) and first land -> last verdict (upper bound), computable only with a relayed hub window; condensation = span/(n-1) seconds per item; rate = n/span; CV = population standard deviation / mean of the gap list (land train only, where per-row times exist); inter-batch idle = previous cluster end -> this cluster start. Sensitivities at gap breaks 1, 2, 3, 5 s are reported beside, never pooled with, the owned 120 s rule.

## Method

Row sets and clocks, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Wave-61 batch definition (tier B + tier M, n=15 rows).** The brief (row `t_2612150327561da363`, filed 2026-12-15T03:27:56Z tier D) lists zero-open seats git1, git4, git5, git6, git7, git9, git31, git32, git33, git34, git35, git37, git38, git40, git48 at probe (claimed32/todo9/blocked15, scoped landed >=2043). DECIDED: the wave-61 denominator is n=15 — the 15 consecutive first-parent squashes `1437729`..`6c150cb` (2026-12-15T03:13:53Z-03:14:20Z) whose seats are exactly that zero-open set (set equality 15/15, one row per seat), filed 816 s before the train end by this row's filing. The brief names no hub window and no in-clone document numbers this train a wave; the wave-61 label is the brief's allocation, matched here by seat-set equality, not by a hub timestamp. Scoped-landed >=2043 is a probe aggregate and is not used as the denominator.
- **Wave-61 land train (tier M, n=15 rows):** the 15 land-squash commits on main whose subjects carry each seat's row id, each an ancestor of HEAD, author time == committer time 15/15, consecutive on the first-parent chain of HEAD (`1437729` git5 03:13:53Z through `6c150cb` git35 03:14:20Z; full table in Results). Span 27 s. The preceding main commit is the non-row Feed commit `4379a4c` at 03:09:05Z (288 s before the train start); the following main commit is 875 s after the train end (03:28:55Z, next train).
- **Hub verdict window (tier NIC, n=15 rows):** no window, span, or per-row hub second is relayed in this brief or found in-clone (measured 2026-12-15: no board export in clone; `burst/supervisor.py:102-106` `notes_of` drops the event `at`). Condensation, median/max gap, CV and the posting leg on the hub clock are therefore unstated, never imputed from the wave-46..60 leg series ([116,152] s lower bounds, `studies/git17-verdict-cluster-timing-wave60-1214.md:93-104`, 2026-12-15).
- **Neighbouring trains (tier M land only, for rhythm):** the wave-60 land train 02:58:55-02:59:52Z (n=25, 57 s; `studies/git17-verdict-cluster-timing-wave60-1214.md:44-72`, 2026-12-15), the following train 03:28:55-03:30:06Z (n=15), and the next train 03:43:52-03:44:05Z (n=7 at HEAD `535812e`, truncated — measured tier M, may continue past HEAD). No hub windows are relayed for the following trains either, so they contribute land-clock rhythm only.
- **Carrier-tip set (tier M, 0/15 readable):** no `refs/heads/burst/<row>` or `origin/burst/<row>` ref exists for any of the 15 wave-61 rows in this clone at HEAD `535812e` (2026-12-15T03:44:05Z, ~30 min after the train end), and `git log --all --grep=<row>` finds exactly one commit (the squash) for each. Tip legs are NIC for all 15 and are never pooled or imputed.
- **Filed time (tier D):** row-id decode, chars 2-14 as YYMMDDHHMMSS UTC. Used only for batch composition and the synchrony spread, not for a cycle-time claim. My own row `t_2612150327561da363` decodes to 2026-12-15T03:27:56Z — 816 s after the wave-61 train end and 59 s before the next train start (03:28:55Z) — a refill filed on the next beat, excluded from the wave-61 cohort.
- **Tier NIC:** the wave-61 hub verdict window and per-row hub seconds; per-row land<->verdict pairing; the posting leg; all 15 carrier tips; any board export (none in clone).

Derived fields: land-train gap = successive squash difference; span = last minus first; condensation = span/(n-1); rate = n/span; CV = pstdev/mean. Bands are applied only where per-row times exist (the land train). No conditional hub-gap bounds are stated: with no relayed hub span there is no n-1 gap sum to bound (contrast wave-60, span 59 s at n=25, `studies/git17-verdict-cluster-timing-wave60-1214.md:38`, 2026-12-15).

## Results

### Wave-61 land train (tier M, measured 2026-12-15, HEAD `535812e`)

| # | Seat | Hash | Row id | Filed (tier D, UTC) | Land squash (UTC) |
|---|---|---|---|---|---|
| 1 | git5 | `1437729` | `t_261215022746784fc2` | 2026-12-15T02:27:46Z | 2026-12-15T03:13:53Z |
| 2 | git48 | `90ce72d` | `t_2612150237433c1d29` | 2026-12-15T02:37:43Z | 2026-12-15T03:13:55Z |
| 3 | git7 | `d129f04` | `t_2612150227498a52d0` | 2026-12-15T02:27:49Z | 2026-12-15T03:13:57Z |
| 4 | git6 | `7496226` | `t_26121502274722b968` | 2026-12-15T02:27:47Z | 2026-12-15T03:13:59Z |
| 5 | git31 | `5775dcf` | `t_261215023731b0ead8` | 2026-12-15T02:37:31Z | 2026-12-15T03:14:01Z |
| 6 | git1 | `f94c3c8` | `t_261215022743fe67e5` | 2026-12-15T02:27:43Z | 2026-12-15T03:14:03Z |
| 7 | git40 | `50d1aca` | `t_261215022808775cfb` | 2026-12-15T02:28:08Z | 2026-12-15T03:14:05Z |
| 8 | git4 | `05782fa` | `t_261215022744d85a38` | 2026-12-15T02:27:44Z | 2026-12-15T03:14:07Z |
| 9 | git9 | `60bf05a` | `t_261215022753a8ce55` | 2026-12-15T02:27:53Z | 2026-12-15T03:14:09Z |
| 10 | git32 | `e981781` | `t_261215022801771c45` | 2026-12-15T02:28:01Z | 2026-12-15T03:14:11Z |
| 11 | git33 | `df8e8be` | `t_261215023733547f75` | 2026-12-15T02:37:33Z | 2026-12-15T03:14:13Z |
| 12 | git37 | `b006d89` | `t_2612150237360966dd` | 2026-12-15T02:37:36Z | 2026-12-15T03:14:15Z |
| 13 | git34 | `1061ad0` | `t_2612150228034a8cad` | 2026-12-15T02:28:03Z | 2026-12-15T03:14:16Z |
| 14 | git38 | `aa96b53` | `t_26121502373893a8ea` | 2026-12-15T02:37:38Z | 2026-12-15T03:14:18Z |
| 15 | git35 | `6c150cb` | `t_26121502280483e331` | 2026-12-15T02:28:04Z | 2026-12-15T03:14:20Z |

Burst card (n=15 rows): span 27 s, gaps 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1, 2, 2 s, median 2.0 s, mean 1.929 s, max 2 s (every gap is 1 or 2 s; the sole 1 s gap is 13th, git37 `b006d89` at 03:14:15Z -> git34 at 03:14:16Z), CV 0.134, condensation 1.929 s/commit, rate 0.556 commits/s. One cluster at every break >=2 s, including the owned 120 s rule. Sensitivity: at >1 s break the train splits into 14 runs ([1]x11 + [2] + [1] + [1], the pair being git37->git34 across the sole 1 s gap); at >=2 s break it is one run again. This is the tightest land train in the series by both CV (0.134 vs wave-60 0.267 at n=25, `studies/git17-verdict-cluster-timing-wave60-1214.md:72`, 2026-12-15) and max gap (2 s vs wave-60's 4 s): median and mean differ by 0.071 s (4%), so the headline mean is a fair cadence quote this wave. The 15 squashes are 27 s wide although the 15 rows were filed across 10.00 min (600 s, 2026-12-15T02:27:43Z git1 `t_261215022743fe67e5` to 02:37:43Z git48 `t_2612150237433c1d29`): the land train is the lander's cadence, not the seats' filing order. Filed->land (tier D upper-bound proxy, never a READY age) reads median 2768 s, range 2172-2783 s, but it is a two-cohort artefact: cycle477 rows (n=10, filed 02:27:43-02:28:08Z, within 25 s) read median 2772.5 s (range 2757-2783 s), cycle478 rows (n=5, filed 02:37:31-02:37:43Z, within 12 s) read median 2199 s (range 2172-2200 s) — the ~563 s filed gap between cohorts, not seat work, sets the overall median.

### Wave-61 hub verdict window (tier NIC — not relayed)

| Field | Value (n=15 rows) | Tier |
|---|---|---|
| n (rows, from train / distinct seats) | 15 / 15 | M (seats B) |
| Hub window | **not relayed in brief, not in clone** | NIC |
| Span, condensation, rate | **unstatable** | NIC |
| Clusters at >120 s rule | **unstatable on the hub clock** (one land cluster is proven; the verdict cluster is not) | NIC |
| Median / max hub gap, CV, max-gap position | NIC | - |
| Posting leg [last land -> first verdict, first land -> last verdict] | NIC (last land 2026-12-15T03:14:20Z; first verdict unknown) | NIC |

The asymmetry with wave-60 is the finding, not a gap in this file: wave-60's brief relayed hub 2026-12-15T03:02:19-03:03:18Z (59 s, leg [147,263] s, `studies/git17-verdict-cluster-timing-wave60-1214.md:74-104`, 2026-12-15), so both stages and the leg between were priced. Wave-61's brief relays a probe (zero-open list, scoped landed >=2043 at filing 03:27:56Z) and `1437729`..`6c150cb` was already described at the wave-60 freeze as a train whose "own hub window NIC" (`studies/git39-verdict-cluster-timing-wave60b-1214.md:36,192`, 2026-12-15). No window is imputed here from the wave-46..60 leg band [120,160] s or from the ~900 s rhythm: a window placed by analogy would manufacture a leg and a condensation that no timestamp supports.

### The posting leg between the two clusters (unscanned for wave-61)

| Wave | Land cluster | Verdict cluster | Posting leg | Lower bound |
|---|---|---|---|---:|
| wave-46 | 2026-12-14T23:28:52-29:23Z (n=11, 31 s) | 23:31:55-23:32:20Z (n=11, 25 s) | [152, 208] s | 152 s |
| wave-47 | 23:58:39-23:58:54Z (n=5, 15 s) | 2026-12-15T00:01:17-00:01:26Z (n=5, 9 s) | [143, 167] s | 143 s |
| wave-49 | 00:28:39-00:29:08Z (n=13, 29 s) | 00:31:16-00:31:43Z (n=13, 27 s) | [128, 184] s | 128 s |
| wave-51 | 00:58:50-01:00:15Z (n=23, 85 s) | 01:02:25-01:03:16Z (n=23, 51 s) | [130, 266] s | 130 s |
| wave-52 | 01:13:43-01:14:04Z (n=6, 21 s) | 01:16:12-01:16:26Z (n=6, 14 s) | [128, 163] s | 128 s |
| wave-56 | 02:14:42-02:15:31Z (n=23, 49 s) | 02:17:27-02:18:24Z (n=23, 57 s) | [116, 222] s | 116 s |
| wave-57 | 02:29:14-02:31:25Z (n=25, 131 s) | 02:33:53-02:35:56Z (n=25, 123 s) | [148, 402] s | 148 s |
| wave-60 | 02:58:55-02:59:52Z (n=25, 57 s) | 03:02:19-03:03:18Z (n=25, 59 s) | [147, 263] s | 147 s |
| wave-61 | 03:13:53-03:14:20Z (n=15, 27 s) | **NIC** | **NIC** | **NIC** |

The wave-61 row cannot be completed: last land is measured (2026-12-15T03:14:20Z, `6c150cb` git35), first verdict is not relayed anywhere in-clone. The eight completed rows above (sources `studies/git17-verdict-cluster-timing-wave60-1214.md:93-104`, 2026-12-15) show the leg lower bound holding in [116,152] s, but that band is a prior, not a measurement of wave-61, and rule 1's re-price trigger (lower bound outside [120,160] s) cannot be evaluated this wave. The only dated bound available is the probe itself: the 15 seats were zero-open at filing 2026-12-15T03:27:56Z, so every wave-61 verdict precedes that second — a 816 s ceiling on last-land -> last-verdict, not a leg.

### Carrier tips and the arrival spread (tier M, 0/15 readable)

0/15 rows have a verifiable carrier ref in this clone at HEAD `535812e` (2026-12-15T03:44:05Z, ~30 min after the train end; both `refs/heads/burst/<row>` and `origin/burst/<row>` checked, `git log --all --grep=<row>` = exactly 1 commit each, the squash). Tip spread and tip->land lags are therefore NIC in full. Contrast wave-60, which read 10/25 at its freeze (`studies/git17-verdict-cluster-timing-wave60-1214.md:106-108`, 2026-12-15) and 2/25 at a later freeze (`studies/git39-verdict-cluster-timing-wave60b-1214.md:118-127`, 2026-12-15): readability is a clone-state property (which carrier refs survive pruning at measurement time), never a wave property, and 0/15 here prices nothing about when the seats finished. Filed spread (all 15, tier D): 600 s (10.00 min, 2026-12-15T02:27:43Z-02:37:43Z) against a 27 s land train — 22.2x. Even this much narrower filing spread refutes exact synchrony: the seats were filed in two cohorts ~9.4 min apart (cycle477 n=10 within 25 s at 02:27:43-02:28:08Z; cycle478 n=5 within 12 s at 02:37:31-02:37:43Z) and landed in one 27 s train.

### Cross-wave land condensation (dated comparators)

| Wave | n | Land span | Land span/(n-1) | Land CV | Source |
|---|---:|---:|---:|---:|---|
| wave-56 | 23 | 49 s | 2.227 s/commit | 0.301 | `studies/git39-verdict-cluster-timing-wave56-1214.md:77`, 2026-12-15 |
| wave-57 | 25 | 131 s | 5.458 s/commit | 1.395 | `studies/git17-verdict-cluster-timing-wave60-1214.md:72`, 2026-12-15 |
| wave-60 | 25 | 57 s | 2.375 s/commit | 0.267 | `studies/git17-verdict-cluster-timing-wave60-1214.md:72`, 2026-12-15 |
| wave-61 | 15 | 27 s | **1.929 s/commit** | **0.134** | this file |

Wave-61's land condensation (1.929 s/commit, max gap 2 s, CV 0.134) is the tightest in the priced series — below the ~2.25 s/verdict hub plateau neighbourhood of waves 47/49/51 and below wave-60's 2.375 s/commit land mean. Stated on tier-M land clocks only: with the hub window NIC there is no wave-61 hub condensation to place beside the 2.25-2.80 s/verdict hub series, and no claim that the verdict stage matched the land cadence is made.

### Inter-batch rhythm (tier M land clock)

| Edge | End->start idle | Start->start |
|---|---:|---:|
| wave-60 train (02:58:55-02:59:52Z) -> wave-61 train start (03:13:53Z) | 841 s | 898 s |
| wave-61 train (03:13:53-03:14:20Z) -> next train start (03:28:55Z) | 875 s | 902 s |
| next train (03:28:55-03:30:06Z) -> next2 train start (03:43:52Z) | 826 s | 897 s |

The three start->start steps (898, 902, 897 s; mean 899 s, spread 5 s) bracket the ~880-893 s cadence carried through wave-60 (steps 871/910/898 s, mean 893 s, `studies/git17-verdict-cluster-timing-wave60-1214.md:130-137`, 2026-12-15) about as tightly as land-clock steps can be bracketed. End->start idles (841, 875, 826 s; mean 847 s, spread 49 s) vary with train width (57 s, 27 s, 71 s). The next2 train (03:43:52Z, n=7 at HEAD) is truncated at measurement and contributes only its start edge. Rhythm claims here are land-clock only; no hub windows are relayed for wave-61 or the following trains, so no verdict-clock step is priced through them.

## Findings

F1. **Wave-61's measurable cluster is the land train: one cluster, 27 s at n=15, gaps 1-2 s.** Condensation is 1.929 s/commit (rate 0.556/s), median gap 2.0 s vs mean 1.929 s (4% apart), CV 0.134, max gap 2 s — the tightest land train in the priced series (wave-60 CV 0.267/max 4 s, wave-57 CV 1.395/max 40 s, both 2026-12-15). At every break >=2 s including the owned 120 s rule it is a single cluster; only a >1 s break splits it (14 runs, one pair across the sole 1 s gap). Per-row land times exist here (tier M), unlike the hub clock.

F2. **The verdict cluster and the posting leg are NIC for wave-61 — the brief relays no hub window.** This brief gives a probe (zero-open 15 seats at filing 2026-12-15T03:27:56Z, scoped landed >=2043), not a LANDED window, and no board export in-clone supplies one (`burst/supervisor.py:102-106` drops the event `at`). Hub condensation, hub gaps/CV, and the leg bracket [lower, upper] are all unstatable; the wave-46..60 lower-bound band [116,152] s is a prior only. The sole dated bound is the probe: all 15 verdicts precede 03:27:56Z, i.e. last-land -> last-verdict <= 816 s. Any wave-61 hub number quoted without a relayed window would be imputation, and none is quoted.

F3. **Wave-61 is defined by seat-set equality, DECIDED, not by a hub label.** No in-clone brief numbers the 03:13:53Z train a wave; it is matched to wave-61 because its 15 seats are exactly the brief's zero-open list (15/15) and this row was filed 816 s after its train end. The allocation label is the brief's; the train is this file's measurement. Scoped-landed >=2043 is a probe aggregate and cannot serve as the denominator.

F4. **A tight land train does not mean the seats finished together.** Filed times span 600 s (10.00 min, 2026-12-15, tier D) in two cohorts ~563 s apart (cycle477 n=10 filed within 25 s; cycle478 n=5 within 12 s), against a 27 s land train (22.2x). With carrier tips 0/15 readable there is no second synchrony clock at all this wave: filed times are the only all-15 evidence and they refute exact synchrony. The cluster is manufactured by the lander's posting loop.

F5. **Carrier-tip readability is 0/15 at ~30 min after the train — priced as NIC in full.** Both ref forms fail for all 15 rows and grep hits are exactly 1 (the squash) each. Wave-60 read 10/25 then 2/25 at two freezes (2026-12-15); readability moves with clone ref survival, so 0/15 is a measurement-time clone state, never evidence about seat finish times, and no tip spread is stated.

F6. **Batch rhythm holds on the start->start clock at ~899 s, the tightest three-step spread yet.** Steps into and out of wave-61 are 898, 902, 897 s (mean 899 s, spread 5 s) against the ~893 s mean through wave-60. End->start idles (841, 875, 826 s; mean 847 s) track train widths. The following train starts 875 s after wave-61's end; this row's own filing (03:27:56Z) landed 59 s before that train's start, inside the idle.

F7. **Wave-61's land condensation (1.929 s/commit) sits below the hub plateau neighbourhood — a land-clock statement only.** Waves 47/49/51/60 hub condensations span 2.25-2.458 s/verdict (2026-12-15); wave-61's land mean gap is 1.929 s with no gap above 2 s. Whether its (NIC) verdict stage shared that cadence is unknown, so no plateau extension or break is claimed on the hub clock.

## Ranked recipe: verdict-cluster timing rule for two-stage waves with a missing stage

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Read a wave as two clusters (land train, then hub verdicts, leg between) — and price only the stages a clock actually exists for; where the hub window is not relayed, state the verdict cluster and the leg as NIC, never imputed.** Fix the land set by row id in subject + first-parent consecutiveness, and search the git log from at least 4 min before the train, not only inside any relayed window. Deciding numbers: wave-61 land 03:13:53-03:14:20Z (n=15, 27 s, CV 0.134) with hub window NIC and leg NIC (brief probe 2026-12-15T03:27:56Z gives only a <=816 s ceiling), against wave-60 land 57 s -> hub 59 s leg [147,263] s where both clocks existed (2026-12-15). | 5 | 5 | 5 | 5 | **5.00** |
| 2 | **Span-guard the hub read before asserting a cluster count — and treat a missing window as its own branch, not as span 0.** Deciding numbers: wave-60 span 59 s at n=25 guaranteed one hub cluster (span <=120 s break, proven math, 2026-12-15) while wave-57's 123 s left the count undecidable; wave-61 has no span at all, so neither branch applies and the count is NIC. | 5 | 4 | 5 | 5 | **4.75** |
| 3 | **Never infer seat synchrony from a tight window; report the filed spread (all rows) and the carrier-tip spread on its readable subset only, with readable x/n at measurement time — including 0/N.** Deciding numbers: wave-61 filed spread 600 s (two cohorts, 2026-12-15, tier D) vs 27 s land span; tips 0/15 at ~30 min, so filed times are the sole synchrony evidence. | 5 | 4 | 5 | 5 | **4.75** |
| 4 | **Report the land train's median gap beside its mean, with break sensitivities when any gap exceeds the median.** Deciding numbers: wave-61 median 2.0 s vs mean 1.929 s, CV 0.134, max gap 2 s; at >1 s break the train is 14 runs (one pair across the sole 1 s gap, git37->git34). This wave the mean is fair (4% above median, vs wave-57's 82%) — the sensitivity line is what proves that, wave by wave. | 4 | 5 | 5 | 4 | **4.45** |
| 5 (REJECTED) | **Impute wave-61's hub window or leg from the wave-46..60 band, extend the 2.25 s/verdict hub plateau to wave-61's NIC verdict stage, or read 0/15 carrier tips as seat evidence.** Refuted: the brief relays no hub window (probe only, 2026-12-15T03:27:56Z), tips are a clone-state 0/15 at this freeze, and the only wave-61 hub-clock bound is the <=816 s probe ceiling — every stronger hub statement would rest on analogy, not a timestamp. | 1 | 2 | 5 | 1 | **2.20** |

Winner: rule 1 (5.00). Measurable check for a follow-up row: on the next wave whose brief relays no hub window, (a) fix the land train by row id + first-parent consecutiveness and verify seat-set equality with the brief's zero-open list before naming the wave; (b) state the hub window, condensation and leg NIC with the <=816 s-style probe ceiling as the only bound; (c) re-check the leg lower bound only when a window is relayed, against the series 152, 143, 128, 130, 128, 116, 148, 147 s — a lower bound outside [120,160] s re-prices rule 1; (d) record carrier-tip readability (here 0/15 at ~30 min) at measurement time; and (e) test the ~899 s start-start rhythm (last three steps 898/902/897 s) against the next two land trains, counting truncated trains by their start edge only.

## Limits / unscanned scope

- **The wave-61 hub verdict window is NIC — the central limit of this wave.** No LANDED window, per-row hub second, or board export exists in-clone (measured 2026-12-15; `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}`). Hub condensation, hub median/max gap, CV, max-gap position, per-row hub order, and any hub cluster count are unscanned; only the land clock is priced. The probe ceiling (all verdicts before 2026-12-15T03:27:56Z, <=816 s after last land) is the sole hub-clock statement.
- **Per-row land<->verdict pairing and the posting leg are NIC.** No bracket is stated for wave-61; the wave-46..60 table is comparators only. A follow-up with a relayed hub window could complete the row without changing any land-clock number here.
- **Carrier tips are 0/15 readable.** At HEAD `535812e` (2026-12-15T03:44:05Z) no carrier ref verifies for any wave-61 row by either ref form and grep hits are 1 each. Tip spread, tip->land and tip->verdict legs are unscanned for all 15; F4's synchrony refutation rests on filed times alone. A later fetch could change readability without changing F1-F3/F6.
- **Wave-61 membership is DECIDED by seat-set equality.** The train `1437729`..`6c150cb` is matched to the brief's wave-61 allocation because its 15 seats equal the brief zero-open list exactly; no hub document numbers it. If the hub's wave-61 batch differs, the land-clock stats stand for this train but the wave label would need re-matching.
- **The following trains are truncated at HEAD.** The 03:28:55Z train (n=15 complete by its 03:30:06Z end) and the 03:43:52Z train (n=7 at HEAD, may continue) contribute start edges only; no size, span or hub claim is made for them beyond the rhythm edges measured.
- **Land-train membership uses ancestry and consecutiveness, not time alone.** The train is fixed by row id + first-parent consecutiveness at HEAD `535812e`; a time-window-only read of `git log --all` would mix in off-main carrier commits from other rows. Stats here are for the 15 ancestor squashes.
- **Single night, nine readable waves.** Waves 46/47/49/51/52/56/57/60 (legs) and 56/57/60/61 (land) are replicates from the night of 2026-12-14/15, and the condensation series mixes tiers (git per-row land vs hub aggregate), so neither the 2.25 s/verdict plateau neighbourhood nor the ~899 s rhythm is a proven constant.
- **External lander unscanned.** The burst lander implementation is not in this repo; queue citations describe the in-repo pass only.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit is restored before commit and is never staged.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py` (60-day tool/data class, 2-year method class): tool rows within 60 days of 2026-12-15; method rows within 2 years; proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_2612150327561da363` (SL-GOAL fill15 cycle483, allocation git31 verdict-cluster-timing-wave61): zero-open seats git1, git4, git5, git6, git7, git9, git31, git32, git33, git34, git35, git37, git38, git40, git48 at probe (claimed32/todo9/blocked15, doubles git2,10,13,14,16,17,18,19,20,21,24,27,36,39,42; scoped landed >=2043); no hub LANDED window relayed | 2026-12-15 | tool (board relay) | Batch definition (DECIDED n=15), probe ceiling, NIC status of hub window |
| S2 | `git log --first-parent` at HEAD `535812e` (2026-12-15T03:44:05Z), measured 2026-12-15: wave-61 train `1437729` 03:13:53Z ... `6c150cb` 03:14:20Z (table above); row id in subject 15/15; author time == committer time 15/15; consecutive on first-parent; Feed `4379a4c` 03:09:05Z before, next train start 03:28:55Z after; wave-60 train 02:58:55-02:59:52Z (n=25) | 2026-12-15 | tool (git measurement) | Land train rows, gaps, span, CV, condensation, rhythm steps |
| S3 | Carrier-tip scan measured 2026-12-15: `refs/heads/burst/<row>` and `origin/burst/<row>` verify for 0/15 wave-61 rows at HEAD `535812e`; `git log --all --grep=<row>` hits exactly 1 commit (the squash) for all 15 | 2026-12-15 | tool (git measurement) | Tip readability 0/15; synchrony NIC in full |
| S4 | Row-id decodes (tier D) this run: cohort filed 2026-12-15T02:27:43Z (git1 `t_261215022743fe67e5`) through 02:37:43Z (git48 `t_2612150237433c1d29`), spread 600 s; cohorts cycle477 n=10 (02:27:43-02:28:08Z), cycle478 n=5 (02:37:31-02:37:43Z); this row filed 2026-12-15T03:27:56Z (59 s before next train start) | 2026-12-15 | tool (tier D) | Filed spread and cohorts; own refill position on the rhythm |
| S5 | `studies/git17-verdict-cluster-timing-wave60-1214.md:25,31,38,44-72,76-104,106-137,161-167` (wave-60 land 57 s CV 0.267, hub 59 s at n=25, leg [147,263] s, tips 10/25, filed spread 707 s, rhythm steps 871/910/898 s, [120,160] s re-price trigger), 2026-12-15 | 2026-12-15 | method | Template; leg series; span-guard precedent; rhythm precedent — and the contrast that wave-60's brief relayed a hub window while wave-61's does not |
| S6 | `studies/git39-verdict-cluster-timing-wave60b-1214.md:36,118-127,136,185,192` (03:13:53Z train 15 commits to its HEAD, own hub window NIC; wave-60 tips 2/25 at later freeze; start-start out 898 s), 2026-12-15; `studies/git39-verdict-cluster-timing-wave56-1214.md:77,98-122` (wave-56 land 49 s CV 0.301, leg [116,222] s), 2026-12-15 | 2026-12-15 | method | Wave-61 train's prior NIC status; tip-readability-by-freeze precedent; land comparator |
| S7 | `studies/lander-wave-batching-1210.md:104-108` (cluster = maximal run gaps <=120 s; author==committer squash caveat checked), 2026-12-11 | 2026-12-11 | method | Cluster bands, committer-time caveat |
| S8 | `superleader/ready_note.py:96-103` (READY/LANDED/FIX kinds) and `burst/supervisor.py:102-106` (`notes_of` drops event `at`), read 2026-12-15 | 2026-12-15 | tool (code) | Verdict vocabulary; why per-row hub seconds are NIC |
| S9 | `tools/study_freshness_check.py` (60-day tool / 2-year method classes; CLI; `tools/test_study_door.py` absent, `ls tools/` this run), read 2026-12-15 | 2026-12-15 | tool | Dated-source discipline, form note |

Dated tally: S1-S9 = 9 dated sources, 2026-12-11 to 2026-12-15, all inside the 60-day tool class and 2-year method class at reference date 2026-12-15. Proven math flagged and excluded from the count: medians/means of gap lists; CV = population standard deviation / mean; condensation = span/(n-1); rate = n/span; filed-span, cohort-median and tip-scan arithmetic; rhythm step arithmetic; and percentage/ratio conversions.

## CHECK

Brief CHECK: `test -f studies/git31-verdict-cluster-timing-wave61-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git31-verdict-cluster-timing-wave61-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git31-verdict-cluster-timing-wave61-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Suite: `python3 -m pytest -q` in this worktree, measured by the checker sub-agent — pass count carried on this row's RESULT line.

Scope: this row's committed diff is only `studies/git31-verdict-cluster-timing-wave61-1214.md`; the pre-existing harness `opencode.json` modification is restored before commit and is never staged.

## FILES

studies/git31-verdict-cluster-timing-wave61-1214.md (new, only changed file)

---

*Study conducted 2026-12-15, reference date 2026-12-15.*
