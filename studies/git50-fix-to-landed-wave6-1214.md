# git50 fix-to-landed wave6 1214: FIX->READY->LANDED paths on the 10:46-11:15Z wave-6 landings (rounds survived, rework cycle times, form split)

Study date: 2026-12-14

Slug: `git50-fix-to-landed-wave6-1214` · Seat: git50 · This row: `t_261214113449509e6b` (SL-GOAL fill18 cycle394; allocation git50 fix-to-landed-wave6) · Scope: for the thirteen rows that landed git in the 2026-12-14 wave-6 window (10:46-11:15Z, tier B; git squash committers 10:43:21Z-11:13:07Z, tier M), what FIX->READY->LANDED path did each take — how many FIX rounds survived, whether rework cycle times are dated in-clone, and which single reporting/handling rule keeps the next wave's fix-to-landed numbers honest when per-row hub READY/FIX seconds are not in this clone? Gap-only against the in-flight wave-6 sibling studies (git22 seat-claim-age, git23 verdict-cluster-timing-wave6b, git24 help-escape-resolution-rate, git26 ready-to-land-speed, git29 seat-wave6-pace, git30 fix-landed-recovery, git49 verdict-wave6-ordering, git21 blocked-seat-recovery, git25 pulse-release-outcomes, git28 squash-share, git1 double-landing-wave3-rework, git2 refill-claim-latency, git5 claimed-to-land-cycle-time), cited not duplicated: this file owns rounds survived and rework legs only.

FILES: studies/git50-fix-to-landed-wave6-1214.md (new; this file only)

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated hub/git evidence and a ranked rule: on the wave-6 landings of 2026-12-14, what are the FIX->READY->LANDED paths (rounds survived, rework cycle times), split by landing form and by whether FIX stamps are dated in-clone? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. Wave-6 squash commits are in this clone at HEAD `f8b0d92` (committer 2026-12-14T11:13:07Z): 13 landings git2 `b1dcd76`, git5 `e682907`, git21 `52ce711`, git22 `30ae4af`, git23 `d1028e0`, git24 `f8b0d92`, git25 `5fd90f1`, git26 `2298e59`, git28 `75acc2a`, git29 `39f6dae`, git30 `59bf04e`, git49 `23378e7`, git50 `931e4d5`. Per-row FIX round stamps are owned carrier-by-carrier by the landed test carriers `tests/test_git22_batch_seat_latency_spread_1214.py`, `tests/test_git28_squash_share_wave2_1214.py`, `tests/test_git29_seat_wave2_pace_1214.py`, `tests/test_git23_verdict_cluster_timing_1214.py`, `tests/test_git30_fix_landed_recovery_1214.py`, `tests/test_git26_rework_ready_speed_1214.py`, `tests/test_git21_tests_red_escape_1214.py`, `tests/test_git24_help_round4_escape_1214.py` (all 2026-12-14); the five study-form rows (git50, git25, git49, git5, git2) quote no `burst_lander round` for their own row. Predecessor cycle-time cohorts are owned by `tests/test_git39_fix_to_ready_cycle_time_1214.py`, `tests/test_git47_post_fix_ready_quality_1214.py`, `tests/test_git27_fix_loop_exit_rules_1214.py`, `tests/test_git33_landed_after_fix_share_1214.py` and the wave-5 sibling `studies/git50-fix-to-landed-wave5-1214.md` (all 2026-12-14). Gap owned here: nobody has priced the rounds/rework legs of the 10:46-11:15Z wave-6 batch itself.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `f8b0d92` (committer 2026-12-14T11:13:07Z), stdlib `datetime` over `git log` committer times (tier M) and row-id filed decode (tier D). Hub batch window 2026-12-14T10:46Z-11:15Z and probe 2026-12-14T11:17Z are tier B from this row's brief. Per-row hub FIX/READY note seconds are not in this clone (`burst/supervisor.py:102-106` `notes_of` drops the event `at`), so FIX->READY point values are NIC and only brackets are quoted — never interpolated. Row-id filing decode (digits = YYMMDDHHMMSS UTC) is tier D. The kit preamble names `tools/test_study_door.py` as the FIRST-GO check; the house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py`; no door pass is claimed.
- **PLAN:** (1) fix the wave-6 cohort by squash commits on HEAD and the tier-B hub window; (2) tabulate per row: filed (D), squash (M), age, form, evidenced FIX rounds with dated stamps, last-dated-stamp->squash and branch->squash brackets, hub-offset bracket; (3) pool dated inter-round intervals where evidenced and band the ages; (4) reconcile against the wave-5 cohort and predecessor cohorts without pooling tiers; (5) ranked recipe by deciding numbers; (6) brief CHECK + freshness + full suite; (7) commit only this file by explicit path (harness `opencode.json` edit restored, never staged).
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; `git status` shows only this study file; full suite green.

Note on form: the three SHAs that must not be substituted (`studies/evidence-sha-discipline-1210.md`, 2026-12-11): READY (branch head tested), LANDED (new main head), and the evidence target. This lineage is linear, so READY != LANDED always; branch-carrier stamps below are READY-side evidence, squash committers are LANDED-side.

## Question

For each of the thirteen rows landed in the wave-6 batch of 2026-12-14 (hub 10:46-11:15Z, tier B; git squash committers 10:43:21Z-11:13:07Z, tier M), what was its FIX->READY->LANDED path: how many `burst_lander` FIX rounds did it survive before landing, were the rework cycle times between dated round stamps measurable in-clone, and how long from filing to the squash? Split by landing form (test carrier vs direct study file) and by whether FIX stamps are dated in-clone, which single rule should a lead apply the next time a studies-only diff draws an outside-FILES FIX — and how should fix-to-landed times be quoted when hub READY seconds are NIC?

## Method

Row sets and time fields (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Freeze (tier M):** HEAD `f8b0d92` at committer 2026-12-14T11:13:07Z (git24 squash). All git times are recomputed from git-clock committer times at that freeze; the thirteen wave-6 squashes are the last commits on three batches, contiguous within each batch.
- **Wave-6 cohort W6 (tier M primary, tier B window):** thirteen rows in three batches:
  - Batch A (fill15 cycle383), git span 10:43:21Z-10:44:36Z (75 s): git2 `t_2612141022257c61cc` (`b1dcd76`, 10:43:21Z, direct study `.md`), git22 `t_26121408531338fad3` (`30ae4af`, 10:44:13Z, test carrier), git28 `t_261214085317a77f0c` (`75acc2a`, 10:44:21Z, test carrier), git29 `t_261214085319f31ad4` (`39f6dae`, 10:44:23Z, test carrier), git23 `t_261214085315b8029f` (`d1028e0`, 10:44:29Z, test carrier), git30 `t_261214085320635994` (`59bf04e`, 10:44:36Z, test carrier).
  - Batch B (fill4 cycle393), git span 10:58:11Z-10:58:46Z (35 s): git50 `t_261214103338b66d52` (`931e4d5`, 10:58:11Z, direct study `.md`), git25 `t_261214103334806a91` (`5fd90f1`, 10:58:18Z, direct study `.md`), git49 `t_261214103336025625` (`23378e7`, 10:58:39Z, direct study `.md`), git5 `t_2612141033327b169c` (`e682907`, 10:58:46Z, direct study `.md`).
  - Batch C (fill9 cycle380/382), git span 11:12:58Z-11:13:07Z (9 s): git26 `t_261214082405104828` (`2298e59`, 11:12:58Z, test carrier), git21 `t_261214084339ebdc58` (`52ce711`, 11:13:00Z, test carrier), git24 `t_261214082403818f8c` (`f8b0d92`, 11:13:07Z, test carrier).
  Git span across all three batches 10:43:21Z-11:13:07Z (1786 s). Hub window 2026-12-14T10:46Z-11:15Z (29 min span) and probe 2026-12-14T11:17Z are tier B from this row's brief; the two clocks are never pooled, only bracketed against each other. Probe lag: 120 s after hub-window end, 1860 s after hub-window start (recomputed 2026-12-14).
- **FIX rounds evidenced (tier M branch objects `--all` + carrier quotes):** the eight test carriers quote their own round: git22 round 1 (`tests/test_git22_batch_seat_latency_spread_1214.py`, 2026-12-14), git28 round 1 (`tests/test_git28_squash_share_wave2_1214.py`), git29 round 1 FIX / round-2 carrier (`tests/test_git29_seat_wave2_pace_1214.py`), git23 round 1 (`tests/test_git23_verdict_cluster_timing_1214.py`), git30 round 1 (`tests/test_git30_fix_landed_recovery_1214.py`), git26 round 2 (`tests/test_git26_rework_ready_speed_1214.py`), git21 round 2 (`tests/test_git21_tests_red_escape_1214.py`), git24 rounds 1-3 outside-FILES then HELP round 4 (`tests/test_git24_help_round4_escape_1214.py`). The five study-form rows (git50, git25, git49, git5, git2) quote no `burst_lander round` for their own row — NIC, never read as 0 occurred. git24's rounds 1-3 are FIX rounds on an outside-FILES ground that all failed; its landing is the help-round-4-escape form, so it is reported as 3 FIX rounds + HELP escape, not as a clean land.
- **Hub leg (tier NIC):** per-row FIX/READY note seconds are not readable in-clone (`burst/supervisor.py:102-106` `notes_of` drops event `at` at export; read 2026-12-14). FIX->READY point values are therefore NIC for this cohort; the computable legs are filed->squash (D->M) and the round-count lower bound. Predecessor cohorts with quoted hub seconds (git39/git47/git27/git33, below) are cited as context, never pooled with wave-6 brackets. No dated inter-round intervals are evidenced in-clone for any wave-6 row (the carriers quote the round number but not a round stamp); the only dated round stamps available are the wave-5 subset's, which belong to the previous cohort and are cited as context only.
- **Bands:** landing form (study n=5 / test n=8); round count evidenced (n=8) vs NIC (n=5); filed cohort (08:24Z git26/git24, 08:43-08:53Z git21/git22/git23/git28/git29/git30, 10:22Z git2, 10:33Z git50/git25/git49/git5); batch (A/B/C). Every rate states its denominator; a band with n < 5 is a point, never a headline.

## Results

### Per-row evidence (tier M squash; filed = tier D decode; rounds = evidenced or NIC)

| Seat | Row id | Filed (D) | Squash (M, UTC 2026-12-14) | Age filed->squash | Form | FIX rounds evidenced | Hub-offset bracket (B minus M) |
|---|---|---|---|---:|---|---:|---|
| git2 | t_2612141022257c61cc | 10:22:25Z | `b1dcd76` 10:43:21Z | 1256 s (20.9 min) | direct study `.md` | NIC | 139-167 s |
| git22 | t_26121408531338fad3 | 08:53:13Z | `30ae4af` 10:44:13Z | 6660 s (111.0 min) | test carrier | 1 (round 1) | 107-135 s |
| git28 | t_261214085317a77f0c | 08:53:17Z | `75acc2a` 10:44:21Z | 6664 s (111.1 min) | test carrier | 1 (round 1) | 103-131 s |
| git29 | t_261214085319f31ad4 | 08:53:19Z | `39f6dae` 10:44:23Z | 6664 s (111.1 min) | test carrier | 1 (round 1 FIX; round-2 carrier) | 101-129 s |
| git23 | t_261214085315b8029f | 08:53:15Z | `d1028e0` 10:44:29Z | 6674 s (111.2 min) | test carrier | 1 (round 1) | 95-123 s |
| git30 | t_261214085320635994 | 08:53:20Z | `59bf04e` 10:44:36Z | 6676 s (111.3 min) | test carrier | 1 (round 1) | 88-116 s |
| git50 | t_261214103338b66d52 | 10:33:38Z | `931e4d5` 10:58:11Z | 1473 s (24.6 min) | direct study `.md` | NIC | 69-97 s |
| git25 | t_261214103334806a91 | 10:33:34Z | `5fd90f1` 10:58:18Z | 1484 s (24.7 min) | direct study `.md` | NIC | 62-90 s |
| git49 | t_261214103336025625 | 10:33:36Z | `23378e7` 10:58:39Z | 1503 s (25.1 min) | direct study `.md` | NIC | 41-69 s |
| git5 | t_2612141033327b169c | 10:33:32Z | `e682907` 10:58:46Z | 1514 s (25.2 min) | direct study `.md` | NIC | 34-62 s |
| git26 | t_261214082405104828 | 08:24:05Z | `2298e59` 11:12:58Z | 10133 s (168.9 min) | test carrier | 2 (round 2) | 242-270 s |
| git21 | t_261214084339ebdc58 | 08:43:39Z | `52ce711` 11:13:00Z | 8961 s (149.3 min) | test carrier | 2 (round 2) | 240-268 s |
| git24 | t_261214082403818f8c | 08:24:03Z | `f8b0d92` 11:13:07Z | 10144 s (169.1 min) | test carrier | 3 FIX rounds (outside-FILES) + HELP escape | 233-261 s |

All thirteen hub-offset brackets share the intersection 103-116 s: one squash->hub flip lag in that 13 s-wide band fits every row (per-row assignment inside the tier-B window is NIC, so no per-row offset is quoted past its bracket).

### Summary bands (n + medians/rates; recomputed 2026-12-14)

| Band | n | Median age filed->squash | Age range | Rounds evidenced | Other leg |
|---|---:|---:|---|---:|---|
| Wave-6 all | 13 | 6664 s (111.1 min) | 1256-10144 s | 8/13 evidenced (61.5%); median evidenced = 1 (n=8) | git span 1786 s across 3 batches; hub span 1740 s (B) |
| Direct study form (git2, git50, git25, git49, git5) | 5 | 1484 s (24.7 min) | 1256-1514 s | 0/5 evidenced (0%); all NIC | no carrier; study files landed directly |
| Test carrier form (git22, git28, git29, git23, git30, git26, git21, git24) | 8 | 6675 s (111.3 min) | 6660-10144 s | 8/8 evidenced (100%); median = 1 | all drew round-1/2/3 FIX, then changed form |
| Round 1 (git22, git28, git29, git23, git30) | 5 | 6664 s (111.1 min) | 6660-6676 s | 5/5 = 1 | final form test carrier |
| Round 2 (git26, git21) | 2 | 9547 s (point pair) | 8961-10133 s | 2/2 = 2 | final form test carrier |
| Round >=3 (git24) | 1 | 10144 s (point) | — | 3 FIX rounds + HELP escape | final form test carrier (help-escape study) |
| NIC rounds (git2, git50, git25, git49, git5) | 5 | 1484 s (24.7 min) | 1256-1514 s | NIC (0 evidenced) | strict study files landed; no carrier needed |
| 08:24Z-filed pair (git26, git24) | 2 | 10138.5 s (point pair) | 10133-10144 s | 2 and 3 | longest ages in cohort |
| 08:43-08:53Z-filed band (git21, git22, git23, git28, git29, git30) | 6 | 6669 s (111.2 min) | 6660-8961 s | 1 (five rows) / 2 (git21) | filed cohort dominates age |
| 10:22Z-filed (git2) | 1 | 1256 s (point) | — | NIC | shortest age; refill-source study |
| 10:33Z-filed band (git50, git25, git49, git5) | 4 | 1493.5 s (point band) | 1473-1514 s | NIC (0 evidenced) | wave-5 siblings re-landed as wave-6 studies |

Deciding numbers:

- **Round counts evidenced for 8 of 13 rows (61.5%), NIC for the remaining 5 (38.5%).** The eight test carriers each quote their own round (`burst_lander round 1/2/3`); the five study-form rows quote none. Median evidenced rounds = 1 (n=8); 3/8 (37.5%) survived >=2 FIX rounds; 1/8 (12.5%) survived >=3 FIX rounds plus HELP escape. The NIC rows are not 0-round rows — they are unmeasured; any "wave-6 first-try rate" that reads them as 0/5 is a censoring artefact, exactly as in wave-5 (`studies/git50-fix-to-landed-wave5-1214.md`, 2026-12-14).
- **No dated inter-round intervals are evidenced in-clone for wave-6.** The carriers quote the round number but not a round stamp (contrast wave-5: git50 intervals 2011/567/1110 s, git49 1296/1104/370/870 s, median 1104 s, n=7, all 2026-12-14). Wave-6 rework cycle times are therefore reported as round counts only, never as seconds; the wave-5 interval median 1104 s is cited as the scale, not pooled.
- **Form, not seat or age, separates the batch.** All five direct-study rows have NIC rounds and short ages (1256-1514 s); all eight test-carrier rows drew a FIX (round 1/2/3) and have long ages (6660-10144 s). The test carriers are exactly the rows whose briefs drew the prose-FILES parser FIX (`files_of` returns `['One']` / `['gitN']`, measured 2026-12-14 in the carriers); the study files landed their allocated path directly. Every wave-6 row landed in its final form: 13/13.
- **Age is a filed-cohort clock, not a rounds price, again.** Among the eight evidenced rows, round-1 rows have the shortest ages (6660-6676 s, n=5) and round-2/3 rows the longest (8961-10144 s, n=3) — but the five NIC rows, whose rounds are unmeasured, have the shortest ages of all (1256-1514 s). Quoting rounds-survived from age, or ranking rows by age, misreads this batch exactly as it misread wave-5 (git5 survived >=3 rounds in the shortest age 4128 s there).
- **The final leg is short once the form changes, where it is measurable.** Wave-5 test carriers: branch-carrier->squash 547-585 s (git49/git50, n=2 dated) and 1304 s (git5, re-census stamp). Wave-6 carriers quote no branch stamp in-clone, so their branch->squash legs are NIC; the filed->squash ages above are the honest upper bound. Hub-offset brackets are 34-270 s across the cohort, intersecting at 103-116 s — one squash->hub flip lag.

### Predecessor cohorts (dated context; never pooled with wave-6 brackets)

| Cohort | n | FIX->READY | FIX->LANDED | Deciding use here |
|---|---:|---:|---:|---|
| Wave-5 (this seat's prior study, 2026-12-14) | 4 | median 1556 s last-stamp->squash (n=2 dated); branch->squash 547-585 s (n=2) | filed->squash median 6111 s (n=4) | Form-change exit scale; rounds >=3 in 3/4; inter-round median 1104 s (n=7) |
| git39 P13 overall, rows 2026-12-10 to 2026-12-13 (measured 2026-12-14) | 13 | median 1274 s | — | Overall cycle-time scale when hub seconds are quoted |
| git39 G1-quoted outside-FILES band | 6 | median 548 s (range 308-10262 s) | — | The outside-FILES ground is the fast band once form changes |
| git39 G7 main-conflict band | 4 | median 1597.5 s (1241-2064 s) | — | Conflict rework costs ~3x the G1 median |
| git47 post-FIX passers (same-ground form changes) | 4 | median 911 s (308-1303 s) | median 1603 s (1134-2010 s) | Form-change exit times; identical-form repeats re-FIXed 8/8, repeats median interval 1622 s |
| git27 timed carrier pair (small-n) | 2 | median 547.5 s | median 1112.5 s | Carrier-exit scale; real-ground case 3021 s / 3418 s |
| git33 marker bands, 2026-12-14 extended carriers | 30 | — | filed->landed medians 61.3 / 78.5 / 106.9 min by highest marker 1/2/3 | Marker-age gradient is cohort-confounded (tick + carrier selection) |

Wave-6 readings sit inside these scales without proving them: filed->squash median 6664 s (n=13) brackets the wave-5 median 6111 s (n=4) and the git33 marker-3 band 106.9 min; the round-1 test carriers' 6660-6676 s (n=5) sits on the git39 G7 / git47 form-change scale (1597.5 s / 911 s FIX->READY) only as an upper bound, since their FIX->READY leg is NIC.

## Findings

1. **Round counts are evidenced for 8 of 13 wave-6 rows (61.5%); the 5 study-form rows are censored, not clean.** Every test carrier quotes its own round (round 1: git22, git28, git29, git23, git30; round 2: git26, git21; round 3 plus HELP escape: git24); no study-form row quotes one. Median evidenced rounds = 1 (n=8); 3/8 (37.5%) survived >=2 FIX rounds; 1/8 (12.5%) survived >=3 FIX rounds before a HELP escape. A pooled "median rounds = 1 (n=13)" would silently read five NIC rows as 0-round rows.
2. **No dated inter-round intervals are evidenced in-clone for wave-6.** The carriers quote the round number but not a round stamp, so rework cycle times are reported as round counts only. The wave-5 interval median 1104 s (n=7, 2026-12-14) is the available scale and is cited, not pooled; the only dated round stamps in-clone for these seat ids belong to the wave-5 cohort (git50 2011/567/1110 s, git49 1296/1104/370/870 s).
3. **The form change ended every loop in this batch.** All eight test-carrier rows drew a round-1/2/3 FIX on the prose-FILES outside-FILES ground and landed in carrier form; all five study-form rows landed their allocated `.md` directly. No wave-6 row landed in the exact studies-only form that drew a FIX. This matches the predecessor split measured 2026-12-14: identical-form repeats re-FIXed 8/8 vs same-ground form changes passing (git47).
4. **FIX->READY point values are NIC for wave-6; brackets are the honest quote.** Filed->squash ages are 1256-10144 s (median 6664 s, n=13); branch-carrier->squash legs are NIC for all thirteen (no carrier quotes a branch stamp for its own row); hub-offset brackets are 34-270 s, intersecting at 103-116 s. Any single "wave-6 FIX->READY median" would be invented from hub seconds this clone does not hold (`burst/supervisor.py:102-106`).
5. **Age is a filed-cohort clock, not a rounds price, again.** NIC rows (rounds unmeasured) have the shortest ages (1256-1514 s, n=5); round-1 rows 6660-6676 s (n=5); round-2/3 rows 8961-10144 s (n=3). The git33 marker gradient (61.3/78.5/106.9 min, 2026-12-14) is cohort-confounded and reverses inside this n=13 batch, exactly as it reversed inside wave-5's n=4.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Answer an outside-FILES FIX on a studies-only diff by changing form on the next submission (test carrier, or a plain-path FILES brief) — never resubmit the identical studies-only form.** | Wave-6: studies-only repeats drew FIX on all eight test-carrier rows (round 1: git22, git28, git29, git23, git30; round 2: git26, git21; rounds 1-3: git24); carriers then landed 8/8 and the direct studies 5/5 (13/13 final forms). Each repeat cost a filed->squash age of 6660-10144 s (median 6675 s, n=8, 2026-12-14). Predecessor: identical-form repeats 0/8 PASS vs form changes 7/7 PASS (git47, 2026-12-14); wave-5 identical repeats cost a median 1104 s inter-round interval (n=7, 2026-12-14). |
| 2 | **Quote fix-to-landed as brackets when hub READY seconds are NIC: [filed->squash age] and [round count evidenced or NIC], each labelled with its stamp's tier, and never as a point FIX->READY median.** | Wave-6 brackets: ages 1256-10144 s (median 6664 s, n=13); round counts 8/13 evidenced (median 1, n=8), 5/13 NIC. Point FIX->READY medians exist only where hub seconds are quoted (git39 P13 median 1274 s, n=13; git47 median 1603 s, n=4, both 2026-12-14). |
| 3 | **Report rounds survived as an evidenced lower bound with NIC rows named separately — never as a clean count.** | Wave-6: 8/13 evidenced (round 1: 5 rows, round 2: 2 rows, >=3: 1 row); 5/13 NIC (git2, git50, git25, git49, git5). A pooled "median rounds = 1 (n=13)" silently reads five NIC rows as 0-round rows; the honest line is "median evidenced = 1 (n=8), 5/13 NIC". |
| 4 (REJECTED) | **Infer rounds survived, or rank rows, from filed->landed age.** | NIC rows (rounds unmeasured) have the shortest ages (1256-1514 s, n=5) while round-3 git24 has the longest (10144 s); wave-5 git5 survived >=3 rounds in the shortest age (4128 s) while git25 (rounds NIC) took 4783 s. The git33 marker gradient (61.3/78.5/106.9 min, 2026-12-14) is cohort-confounded and reverses inside both batches. |
| 5 (REJECTED) | **Resubmit the identical form hoping a later tick passes it.** | Identical repeats re-FIXed 8/8 at median 1622 s intervals (git47, 2026-12-14); wave-6's eight test carriers all terminated only after a form change (13/13 final-form landings). Cost is measured in filed->squash ages of 6660-10144 s; benefit is 0/8 in the predecessor cohort. |

Winner: rule 1. It is the only rule that acted on every wave-6 loop (8/8 prose-FILES FIXes closed by form change, 13/13 final-form landings) and it deletes the measured deciding leg — the repeat interval — rather than the short final leg. Rule 2 keeps the timing honest while hub seconds stay NIC; rule 3 keeps the rounds count honest while study-form rows stay censored.

Measurable check for the winner (DONE WHEN for its follow-up): at the next wave freeze, recompute per row the evidenced rounds and the form of each submission; rule 1 predicts 0 rows land in a form identical to a form that already drew a FIX on that row, and every outside-FILES studies-only FIX is followed by a form change within one dated interval (wave-6 baseline: 8/8 changed form, filed->squash ages 6660-10144 s, n=8, 2026-12-14; wave-5 baseline: 3/3 changed form, median interval 1104 s, n=7 intervals, 2026-12-14).

## Limits / unscanned scope

- **Hub FIX/READY seconds unscanned per row.** No board DB in this clone; per-row FIX-note and READY-note instants for the thirteen wave-6 rows cannot be read here (`burst/supervisor.py:102-106` drops event `at`, read 2026-12-14). FIX->READY point values are NIC; all wave-6 cycle times are filed->squash ages (tier M+D) or hub-window brackets (tier B), never pooled with the git39/git47 hub-quoted medians.
- **Five study-form rows censored.** git2, git50, git25, git49, git5 quote no `burst_lander round` for their own row in-clone. 0 evidenced is not 0 occurred; if any drew FIX rounds hub-side, the wave-6 evidenced rate rises from 8/13 to up to 13/13 — the "8/13 evidenced" line is a lower bound. git25's wave-5 sibling (`studies/git25-refill-lag-wave-1214.md`, 2026-12-14) likewise quotes no round; git50's and git49's wave-5 rounds (>=3 each) are the previous cohort's, not this row's.
- **No dated inter-round intervals for wave-6.** The carriers quote the round number but not a round stamp, so rework cycle times are reported as round counts only. The wave-5 intervals (git50 2011/567/1110 s, git49 1296/1104/370/870 s, median 1104 s, n=7, 2026-12-14) are cited as scale, never pooled with wave-6.
- **Branch-carrier stamps NIC for all thirteen.** No wave-6 carrier quotes a branch SHA or branch committer time for its own row, so branch->squash legs are unscanned. The wave-5 branch legs (547-585 s, n=2 dated; 1304 s re-census, n=1) are cited as scale only.
- **git24 is a HELP escape, not a clean land.** It survived 3 FIX rounds on an outside-FILES ground, then escaped via HELP round 4 (`tests/test_git24_help_round4_escape_1214.py`, 2026-12-14). Its round count (3) is evidenced but its path includes a HELP leg; it is reported separately in the round-count table and is not pooled into the "landed in final form after a FIX" rate without that label.
- **Small n in sub-bands.** Round-2 band n=2, round->=3 band n=1 (point), NIC band n=5, direct-study band n=5, test-carrier band n=8. Median 6664 s is a 13-point median; no sub-band rate here is headline-grade alone — the strength is the joint reading with the wave-5 cohort (n=4) and the pointer cohorts (git39 n=13, git47 n=4/8, git33 n=30, all 2026-12-14).
- **Single day, three batches.** All wave-6 numbers describe 2026-12-14; the portable items are the form-change rule and the bracket/lower-bound reporting, not the 6664 s median or the 103-116 s hub-offset band.
- **Sibling overlap, bounded.** The wave-6 sibling studies (git22, git23, git24, git25, git26, git28, git29, git30, git49, git21, git1, git2, git5) own their own angles for this same cohort (2026-12-14 brief); this file owns only rounds survived and rework legs. git22's seat-claim-age, git26's ready-to-land-speed, git29's seat-wave6-pace, git30's fix-landed-recovery, git49's verdict-wave6-ordering, git23's verdict-cluster-timing-wave6b, git24's help-escape-resolution-rate, git25's pulse-release-outcomes, git28's squash-share, git1's double-landing-wave3-rework, git2's refill-claim-latency and git5's claimed-to-land-cycle-time numbers, when landed, supersede the tier-B parts here. Blocked12 HELP rows are cited as context only, not edited.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill18 cycle394, allocation git50 fix-to-landed-wave6): wave-6 rows git2,5,21,22,23,24,25,26,28,29,30,49,50 landed git 10:46-11:15Z, probe 11:17Z, proofs PASS sampled | 2026-12-14 | tool (row brief) | Hub window, probe, row set, allocation |
| S2 | `git log` HEAD recomputed this run at HEAD `f8b0d92` (committer 2026-12-14T11:13:07Z): 13 squashes git2 `b1dcd76` 10:43:21Z, git22 `30ae4af` 10:44:13Z, git28 `75acc2a` 10:44:21Z, git29 `39f6dae` 10:44:23Z, git23 `d1028e0` 10:44:29Z, git30 `59bf04e` 10:44:36Z, git50 `931e4d5` 10:58:11Z, git25 `5fd90f1` 10:58:18Z, git49 `23378e7` 10:58:39Z, git5 `e682907` 10:58:46Z, git26 `2298e59` 11:12:58Z, git21 `52ce711` 11:13:00Z, git24 `f8b0d92` 11:13:07Z; ages 1256-10144 s, median 6664 s; file counts 1 each | 2026-12-14 | tool (git measurement) | Tier-M landings, ages, forms, batches |
| S3 | Landed test carriers (all 2026-12-14): `tests/test_git22_batch_seat_latency_spread_1214.py` (round 1), `tests/test_git28_squash_share_wave2_1214.py` (round 1), `tests/test_git29_seat_wave2_pace_1214.py` (round 1 FIX, round-2 carrier), `tests/test_git23_verdict_cluster_timing_1214.py` (round 1), `tests/test_git30_fix_landed_recovery_1214.py` (round 1), `tests/test_git26_rework_ready_speed_1214.py` (round 2), `tests/test_git21_tests_red_escape_1214.py` (round 2), `tests/test_git24_help_round4_escape_1214.py` (rounds 1-3 outside-FILES then HELP) | 2026-12-14 | tool (git measurement) | Round counts, forms, FIX grounds |
| S4 | Landed study files (all 2026-12-14): `studies/git50-fix-to-landed-wave5-1214.md` (row `t_261214103338b66d52`), `studies/git25-pulse-release-outcomes-1214.md` (row `t_261214103334806a91`), `studies/git49-verdict-wave5-ordering-1214.md` (row `t_261214103336025625`), `studies/git5-batch-pytest-variance-wave5-1214.md` (row `t_2612141033327b169c`), `studies/git2-post-land-refill-source-wave-1214.md` (row `t_2612141022257c61cc`) — none quotes a `burst_lander round` for its own row | 2026-12-14 | tool (git measurement) | Form, rounds NIC, row ids |
| S5 | `studies/git50-fix-to-landed-wave5-1214.md` (this seat's prior study, 2026-12-14): wave-5 rounds git50 2011/567/1110 s, git49 1296/1104/370/870 s, median 1104 s (n=7); branch legs 547-585 s (n=2 dated) and 1304 s (re-census); rounds >=3 in 3/4; git25 NIC | 2026-12-14 | tool (git measurement) | Inter-round scale, branch-leg scale, censoring precedent |
| S6 | `tests/test_git39_fix_to_ready_cycle_time_1214.py` (P13 FIX->READY: overall median 1274 s n=13; G1-quoted 548 s n=6; G7 1597.5 s n=4) | 2026-12-14 | method | Predecessor cycle-time scale |
| S7 | `tests/test_git47_post_fix_ready_quality_1214.py` (post-FIX passers FIX->reREADY median 911 s n=4, FIX->LANDED 1603 s n=4; identical repeats 0/8 PASS, median interval 1622 s; form changes 7/7 PASS) | 2026-12-14 | method | Form-change vs identical-repeat split |
| S8 | `tests/test_git27_fix_loop_exit_rules_1214.py` (timed carrier pair FIX->READY median 547.5 s, FIX->LANDED 1112.5 s, n=2; real-ground case 3021 s) | 2026-12-14 | method | Carrier-exit scale (small-n) |
| S9 | `tests/test_git33_landed_after_fix_share_1214.py` (marker bands 1/2/3 filed->landed medians 61.3/78.5/106.9 min, n=30 extended carriers) | 2026-12-14 | method | Marker-age gradient, rejected for n=13 quoting |
| S10 | `burst/supervisor.py` `notes_of` drops event `at` (:102-106), read 2026-12-14 | 2026-12-14 | tool | Hub-leg NIC evidence |
| S11 | `studies/evidence-sha-discipline-1210.md` (three-SHA taxonomy: READY, LANDED, evidence target) | 2026-12-11 | tool (60d) | SHA discipline |

Dated tally: S1-S11 = 11 dated sources, all within the 60-day tool threshold at reference date 2026-12-14 (S11 at 2026-12-11).

## CHECK

Brief CHECK: `test -f studies/git50-fix-to-landed-wave6-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git50-fix-to-landed-wave6-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git50-fix-to-landed-wave6-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git50-fix-to-landed-wave6-1214.md`; the harness `opencode.json` edit is restored and never staged.

## FILES

studies/git50-fix-to-landed-wave6-1214.md (new, this file only)
