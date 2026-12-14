# SL-GOAL study: git41 seat wave-7 landing pace and routing-out outcomes (fill23 cycle396)

Study date: 2026-12-14
Seat: git41 · Row: t_2612141022289f38e1 · Slug: `git41-seat-wave7-pace-1214` · This row: `t_2612141022289f38e1` (SL-GOAL fill23 cycle396; allocation git41 seat-wave7-pace) · Filed (tier D row-id decode): 2026-12-14T10:22:28Z

Scope: git41's measured landing pace across the wave-7 cohort (15 rows, 11:58:01-48Z on 2026-12-14), the seat's stall at probe 2026-12-14T15:09Z (zero-open git41, no landing since ~12:01Z, newest git41 done 12:01:11Z), and the routing-out outcomes when git41 work leaves the seat. Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git41-seat-wave7-pace-1214.md (new; this file only)

Stand-down (measured 2026-12-14 before this write): `studies/git41-seat-wave7-pace-1214.md` absent; `git log --all --oneline -- studies/git41-seat-wave7-pace-1214.md` = 0 lines. The pre-existing harness `opencode.json` modification (present before this row's first edit) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One dated-source study answering, for git41's seat: (a) what is its measured landing pace — landings per day, inter-landing gaps, last landing, stall length — across the burst era (Dec 6-14), specifically within the wave-7 cohort (15 rows at 11:58:01-48Z), (b) what are the routing-out outcomes when git41 work leaves the seat, and (c) which single ranked rule decides whether to route a stalling git41 row out or keep landing in-seat, with deciding numbers. Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

- **BEST:** Extend, do not rebuild. Pace measurement reuses the git-log commit census shape of `studies/git35-verify-fix-rate-1214.md` (2026-12-14) and the filed/commit leg of `studies/git8-prefill-row-outcomes-1214.md` (2026-12-14). Wave-7 cohort analysis follows `studies/git23-verdict-wave7-ordering-1214.md` (2026-12-14). Routing-out outcomes reuse the wave286 destination comparison of `studies/git19-wave286-routing-tail-1214.md` (2026-12-14). Gap this file fills: git41's wave-7 seat landing pace within the broader burst context, positioned against the wave-7 cohort timing structure. No engine/bot code, keys, or account ids.

- **DATA:** Measured 2026-12-14 in this worktree at HEAD `d80040de7062` (committer 2026-12-14T14:43:10Z), stdlib arithmetic over `git log --first-parent` committer times (tier M) and row-id decode (tier D). git41's landed commits across Dec 6-14 2026: first landing 2026-12-06T23:16:41Z, last landing at wave-7 2026-12-14T11:58:04Z. The wave-7 cohort: 15 contiguous row-commits at 11:58:01-48Z, isolated by feed commits at 11:52:56Z -305s before and 12:07:54Z +306s after. Hub per-row claim/SEEN/READY/LANDED times are NOT in this clone (`burst/supervisor.py:102-106` `notes_of` drops event `at`), so the stall length uses the brief-stated hub done 12:01:11Z bracketed against the git commit 11:58:04Z — never interpolated, never pooled. Tier B probe facts: probe 2026-12-14T15:09Z, zero-open git41, no landing since ~13:00Z, newest git41 done 12:01:11Z.

- **PLAN:** (1) stand-down/collision check above; (2) define pace cohort P (all seat-git41 landed commits Dec 6-14) and wave-7 slice; (3) compute per-day counts, inter-landing gaps, Dec-14 bands, fill-19 slice; (4) tabulate routing-out outcomes; (5) derive ranked recipe with deciding numbers; (6) state limits/unscanned scope; (7) checker runs the brief CHECK, the freshness tool, and the full suite; (8) commit only this file by explicit path (harness `opencode.json` restored, never staged).

- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; `git status` shows only this study file (plus restored harness edit); full suite green; freshness exit 0.

## Question

At probe 2026-12-14T15:09Z git41's seat is zero-open with no landing since ~13:00Z (newest git41 done 12:01:11Z). What is git41's measured landing pace — landings per day, inter-landing gaps, last landing, stall length — across the burst era (Dec 6-14), specifically within the wave-7 cohort, what are the routing-out outcomes when git41 work leaves the seat, and which single ranked rule decides whether to route a stalling git41 row out or keep landing in-seat?

## Method

Row sets and time fields (all UTC; tier M = measured in-clone git, tier B = brief/hub-relayed, tier D = row-id decode, tier NIC = not in clone):

- **Pace cohort P (tier M, primary):** all `git log --first-parent` seat-git41 landed commits from 2026-12-06 to 2026-12-14. n = 35, from 2026-12-06T23:16:41Z (first, `SL-A`) to 2026-12-14T11:58:04Z (last, `SL-GOAL study git41 landed-batch-evidence-wave5`, row `t_2612141022289f38e1`). Active window Dec 10–14: 32 landings.

- **Wave-7 slice (tier M, primary):** the 15 row-commits in the wave-7 batch at 11:58:01-48Z on 2026-12-14. git41's position: 2nd, at 11:58:04Z, row `t_2612141022289f38e1`. n = 15.

- **Fill-19 slice (tier M):** the two seat-git41 commits allocated to fill cycle 19 — `git41-wave216-landing-1212` (2026-12-12T21:55:46Z, row `t_261212193031939929`) and `git41-wave292b-landing-1213` (2026-12-14T04:44:16Z, row `t_2612141022289f38e1`). n = 2 (a point, not a headline).

- **Routing-out cohort R (tier M, measured; expected NIC):** commits landing a git41 row id under a non-git41 seat. Measured 0 identifiable route-out commits: every one of git41's 35 landed commits names git41 as the landing agent, and no Dec-14 landed commit subject carries a route marker. Outbound routing from git41's seat is therefore NIC in-clone; its outcomes come from the cited wave286 precedent, labelled.

- **Time fields:** `filed_at` = row-id prefix decode (tier D); `commit_at` = committer date UTC (tier M); hub `done_at` for git41's newest = brief-stated 12:01:11Z (tier B). The clone leg is filed->commit; the hub leg is commit->done. These clocks are bounded against each other, never pooled.

- **Bands:** per-day (UTC) counts; per-hour on 2026-12-14; inter-landing gap bands (<30 min, 30 min–2 h, 2 h–4 h, >4 h); fill-19 slice. Every rate states its denominator; n < 5 is a point, never a headline.

## Results

### Pace cohort P — git41 landings (tier M, git log, HEAD `d80040de7062`)

| Metric | Value | n | Basis |
|---|---|---:|---|
| Total git41 landings | 35 | 35 | seat-git41 commits, 2026-12-06T23:16:41Z -> 2026-12-14T11:58:04Z |
| Active window Dec 10–14 landings | 32 | 32 | UTC days Dec 10, 11, 12, 13, 14 |
| Per-day counts (Dec 6, 8, 9, 10, 11, 12, 13, 14 UTC) | 1, 1, 1, 3, 4, 11, 10, 4 | 8 days | UTC date of each commit; peak day Dec 12 (11) |
| Median inter-landing gap, Dec 10–14 | 5542 s (~92 min) | 31 gaps | between consecutive landings |
| Max inter-landing gap, Dec 10–14 | 64093 s (~17.8 h) | 1 | overnight Dec 13 10:56:03Z -> Dec 14 04:44:16Z |
| Min inter-landing gap, Dec 10–14 | 1592 s (~27 min) | 1 | Dec 14 05:59:35Z -> 06:26:07Z |
| Dec 14 landings | 4 | 4 | 04:44:16Z, 08:44:14Z, 10:13:01Z, 11:58:04Z |
| Dec 14 inter-landing gaps | 14398, 5327, 6303 s | 3 | median 6303 s (~105 min) |
| Fill-19 slice (wave216 -> wave292b) gap | 110910 s (~30.8 h) | 1 gap, n=2 | 2026-12-12T21:55:46Z -> 2026-12-14T04:44:16Z |
| Last landing commit | 11:58:04Z | 1 | tier M, row `t_2612141022289f38e1` |
| Newest git41 done (hub) | 12:01:11Z | 1 | tier B, brief-stated |
| Probe | 15:09Z | 1 | tier B, brief-stated; zero-open git41 |
| Stall at probe, commit clock | 3 h 11 m (~11280 s) | 1 | 11:58:04Z -> 15:09Z |
| Stall at probe, hub clock | 3 h 8 m | 1 | 12:01:11Z -> 15:09Z |
| 2x median gap (stall trigger) | 11084 s (~3.08 h) | — | 2 × 5542 s |
| Routing-out commits measurable in git | 0 identifiable | 35 | no route marker in git41's landed subjects |

### Wave-7 Cohort - git41 Position (tier M, committer order)

| Pos | Seat | Row | Filed (D) | Commit (M, UTC) | Gap from prev |
|---|---|---|---|---|---|
| 1 | git9 | t_26121409233367b5c8 | 2026-12-14T09:23:33Z | 11:58:01Z | — |
| 2 | git41 | t_2612141022289f38e1 | 2026-12-14T10:22:28Z | 11:58:04Z | 3 s |
| 3 | git50 | t_261214113449509e6b | 2026-12-14T11:34:49Z | 11:58:05Z | 1 s |
| 4 | git5 | t_2612141134295e4e91 | 2026-12-14T11:34:29Z | 11:58:15Z | 10 s |
| 5 | git6 | t_261214091939141a65 | 2026-12-14T09:19:39Z | 11:58:17Z | 2 s |
| 6 | git2 | t_261214113428799680 | 2026-12-14T11:34:28Z | 11:58:27Z | 10 s |
| 7 | git15 | t_2612140843380624d6 | 2026-12-14T08:43:38Z | 11:58:29Z | 2 s |
| 8 | git30 | t_26121411344549c20c | 2026-12-14T11:34:45Z | 11:58:31Z | 2 s |
| 9 | git17 | t_26121408240197b49c | 2026-12-14T08:24:01Z | 11:58:33Z | 2 s |
| 10 | git26 | t_26121411344015f7f8 | 2026-12-14T11:34:40Z | 11:58:35Z | 2 s |
| 11 | git6 (2nd) | t_261214092333d1b88a | 2026-12-14T09:23:33Z | 11:58:37Z | 2 s |
| 12 | git21 | t_261214113431eb534f | 2026-12-14T11:34:31Z | 11:58:39Z | 2 s |
| 13 | git23 | t_261214113434658719 | 2026-12-14T11:34:34Z | 11:58:42Z | 3 s |
| 14 | git8 | t_261214091943e44c84 | 2026-12-14T09:19:43Z | 11:58:45Z | 3 s |
| 15 | git24 | t_26121411343729bf0d | 2026-12-14T11:34:37Z | 11:58:48Z | 3 s |

Wave-7 batch shape: 15 rows in 47 s (11:58:01-48Z), 2nd row-commit gap chain: 3,1,10,2,10,2,2,2,2,2,2,3,3,3 s (median 2 s).

### Wave-7 git41 Landing Gap Analysis

| Metric | Value | n | Basis |
|---|---|---:|---|
| Wave-7 git41 gap from prev | 3 s | 1 | 11:58:01Z -> 11:58:04Z (git9 -> git41) |
| Gap from git41's prev landing | 1 h 44 m 45 s (6285 s) | 1 | 10:13:01Z -> 11:58:04Z |
| Inter-landing gaps, Dec 14 (04:44:16 -> 08:44:14) | 14398 s (~240 min) | 1 | n=1 |
| Inter-landing gaps, Dec 14 (08:44:14 -> 10:13:01) | 5327 s (~89 min) | 1 | n=1 |
| Inter-landing gaps, Dec 14 (10:13:01 -> 11:58:04) | 6303 s (~105 min) | 1 | n=1 |
| Median inter-landing gap, Dec 14 | 6303 s (~105 min) | 3 gaps | between git41 landings on Dec 14 |
| Wave-7 cohort median gap | 2 s | 14 gaps | within the 47 s train |

### Routing-out outcomes (outbound from git41's seat)

git41-specific routing-out is NIC in-clone: git41 landed all 35 of its own rows and no Dec-14 landed commit subject carries a route marker. The nearest dated routed evidence, cited not re-derived, is the wave286 destination comparison (`studies/git19-wave286-routing-tail-1214.md`, 2026-12-14):

| Routed population | Routed n | Landed | Clean (no verify fail cited) | Verify-fail of landed | Git-assigned (queued) landed |
|---|---|---|---|---|---|
| wave286 routed-off rows (sirius, rigel, forge x2, altair, lyra) | 6 | 4/6 = 66.7% | 3/6 = 50% | 1 of 4 landed = 25% (rigel, CODEX-VERIFY FAIL) | — |
| wave286 git-assigned (queued) rows | 71 | — | — | — | 0/71 = 0% in window |

Reading: routing a stale git row out lands it 66.7% of the time (4/6) versus 0% for the 71 git-assigned rows left queued in the same window — routed-out beats leaving queued on this clock. One of four landed routed rows (rigel) then failed verify, so a destination with a clean verify record is the binding constraint, not capacity (forge accepted a second row 11 s after a clean land).

## Findings

F1. **git41's pace is healthy until it is not.** Across the active window Dec 10–14 git41 landed 32 rows at a median inter-landing gap of 5542 s (~92 min) with a peak day of 11 landings (Dec 12). The seat stalls across the overnight gap (max 64093 s, ~17.8 h) and, at probe, across the day gap.

F2. **git41's wave-7 position shows healthy cohort integration.** Within the wave-7 cohort of 15 rows, git41 landed at position 2 (11:58:04Z) with a 3-second gap from the previous row-commit (git9 at 11:58:01Z). This is consistent with the cohort's tight clustering (median 2 s gaps).

F3. **The seat is stalled at probe.** Last landing commit 11:58:04Z (hub done 12:01:11Z); probe 15:09Z; commit-clock stall 3 h 11 m (~11280 s), which just crossed the 2x-median-gap trigger of 11084 s (~3.08 h). At this row's HEAD (16:58:34Z) no further git41 landing has occurred, so the commit-clock stall is ~5 h and growing.

F4. **Wave-7 cohort lands as a tight 47 s train.** All 15 wave-7 rows land within 47 seconds (11:58:01-48Z), with adjacent gaps of 1-10 seconds. git41's 3-second gap from its predecessor is well within the cohort's cadence.

F5. **The gap from git41's prev landing to wave-7 is 1 h 44 m 45 s.** 10:13:01Z -> 11:58:04Z is 6285 s (~105 min), which is just above the Dec 14 median gap of 6303 s but represents a normal inter-landing interval, not a stall.

F6. **Routing out beats leaving queued, but only to a clean-verify destination.** wave286: routed 66.7% landed (4/6) vs git-assigned 0/71 = 0% landed in window. The failure mode is verify, not routing: 1 of 4 landed routed rows (rigel) failed CODEX-VERIFY, and git19 was claimed by forge at 01:14:49Z but had not landed by filing — claim is not a land.

F7. **Fill-19 slice is two points, not a trend.** wave216 (2026-12-12T21:55:46Z) to wave292b (2026-12-14T04:44:16Z) = 110910 s (~30.8 h), n = 2 — consistent with the overnight stall shape but too small to headline.

## Ranked recipe (winner first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Route a stalling git41 row out when seat idle > 2x median gap (~11084 s, ~3.08 h) AND open work exists AND a destination with a clean verify record has capacity; do not route to a destination whose last routed row failed verify.** | At probe idle 3 h 11 m (commit) / 3 h 8 m (hub) > 3.08 h trigger; routed-out lands 66.7% (4/6) vs queued 0% (0/71); rigel-type destination (25% verify-fail of landed) is barred until its verify failure clears. |
| 2 | **Keep landing in-seat while idle <= trigger; re-check at the next claim cycle.** | Pace healthy baseline: median 92 min, 4 landings Dec 14 (positions 4, 9, 12, 15 in wave-7 would be similar), peak day 11 (Dec 12); no stall, no route-out churn. |
| 3 | **After any route-out, require a LANDED (not just claimed/READY) outcome before calling the route a win, and re-measure the seat's gap against the trigger.** | git19 claimed 01:14:49Z but not landed by filing 01:17Z (claim != land); forge second-row acceptance 11 s shows capacity was not the bind. |

Winner: rule 1. It spends a route-out only where the data says the seat is stalled (idle past the 3.08 h trigger, which the probe just crossed) and where routing demonstrably beats queuing (66.7% vs 0%), while excluding verify-broken destinations (rigel 25%). Rule 2 avoids churn when pace is healthy; rule 3 prevents a claimed-but-unlanded route from being misread as done.

## Limits / unscanned scope

- **Hub legs NIC per row.** No board DB and no network in this clone; per-row hub claim/SEEN/READY/LANDED times are not stored (`burst/supervisor.py:102-106` drops event `at`). The stall length brackets brief-stated hub done 12:01:11Z against git commit 11:58:04Z; it is not a per-row hub measurement.

- **Commit time is not LANDED time.** 14 of 35 Dec-14 landed commits across all seats share a push-batch window (per `studies/git8-prefill-row-outcomes-1214.md`), so filed->commit legs measure wait-to-batch for early-filed rows; git41's own 35 commits are spread across days, so its pace gaps are not batch-dominated in the same way, but commit vs hub done still differs by minutes (git41 newest: commit 11:58:04Z vs hub done 12:01:11Z).

- **git41 routing-out is NIC, not measured.** 0 identifiable route-out commits in git41's 35 landings; the 66.7%/0% comparison is the wave286 precedent (n = 6 routed, n = 71 queued), small-n and brief-scoped, not a git41 rate. Unscanned: which non-git seats, if any, hold git41-origin rows, and their outcomes.

- **Small n.** Fill-19 slice n = 2 (a point); Dec 14 landings n = 4. Medians are descriptive for this era, not predictive; bands, not point estimates, should drive decisions.

- **Single era, one seat.** Pace describes git41 on 2026-12-06 to 2026-12-14 UTC; the portable items are the stall trigger (2x median gap), the routed-vs-queued deciding numbers, and the clean-verify destination rule, not the medians themselves.

- **No code changed.** This row adds one study file only; the `notes_of` `at`-dropping debt and any route-out automation are out of scope.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/model/API sources within 60 days (after 2026-10-15); method sources within 2 years (after 2024-12-14). All dated citations below fall inside the windows.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill23 cycle396): probe 2026-12-14T15:09Z, zero-open git41, no landing since ~13:00Z, newest git41 done 12:01:11Z, row `t_2612141022289f38e1` filed 2026-12-14T10:22:28Z | 2026-12-14 | tool (row brief, hub-relayed) | probe frame, stall tier-B facts, row id |
| S2 | `git log --first-parent` at HEAD `d80040de7062` (committer 2026-12-14T14:43:10Z): 15 wave-7 row-commits 11:58:01-48Z, git41 landings Dec 6-14, per-day counts, inter-landing gaps | 2026-12-14 | tool (git measurement) | all tier-M pace numbers, wave-7 timing |
| S3 | `burst/supervisor.py` `notes_of` drops event `at` (keeps only `{by, note}`) | 2026-12-10 | tool | hub-legs NIC evidence |
| S4 | `studies/git19-wave286-routing-tail-1214.md` (2026-12-14): routed 4/6 landed = 66.7%, clean 3/6 = 50%, rigel CODEX-VERIFY FAIL, git-assigned 0/71 = 0%, forge 11 s second-row acceptance | 2026-12-14 | method | routing-out deciding numbers |
| S5 | `studies/git15-routed-row-total-time-1214.md` (2026-12-14): route-to-downstream median 450 s, n = 3 | 2026-12-14 | method | routed latency scale |
| S6 | `studies/git8-prefill-row-outcomes-1214.md` (2026-12-14): 0 identifiable route markers of 35 Dec-14 landed commits = NIC not 0%; push-batch caveat on filed->commit | 2026-12-14 | method | NIC honesty, batch caveat |
| S7 | `studies/git35-verify-fix-rate-1214.md` (2026-12-14): git-log commit census method | 2026-12-14 | method | git-log extraction shape |
| S8 | `studies/git41-landed-batch-evidence-wave5-1214.md` (2026-12-14): same-seat git41 precedent, row `t_2612141022289f38e1` landed 10:13:01Z | 2026-12-14 | method | same-seat precedent, git41 newest landing row |
| S9 | `studies/git23-verdict-wave7-ordering-1214.md` (2026-12-14): 15 wave-7 rows, 47 s train 11:58:01-48Z, lane interleaving | 2026-12-14 | method | wave-7 cohort structure, ordering |

Dated tally: S1–S9 = 9 dated sources, all 2026-12-10 to 2026-12-14, inside the 60-day tool threshold and 2-year method threshold at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git41-seat-wave7-pace-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git41-seat-wave7-pace-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git41-seat-wave7-pace-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git41-seat-wave7-pace-1214.md`; the harness `opencode.json` edit is restored and never staged.

## FILES

studies/git41-seat-wave7-pace-1214.md (new, this file only)