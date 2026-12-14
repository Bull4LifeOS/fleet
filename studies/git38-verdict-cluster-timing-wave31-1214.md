# git38 verdict-cluster-timing-wave31 1214: verdict cluster timing inside the wave-31 batches (hub 19:16:41-19:32:02Z)

Study date: 2026-12-14

Slug: `git38-verdict-cluster-timing-wave31-1214` · Seat: git38 · This row: `t_26121419334010cb7a` (SL-GOAL fill9 cycle438; allocation git38 verdict-cluster-timing-wave31) · Scope: for the 16 rows the brief lists as landed git in the wave-31 window on 2026-12-14 (hub 2026-12-14T19:16:41Z-19:32:02Z, batches, proofs PASS) plus git34 blocked, how are verdicts clustered in time - burst span, inter-verdict gaps and where the long gaps sit, inter-batch rhythm, and how much the hub verdict clock displaces the git push clock - and which clocks are measurable here versus NIC. Deliverable: this file only.

FILES: studies/git38-verdict-cluster-timing-wave31-1214.md (new; this file only)

Stand-down (measured 2026-12-14 before this write): `studies/git38-verdict-cluster-timing-wave31-1214.md` absent and the slug free (the 8 existing verdict-cluster studies are wave6b/7/11/12/16/21/27/30, none wave31); brief CHECK red on the absent file. The pre-existing harness `opencode.json` modification present before this row's first edit is left untouched during the row and restored before commit; it is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-31 batches (16 rows landed git, hub window 2026-12-14T19:16:41Z-19:32:02Z, proofs PASS, git34 blocked), how are verdicts clustered in time - burst span, inter-verdict gaps and where the long gaps sit, inter-batch rhythm, hub-vs-git-clock displacement - and which clocks are measurable here versus NIC? Deliverable: this file only - question, method (row sets + time fields + bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, gaps <=120 s), the two-clocks discipline, the hub-lags-git displacement band and the scored-recipe form are owned by `studies/lander-wave-batching-1210.md:101-106` (2026-12-11), `studies/git34-wave31-landing-1212.md` (lag band 176-185 s, median 179 s; hub order = git order 120/120) and `studies/git17-verdict-cluster-timing-wave30-1214.md` (2026-12-14; wave-30 hub window 19:01:43-19:02:03Z, n=7, per-row commit times then NIC). Gap owned here: wave-31's landed squash commits ARE now reachable in this clone (16 ancestors of HEAD, measured 2026-12-14), so wave-31 is the first verdict-cluster study of this family with per-row LANDED-side times for the whole wave - plus the wave-30 re-measurement its predecessor explicitly asked for.
- **DATA:** Measured 2026-12-14 in this worktree. Tier M: `git log --all` + `git merge-base --is-ancestor <sha> HEAD` gives exactly 16 row-commits between 19:14:05Z and 19:29:38Z (two pulses of 8; subjects carry seat + row id); two further mid-window commits (19:21:53Z, 19:22:00Z) are NOT ancestors of HEAD (branch `origin/burst/t_26121410074378f380`). Wave-30 comparator: 7 landed commits 18:58:45-18:59:07Z, seats git36/git23/git26/git16/git17/git15/git33. Tier B: the brief's hub window 19:16:41Z-19:32:02Z (921 s), n=16, proofs PASS. Tier D: row-id chars 2-14 decode as YYMMDDHHMMSS filing time, crossed with tier M for filed->landed age. Tier NIC: per-row hub verdict seconds (`burst/supervisor.py:101-106` `notes_of` drops event `at`), per-row hub order, READY/FIX times, true READY->LANDED, claim stamps, per-row hub lag. Not imputed anywhere.
- **PLAN:** (1) stand-down above; (2) fix the landed set by ancestry, exclude the unlanded pair; (3) cluster at the <=120 s rule and compute per-pulse span/gaps/median/max+position/CV/condensation; (4) map pulses onto the tier-B hub window via edge lags and the span identity; (5) inter-batch idle and the evening landed-pulse cadence; (6) re-measure wave-30 per-row shape (the predecessor's follow-up ask); (7) filed->landed ages (tier D x tier M); (8) ranked recipe with deciding numbers; (9) brief CHECK + freshness + full suite via the checker; (10) restore the pre-existing `opencode.json` edit, commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method (row sets + time fields + bands)/results table (n + medians + rates)/ranked recipe with deciding numbers/limits + unscanned scope all present with named seats and timestamps; `git status` shows only this study file; full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-14: `tools/` holds only `study_freshness_check.py`), so per in-tree precedent (`studies/git17-verdict-cluster-timing-wave30-1214.md:19`) this embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

## Question

For the 16 rows the brief lists as landed git in the wave-31 window (hub 2026-12-14T19:16:41Z-19:32:02Z; batches; proofs PASS) plus git34 blocked - how are those verdicts clustered in time: burst span, inter-verdict gaps and where the long gaps sit inside each batch, inter-batch rhythm around and inside the window, and how much does the hub verdict clock displace the git push clock? And which of these are measurable here versus not-in-clone (NIC)? A "verdict" here is the kit's own note vocabulary - READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, READY/LANDED parsed with branch+sha at :122-128, read 2026-12-14); a git commit exists iff the row LANDED, so the git clock times LANDED verdicts only.

Bands, fixed before results (2026-12-14): cluster = maximal run with successive gaps <=120 s (the `studies/lander-wave-batching-1210.md` rule, 2026-12-11); big clusters = n>=3 rows; inter-batch idle = previous cluster end to next cluster start; condensation = span / (n-1) seconds per verdict; duty = busy span over the interval being reported. All bands apply only where per-row times exist; here they bound what can be claimed.

## Method

Row sets (all times UTC):

- **Wave-31 landed set (tier M, measured 2026-12-14):** `git log --all` plus `git merge-base --is-ancestor <sha> HEAD` in this worktree returns exactly 16 row-commits (subjects of the form `SL-... (burst agent gitNN, row t_...)`) that are ancestors of HEAD between 19:14:05Z and 19:29:38Z - 8 in pulse A (seats git29, git9, git3, git7, git30, git38, git28, git11) and 8 in pulse B (seats git19, git14, git2, git32, git47, git49, git12, git17). A commit exists iff the row LANDED, so the committer clock times LANDED verdicts only.
- **Excluded mid-window commits (tier M):** 19:21:53Z and 19:22:00Z (carrier + study, git34 double-landing-wave4, row `t_261214084343d8ff42`) sit on `origin/burst/t_26121410074378f380` and are NOT ancestors of HEAD - an unlanded worktree branch, consistent with git34's blocked seat (its blocked row `t_261214193338996dbb`, fill9-cycle438, decodes to filed 2026-12-14T19:33:38Z, after the window closed).
- **Hub window (tier B, brief relayed):** 2026-12-14T19:16:41Z-19:32:02Z (921 s), n=16, proofs PASS. Quoted, never recomputed; per-row hub seconds are not in this brief.
- **Comparator (tier M):** wave-30's 7 landed commits, 18:58:45-18:59:07Z, seats git36, git23, git26, git16, git17, git15, git33 - now ancestors of HEAD in this clone; they were NIC when `studies/git17-verdict-cluster-timing-wave30-1214.md` was written (2026-12-14).
- **Rhythm context (tier M):** nearest landed pulses around the window: 18:43:57-18:45:20Z (n=6) and 19:43:30-19:43:39Z (n=4, seats git33, git15, git16, git20).

Time fields (never conflated, all UTC):

- **Tier M (measured, primary):** git committer `%cI` on the landed squash commits (the push clock); land test = ancestor of HEAD.
- **Tier B (brief/hub relayed):** the aggregate hub window above, used only as window-level bounds and edge lags.
- **Tier D (decoded):** row-id chars 2-14 as YYMMDDHHMMSS UTC (filing), crossed with tier M for filed->landed row age.
- **Tier NIC:** per-row hub verdict seconds (`burst/supervisor.py:101-106` `notes_of` returns only `{by, note}` and drops event `at`), per-row hub order, READY/FIX times, true READY->LANDED, builder-tip times, claim stamps, per-row hub lag. Not imputed anywhere.

Derived fields (computed only where per-row times exist): inter-verdict gap = successive commit difference inside a pulse; max-gap position = argmax index / (n_gaps-1), 0 = head, 1 = tail; CV = population standard deviation / mean of the gap list; condensation = span / (n-1); duty = busy span / reported interval; edge lag = hub window edge - nearest push on the same side.

Bands, applied to what is measurable: the 16 landed commits form two runs (max internal gap 8 s and 6 s; inter-pulse gap 889 s, far above the 120 s break) => two clusters of n=8 inside one 921 s hub window. The hub window alone cannot place the break (per-row hub times NIC); the git clock can.

## Results

### Wave-31 landed pulses on the git clock (tier M, measured 2026-12-14)

| Pulse | Seats (committer order) | n | Start | End | Span (s) | Gaps (s) | Median (s) | Max (s) | Max position | CV | Condensation (s/verdict) |
|---|---|---:|---|---|---:|---|---:|---:|---|---:|---:|
| A | git29, git9, git3, git7, git30, git38, git28, git11 | 8 | 19:14:05Z | 19:14:26Z | 21 | 2,2,3,2,8,2,2 | 2 | 8 | 0.667 (back third) | 0.69 | 3.00 |
| B | git19, git14, git2, git32, git47, git49, git12, git17 | 8 | 19:29:15Z | 19:29:38Z | 23 | 5,2,3,3,2,6,2 | 3 | 6 | 0.833 (tail) | 0.45 | 3.29 |

### Hub window vs git pulses (two clocks, measured 2026-12-14)

| Edge | Git push (M) | Hub window edge (B) | Lag (s) |
|---|---|---|---:|
| Head | 19:14:05Z | 19:16:41Z | 156 |
| Tail | 19:29:38Z | 19:32:02Z | 144 |

Span identity: git wave span 933 s vs hub window span 921 s; the 12 s difference is exactly the edge-lag difference (156 - 144). Duty: 44 s busy / 921 s hub window = 4.8% (one verdict per ~21 s of window). Landings per pulse-second: 0.38 (A), 0.35 (B).

### Inter-batch rhythm (tier M, measured 2026-12-14)

| Interval | From | To | Seconds | Minutes |
|---|---|---|---:|---:|
| A end -> B start | 19:14:26Z | 19:29:15Z | 889 | 14.8 |
| A start -> B start | 19:14:05Z | 19:29:15Z | 910 | 15.2 |

Evening landed-pulse cadence (pulse starts): 18:43:57Z (n=6, span 83 s, gaps 41,6,17,10,9, median 10 s, max 41 s @0.000, CV 0.77), 18:58:45Z (n=7), 19:14:05Z (n=8), 19:29:15Z (n=8), 19:43:30Z (n=4, span 9 s, gaps 3,3,3, CV 0.00). Start-to-start: 888 / 920 / 910 / 855 s (14.3-15.3 min; median 899 s).

### Wave-30 comparator - the re-measurement `git17-verdict-cluster-timing-wave30` asked for (tier M, measured 2026-12-14)

| Field | Value | Tier | Source |
|---|---|---|---|
| n (rows) | 7 | M | landed commits, ancestors of HEAD |
| Seats | git36, git23, git26, git16, git17, git15, git33 | M | commit subjects |
| Pulse | 18:58:45Z-18:59:07Z, span 22 s | M | committer stamps |
| Gaps (s) | 3,5,7,3,2,2 | M | derived |
| Median gap / Max gap | 3 s / 7 s @0.400 | M | derived |
| CV / Condensation | 0.49 / 3.67 s per verdict | M | derived |
| Hub lag (head / tail) | 178 s / 176 s | M+B | 19:01:43Z / 19:02:03Z vs pulse edges |
| Hub span vs git span | 20 s vs 22 s | B+M | brief window vs committer stamps |
| Cluster at <=120 s rule | 1 cluster, n=7 | M+inference | max internal gap 7 s below break |

### Filed->landed row age (tier D x tier M, measured 2026-12-14)

| Pos | Seat | Row | Filed (D) | Landed (M) | Age (min) | Pulse |
|---|---|---|---|---|---:|---|
| 1 | git29 | t_261214154040154fbd | 15:40:40Z | 19:14:05Z | 213.4 | A |
| 2 | git9 | t_2612141451072d0911 | 14:51:07Z | 19:14:07Z | 263.0 | A |
| 3 | git3 | t_26121413403343b279 | 13:40:33Z | 19:14:09Z | 333.6 | A |
| 4 | git7 | t_26121413403706674a | 13:40:37Z | 19:14:12Z | 333.6 | A |
| 5 | git30 | t_261214154042f9a03e | 15:40:42Z | 19:14:14Z | 213.5 | A |
| 6 | git38 | t_261214155053436ab9 | 15:50:53Z | 19:14:22Z | 203.5 | A |
| 7 | git28 | t_26121415403875aac0 | 15:40:38Z | 19:14:24Z | 213.8 | A |
| 8 | git11 | t_261214182111dd07d4 | 18:21:11Z | 19:14:26Z | 53.2 | A |
| 9 | git19 | t_261214163548ea22b9 | 16:35:48Z | 19:29:15Z | 173.4 | B |
| 10 | git14 | t_261214162558ea47de | 16:25:58Z | 19:29:20Z | 183.4 | B |
| 11 | git2 | t_261214170843dcea1f | 17:08:43Z | 19:29:22Z | 140.7 | B |
| 12 | git32 | t_26121418211880e316 | 18:21:18Z | 19:29:25Z | 68.1 | B |
| 13 | git47 | t_2612141311192848cc | 13:11:19Z | 19:29:28Z | 378.1 | B |
| 14 | git49 | t_261214182124cd53b3 | 18:21:24Z | 19:29:30Z | 68.1 | B |
| 15 | git12 | t_261214183943cd4db4 | 18:39:43Z | 19:29:36Z | 49.9 | B |
| 16 | git17 | t_2612141906481ea685 | 19:06:48Z | 19:29:38Z | 22.8 | B |

Ages span 22.8-378.1 min, median 193.4 min; pulse A median 213.7 min, pulse B median 104.4 min. This is whole-row lifetime from filing; the claim and READY seconds inside it are NIC.

## Findings

F1. **Wave-31 landed as two push pulses of exactly n=8 each, 889 s apart, inside one 921 s hub window - the brief's "batches".** Pulse A: 8 landings in 21 s, gaps 2,2,3,2,8,2,2 (median 2 s, max 8 s at position 0.667). Pulse B: 8 landings in 23 s, gaps 5,2,3,3,2,6,2 (median 3 s, max 6 s at position 0.833). Condensation 3.00 / 3.29 s per verdict: the same 2-3 s saturated floor as wave-30 (median 3 s, measured 2026-12-14) and the wave-7 / wave-16 family. Unlike wave-30 (one pulse) and the 20 s hub windows, a 921 s window does not imply a loose batch: both sub-batches are denser than the evening's 18:43:57Z pulse (median gap 10 s).

F2. **The hub clock trails the git push clock; compare spans and edge lags, never absolute times.** Wave-31 edge lags: 156 s at the head, 144 s at the tail; the spans agree across clocks (git 933 s, hub 921 s; the 12 s difference is exactly 156 - 144). Wave-30 on the same method: lags 178 / 176 s, spans 22 s vs 20 s. The 1212 wave-31 family measured 176-185 s (median 179 s); wave-31 tonight is tighter (144-156 s) - the band does not carry across waves.

F3. **The landed set is exactly 16; the mid-window pair is not landed.** Two commits at 19:21:53Z / 19:22:00Z (git34 double-landing-wave4, row `t_261214084343d8ff42`) sit on `origin/burst/t_26121410074378f380` and are not ancestors of HEAD. Counting them would fabricate a 17-row wave and a third pulse between A and B; the brief's "plus git34 blocked" matches: git34's blocked row `t_261214193338996dbb` (filed 19:33:38Z, tier D) left no wave-31 landing.

F4. **Filed->landed age is wide and not pulse-ordered.** Ages 22.8-378.1 min (median 193.4 min); pulse A median 213.7 min vs pulse B 104.4 min. The oldest row (git47, 378.1 min) landed mid-pulse B beside 22.8 min git17; the lander's order shows no age priority at n=8 per pulse (weak power, one day).

F5. **Wave-30's follow-up ask is now answerable.** `studies/git17-verdict-cluster-timing-wave30-1214.md` marked per-row commit times NIC and asked for a re-measurement if the objects land in-clone. They have (ancestors of HEAD, measured 2026-12-14): one pulse, n=7, span 22 s, gaps 3,5,7,3,2,2, median 3 s, max 7 s @0.400, CV 0.49, condensation 3.67 - confirming its single-cluster inference from the 20 s hub window, now with measured per-row shape.

F6. **The evening lands on a ~15-minute pulse cadence, and wave-31 rides it.** Landed pulse starts 18:43:57Z, 18:58:45Z, 19:14:05Z, 19:29:15Z, 19:43:30Z: start-to-start 888 / 920 / 910 / 855 s (14.3-15.3 min, median 899 s). Wave-31's two pulses sit inside that cadence with an unusual 889 s intra-wave idle; the ~14.8-minute rhythm this seat's wave-21 recipe named (2026-12-14) holds on the landed-pulse clock.

## Ranked recipe: verdict-cluster timing rule for wave-31 batches (scored; winner named)

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Read a landed wave on the git clock as one or more <=120 s push pulses; report per-pulse n, span, median gap, max gap + position and condensation, the inter-pulse idle, and the hub edge lags - never a gap statistic off the hub window alone.** Deciding numbers: wave-31 = 16 landed commits in two n=8 pulses (spans 21 s / 23 s, median gaps 2 s / 3 s, max 8 s @0.667 / 6 s @0.833, condensation 3.0 / 3.3 s), idle 889 s, hub trailing pushes 156 s head / 144 s tail, duty 4.8% (2026-12-14). | 5 | 5 | 5 | 4 | **4.85** |
| 2 | **Compare the two clocks by span and edge lag only.** Deciding numbers: wave-31 git span 933 s vs hub 921 s (diff 12 s = 156-144); wave-30 22 s vs 20 s with lags 178/176 s; the 1212 wave-31 lag band 176-185 s (median 179 s) does not carry to tonight's 144-156 s. | 5 | 4 | 5 | 5 | **4.75** |
| 3 | **Filter to landed commits (ancestor of HEAD) before clustering; a mid-window commit on a burst branch is not a verdict.** Deciding numbers: 19:21:53Z / 19:22:00Z on `origin/burst/t_26121410074378f380` are not ancestors of HEAD; counting them fabricates a 17-row wave and a third pulse. | 5 | 4 | 5 | 4 | **4.60** |
| 4 (REJECTED) | **Publish per-row READY->LANDED latency or per-row hub verdict order for wave-31.** Refuted: per-row hub seconds NIC (`notes_of` drops event `at`); no board export in clone; nothing to measure. | 1 | 1 | 5 | 1 | **1.80** |
| 5 (REJECTED) | **Split the 921 s hub window into equal sub-batches, or call it one cluster from the window alone.** Refuted: the window cannot place the <=120 s break without per-row hub times; the git clock already shows two n=8 pulses 889 s apart. | 2 | 2 | 4 | 2 | **2.40** |

Winner: rule 1. It is the only rule that turns wave-31's measurable clock into a per-pulse shape (n, span, median, max + position, condensation, idle, edge lags) while staying honest about the hub side. Rules 2-3 are its reporting companions.

Measurable check for the winner's follow-up row: on the next wave, re-run the pulse reading (ancestry filter, <=120 s runs, edge lags) and test the cadence claim: pulses of ~8 landings, spans 20-25 s, median gap 2-3 s, pulse starts 14-15 min apart, hub lag 2.5-3 min. If `notes_of` ever preserves event `at`, per-row hub gaps become computable and the inference from pulses can be replaced by hub-side measurement.

## Limits / unscanned scope

- **Per-row hub verdict seconds are NIC.** `burst/supervisor.py:101-106` `notes_of` returns only `{by, note}` and drops the event `at`; no board export is in this clone. Hub per-row order, gaps, spans and per-row lag are unscanned; the window edges and n=16 are tier B (brief relayed, quoted).
- **The pulse-to-window mapping is a measured inference, not a hub reading.** It rests on two edge lags (156 s / 144 s) and the span identity (933 - 12 = 921), both tier M x tier B. No per-row hub timestamp confirms which push maps to which note.
- **True READY->LANDED per row is NIC.** READY/FIX times and claim stamps are hub-only; the gate grade reads note order, not seconds (`superleader/land_gate.py:130-159`). Tier D ages above are whole-row filing-to-land lifetimes, not gate latency.
- **Committer stamps are push times on unrewritten squashes.** All 16 are ancestors of HEAD in this clone; a rewritten or amended commit would erase its stamp (the family caveat from the 1212 wave-31 studies).
- **n=16 in one wave on one day (2026-12-14).** Per-pulse n=8 yields 7 gaps and 28 pairs; any single gap moves a pulse median by up to ~14%. Cohort statistics have wide uncertainty.
- **Scan floor is 18:40:00Z.** Earlier evening landed pulses are unscanned; cross-day rhythm is another seat's allocation and not duplicated.
- **Unlanded worktree commits measured but excluded.** The pair at 19:21:53Z / 19:22:00Z is quoted as evidence for the filter, not as wave-31 timing.
- **External lander unscanned.** The burst lander implementation is not in this repo; the cadence and duty numbers describe the in-repo clock reading only.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/data sources within 60 days of 2026-12-14 (after 2026-10-15); method sources within 2 years (after 2024-12-14); proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_26121419334010cb7a` (SL-GOAL fill9 cycle438, allocation git38 verdict-cluster-timing-wave31): 16 rows landed git at 2026-12-14T19:16:41Z-19:32:02Z, batches, proofs PASS; probe claimed19 / todo26 / blocked15; zero-open git3,7,9,11,28,29,30,34,38; scoped landed >=1815 (16 new since 19:16:28Z) | 2026-12-14 | tool/data (board relay) | Wave definition, hub window, n, batches, proofs |
| S2 | `git log --all` + `git merge-base --is-ancestor <sha> HEAD` in this worktree, measured 2026-12-14: exactly 16 landed row-commits 19:14:05Z-19:29:38Z (pulses A/B), 2 mid-window commits not ancestors of HEAD (branch `origin/burst/t_26121410074378f380`) | 2026-12-14 | tool/git | Landed set, per-pulse times, gaps, spans, medians, edge lags |
| S3 | `git log HEAD` committer stamps 18:58:45-18:59:07Z, seats git36, git23, git26, git16, git17, git15, git33 (wave-30 landed set, ancestors of HEAD), measured 2026-12-14 | 2026-12-14 | tool/git | Wave-30 re-measurement (F5) |
| S4 | `superleader/ready_note.py` (`_kind_of` recognises READY/LANDED/SEEN/FIX; `parse` fills branch+sha for READY and LANDED only - a commit exists iff the row LANDED), read 2026-12-14 | 2026-12-14 | tool/code | Verdict vocabulary; git clock times LANDED only |
| S5 | `burst/supervisor.py:101-106` (`notes_of` returns `{by, note}`, drops event `at` - why per-row hub verdict seconds are NIC), read 2026-12-14 | 2026-12-14 | tool/code | NIC marking of per-row hub seconds |
| S6 | `studies/lander-wave-batching-1210.md` (maximal-run <=120 s cluster rule; big clusters n>=3), 2026-12-11 | 2026-12-11 | method | Cluster break rule, big-cluster band |
| S7 | `studies/git17-verdict-cluster-timing-wave30-1214.md` (wave-30 predecessor: hub 19:01:43-19:02:03Z, n=7, per-row commit times then NIC, explicit follow-up re-measurement ask), 2026-12-14 | 2026-12-14 | method | Same-kind comparator; two-clocks discipline; follow-up answered in F5 |
| S8 | `studies/git34-wave31-landing-1212.md` (1212 wave-31: hub order = git order 120/120; lag band 176-185 s, median 179 s), 2026-12-12 | 2026-12-12 | method | Hub-lags-git displacement band; bands do not carry across waves |
| S9 | `studies/git38-verdict-cluster-timing-wave21-1214.md` (this seat's wave-21 recipe: ~14.8-minute rhythm; scaffold state), 2026-12-14 | 2026-12-14 | method | Rhythm clause checked in F6 |
| S10 | `studies/git34-help-escape-resolution-rate-wave31-1214.md` (git34 blocked seat, fill9-cycle438 row `t_261214193338996dbb`, filed 19:33:38Z per tier D), 2026-12-14 | 2026-12-14 | tool | "plus git34 blocked" side of the wave (F3) |
| S11 | `tools/study_freshness_check.py` (source-age classes; this file's CHECK), 2026-12-14 | 2026-12-14 | tool | Dated-source discipline |
| S12 | Row-id filing decodes (tier D, chars 2-14 YYMMDDHHMMSS) for the 16 landed rows, measured 2026-12-14 | 2026-12-14 | tool/data (decode) | Filed->landed ages (F4) |

In-threshold tally: 12 dated source rows (S1-S5, S7, S9-S12 at 2026-12-14; S6 at 2026-12-11; S8 at 2026-12-12), all within the 60-day tool/data class and the 2-year method class at reference date 2026-12-14. Proven math (cluster rule, span/(n-1), CV, max-gap position, edge lags 156/144 s, 933-12=921, duty 4.8%, cadence medians) flagged and excluded from the count.

## CHECK

Brief CHECK: `test -f studies/git38-verdict-cluster-timing-wave31-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git38-verdict-cluster-timing-wave31-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git38-verdict-cluster-timing-wave31-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git38-verdict-cluster-timing-wave31-1214.md`; the pre-existing `opencode.json` harness edit is restored before commit and never staged.

## FILES

studies/git38-verdict-cluster-timing-wave31-1214.md (new, only changed file)

---

*Study conducted 2026-12-14, reference date 2026-12-14.*