# git17 verdict-cluster-timing-wave63 1214: verdict cluster timing inside the wave-63 batches (land beats 2026-12-15T03:13:53Z, 03:28:55Z, 03:43:52Z; hub verdict window NIC in clone)

Study date: 2026-12-15

Slug: `git17-verdict-cluster-timing-wave63-1214` · Seat: git17 · This row: `t_261215035756b4514a` (SL-GOAL fill6 cycle486; allocation git17 verdict-cluster-timing-wave63; filed 2026-12-15T03:57:56Z, tier D) · Scope: the batches after wave-60 — the brief for this row (2026-12-15) relays no wave-63 hub window and no landed seat list for it, only the probe (claimed18/todo26/blocked15, doubles git1, git2, git9, git10, git13, git14, git16, git21, git24, git27, git34, git40, git42; zero-open seats exactly git17, git18, git19, git20, git36, git39; scoped landed >=2064). So this study prices what is measurable in-clone — the land-squash beats on main at HEAD `535812e` (2026-12-15T03:44:05Z) — and states the verdict (hub) clock as NIC, never imputed. Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git17-verdict-cluster-timing-wave63-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): target file absent; no `*wave63*`, `*wave61*` or `*wave62*` study exists in this clone, and no cycle482-485 study is in-tree (latest priced cycle is cycle481/wave-60). Sibling allocations in the same brief (git18 seat-claim-age, git19 blocked-seat-recovery, git20 pulse-release, git36 fix-to-landed, git39 verdict-cluster-timing-wave63b) are gap-only here, not duplicated. The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-15) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: how are the verdicts clustered in time inside the wave-63 batches — how many clusters, spans, cadence, the land trains before them, the leg between, whether a tight cluster proves seats finished together, the inter-batch rhythm, and which clocks are measurable versus NIC? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, gaps <=120 s) is owned by `studies/lander-wave-batching-1210.md:104-108` (2026-12-11); the two-cluster read (land squashes, then hub verdicts, with the posting leg between, quoting the leg lower bound) was priced through wave-60 in `studies/git17-verdict-cluster-timing-wave60-1214.md:91-104,155-167` (2026-12-15; leg lower bounds 152, 143, 128, 130, 128, 116, 148, 147 s on waves 46/47/49/51/52/56/57/60; wave-60 hub span 59 s at n=25, condensation 2.458 s/verdict, land CV 0.267; follow-up trigger: a lower bound outside [120,160] s re-prices the rule). Gap owned here: the wave-63 brief relays no hub window, and this clone's HEAD (2026-12-15T03:44:05Z) truncates the last train at 7 commits, so wave-63 re-prices the rule on the land clock only — whether the 120 s cluster rule, the ~880-899 s start-start rhythm, and the filed-spread synchrony refutation hold on the three beats after wave-60, with the verdict clock stated NIC rather than assumed.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `535812e` (2026-12-15T03:44:05Z). Tier M: `git log --first-parent` on main — three beats after the wave-60 train: 15 rows 03:13:53-03:14:20Z, 15 rows 03:28:55-03:30:06Z, and a truncated head of 7 rows 03:43:52-03:44:05Z (row id in subject 37/37, author time == committer time 60/60 on the last 60 main commits). Tier B: probe counts, zero-open seats and scoped landed >=2064 from this brief. Tier D: row-id filing decode (chars 2-14 as YYMMDDHHMMSS UTC). Tier NIC: the wave-63 hub verdict window and per-row hub seconds (no brief relays them; `burst/supervisor.py:102-106` drops the event `at`), the final n of the truncated 03:43 train, and all carrier tips (0/37 rows readable, both ref and grep methods).
- **PLAN:** (1) stand-down above; (2) fix the three post-wave-60 land beats by row id + first-parent consecutiveness at the 120 s rule; (3) tabulate beat rows (seat, hash, row id, filed, land) and burst stats with break sensitivities at 2/3/5/10 s; (4) test the provisional wave61/62/63 labelling against three named checks (rhythm continuity, seat-set match to the brief's zero-open six, scoped-landed arithmetic 2064-2034=30); (5) price filed spreads and filed->land cohort medians per beat; (6) measure carrier-tip readability (0/37); (7) state the verdict clock NIC with the conditional framework ready to price the leg when a hub window arrives; (8) ranked recipe with deciding numbers; (9) brief CHECK + freshness + full suite via the checker; (10) commit only this file by explicit path, restoring `opencode.json` first.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question / method (row sets + time fields + bands) / results table (n + medians/rates) / ranked recipe with deciding numbers / limits + unscanned scope all present with named seats and measured timestamps; `git status` shows only this study file; full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds only `study_freshness_check.py`), so per in-tree precedent (`studies/git17-verdict-cluster-timing-wave60-1214.md:19`) the embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

## Question

For the wave-63 batches — the beats after wave-60 (hub 2026-12-15T03:02:19-03:03:18Z, `studies/git17-verdict-cluster-timing-wave60-1214.md:1`, 2026-12-15) that emptied seats git17, git18, git19, git20, git36, git39 (brief probe, 2026-12-15) — how are those verdicts clustered in time: one cluster or several, how wide, how fast per verdict, what precedes them on the land clock, what leg separates land from verdict, does the tight cluster prove the seats finished together, and what rhythm separates these beats from wave-60? A "verdict" here is the kit's own note vocabulary — READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, read 2026-12-15). The hub LANDED window for wave-63 is relayed by no brief in this clone (tier NIC); the git clock carries the land-squash commits (tier M), so wave-63 is read land-clock-first, the opposite decidability state from wave-60. All times UTC.

Bands, fixed before results (2026-12-15): cluster = maximal run whose successive gaps are all <=120 s (the `studies/lander-wave-batching-1210.md:104-108` rule, 2026-12-11); big cluster = n>=3; land cluster (beat) = maximal run of land-squash commits on main with gaps <=120 s; verdict cluster = the hub LANDED window; posting leg = last land -> first verdict (lower bound) and first land -> last verdict (upper bound), because per-row pairing is NIC; condensation = span/(n-1) seconds per item; rate = n/span; CV = population standard deviation / mean of the gap list (land beats only, where per-row times exist); inter-batch idle = previous cluster end -> this cluster start. Sensitivities at gap breaks 2, 3, 5, 10 s are reported beside, never pooled with, the owned 120 s rule.

## Method

Row sets and clocks, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Wave-63 verdict window (tier NIC, n unknown):** no in-clone brief relays a wave-63 hub window, a landed row count, or per-row hub seconds. The brief for this row (`t_261215035756b4514a`, filed 2026-12-15T03:57:56Z tier D) relays only the probe: claimed18/todo26/blocked15, doubles git1, git2, git9, git10, git13, git14, git16, git21, git24, git27, git34, git40, git42, zero-open seats git17, git18, git19, git20, git36, git39, scoped landed >=2064. DECIDED: no hub span, condensation, or leg is priced for wave-63 — inventing one from the [120,160] s band would be a draft, not a measurement; the conditional framework in Derived fields is ready for the first relayed window.
- **Post-wave-60 land beats (tier M):** the maximal 120 s-gap runs on the first-parent chain of HEAD `535812e` after the wave-60 train (`3af8cc1` git16 2026-12-15T02:58:55Z through `0e65fc7` git8 02:59:52Z, `studies/git17-verdict-cluster-timing-wave60-1214.md:31-32`, 2026-12-15): beat A = 15 rows 03:13:53-03:14:20Z (`1437729` git5 through `6c150cb` git35), beat B = 15 rows 03:28:55-03:30:06Z (`7245f39` git36 through `80161d6` git12), beat C-head = 7 rows 03:43:52-03:44:05Z (`4b5b490` git39 through `535812e` git20, truncated at HEAD). Row id in subject 37/37; author time == committer time 60/60 on the shank of HEAD. Between wave-60 and beat A sits one non-row Feed commit `4379a4c` at 03:09:05Z (553 s after the wave-60 train end), which carries no row id and forms no beat.
- **Provisional wave labels (tier M+B+D, DECIDED):** DECIDED: beat A is labelled wave61-land, beat B wave62-land, beat C-head wave63-land — provisional, land-clock only — because three independent checks concur: (i) start-start steps into/out of wave-60 are 898, 902, 897 s (mean 899 s, spread 5 s, Results), continuing wave-60's own 898 s step (`studies/git17-verdict-cluster-timing-wave60-1214.md:134`, 2026-12-15); (ii) beat C-head's distinct seats {git39, git17, git19, git36, git18, git20} equal the brief's zero-open six exactly (set equality 6/6, measured 2026-12-15); (iii) scoped landed rose >=2034 (wave-60 brief, 2026-12-15T03:08:26Z filing) to >=2064 (this brief), a delta of 30 that equals beats A+B (15+15) exactly. If a fuller clone or a relayed hub window contradicts any check, the labels are withdrawn and the beats keep their timestamps.
- **Carrier-tip set (tier M, 0/37 readable):** a `burst/t_<row>` ref exists for 0 of the 37 beat rows in this clone (`for-each-ref` set, measured 2026-12-15 at HEAD 03:44:05Z), and `git log --all --grep=<row>` hits exactly 1 commit (the squash) for the 7 beat-C rows spot-checked, versus 2 (squash + tip) where a tip survives. Tip->land legs are therefore NIC for all 37 and never pooled.
- **Filed time (tier D):** row-id decode, chars 2-14 as YYMMDDHHMMSS UTC. Used only for batch composition, filed spreads and filed->land cohort proxies, never a READY age. My own row `t_261215035756b4514a` decodes to 2026-12-15T03:57:56Z — 831 s after HEAD's committer time, a post-beat-C refill excluded from the beats.
- **Tier NIC:** wave-63 hub verdict window and per-row hub seconds (`burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`, re-read 2026-12-15); per-row land<->verdict pairing; the final n/span of beat C (truncated at HEAD); 37/37 carrier tips; any board export (none in clone).

Derived fields: land-beat gap = successive squash difference; span = last minus first; condensation = span/(n-1); rate = n/span; CV = pstdev/mean; posting leg = [last land -> first verdict, first land -> last verdict] (priced only when a hub window is relayed); bracket width = land span + hub span (identity). Conditional hub bounds, ready for a relayed window of span S at n rows: mean gap exactly S/(n-1), median in [0, 2S/(n-1)] s (at least half the gaps are >= the median, proven math), max gap in [S/(n-1), S] s, and one cluster at the 120 s rule is guaranteed iff S <= 120 s. On the land clock all three beats are one cluster at the owned rule (max gaps 2, 10, 3 s respectively, all << 120 s).

## Results

### Beat A — provisional wave61-land (tier M, measured 2026-12-15, HEAD `535812e`)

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

Burst card (n=15 rows, 15 distinct seats): span 27 s, gaps 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1, 2, 2 s, median 2.0 s, mean 1.929 s, max 2 s, CV 0.134, condensation 1.929 s/commit, rate 0.556 commits/s. One run at every break >=2 s — the tightest complete beat in the series by both CV and max gap (wave-60: CV 0.267, max 4 s, `studies/git17-verdict-cluster-timing-wave60-1214.md:72`, 2026-12-15). Filed spread 600 s (2026-12-15T02:27:43Z git1 `t_261215022743fe67e5` to 02:37:43Z git48 `t_2612150237433c1d29`), 22.2x the land span, in two cohorts: the 02:27 cohort (n=10, filed 02:27:43-02:28:08Z) reads filed->land median 2772.5 s (range 2757-2783 s) and the 02:37 cohort (n=5, filed 02:37:31-02:37:43Z) reads median 2199 s (range 2172-2200 s) — the ~573 s cohort gap, not seat work, sets the overall median lag of 2768 s. This is the same two filing cohorts that fed wave-60's train (02:58:55Z), landed one beat later; at wave-60's freeze this beat was the truncated "following train, n=15 at HEAD `6c150cb`" (`studies/git17-verdict-cluster-timing-wave60-1214.md:33`, 2026-12-15) and is now complete at 15.

### Beat B — provisional wave62-land (tier M, measured 2026-12-15, HEAD `535812e`)

| # | Seat | Hash | Row id | Filed (tier D, UTC) | Land squash (UTC) |
|---|---|---|---|---|---|
| 1 | git36 | `7245f39` | `t_261215030901fef4b5` | 2026-12-15T03:09:01Z | 2026-12-15T03:28:55Z |
| 2 | git10 | `a9327df` | `t_261215030815e6f1d7` | 2026-12-15T03:08:15Z | 2026-12-15T03:28:58Z |
| 3 | git3 | `88dd01f` | `t_261215030811b16780` | 2026-12-15T03:08:11Z | 2026-12-15T03:29:01Z |
| 4 | git39 | `626274a` | `t_2612150309060a706c` | 2026-12-15T03:09:06Z | 2026-12-15T03:29:04Z |
| 5 | git18 | `5baef89` | `t_261215030848b9d3cd` | 2026-12-15T03:08:48Z | 2026-12-15T03:29:13Z |
| 6 | git8 | `f479516` | `t_26121503081302cf74` | 2026-12-15T03:08:13Z | 2026-12-15T03:29:19Z |
| 7 | git20 | `2dc1d46` | `t_261215030856a5208d` | 2026-12-15T03:08:56Z | 2026-12-15T03:29:29Z |
| 8 | git2 | `ec67a99` | `t_2612150308090e3531` | 2026-12-15T03:08:09Z | 2026-12-15T03:29:38Z |
| 9 | git16 | `3f522cd` | `t_2612150308258d3731` | 2026-12-15T03:08:25Z | 2026-12-15T03:29:43Z |
| 10 | git14 | `5769b83` | `t_261215030821365194` | 2026-12-15T03:08:21Z | 2026-12-15T03:29:48Z |
| 11 | git13 | `209a629` | `t_2612150308207a56b2` | 2026-12-15T03:08:20Z | 2026-12-15T03:29:51Z |
| 12 | git19 | `358319e` | `t_2612150308532e18b6` | 2026-12-15T03:08:53Z | 2026-12-15T03:29:54Z |
| 13 | git11 | `62b9d67` | `t_261215030816f135e6` | 2026-12-15T03:08:16Z | 2026-12-15T03:29:58Z |
| 14 | git15 | `6914905` | `t_261215030823801ee6` | 2026-12-15T03:08:23Z | 2026-12-15T03:30:00Z |
| 15 | git12 | `80161d6` | `t_261215030818c0bbe9` | 2026-12-15T03:08:18Z | 2026-12-15T03:30:06Z |

Burst card (n=15 rows, 15 distinct seats): span 71 s, gaps 3, 3, 3, 9, 6, 10, 9, 5, 5, 3, 3, 4, 2, 6 s, median 4.5 s, mean 5.071 s, max 10 s (git8 `f479516` at 03:29:19Z -> git20 at 03:29:29Z), CV 0.497, condensation 5.071 s/commit, rate 0.211 commits/s. One run at the owned 120 s rule and at >10 s; at >5 s it splits [4] + [1] + [1] + [1] + [7] + [1] (03:28:55-03:29:04Z span 9 s; singletons git18, git8, git20; a 7-run 03:29:29-03:30:00Z span 31 s; singleton git12); at >3 s it is 8 runs ([4]/[1]/[1]/[1]/[1]/[3]/[2]/[1]). Filed spread only 57 s (2026-12-15T03:08:09Z git2 `t_2612150308090e3531` to 03:09:06Z git39 `t_2612150309060a706c`) — narrower than the 71 s land span itself — in one cohort (the cycle481 filing of 2026-12-15T03:08-03:09Z), filed->land median 1266 s, range 1194-1308 s. Beat B is the loosest complete beat since wave-57 (CV 1.395 there, `studies/git17-verdict-cluster-timing-wave60-1214.md:72`, 2026-12-15) on the mean, while its median (4.5 s) exposes the mid-train 5-10 s gaps the mean hides.

### Beat C-head — provisional wave63-land, truncated (tier M, measured 2026-12-15, HEAD `535812e`)

| # | Seat | Hash | Row id | Filed (tier D, UTC) | Land squash (UTC) |
|---|---|---|---|---|---|
| 1 | git39 | `4b5b490` | `t_2612150308363ccbed` | 2026-12-15T03:08:36Z | 2026-12-15T03:43:52Z |
| 2 | git17 | `4c857c8` | `t_26121503082657b701` | 2026-12-15T03:08:26Z | 2026-12-15T03:43:55Z |
| 3 | git19 | `ffc983e` | `t_261215030830268f56` | 2026-12-15T03:08:30Z | 2026-12-15T03:43:57Z |
| 4 | git36 | `7c847fb` | `t_261215030833d030b2` | 2026-12-15T03:08:33Z | 2026-12-15T03:43:59Z |
| 5 | git18 | `e91958a` | `t_261215030828dbe2a0` | 2026-12-15T03:08:28Z | 2026-12-15T03:44:01Z |
| 6 | git17 | `5703a23` | `t_261215030845b146a7` | 2026-12-15T03:08:45Z | 2026-12-15T03:44:03Z |
| 7 | git20 | `535812e` | `t_2612150308319f0091` | 2026-12-15T03:08:31Z | 2026-12-15T03:44:05Z |

Burst card, head segment only (n=7 rows, 6 distinct seats — git17 lands twice, rows `t_26121503082657b701` and `t_261215030845b146a7`): span 13 s, gaps 3, 2, 2, 2, 2, 2 s, median 2.0 s, mean 2.167 s, max 3 s, CV 0.172, head condensation 2.167 s/commit, head rate 0.538 commits/s. At >2 s break the head splits [1] + [6]; at >=3 s it is one run. Filed spread 19 s (2026-12-15T03:08:26Z git17 to 03:08:45Z git17's second row) — the same cycle481 cohort as beat B, landed one beat later — filed->land median 2127 s, range 2116-2134 s, i.e. 861 s above beat B's median lag for the same filing minute. **Truncation warning (deciding):** HEAD `535812e` at 2026-12-15T03:44:05Z cuts this train mid-flight; its final n and span are unknown in this clone (n>=7), and wave-60 seats git41, git42, git43, git44, git45, git46, git47, git49, git50 have not yet appeared in the train. The head stats above price the lander's first 13 s only and must never be quoted as wave-63's cadence. The seat-set match is exact, though: the 6 distinct seats in the head are precisely the brief's zero-open six (git17, git18, git19, git20, git36, git39; brief 2026-12-15).

### Wave-63 verdict window (tier NIC; no leg priced)

| Field | Value | Tier |
|---|---|---|
| Hub window, n rows/seats | not relayed in any in-clone brief | NIC |
| Span, condensation, rate | not stateable | NIC |
| Clusters at >120 s rule | land beats: one each (max gaps 2/10/3 s); verdict clock: undecidable | M / NIC |
| Posting leg [lower, upper] | not stateable (no hub window) | NIC |
| Conditional bounds if a window (span S, n) is relayed | mean gap = S/(n-1); median in [0, 2S/(n-1)] s; max gap in [S/(n-1), S] s; one cluster guaranteed iff S <= 120 s | proven math |

No commit-count claim is made inside a hub window for wave-63, because no window is relayed. For reference only, the leg lower-bound series through wave-60 is 152, 143, 128, 130, 128, 116, 148, 147 s (waves 46/47/49/51/52/56/57/60, all measured 2026-12-15, `studies/git17-verdict-cluster-timing-wave60-1214.md:93-104`); the follow-up check below searches for wave-63's window from beat-C's last land (03:44:05Z at HEAD, itself truncated) onward, never inside it.

### Carrier tips and the arrival spread (tier M, 0/37 readable)

0/37 beat rows have a `burst/t_<row>` ref in this clone (for-each-ref set, 2026-12-15); the 7 beat-C rows spot-checked by `git log --all --grep=<row>` hit exactly 1 commit each (the squash). Against wave-60's 10/25 readable at ~15 min (`studies/git17-verdict-cluster-timing-wave60-1214.md:108`, 2026-12-15) and wave-57's 0/25 at ~8 min, readability remains a clone-state property (which carrier refs survive at measurement time), so no tip spread is priced and the synchrony read rests on filed times for all 37 rows.

### Inter-batch rhythm (tier M land clock)

| Edge | End->start idle | Start->start |
|---|---:|---:|
| wave-60 train (02:58:55-02:59:52Z) -> beat A start (03:13:53Z) | 841 s | 898 s |
| beat A (03:13:53-03:14:20Z) -> beat B start (03:28:55Z) | 875 s | 902 s |
| beat B (03:28:55-03:30:06Z) -> beat C start (03:43:52Z) | 826 s | 897 s |

The three start->start steps (898, 902, 897 s; mean 899 s, spread 5 s) are the tightest rhythm in the series — wave-60's own steps into it were 871, 910, 898 s (mean 893 s, spread 39 s, `studies/git17-verdict-cluster-timing-wave60-1214.md:130-137`, 2026-12-15). End->start idles (841, 875, 826 s; mean 847 s, spread 49 s) widen because beat spans differ (27/71/13 s-head): start->start is the lander's true clock. The non-row Feed commit `4379a4c` at 03:09:05Z sits 553 s after wave-60's end and 288 s before beat A's start, off-beat; it carries no row id and no hub window is relayed for it, so it is rhythm furniture only, exactly as in wave-60.

## Findings

F1. **The wave-63 verdict clock is NIC in this clone — and that is a measurement result, not a gap to fill.** No brief relays a wave-63 hub window, its n, or per-row hub seconds (brief of `t_261215035756b4514a`, 2026-12-15), and `burst/supervisor.py:102-106` drops the event `at` (re-read 2026-12-15). So no verdict span, condensation, cluster count, or posting leg is stated for wave-63. What is stated: three land beats after wave-60, each one cluster at the owned 120 s rule (max gaps 2, 10, 3 s), with the conditional hub framework priced ready (mean gap S/(n-1); one cluster iff S <= 120 s) for the first relayed window.

F2. **The land beats are wildly unequal in tightness: beat A is the tightest complete beat in the series, beat B the loosest since wave-57.** Beat A: median gap 2.0 s, mean 1.929 s, CV 0.134, max gap 2 s, one run at every break >=2 s (n=15, span 27 s). Beat B: median 4.5 s, mean 5.071 s, CV 0.497, max gap 10 s, splitting [4]/[1]/[1]/[1]/[7]/[1] at >5 s (n=15, span 71 s). Beat C-head (truncated): median 2.0 s, mean 2.167 s, CV 0.172, max 3 s over its first 13 s only. Quoting any single "wave-63 cadence" across these beats would average a 1.929 s/commit beat with a 5.071 s/commit beat; per-beat median+mean+CV is the minimum honest quote.

F3. **The ~899 s start-start rhythm holds to within 5 s across three beats — the tightest beat-to-beat clock in the series.** Steps 898, 902, 897 s (mean 899 s) continue wave-60's 898 s step and the ~880-893 s means carried through wave-57/60 (`studies/git17-verdict-cluster-timing-wave60-1214.md:137`, 2026-12-15). This regularity is also the strongest evidence for the provisional wave61/62/63 labelling (DECIDED in Method), corroborated independently by the seat-set match and the scoped-landed delta of 30.

F4. **A tight land beat does not mean seats finished together — and the filed spread flips sign between beats.** Beat A: filed spread 600 s (two cohorts, 02:27 n=10 filed->land median 2772.5 s vs 02:37 n=5 median 2199 s) against a 27 s land span, 22.2x. Beat B: filed spread 57 s against a 71 s land span — the seats were filed tighter than they landed. Beat C-head: filed spread 19 s, filed->land median 2127 s, 861 s above beat B's median lag for the same 03:08 filing cohort. The two cycle481 beats waited different numbers of whole ~899 s beats (B: median lag 1266 s; C: 2127 s); the cluster is manufactured by the lander's beat schedule, not by seat finish times. Carrier tips corroborate nothing this wave (0/37 readable).

F5. **Beat C is truncated at HEAD — its head stats are a lower-bound segment, never a cadence.** At HEAD `535812e` (2026-12-15T03:44:05Z) beat C shows 7 rows / 6 distinct seats in 13 s; final n >= 7 is unknown in-clone, and git17 contributes 2 of the 7 rows. The exact match of its 6 distinct seats to the brief's zero-open six is evidence for the wave63 label, but any condensation/rate quote from the head (2.167 s/commit, 0.538/s) would be a start-transient artefact. Wave-60's following-train precedent is identical in form: truncated at n=15 there, complete at n=15 here only because this clone is one beat later (`studies/git17-verdict-cluster-timing-wave60-1214.md:33,174`, 2026-12-15).

F6. **The scoped-landed arithmetic closes exactly, with no room for a fourth priced beat.** Scoped landed >=2034 at wave-60's filing (2026-12-15T03:08:26Z) to >=2064 at this brief: delta 30 = beat A (15) + beat B (15), measured 2026-12-15. Beat C's hub verdicts, whenever posted, are not in this probe's count — consistent with HEAD truncating beat C's land train before any wave-63 hub window could be relayed to this clone. The delta is a consistency check on the labelling, not a per-row hub measurement.

## Ranked recipe: verdict-cluster timing rule for two-stage waves under a NIC hub clock

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Read a wave as two clusters on their own clocks — land train (tier M), then hub verdicts (tier B) with the leg between — and price only the clock that is relayed; when the hub window is NIC, quote the leg's replacement scalars (land-beat stats + provisional labels) and never impute a leg from the band.** Deciding numbers: through wave-60 the leg lower bound was stateable (147 s, series 152, 143, 128, 130, 128, 116, 148, 147 s, all 2026-12-15); for wave-63 no hub window is relayed in-clone (brief `t_261215035756b4514a`, 2026-12-15) and HEAD truncates the land train itself, so the honest scalars are the beat cards (A: n=15, span 27 s, median gap 2.0 s; B: n=15, span 71 s, median 4.5 s; C-head: n>=7, span >=13 s) labelled provisional. | 5 | 5 | 5 | 5 | **5.00** |
| 2 | **Label unrelayed beats by the start-start rhythm, then corroborate with an independent count before trusting the label.** Deciding numbers: steps 898, 902, 897 s (mean 899 s, spread 5 s, tier M 2026-12-15) continue wave-60's 898 s step; beat C-head's distinct seats equal the brief's zero-open six (6/6); scoped delta 2064-2034 = 30 = beats A+B (15+15). Three concordant checks, any one of which failing withdraws the label. | 4 | 5 | 4 | 4 | **4.30** |
| 3 | **Span-guard and clock-guard the hub read: assert a verdict cluster count only when a hub span S is relayed (one cluster free iff S <= 120 s; conditional bounds mean-gap S/(n-1), median in [0, 2S/(n-1)]); on the land clock the 120 s rule is priced per beat from max gap.** Deciding numbers: land max gaps 2/10/3 s pass the 120 s rule trivially; wave-63's hub S is NIC, so the verdict count stays undecidable — the guard is what stops a land-clock answer being read as a verdict-clock answer. | 5 | 4 | 5 | 4 | **4.80** |
| 4 | **Never infer seat synchrony from a tight beat; report filed spread and filed->land cohort medians per beat, and carrier-tip spread only on its readable subset with readable x/n stated.** Deciding numbers: beat A filed 600 s (cohort medians 2772.5 vs 2199 s) vs 27 s span; beat B filed 57 s vs 71 s span (median lag 1266 s); beat C-head filed 19 s vs 13 s-head (median lag 2127 s, +861 s over beat B for the same filing cohort); tips 0/37 readable (2026-12-15). | 5 | 4 | 5 | 5 | **4.75** |
| 5 | **Report the land beat's median gap beside its mean, with break sensitivities when any gap exceeds the median.** Deciding numbers: beat A median 2.0 s vs mean 1.929 s, CV 0.134, max 2 s (mean fair, one run at >2 s); beat B median 4.5 s vs mean 5.071 s, CV 0.497, max 10 s, splitting [4]/[1]/[1]/[1]/[7]/[1] at >5 s; beat C-head median 2.0 s vs mean 2.167 s, CV 0.172, splitting [1]+[6] at >2 s. | 4 | 5 | 5 | 4 | **4.45** |
| 6 (REJECTED) | **Quote beat C-head's stats (n=7, span 13 s, 2.167 s/commit) as wave-63's cadence, or impute wave-63's hub window/leg from the [120,160] s band.** Refuted: HEAD `535812e` (2026-12-15T03:44:05Z) truncates beat C mid-train (final n >= 7 unknown; wave-60 seats git41-47, git49, git50 not yet in it); and eight priced waves (46/47/49/51/52/56/57/60) show the leg lower bound varying 116-152 s with wave-56 already outside the band, so a band-imputed window is a draft, not evidence. | 1 | 5 | 5 | 1 | **2.90** |

Winner: rule 1 (5.00), with rule 3 (4.80) as its guard. Measurable check for a follow-up row: on the next clone that contains beat C's completion and a relayed wave-63 hub window, (a) fix C's final n/span by row id + first-parent consecutiveness and re-price its median/mean/CV against the head segment above (a final condensation outside [1.5, 3.0] s/commit refutes the head as representative); (b) price the leg [last land -> first verdict] against the series 152, 143, 128, 130, 128, 116, 148, 147 s — a lower bound outside [120,160] s re-prices rule 1; (c) branch on hub span vs 120 s before any cluster-count claim; (d) test the rhythm's next start-start step against 899 s and beat C's start (03:43:52Z), counting the Feed commit `4379a4c` (03:09:05Z) as furniture, not a beat; (e) record carrier-tip readability at measurement time (here 0/37) so rule 4 knows which synchrony clock it has. Also confirm or withdraw the provisional wave61/62/63 labels against the relayed window's seat set.

## Limits / unscanned scope

- **The wave-63 hub verdict window is NIC.** No in-clone brief relays it; per-row hub seconds are dropped by `burst/supervisor.py:102-106` (re-read 2026-12-15) and no board export is in this clone. Verdict span, condensation, cluster count, median/max gap, CV, per-row hub order and the posting leg are all unscanned for wave-63 — stated, not estimated. F1's land-clock cluster claims are tier M and do not transfer to the verdict clock.
- **Beat C is truncated.** Final n, span, gaps, filed spread and seat set of the 03:43:52Z train are unknown in this clone (HEAD `535812e`, 2026-12-15T03:44:05Z; n>=7, span>=13 s). All beat-C numbers are head-segment only and labelled so; the wave63 label rests on the three checks in Method, each falsifiable on a fuller clone.
- **Provisional wave61/62/63 labels.** No in-clone brief names beats A/B/C a wave number. The labelling (DECIDED above) is an inference from rhythm (898/902/897 s), seat-set equality (6/6) and scoped delta (30=15+15); if the relayed hub windows seat different rows, the labels withdraw and only the timestamps/stats survive.
- **Carrier tips are 0/37 readable.** No `burst/t_<row>` ref for any beat row at measurement (HEAD `535812e`, 2026-12-15T03:44:05Z); tip->land and tip->verdict legs are unscanned for all 37. Synchrony reads rest on filed times alone.
- **Filed->land lags are tier-D proxies.** Row-id decode gives filing seconds, not claim/READY times; lag medians price cohort composition and beat waiting, never seat work time. Beat A mixes two filing cohorts (02:27/02:37) and beat B/C mix two queued beats of the same 03:08 cohort, so lag comparisons across beats are beat-schedule statements.
- **Land-beat membership uses ancestry and consecutiveness, not time alone.** Beats are fixed by row id + first-parent consecutiveness at HEAD `535812e`; a time-window-only read of `git log --all` would mix in off-main commits (queue/outbox refs after 03:44Z exist in this clone but carry no row land squashes).
- **Single night, eleven readable beats.** Waves 46/47/49/51/52/56/57/60 (hub+land) and beats A/B/C-head (land only) are replicates from the night of 2026-12-14/15, mixing tiers, so neither the 2.25-2.46 s/verdict hub neighbourhood nor the 899 s rhythm is a proven constant; the rhythm's spread (5 s over 3 steps) is three points, not a law.
- **External lander unscanned.** The burst lander implementation is not in this repo; queue citations describe the in-repo pass only.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit is restored before commit and is never staged.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py` (60-day tool/data class, 2-year method class): tool rows within 60 days of 2026-12-15; method rows within 2 years; proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_261215035756b4514a` (SL-GOAL fill6 cycle486, allocation git17 verdict-cluster-timing-wave63): probe claimed18/todo26/blocked15, doubles git1,2,9,10,13,14,16,21,24,27,34,40,42, zero-open git17,18,19,20,36,39; scoped landed >=2064; no hub window relayed | 2026-12-15 | tool (board relay) | Probe, zero-open six, scoped delta endpoint, verdict-clock NIC |
| S2 | `git log --first-parent` on main at HEAD `535812e` (2026-12-15T03:44:05Z), measured 2026-12-15: beat A `1437729` 03:13:53Z ... `6c150cb` 03:14:20Z (n=15); beat B `7245f39` 03:28:55Z ... `80161d6` 03:30:06Z (n=15); beat C-head `4b5b490` 03:43:52Z ... `535812e` 03:44:05Z (n=7 truncated); Feed `4379a4c` 03:09:05Z; row id in subject 37/37; author==committer 60/60 | 2026-12-15 | tool (git measurement) | Land beats, gaps, spans, CV, rhythm steps, truncation |
| S3 | Carrier-tip scan measured 2026-12-15: `refs/heads/burst/t_<row>` present for 0/37 beat rows by `for-each-ref`; `git log --all --grep=<row>` = 1 hit (the squash) for the 7 beat-C rows spot-checked | 2026-12-15 | tool (git measurement) | Tip readability 0/37; synchrony clock unavailable |
| S4 | Row-id decodes (tier D) this run: beat A filed 2026-12-15T02:27:43Z (git1 `t_261215022743fe67e5`) to 02:37:43Z (git48 `t_2612150237433c1d29`); beat B filed 03:08:09Z (git2) to 03:09:06Z (git39); beat C-head filed 03:08:26Z to 03:08:45Z (both git17 rows); this row filed 2026-12-15T03:57:56Z | 2026-12-15 | tool (tier D) | Filed spreads, cohort medians, own refill lag 831 s after HEAD |
| S5 | `studies/git17-verdict-cluster-timing-wave60-1214.md:1-38,72,93-108,130-137,155-167` (wave-60 hub 59 s at n=25, land 57 s CV 0.267, leg [147,263] s, tips 10/25, rhythm steps 871/910/898 s, following train 03:13:53Z n=15 at its freeze), 2026-12-15 | 2026-12-15 | method | Template; leg series; rhythm and truncation precedent |
| S6 | `studies/git17-verdict-cluster-timing-wave57-1214.md` (wave-57 land 131 s CV 1.395, hub 123 s at n=25 undecidable, leg [148,402] s, tips 0/25) and `studies/git39-verdict-cluster-timing-wave56-1214.md` (wave-56 leg [116,222] s first unconditional below-band), 2026-12-15, via `studies/git17-verdict-cluster-timing-wave60-1214.md:192` | 2026-12-15 | method | Loose-beat and below-band precedents |
| S7 | `studies/lander-wave-batching-1210.md:100-108` (cluster = maximal run gaps <=120 s; author==committer squash caveat), 2026-12-11 | 2026-12-11 | method | Cluster bands, committer-time caveat |
| S8 | `superleader/ready_note.py:96-103` (READY/LANDED/FIX kinds) and `burst/supervisor.py:102-106` (`notes_of` drops event `at`), read 2026-12-15 | 2026-12-15 | tool (code) | Verdict vocabulary; why per-row hub seconds are NIC |
| S9 | `tools/study_freshness_check.py` (60-day tool / 2-year method classes; `tools/test_study_door.py` absent, `ls tools/` this run), read 2026-12-15 | 2026-12-15 | tool | Dated-source discipline, form note |

Dated tally: S1-S9 = 9 dated sources, 2026-12-11 to 2026-12-15, all inside the 60-day tool class and 2-year method class at reference date 2026-12-15. Proven math flagged and excluded from the count: medians/means of gap lists; CV = population standard deviation / mean; condensation = span/(n-1); rate = n/span; start-start step arithmetic; conditional hub gap bounds (mean exactly S/(n-1), median in [0, 2S/(n-1)], max in [S/(n-1), S]); filed-span, cohort-median and lag arithmetic; scoped delta 2064-2034=30; set-equality checks.

## CHECK

Brief CHECK: `test -f studies/git17-verdict-cluster-timing-wave63-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-verdict-cluster-timing-wave63-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git17-verdict-cluster-timing-wave63-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Suite: `python3 -m pytest -q` in this worktree, measured by the checker sub-agent — pass count carried on this row's RESULT line.

Scope: this row's committed diff is only `studies/git17-verdict-cluster-timing-wave63-1214.md`; the pre-existing harness `opencode.json` modification is restored before commit and is never staged.

## FILES

studies/git17-verdict-cluster-timing-wave63-1214.md (new, only changed file)

---

*Study conducted 2026-12-15, reference date 2026-12-15.*
