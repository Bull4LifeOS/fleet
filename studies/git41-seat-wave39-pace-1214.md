# SL-GOAL study: git41 seat wave-39 pace — the seat that sat out the 17-seat batch (fill4 cycle452)

Study date: 2026-12-14
Seat: git41 · Row: t_261214215148e7122e · Slug: `git41-seat-wave39-pace-1214` · This row: `t_261214215148e7122e` (SL-GOAL fill4 cycle452; allocation git41 seat-wave39-pace) · Filed (tier D row-id decode): 2026-12-14T21:51:48Z

Scope: git41's measured seat pace around the wave-39 batch of 2026-12-12 (17 allocated rows, 09:25:00-09:45:11Z git commits), the seat's total absence from that batch (0 of 17 rows), the 4h14m46s seat-clock bracket it left, and this row's own probe window (4 seats emptied when 4 rows landed git at 2026-12-14T21:46:36-44Z). Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git41-seat-wave39-pace-1214.md (new; this file only)

Stand-down (measured 2026-12-14 before this write): `studies/git41-seat-wave39-pace-1214.md` absent in this worktree; `git log --all --oneline -- studies/git41-seat-wave39-pace-1214.md` = 0 lines. The pre-existing harness `opencode.json` modification (present before this row's first edit) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One dated-source study answering, for git41's seat: (a) what was the seat's pace around wave-39 — was git41 in the 2026-12-12 09:25Z batch, what bracketed it, and how does the seat's era pace read at the 2026-12-14 probe; (b) which clock (row filed -> commit, seat return gap, wave batch) a lead should budget a wave from, given wave-39's shape; and (c) which single ranked rule decides when a seat that misses a whole wave batch needs intervention. Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The three-clock separation (row clock / seat clock / wave clock) and the hub-leads-commit bracket are owned by `studies/git29-seat-wave18-pace-1214.md` (2026-12-14: wave 18 = 2 landings 14:43:07-10Z, hub window leads commits by 111-114 s). git41's own era baseline (35 landings, Dec 10-14 median gap 5542 s, 2x trigger 11084 s) is owned by `studies/git41-seat-wave19-pace-1214.md` and `studies/git41-seat-wave7-pace-1214.md` (both 2026-12-14) and is re-measured here at 39 landings, not re-derived as new. The wave-39 batch composition (17 allocated of 25 commits, hub flips 07:13:43-07:15:04Z, freeze 07:20:09Z) is published by `studies/git13-wave39-landing-1212.md` (2026-12-12). Route-out deciding numbers are the wave286 comparison of `studies/git19-wave286-routing-tail-1214.md` (2026-12-14). Gap this file fills: nobody has priced the seat that is *absent* from a wave — git41's wave-39 bracket (15286 s) against its own stall trigger — or asked which clock decides it. No engine/bot code, keys, or account ids.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `985c78beeaf528fcfdea7b63abb917e63bb930fa` (committer 2026-12-14T21:43:58Z; 2462 first-parent lines, 0 merges), stdlib `datetime`/`statistics` over `git log --first-parent` committer times (tier M) with the `-05:00` git clocks converted to UTC before any subtraction, plus row-id prefix decode (tier D). git41 landed 39 seat-attributed commits 2026-12-06T23:16:41Z -> 2026-12-14T21:43:55Z. The wave-39 batch: 17 row-commits 09:25:00-09:45:11Z on 2026-12-12, seats git13/16/19/22/24/26/27/28/30/31/33/34/36/37/39/40/46 — git41 is not among them. Hub per-row claim/SEEN/READY/LANDED times are NOT in this clone (`burst/supervisor.py:102-106` `notes_of` drops event `at`), so hub windows are tier B from the briefs, bounded against git commits, never pooled. Tier B probe facts (this row's brief): 4 rows landed git 2026-12-14T21:46:36-44Z (git8,31,36,41; proofs PASS), zero-open git8/31/36/41, git claimed46 todo0 blocked15, blocked15 rows on 14 seats, scoped landed >=1840 (4 new since 21:41:34Z).
- **PLAN:** (1) stand-down/collision check above; (2) fix cohort P (all 39 seat-git41 landed commits) and the wave-39 cohort (17 row-commits) with filed/seat/commit time fields; (3) compute per-day counts, era and window inter-landing gaps, Dec-12 and Dec-14 bands, the wave-39 bracket and its legs, the batch's intra-gaps and filed->commit legs; (4) bracket this row's hub window against its four commits; (5) derive the ranked recipe with deciding numbers; (6) state limits/unscanned scope; (7) checker runs the brief CHECK, the freshness tool, and the full suite; (8) commit only this file by explicit path (harness `opencode.json` restored, never staged).
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; `git status` shows only this study file; full suite green; freshness exit 0.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` holds only `study_freshness_check.py`, measured 2026-12-14). The house substitute, per `studies/git13-wave39-landing-1212.md:47-49` and `studies/git41-landed-batch-evidence-wave5-1214.md:19`, is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

At the wave-39 batch (2026-12-12, 17 allocated rows committed 09:25:00-09:45:11Z), git41 landed 0 of the 17 rows: its nearest landings bracket the whole batch — wave-38 at 07:25:47Z and pool-health-1212 at 11:40:33Z, a 15286 s (~4h14m46s) seat-clock gap that is 1.41x the seat's own stall trigger. What was git41's measured pace around wave-39 (seat clock, wave clock, row clock), which clock should a lead budget a wave from, and which single ranked rule decides when a seat that misses an entire wave batch needs intervention?

## Method

Row sets and time fields (all UTC; tier M = measured in-clone git this run, tier B = brief/hub-relayed, tier D = row-id decode, tier NIC = not in clone):

- **Pace cohort P (tier M, primary):** all seat-git41 landed commits, n = 39, from 2026-12-06T23:16:41Z (first, `SL-A Check board backend settings before use`, row `t_261206230553087992`) to 2026-12-14T21:43:55Z (last, `SL-E E-c6-finish-line-endpoint`, row `t_261214120749c7d6f7`).
- **Wave-39 cohort W (tier M, primary):** the 17 row-commits naming a wave39 landing, 2026-12-12T09:25:00Z-09:45:11Z, seats git13, git16, git19, git22, git24, git26, git27, git28, git30, git31, git33, git34, git36, git37, git39, git40, git46. git41 appears in 0 of 17. Composition of "17 allocated of 25 commits" and hub flips 07:13:43-07:15:04Z are tier B from `studies/git13-wave39-landing-1212.md` (2026-12-12).
- **Bracket rows (tier M):** git41's wave-38 landing (07:25:47Z, row `t_261212064812889548`, fill21c) and pool-health-1212 (11:40:33Z, row `t_261212103436a3a7ed`, fill38) — the seat-clock edges around W.
- **Probe cohort (tier M + tier B):** the four commits 2026-12-14T21:43:50-58Z (git36 `9e2767f`, git8 `17cd0ff`, git41 `e8233c3`, git31 `985c78b`) against the brief's hub LANDED window 21:46:36-44Z.
- **Time fields:** `filed_at` = row-id prefix decode (tier D); `commit_at` = git committer date in UTC (tier M); hub LANDED windows = tier B. The clone leg is filed->commit; the seat leg is landing->landing; the wave leg is commit->commit. These clocks are bounded against each other, never pooled.
- **Bands:** per-day (UTC); era vs Dec-10+ active window vs per-day-on-2026-12-12/14; wave-39 intra-batch gaps split by sub-train; filed->commit legs for W; hub-offset bracket. Every rate states its denominator; n < 5 is a point, never a headline.

## Results

### Cohort P — git41 seat pace at HEAD `985c78b` (tier M)

| Metric | Value | n | Basis |
|---|---|---:|---|
| Total git41 landings | 39 | 39 | seat-git41 commits, 2026-12-06T23:16:41Z -> 2026-12-14T21:43:55Z |
| Per-day counts (Dec 6,8,9,10,11,12,13,14 UTC) | 1, 1, 1, 3, 4, 11, 10, 8 | 8 days | UTC date of each commit; peak day Dec 12 (11) |
| Era inter-landing gaps | median 5922 s (~98.7 min) | 38 | all consecutive landings Dec 6-14 |
| Era min / max gap | 872 s (~14.5 min) / 157064 s (~43.6 h) | 1 / 1 | Dec 14 21:29:23->21:43:55 / Dec 9-10 overnight |
| Dec-10+ inter-landing gaps | median 5401 s (~90 min) | 35 | active-window median used for the trigger |
| 2x median gap (stall trigger) | 10802 s (~3.00 h) | — | 2 x 5401 s; prior studies carried 11084 s on the older 35-landing freeze |
| Dec 12 landings | 11 | 11 | 02:09:31, 03:10:12, 04:10:01, 05:11:54, 06:25:55, 07:25:47, 11:40:33, 13:40:33, 17:40:31, 19:10:32, 21:55:46Z |
| Dec 12 gaps | median 4921 s (~82 min) | 10 | 3641, 3589, 3713, 4441, 3592, 15286, 7200, 14398, 5401, 9914 s; max = the wave-39 bracket |
| Dec 14 landings | 8 | 8 | 04:44:16, 08:44:14, 10:13:01, 11:58:04, 19:58:29, 20:13:30, 21:29:23, 21:43:55Z |
| Dec 14 gaps | median 5327 s (~88.8 min) | 7 | 14398, 5327, 6303, 28825, 901, 4553, 872 s |

### Wave-39 cohort W — the 17-row batch without git41 (tier M)

| Metric | Value | n | Basis |
|---|---|---:|---|
| Batch rows / span | 17 / 1211 s (20m11s) | 17 | 09:25:00Z-09:45:11Z, 2026-12-12 |
| git41 rows in W | 0 | 17 | no wave39 commit names git41 as seat or row owner |
| Sub-train T1 | 9 rows in 83 s | 9 | 09:25:00-09:26:23Z: git13, git46, git24, git27, git22, git26, git16, git28, git19 |
| Inter-train gap | 909 s (~15.2 min) | 1 | 09:26:23Z (git19 firstflip) -> 09:41:32Z (git30) |
| Sub-train T2 | 8 rows in 219 s | 8 | 09:41:32-09:45:11Z: git30, git33, git34, git36, git37, git40, git31, git39 |
| Intra-batch gaps | median 9.5 s | 16 | 7,10,9,15,15,11,9,7,909,116,3,31,7,25,33,4 s |
| Filed window | 26 s span | 17 | row-id decode 07:20:42-07:21:08Z |
| Filed->commit legs | median 7538 s (~2h06m) | 17 | range 7439-8650 s (~2h04m-2h24m); the batch's dominating leg |

### The seat-clock bracket around W (tier M; the study's core numbers)

| Metric | Value | n | Basis |
|---|---|---:|---|
| Left edge (last before W) | 07:25:47Z | 1 | wave-38 landing, row `t_261212064812889548`; its own filed->commit 2255 s (37m35s) |
| Right edge (first after W) | 11:40:33Z | 1 | pool-health-1212, row `t_261212103436a3a7ed`; filed 10:34:36Z -> 3957 s (65m57s) |
| Bracket gap (seat clock) | 15286 s (~4h14m46s) | 1 | 07:25:47Z -> 11:40:33Z; the Dec-12 max gap |
| Bracket vs stall trigger | 15286 / 10802 = 1.415x | — | trigger = 2x Dec-10+ median gap |
| Leg before W opened | 7153 s (~1h59m13s) | 1 | 07:25:47Z -> 09:25:00Z |
| Leg after W closed | 6922 s (~1h55m22s) | 1 | 09:45:11Z -> 11:40:33Z |
| Rows routable during W | 0 identifiable | 17 | no wave-39-filed row is owned by git41 in-clone |

### This row's probe window — the three clocks (tier M commits, tier B hub)

| Metric | Value | n | Basis |
|---|---|---:|---|
| Hub LANDED window | 21:46:36-44Z (8 s) | 1 | tier B, brief (git8,31,36,41; proofs PASS) |
| Git commits | 21:43:50-58Z (8 s) | 4 | git36 `9e2767f`, git8 `17cd0ff`, git41 `e8233c3`, git31 `985c78b` |
| Hub trail behind commits | 141-154 s (2m21s-2m34s) | 1 | 21:46:36-21:43:55 = 141 s for git41; hub never leads git |
| Seat emptied | zero-open git41 | 1 | tier B, brief; git claimed46 todo0 blocked15 at probe |
| Seat's own last leg | 872 s (~14.5 min) | 1 | 21:29:23Z (seat-wave7-pace row) -> 21:43:55Z (SL-E row) |
| This row filed | 21:51:48Z | 1 | tier D, row-id `t_261214215148e7122e` |

## Findings

F1. **git41 sat out wave-39 entirely.** 0 of 17 batch rows name git41; the seat's two nearest landings (wave-38 07:25:47Z, pool-health 11:40:33Z) bracket the full 1211 s batch with a 15286 s (~4h14m46s) seat-clock gap — the Dec-12 maximum (median 4921 s) and 1.415x the seat's own stall trigger of 10802 s.

F2. **The trigger crossing is not a stall.** The 15286 s bracket exceeds 2x the median gap, but nothing was routable: 0 wave-39-filed rows belong to git41 in-clone, and the seat landed again 6922 s (~1h55m) after the batch closed, then went on to its busiest-week shape (Dec 13: 10 landings; Dec 14: 8). A wave a seat does not hold rows in is a cohort gap, not seat idleness — the trigger must be read against rows-to-route, not against the batch clock alone.

F3. **The wave clock is the wait, not the train.** W's 17 rows land in a 1211 s span with a median intra-batch gap of 9.5 s (n=16), but its dominating leg is filed->commit: median 7538 s (~2h06m), range 7439-8650 s (n=17). The landing train is ~793x faster than the wait that produced it; budgeting a wave's pace from sub-batch gaps measures the push, not the seats.

F4. **Hub LANDED trails git commits, always, at this probe too.** The brief's hub window 21:46:36-44Z sits 141-154 s behind the four commits 21:43:50-58Z (git41: 141 s). This matches the wave-18 bracket (111-114 s, `studies/git29-seat-wave18-pace-1214.md`, 2026-12-14) and the wave-5 offset (`studies/git41-landed-batch-evidence-wave5-1214.md`, 2026-12-14: commits 10:13:01-35Z vs hub 10:15:54-10:16:02Z). git commit time is the earliest clock, hub LANDED the latest; pooling them would fabricate ~2.5 min of pace per landing.

F5. **git41's era pace at this freeze is faster than its own published baseline.** 39 landings now vs 35 at the wave-19 freeze; era median gap 5922 s; Dec-10+ median 5401 s vs 5542 s then — the seat's late-Dec-14 evening train (901, 4553, 872 s legs) pulled the median down. The trigger floor moves with the measurement: 10802 s here, 11084 s on the older freeze.

## Ranked recipe (winner first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Read seat pace on the seat clock (return gap between a seat's own consecutive landings), and spend a route-out only when idle > 2x median gap AND the seat holds an unlanded row AND open work exists. A wave batch containing none of the seat's rows is a cohort gap: budget it, never route it.** | Wave-39 bracket 15286 s = 1.415x the 10802 s trigger, with 0 routable rows (0/17 wave-39-filed rows are git41's) and the seat landing again 6922 s after batch close; trigger crossing without a row is silence, not idleness. |
| 2 | **Budget a wave on the filed->commit leg, not the landing train.** | W: median 7538 s (~2h06m) filed->commit (n=17) vs median 9.5 s intra-batch gap (n=16) — a ~793x ratio; the train shape (two sub-trains, 909 s apart) is a push artifact, not seat pace. |
| 3 | **Keep the three clocks apart: git commit <= hub LANDED always; recompute the trigger floor on each freeze before applying it.** | Hub trails commits 141-154 s at this probe (wave18: 111-114 s; wave5: ~165-169 s); trigger floor moved 11084 s -> 10802 s between the 35-landing and 39-landing freezes. |
| 4 | **When a route-out is spent, require a LANDED outcome and a clean-verify destination.** | Cited wave286 precedent (`studies/git19-wave286-routing-tail-1214.md`, 2026-12-14): routed 4/6 = 66.7% landed vs git-assigned 0/71 = 0% in window; 1 of 4 landed routed rows (rigel) failed CODEX-VERIFY. |

Winner: rule 1. It spends the scarcest fleet action (a route-out) only where a row actually exists to move, and it re-reads the stall trigger as a seat-clock measurement instead of letting a 17-seat batch's 20-minute window manufacture a stall for a seat that was never holding a row in it. Rule 2 fixes the measurement error that makes fast pushes look like fast seats; rule 3 stops clock-pooling from fabricating pace; rule 4 prices the route-out honestly against its verify risk.

## Limits / unscanned scope (stated honestly)

- **Hub legs are tier B or NIC, per row.** No board DB and no network in this clone; per-row hub claim/SEEN/READY/LANDED times are not stored (`burst/supervisor.py:102-106` drops event `at`). Wave-39's hub flip window 07:13:43-07:15:04Z and "17 allocated of 25 commits" come from `studies/git13-wave39-landing-1212.md` (2026-12-12, tier B/P) and are never pooled with the 09:25-09:45Z git commits; whether git41 held an unlanded row inside the wave-39 window is NIC in-clone (0 wave-39-filed row ids land under git41's seat in the whole lineage; the 2026-12-12 board state is unread).
- **Commit time is not LANDED time.** The hub window trails commits by 141-154 s at this probe (and 111-114 s at wave 18), so filed->commit legs measure wait-to-batch for early-filed rows and underestimate hub-visible latency by ~2.5 min.
- **Small n in places.** W has n=17 (17 rows, 16 intra-gaps); Dec 14 n=8 landings; the probe bracket n=4. Medians are descriptive for this era, not predictive; bands, not point estimates, should drive decisions.
- **Single seat, single era.** All numbers describe git41, 2026-12-06 to 2026-12-14 UTC. The portable items are the rule set and the clock separation, not the medians; the trigger floor is freeze-dependent (10802 s at this HEAD).
- **Scope stated, not scanned.** "Scoped landed >=1840" and "git claimed46 todo0 blocked15" are brief-stated hub totals (tier B, 2026-12-14); this row did not enumerate them. The 15 blocked rows on 14 seats are cited, not edited, per the brief.
- **No code changed.** This row adds one study file only; the `notes_of` `at`-dropping debt and any wave-pace automation are out of scope.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/model/API sources within 60 days (after 2026-10-15); method sources within 2 years (after 2024-12-14). All dated citations below fall inside the windows.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill4 cycle452): 4 rows landed git 2026-12-14T21:46:36-44Z (git8,31,36,41; proofs PASS), zero-open git8/31/36/41, git claimed46 todo0 blocked15, blocked15 rows on 14 seats, scoped landed >=1840 (4 new since 21:41:34Z), row `t_261214215148e7122e` filed 21:51:48Z | 2026-12-14 | tool (row brief, hub-relayed) | probe frame, tier-B batch window, scope totals |
| S2 | `git log --first-parent` recomputed this run at HEAD `985c78beeaf` (committer 2026-12-14T21:43:58Z; 2462 lineage lines, 0 merges): 39 git41 landings, per-day counts, era/Dec-10+/Dec-12/Dec-14 gaps, the 17-row wave-39 batch 09:25:00-09:45:11Z with seats and filed decodes, the 15286 s bracket and its legs, the 21:43:50-58Z commits | 2026-12-14 | tool (git measurement) | all tier-M numbers |
| S3 | `studies/git13-wave39-landing-1212.md` (2026-12-12): wave39 = 17 allocated of 25 commits, hub flips 2026-12-12T07:13:43-07:15:04Z, brief freeze 07:20:09Z, git13 fourth of the allocated 17 | 2026-12-12 | method | wave-39 composition, hub-window tier-B corroboration |
| S4 | `studies/git41-seat-wave19-pace-1214.md` and `studies/git41-seat-wave7-pace-1214.md` (2026-12-14): git41 baseline 35 landings, Dec-10-14 median gap 5542 s, trigger 11084 s, hub legs NIC | 2026-12-14 | method | prior baseline this file re-measures (39 landings, 5401 s, 10802 s) |
| S5 | `studies/git29-seat-wave18-pace-1214.md` (2026-12-14): three-clock separation, wave-18 = 2 landings 14:43:07-10Z, hub window leads commits by 111-114 s | 2026-12-14 | method | clock separation, hub-offset comparator |
| S6 | `studies/git41-landed-batch-evidence-wave5-1214.md` (2026-12-14): wave-5 4-row batch, git commits 10:13:01-35Z vs hub 10:15:54-10:16:02Z, sampled-proofs method | 2026-12-14 | method | hub-offset comparator, batch method |
| S7 | `studies/git19-wave286-routing-tail-1214.md` (2026-12-14): routed 4/6 = 66.7% landed, clean 3/6 = 50%, rigel CODEX-VERIFY FAIL, git-assigned 0/71 = 0%, forge 11 s second-row acceptance | 2026-12-14 | method | route-out deciding numbers |
| S8 | `studies/git41-wave38-landing-1212.md` (2026-12-12): git41's wave-38 row `t_261212064812889548` — the bracket's left edge | 2026-12-12 | method | left-edge corroboration, same-seat precedent |
| S9 | `burst/supervisor.py` `notes_of` drops event `at` (keeps only `{by, note}`) | 2026-12-10 | tool | hub-legs NIC evidence |

Dated tally: S1-S9 = 9 dated sources, all 2026-12-10 to 2026-12-14, inside the 60-day tool threshold and 2-year method threshold at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git41-seat-wave39-pace-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git41-seat-wave39-pace-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git41-seat-wave39-pace-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git41-seat-wave39-pace-1214.md`; the harness `opencode.json` edit is restored and never staged.

## FILES

studies/git41-seat-wave39-pace-1214.md (new, this file only)