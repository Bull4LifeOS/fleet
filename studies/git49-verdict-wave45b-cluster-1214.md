# git49 verdict-wave45b-cluster 1214: verdict cluster timing inside the wave-45 second cohort (git train 23:13:45-23:14:46Z, hub window 23:17:13-23:17:45Z)

Study date: 2026-12-14

Slug: `git49-verdict-wave45b-cluster-1214` · Seat: git49 · This row: `t_261214232721c470ef` (SL-GOAL fill11 cycle461; allocation git49 verdict-wave45b-cluster) · Scope: wave-45b is the second-cohort read (this seat) of the same 12-row landing event the brief lists at hub 2026-12-14T23:17:13-45Z (seats git11,12,13,14,15,16,23,24,25,40,47,49; proofs PASS; git11 still covered) - as wave-46b was git31's second-cohort read of the wave-46 event (`studies/git31-verdict-cluster-timing-wave46b-1214.md:1,5`, 2026-12-14). It is not a second burst separated by >120 s on either clock: on the git clock the 12 carrier commits form one train 2026-12-14T23:13:45-23:14:46Z (61 s), and they precede the hub window by 147-240 s window-to-window. How are those verdicts clustered in time - burst span, inter-verdict gaps and where the long gaps sit, sub-batch structure, hub-vs-git displacement, filing compression - and which clocks are measurable here versus NIC? Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git49-verdict-wave45b-cluster-1214.md (new; this file only)

Stand-down (measured 2026-12-14 before this write): `studies/git49-verdict-wave45b-cluster-1214.md` absent; brief CHECK red on the absent file. The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-14) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-45 second cohort (12 rows, hub 2026-12-14T23:17:13-45Z tier B; git train 2026-12-14T23:13:45-23:14:46Z tier M; seats git11,12,13,14,15,16,23,24,25,40,47,49, proofs PASS, git11 still covered), how are verdicts clustered in time - burst span, inter-verdict gaps and where the long gaps sit, sub-batch structure at fixed sensitivity breaks, hub-vs-git displacement, inter-pass rhythm, filing compression - and which clocks are measurable versus NIC? git47 owns the first-cohort read of the same event (`studies/git47-verdict-wave45-cluster-1214.md`, allocation in this row's brief, 2026-12-14); cited, not duplicated. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, gaps <=120 s), gap/CV/duty arithmetic, two-clocks discipline and `hub order: unassigned` bound are owned by this seat's `studies/git49-verdict-wave32-cluster-1214.md` (2026-12-14; n=25, span 42 s, median gap 2.0 s, max 3 s, one cluster at every break 3-900 s) and by the root rule `studies/lander-wave-batching-1210.md:104-105,164` (2026-12-11). The second-cohort form is owned by `studies/git31-verdict-cluster-timing-wave46b-1214.md` (2026-12-14), where the git clock was quiet across the hub window and per-row gaps were NIC. Gap owned here: wave-45 differs from both carriers - searching only the hub window finds 0 commits (`studies/git15-seat-claim-age-distribution-wave45-1214.md:15,59`, 2026-12-14), yet a seat-matched 12-commit train sits 147-240 s before the hub window (`studies/git12-claimed-to-land-cycle-time-wave45-1214.md:51,54,62`, 2026-12-14), so per-row git-clock gaps ARE computable as a labelled reconstruction while per-row hub gaps stay NIC. No prior file reconciles those two readings as one cluster on two displaced clocks.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `9f8ddf0` (committer 2026-12-14T19:29:08-05:00): stdlib `datetime`/`statistics` over `git log --all --format=%H|%cI|%s` (-05:00 stamps converted to UTC); the 12-commit train 23:13:45-23:14:46Z, one commit per brief seat, each subject naming its row id; gaps [4,3,3,3,6,4,7,6,10,13,2] s; nearest commits before/after the train (`eff35f6` 23:04:40Z, `681d812` 23:23:22Z); row-id filing decodes (tier D) for the 12 cohort rows from `studies/git12-claimed-to-land-cycle-time-wave45-1214.md:52` (2026-12-14), re-derived filed->commit ages this run; hub window and probe mix from this row's brief (tier B). Per-row READY/FIX/LANDED hub seconds are NIC - `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops event `at` (read 2026-12-14) - never imputed. FIX/HELP verdicts inside the pass leave no commit (git clock is LANDED-only).
- **PLAN:** (1) stand-down above; (2) fix the 12-row cohort both ways - hub window (tier B) and git train (tier M, reconstruction labelled); (3) tabulate per-row seat/row/filed/commit/hash/gap-to-next; (4) burst card: span, gaps, median/mean/max+position, CV, s/row, <=10 s and >30 s rates; (5) sub-batch sensitivity at breaks 2/3/4/5/6/7/10/13/30/120/300/600/900 s, fixed before results; (6) hub-vs-git: pairing width, window-to-window bracket, endpoint lags, `hub order: unassigned`; (7) filing compression and nearest-commit rhythm; (8) cross-wave card vs wave-32 (this seat) and wave-46b (second-cohort precedent); (9) ranked recipe with deciding numbers; (10) brief CHECK + freshness + full suite via the checker sub-agent; (11) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method (row sets + time fields + bands)/results table (n + medians/rates)/ranked recipe with deciding numbers/limits + unscanned scope all present with named row ids and timestamps; `git status` shows only this study file; full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-14: `tools/` holds only `study_freshness_check.py`), so per in-tree precedent (`studies/git12-claimed-to-land-cycle-time-wave45-1214.md:10`, 2026-12-14) this embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

## The board's own goal (quoted, not rewritten by this file)

> "Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure." - `docs/MASTER_GOAL.md:3-5`, read 2026-12-14.

This study serves that goal through the burst card: a lead who reads a hub window as per-row verdict order, or a sub-120 s train as sub-batches, mis-states when landings happened and mis-prices the next pass.

## Question

For the 12 rows the brief lists as landed git at hub 2026-12-14T23:17:13-45Z (seats git11,12,13,14,15,16,23,24,25,40,47,49; proofs PASS; git11 still covered) - read here as the wave-45 second cohort (this seat; git47's first-cohort read cited, not duplicated) - how are the verdicts clustered in time: one burst or several, how wide, how long between verdicts and where do the long gaps sit, does the burst hold sub-batches, how far does the hub verdict clock displace the git clock, what does the filing spread say about dispatch vs drain, and which of these are measurable here versus NIC? A "verdict" here is the kit's own note vocabulary - READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-102`, read 2026-12-14); on the git clock only LANDED verdicts are visible.

Bands, fixed before results (2026-12-14): cluster = maximal run with successive gaps <=120 s (the `studies/lander-wave-batching-1210.md:104-105,164` rule, 2026-12-11); big clusters = n>=3 rows; inter-batch idle = previous cluster end to next cluster start; max-gap position = argmax index / (n_gaps-1), 0 = head, 1 = tail; CV = population standard deviation / mean of the gap list; condensation = span / (n-1); s/row = span / n; duty = busy span / reported interval; sensitivity breaks 2,3,4,5,6,7,10,13,30,120,300,600,900 s (the wave-32 predecessor's set, `studies/git49-verdict-wave32-cluster-1214.md:34`, 2026-12-14, with 13 s added only as the observed max - reported, not used to choose the house rule).

## Method

Row sets and clocks, never conflated (all times UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Wave-45 event (primary, n=12, tier B):** the 12 landings at hub 2026-12-14T23:17:13-45Z (32 s window), seats git11,12,13,14,15,16,23,24,25,40,47,49, proofs PASS, git11 still covered; probe claimed27/todo17/blocked15; scoped landed >=1881 (12 new since 23:12:50Z). Per-row hub times are not in the brief, so per-row hub gaps/order are unavailable.
- **Git train (tier M, reconstruction, n=12):** the 12 carrier commits 2026-12-14T23:13:45-23:14:46Z, one per brief seat, each subject naming its row id, in the single train in the 18:13-18:14 local minutes (count 12 in `git log --all`, measured this run; each row id the carrier per `studies/git12-claimed-to-land-cycle-time-wave45-1214.md:51`, 2026-12-14). The seat match plus the 147-240 s window-to-window lag (below) is the cohort reconstruction: labelled a reconstruction, not a hub join (`studies/git12-claimed-to-land-cycle-time-wave45-1214.md:62,207`, 2026-12-14). No seat has two commits in the train.
- **Hub window only (tier B+M):** searching the hub window itself returns 0 commits; nearest commits are the train's last commit `8c1347a` 23:14:46Z before and `681d812` (Feed) 23:23:22Z after - a 516 s quiet span containing the whole hub window (`studies/git15-seat-claim-age-distribution-wave45-1214.md:15,59`, 2026-12-14; re-measured this run). This is the wave-46b pattern (git quiet across the hub window) and it is why the train must be named a reconstruction with its lag, never silently pooled with the hub clock.
- **Filed time (tier D):** row-id decode, first 12 digits as YYMMDDHHMMSS UTC, for the 12 cohort rows (values in the per-row table, from `studies/git12-claimed-to-land-cycle-time-wave45-1214.md:52`, 2026-12-14; filed->commit ages re-derived this run). This row's own refill `t_261214232721c470ef` decodes to 2026-12-14T23:27:21Z - after the hub window (576 s after its end) and after the train end (755 s); it is a post-wave refill, not a cohort landing, and is excluded from n=12.
- **Tier NIC:** per-row hub verdict seconds (READY/FIX/LANDED), per-row hub order and hub gaps, claim instants (the claim POST stamps nothing, `burst/supervisor.py:93-94`, read 2026-12-14), true READY->LANDED. Never imputed anywhere.
- **Freeze point (tier M):** HEAD `9f8ddf0` at 2026-12-14T19:29:08-05:00, measured this run, after both windows.

Derived fields (computed only where per-row times exist, tier M train): inter-verdict gap = successive committer difference; span = last minus first; median/mean/CV over the gap list; max-gap position = argmax/(n_gaps-1); s/row = span/n; condensation = span/(n-1); pairing width = hub window width + git span; duty = verdict span / (nearest-commit-before to nearest-commit-after window), named with its window.

## Results

### Wave-45b rows in committer order (tier M/D, measured 2026-12-14; hub clock tier B)

| Pos | Seat | Row | Filed (D, UTC) | Commit (M, UTC) | Hash | Gap to next (s) |
|---:|---|---|---|---|---|---:|
| 1 | git23 | `t_2612141906501108b4` | 19:06:50Z | 23:13:45Z | `510e0d8` | 4 |
| 2 | git14 | `t_2612141941297fc0a5` | 19:41:29Z | 23:13:49Z | `82125c1` | 3 |
| 3 | git25 | `t_2612141843334fbcda` | 18:43:33Z | 23:13:52Z | `7755b45` | 3 |
| 4 | git11 | `t_26121422532797e30e` | 22:53:27Z | 23:13:55Z | `43fccae` | 3 |
| 5 | git13 | `t_261214185631a6c92e` | 18:56:31Z | 23:13:58Z | `666d5a3` | 6 |
| 6 | git40 | `t_261214184342966aea` | 18:43:42Z | 23:14:04Z | `44bee34` | 4 |
| 7 | git24 | `t_261214182115983cf9` | 18:21:15Z | 23:14:08Z | `71abc32` | 7 |
| 8 | git12 | `t_2612141941287a2a84` | 19:41:28Z | 23:14:15Z | `ca43a47` | 6 |
| **9** | **git49 cohort row** | **`t_261214194137da0bae`** | **19:41:37Z** | **23:14:21Z** | **`8a26d5f`** | **10** |
| 10 | git16 | `t_261214204129ef27d0` | 20:41:29Z | 23:14:31Z | `b36861f` | 13 |
| 11 | git15 | `t_2612141951252bee66` | 19:51:25Z | 23:14:44Z | `973f009` | 2 |
| 12 | git47 | `t_261214194136f32f7f` | 19:41:36Z | 23:14:46Z | `8c1347a` | - |

This seat's cohort row (position 9, `8a26d5f`, the carrier of `studies/git49-verdict-wave32-cluster-1214.md`, 2026-12-14) is not this study's row: this study's refill row `t_261214232721c470ef` filed 23:27:21Z (tier D) and is excluded from the cohort.

### Burst card (tier M, measured 2026-12-14)

| Counting set | n | Start (UTC) | Span (s) | Gaps (s) | Median (s) | Mean (s) | Max (s) | Max position | CV | <=10 s | >30 s | s/row |
|---|---:|---|---:|---|---:|---:|---:|---|---:|---|---|---:|---:|
| Wave-45b git train (reconstruction) | 12 | 23:13:45Z | 61 | 4,3,3,3,6,4,7,6,10,13,2 | 4.0 | 5.55 | 13 | 0.90 (tail) | 0.582 | 10/11 (90.9%) | 0 | 5.08 |
| Wave-45b hub window (tier B, aggregate only) | 12 | 23:17:13Z | 32 | NIC (per-row seconds not in clone) | NIC | NIC | NIC | NIC | NIC | NIC | NIC | 2.67 (window/n) |

Condensation (span/(n-1)) = 5.55 s per verdict on the git clock (= mean gap, by construction). The aggregate hub rate (12 landings in 32 s, ~1 per 2.7 s of window) is a window-level rate, not a per-row rate, and says nothing about the gap distribution inside the window.

### Sub-batch structure inside the burst (tier M, measured 2026-12-14)

| Break band | Clusters | Sizes | Reading |
|---|---:|---|---|
| >120 s (house rule) | 1 | 12 | one burst |
| >13 s to >900 s | 1 | 12 | single cluster across a 69x stability band (13-900 s) |
| >10 s, >12 s | 2 | 10, 2 | split only at the widest gap (13 s, position 0.90): head 10 + tail pair git15,git47 |
| >7 s | 3 | 9, 1, 2 | git16 isolated between its 10 s and 13 s gaps |
| >6 s | 4 | 7, 2, 1, 2 | tail begins to fragment |
| >4 s, >5 s | 6 | 5, 2, 1, 1, 1, 2 | dense head 5 (gaps 4,3,3,3) + pair + singletons + tail pair |
| >3 s | 8 | 1, 4, 1, 1, 1, 1, 1, 2 | fragmentation, not sub-batches |
| >2 s | 11 | 1 x10, 2 | trivial split on the single 2 s tail gap |

Wave-45b is **one cluster at the 120 s house rule and at every break >=13 s**, but unlike wave-32 (one cluster at every break from 3 s, `studies/git49-verdict-wave32-cluster-1214.md:92`, 2026-12-14) it fragments at every break below 13 s. The structure is a dense head (first 5 rows, gaps <=4 s) loosening to a sparse tail (last gaps 10,13,2 s): the only defensible sub-batch split is the >10 s split into a 10-row head and a 2-row tail pair, and even that split sits at the tail (position 0.90), not mid-burst. There is no mid-burst sub-batch boundary.

### Hub verdict clock vs git clock (tier B vs tier M, measured 2026-12-14)

| Edge | Git train (M) | Hub window (B) | Offset (s) |
|---|---|---|---:|
| Train start -> hub start | 23:13:45Z | 23:17:13Z | 208 |
| Train end -> hub end | 23:14:46Z | 23:17:45Z | 179 |
| Cross extremes (any pairing) | 23:13:45-23:14:46Z | 23:17:13-23:17:45Z | [147, 240] |
| Whole burst | span 61 s | width 32 s | pairing width 93 s |

Pairing width (93 s) exceeds the git span (61 s), so per-row hub order is **unassigned**: any lag in [147, 240] s is consistent with the hub record for any row, and hub gaps are NIC. If hub order preserved committer order (unproven), endpoint lags would be 208 s (head) falling to 179 s (tail) - a fall of exactly 29 s = 61 s git span minus 32 s hub width, arithmetic, not a trend; the endpoints sit inside the four-wave [136, 212] s bracket (`studies/git12-claimed-to-land-cycle-time-wave45-1214.md:161-163`, 2026-12-14). The 240 s endpoint is the cross-pairing bound, never a per-row lag. Contrast wave-32, where the hub window (54 s) was wider than the span (42 s) and lags rose 149->161 s (`studies/git49-verdict-wave32-cluster-1214.md:113`, 2026-12-14): here the hub window is narrower than the span, so the endpoint reading falls.

### Filing composition and rhythm (tier M/D, measured 2026-12-14)

| Measure | Value |
|---|---:|
| Rows in train | 12 (one per brief seat; 11 `SL-GOAL` studies + git11's SL-PLAN round 54 commit `43fccae`) |
| Filed spread | 16332 s (18:21:15Z git24 -> 22:53:27Z git11), compressed into 61 s = 268x |
| Filed->commit | median 12778.5 s, range 1228-17573 s (n=12, tier D->M) |
| Nearest commit before train | `eff35f6` 23:04:40Z (545 s before train start; subject is an uncommitted-changes commit, not a cohort landing) |
| Nearest commit after train | `681d812` 23:23:22Z Feed (516 s after train end; the same commit bracketing the hub window in `studies/git15-seat-claim-age-distribution-wave45-1214.md:59`, 2026-12-14) |
| Duty in [23:04:40Z, 23:23:22Z] | 61 s of 1122 s = 5.44% |
| Next multi-commit pass start (all-commit >120 s clustering) | 23:28:52Z (`b193708`, SL-PLAN round 54 areas E F), n=11 span 31 s in this run's clustering; train-start-to-start 907 s, train-end-to-next-start 846 s |

Sixteen thousand three hundred thirty-two seconds of filed instants (4 h 32 min 12 s) compress into one 61 s commit span: the burst is a **queue drain of a carried backlog**, not a dispatch batch (the 19:41Z filing batch alone is 4 of the 12 rows, `studies/git12-claimed-to-land-cycle-time-wave45-1214.md:77,123`, 2026-12-14). The all-commit rhythm figures name their counting set (every commit, not row landings only) and are not pooled with the row-landing card. Inter-wave anchor (tier B): wave-43 hub window 22:47:40-22:48:12Z -> wave-45 hub window start brackets the gap at [29m01s, 30m05s] (`studies/git15-seat-claim-age-distribution-wave45-1214.md:64,134`, 2026-12-14); wave-44's window is not in this clone's evidence, so that is a two-wave-removed bracket, not a single-sweep cadence.

### Cross-wave burst cards (cited, not re-measured)

| Cohort | n | Span (s) | Median gap (s) | Max gap (s) | Max position | One cluster at breaks | Clock |
|---|---:|---:|---:|---:|---|---|---|
| Wave-45b (this file, tier M train) | 12 | 61 | 4.0 | 13 | 0.90 | >=13 s to 900 s | git (reconstruction); hub per-row NIC |
| Wave-32 (this seat, `studies/git49-verdict-wave32-cluster-1214.md:79-92`, 2026-12-12) | 25 | 42 | 2.0 | 3 | 0.04 | 3 s to 900 s | git measured; hub seconds enumerated |
| Wave-46b (second cohort, `studies/git31-verdict-cluster-timing-wave46b-1214.md:79-85`, 2026-12-14) | 11 | 25 (hub) | NIC | NIC | NIC | inferred 1 at 120 s from aggregate window | hub only; git quiet 231 s across window |
| Wave-27 (this seat carrier, via `studies/git49-verdict-wave32-cluster-1214.md:14`, 2026-12-14) | 8 | 13 | 2.0 | 3 | 0.50 | 3 s to 900 s | git measured |

## Findings

F1. **Wave-45b is one 61-second cluster on the git clock and one 32-second window on the hub clock - the same event displaced, not two bursts.** The train (23:13:45-23:14:46Z, tier M) precedes the hub window (23:17:13-45Z, tier B) by 147-240 s window-to-window, with order-preserved endpoint lags 208->179 s inside the four-wave [136, 212] s bracket. "Second cohort" names this seat's second-cohort read (as wave-46b did for git31), not a second train: no commit carrying a wave-45 seat lands >120 s after the train inside the event, and the next multi-commit pass starts 907 s after the train start. Quoting the two windows as two clusters would double-count one landing wave.

F2. **The burst has a dense head and a sparse tail; its stability band is 13-900 s, not wave-32's 3-900 s.** Gaps [4,3,3,3,6,4,7,6,10,13,2] s: median 4.0 s, mean 5.55 s, max 13 s at position 0.90 (between git16 and git15), CV 0.582, 10/11 gaps <=10 s (90.9%), 0 gaps >30 s, 5.08 s/row. One cluster at every break >=13 s; the only split inside the house rule's neighbourhood is at >10 s into 10 + 2 (tail pair git15,git47). Wave-32's even 1-3 s stream (max 3 s, CV 0.297) does not transfer: a rule stored from wave-32 ("any break >=3 s keeps the burst whole") misfires on 6 of 11 wave-45b gaps.

F3. **Per-row hub gaps and order are unassigned; the hub window is narrower than the burst it records.** Pairing width 93 s > 61 s span: every permutation of the 12 verdicts is consistent with the hub record, so hub order, per-row hub gaps and per-row hub lags are NIC. The order-preserved endpoint fall (208->179 s, -29 s = 61-32 exactly) is span arithmetic, never a per-row lag trend. This is the wave-46b lesson with the sign flipped: there the hub window (25 s) was the only clock; here both clocks exist but neither can order the other (compare `studies/git31-verdict-cluster-timing-wave46b-1214.md:95-99`, 2026-12-14).

F4. **Searching only the hub window proves NIC on that clock, not absence of the burst.** `git log --all` inside 23:17:13-45Z returns 0 commits inside a 516 s quiet span (23:14:46Z-23:23:22Z) (`studies/git15-seat-claim-age-distribution-wave45-1214.md:15,59`, 2026-12-14), exactly the wave-46b git-quiet pattern. The seat-matched train 147-240 s earlier (`studies/git12-claimed-to-land-cycle-time-wave45-1214.md:51,62`, 2026-12-14) is what makes per-row git gaps computable - as a reconstruction with its lag bracket attached. Siblings that searched the hub window only (git13/git14/git15 wave-45 reads, 2026-12-14) correctly labelled per-row hub times NIC; their "unscanned" verdict does not extend to the git train, and this file's train reading does not extend to per-row hub times.

F5. **The burst is a queue drain: 16332 s of filings compressed 268x into 61 s.** Filed spread 18:21:15Z-22:53:27Z (tier D), filed->commit median 12778.5 s (range 1228-17573 s, n=12). Reading "12 rows landed together" as one dispatch batch misstates the build history by 4 h 32 min. This seat's cohort row (`t_261214194137da0bae`, filed 19:41:37Z, commit `8a26d5f` 23:14:21Z, position 9/12) filed->commit is 12764 s - inside the 19:41Z batch that landed 212.33-213.17 min (`studies/git12-claimed-to-land-cycle-time-wave45-1214.md:123`, 2026-12-14), not a fresh row.

F6. **"No FIX evidenced" is not "zero FIX occurred".** The git clock times LANDED verdicts only, and per-row READY/FIX seconds are NIC (`burst/supervisor.py:102-106` drops event `at`, read 2026-12-14), so a hub FIX that did not change the landed form is invisible in-clone. The 12/12 first-commit reading is a lower bound on clean landings, not a fleet FIX rate for wave-45.

## Ranked recipe: verdict-cluster timing rule for wave-45b-class batches (scored; winner named)

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Deciding numbers | Ev | Me | Co | Ri | Weighted |
|---|---|---|---:|---:|---:|---:|---:|
| 1 (WINNER) | **Report every lander pass as ONE burst card per clock, never pooled: git-clock card (start, n with counting set named, span, median gap, max gap + position, CV, >30 s count) and hub-window card (window, width) side by side, with the window-to-window lag bracket between them; flag `hub order: unassigned` whenever pairing width > span; report a split only at a break the burst's own gaps force, with sizes.** | Wave-45b card: git 23:13:45Z, n=12, span 61 s, median 4.0 s, max 13 s @ 0.90, CV 0.582, 0 gaps >30 s, 5.08 s/row; hub width 32 s; pairing 93 s > 61 s span; lag bracket [147, 240] s, endpoints 208->179 s if order preserved (2026-12-14). One cluster at breaks 13-900 s; the only near-house split is >10 s into 10+2 at the tail. | 5 | 5 | 5 | 5 | **5.00** |
| 2 | **Name the counting set and clock with every gap statistic; a hub-window-only search that finds 0 commits proves hub-clock NIC, never burst absence - look for the seat-matched train and label it a reconstruction with its lag.** | Hub window 23:17:13-45Z: 0 commits in-window, 516 s quiet span (`studies/git15-...wave45-1214.md:59`, 2026-12-14); train 23:13:45-23:14:46Z: 12 commits, 12/12 brief seats, lag [147, 240] s inside the [136, 212] s endpoint bracket (2026-12-14). | 5 | 4 | 5 | 5 | **4.75** |
| 3 | **Read the burst as a queue drain: print filed spread and filed->commit median with the card; never call same-second commits a dispatch batch.** | Filed spread 16332 s compressed 268x into 61 s; filed->commit median 12778.5 s, range 1228-17573 s (n=12, 2026-12-14). | 5 | 4 | 4 | 5 | **4.55** |
| 4 | **Quote hub lag as a bracket (window-to-window extremes and order-preserved endpoints separately), never a point, and never order a burst from a hub window.** | Extremes [147, 240] s; endpoints 208 s -> 179 s (-29 s = 61-32 span arithmetic); pairing width 93 s > 61 s span leaves every permutation of 12 consistent (2026-12-14). | 5 | 3 | 5 | 4 | **4.35** |
| 5 (REJECTED) | **Read the hub window as per-row landing order, or publish per-row hub gaps for wave-45b.** | Per-row hub seconds NIC (`burst/supervisor.py:102-106`, 2026-12-14); a 32 s window fits any permutation of 12 rows; pairing width 93 s > span. | 1 | 2 | 5 | 1 | **2.05** |
| 6 (REJECTED) | **Carry wave-32's stability band (one cluster at every break 3-900 s) or judge pass health by median gap alone.** | Wave-45b fragments at every break <13 s (8 clusters at >3 s); median 4.0 s hides the 13 s tail gap (position 0.90) and CV 0.582 vs wave-32's 0.297 (2026-12-12/2026-12-14). | 2 | 5 | 5 | 1 | **3.20** |

Winner: rule 1, with rule 2 as its mandatory second line. It is the only rule that reproduces both wave-45b clocks from evidence in this clone (12-commit train, tier M; 32 s hub window, tier B) without pooling them, states the displacement as a bracket, and refuses the order the hub record cannot assign. Rules 3-4 keep the drain reading and the lag honest; rules 5-6 are rejected on this cohort's own numbers. Measurable check for the winner's follow-up row: at the next freeze, recompute the train at the >120 s house rule from `git log --all`; the rule reproduces iff every pass prints both cards with counting sets named, the lag bracket is recomputed from the two windows, any pairing width > span flags `hub order: unassigned`, and no split is reported below the burst's own observed max gap without sizes.

## Limits / unscanned scope

- **Per-row hub verdict seconds are NIC.** `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops event `at`; no board export is in this clone. Per-row hub order, hub gaps and per-row hub lags are unscanned; every hub number here is a window or a bracket (pairing width 93 s, extremes [147, 240] s).
- **The git train is a reconstruction, not a hub join.** Seat match (12/12 brief seats, one commit each) plus lag-window consistency identifies it (`studies/git12-claimed-to-land-cycle-time-wave45-1214.md:62,207`, 2026-12-14); per-row hub instants that would prove the join are NIC. A wave-45 row that landed without a carrier commit in the train, or a seat whose row landed later, would be invisible; non-git seats are unscanned.
- **Endpoint lags assume order preservation (unproven).** The 208->179 s endpoints hold only if hub order preserves committer order; the pairing width (93 s > 61 s span) means the hub record cannot test that assumption. Endpoints are reported as arithmetic bounds, never as measured per-row lags.
- **FIX/HELP verdicts inside the pass are invisible.** The git clock records LANDED only; whether wave-45b's pass was heavy in non-LANDED verdicts is unscanned. 12/12 carrier commits is a lower bound, not a FIX rate (F6).
- **Committer order is a proxy for landed order.** It is the only measured per-row order in-clone; a verdict held at the gate leaves no in-clone trace.
- **Tier D filing decode** carries any row-id decode error; filed times are quoted for identification and compression only, and filed->commit is an upper bound on claim->landed (claim instants NIC, `burst/supervisor.py:93-94`).
- **Rhythm figures are thin.** Nearest-commit quiet spans (545 s before, 516 s after) bracket any kind of commit, including non-landing subjects (`eff35f6`, Feed `681d812`); the 907 s start-to-start figure uses an all-commit >120 s clustering (next pass `b193708` 23:28:52Z), not a row-landing-only pass list. The wave-43->wave-45 bracket [29m01s, 30m05s] skips wave-44 (not in clone evidence). None of these is a cadence law.
- **Sibling overlap, bounded:** git47's first-cohort cluster read of the same event is cited, not duplicated; git12's cycle-time read owns the filed->commit distribution (this file cites its decodes and re-derives only the compression figures it needs); git13/git14/git15 wave-45 reads own their facets and their hub-window NIC verdict on their own clocks (F4). Prior waves (32, 46b, 27) are quoted from their own studies, not re-measured.
- **Single wave, single date (2026-12-14), n=12.** The 61 s span, 13 s max gap at 0.90 and 13-900 s stability band are this cohort's observation; n=12 gives 11 gaps, so one gap moves the median between adjacent order statistics. Bands must be re-fixed by each burst's own gaps (winner rule), never stored from wave-45b.
- **This study is "study only" per the brief:** it changes no other file, owns no engine/bot behaviour, and contains no keys, tokens, account ids or names of people, accounts or companies. Blocked15 rows are cited, not edited.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit is restored before commit and is never staged.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool sources within 60 days of 2026-12-14 (after 2026-10-15); method sources within 2 years (after 2024-12-14); proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_261214232721c470ef` (SL-GOAL fill11 cycle461, allocation git49 verdict-wave45b-cluster): 12 rows landed git 2026-12-14T23:17:13-45Z, seats git11,12,13,14,15,16,23,24,25,40,47,49, proofs PASS, git11 still covered; probe claimed27/todo17/blocked15; doubles git1,2,3,4,8,9,10,19,21,27,34,42; zero-open git12,13,14,15,16,23,24,25,40,47,49; scoped landed >=1881 (12 new since 23:12:50Z); git47 first-cohort / git49 second-cohort allocation | 2026-12-14 | tool (board relay) | Cohort definition, hub window, probe mix, second-cohort scope |
| S2 | `git log --all` measured this run at HEAD `9f8ddf0` (committer 2026-12-14T19:29:08-05:00): 12-commit train 23:13:45-23:14:46Z (`510e0d8, 82125c1, 7755b45, 43fccae, 666d5a3, 44bee34, 71abc32, ca43a47, 8a26d5f, b36861f, 973f009, 8c1347a`), -05:00 stamps converted to UTC; gaps [4,3,3,3,6,4,7,6,10,13,2] s; nearest commits before `eff35f6` 23:04:40Z and after `681d812` 23:23:22Z; next all-commit pass start `b193708` 23:28:52Z | 2026-12-14 | tool (git measurement) | All tier-M times, burst card, sensitivity, rhythm |
| S3 | `studies/git12-claimed-to-land-cycle-time-wave45-1214.md` (git12, 2026-12-14): E3 train table and count-12 claim, E4 row-id decodes, E6 window-to-window [147,240] s and endpoints 179-208 s, reconstruction labelling (:62,:207), 19:41Z batch ages 212.33-213.17 min (:123) | 2026-12-14 | method | Cohort reconstruction, filing decodes, lag bracket |
| S4 | `studies/git15-seat-claim-age-distribution-wave45-1214.md` (git15, 2026-12-14): 0 commits inside hub window, bracket `8c1347a` 23:14:46Z / `681d812` 23:23:22Z (:15,:59); wave-43->wave-45 bracket [29m01s, 30m05s] (:64,:134) | 2026-12-14 | method | Hub-window NIC verdict, quiet span, inter-wave bracket |
| S5 | `studies/git49-verdict-wave32-cluster-1214.md` (this seat, 2026-12-14): cluster/gap/CV/duty method and sensitivity breaks (:21,:34); n=25 span 42 s median 2.0 s max 3 s @ 0.04 CV 0.297, one cluster breaks 3-900 s (:79-92); hub lag band [149,161] s, pairing width 96 s (:113) | 2026-12-14 | method | Same-seat predecessor method, cross-wave card, rule 6 refutation |
| S6 | `studies/git31-verdict-cluster-timing-wave46b-1214.md` (2026-12-14): second-cohort form for the same event read twice (:1,:5); git-quiet hub window, per-row NIC, winner rule quote-n+span (:79-85,:95-103) | 2026-12-14 | method | Second-cohort precedent, hub-clock NIC pattern |
| S7 | `studies/lander-wave-batching-1210.md:104-105,164` (2026-12-11): cluster = maximal run of commits with successive committer gaps <=120 s; break rule >120 s | 2026-12-11 | method | House cluster break |
| S8 | `burst/supervisor.py:93-94,102-106` (read 2026-12-14): claim POST stamps nothing; `notes_of` keeps `{by, note}`, drops event `at` | 2026-12-14 | tool (code) | Claim-instant and per-row hub-second NIC boundary |
| S9 | `superleader/ready_note.py:96-102` (read 2026-12-14): verdict vocabulary READY/LANDED/FIX | 2026-12-14 | tool (code) | Verdict definition; git clock is LANDED-only |
| S10 | `docs/MASTER_GOAL.md:3-5` (read 2026-12-14): the board's own goal, quoted in the goal section | 2026-12-14 | tool (doc) | Goal quote |
| S11 | `tools/study_freshness_check.py` (read 2026-12-14): 60-day tool / 2-year method source-age gate; this file's CHECK | 2026-12-14 | tool | Dated-source discipline |

Dated tally: S1-S11 = 11 dated sources (S7 at 2026-12-11; S1-S6, S8-S11 at 2026-12-14), all within the 60-day tool/data class and 2-year method class at reference date 2026-12-14. Proven math flagged and excluded from the count: median/mean/pstdev of the stated gap list; CV = pstdev/mean (0.582); max-gap position = 9/10 = 0.90; s/row = 61/12 = 5.08; condensation = 61/11 = 5.55; pairing width = 32+61 = 93 s; endpoint fall -29 s = 32-61; filed spread 16332 s and 268x = 16332/61; duty 61/1122 = 5.44%; window-to-window offsets 208/179/[147,240] s from the stated windows.

## CHECK

Brief CHECK: `test -f studies/git49-verdict-wave45b-cluster-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-verdict-wave45b-cluster-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git49-verdict-wave45b-cluster-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git49-verdict-wave45b-cluster-1214.md` added (the pre-existing harness `opencode.json` edit is restored and never committed).

CHECK output (filled from this run):

- `test -f studies/git49-verdict-wave45b-cluster-1214.md` -> OK (file present).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-verdict-wave45b-cluster-1214.md` -> `60` (>= 5 required; checker run, 2026-12-14).
- `python3 tools/study_freshness_check.py studies/git49-verdict-wave45b-cluster-1214.md --today 2026-12-14` -> exit 0: `dated=28 oldest=2024-12-14 reference=2026-12-14`, no STALE line (checker run, 2026-12-14).
- `python3 -m pytest -q` -> `5727 passed, 4 skipped, 409 xfailed in 141.28s`, exit 0 (checker run, 2026-12-14; this row adds no code); pass count carried on this row's RESULT line.
- `git status --porcelain` -> `?? studies/git49-verdict-wave45b-cluster-1214.md` only.

## FILES

studies/git49-verdict-wave45b-cluster-1214.md (new, this file only)

---

*Study conducted 2026-12-14, reference date 2026-12-14.*
