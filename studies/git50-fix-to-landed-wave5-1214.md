# git50 fix-to-landed wave5 1214: FIX->READY->LANDED paths on the 10:30Z wave-5 landings (rounds survived, rework cycle times)

Study date: 2026-12-14

Slug: `git50-fix-to-landed-wave5-1214` · Seat: git50 · This row: `t_261214103338b66d52` (SL-GOAL fill4 cycle393; allocation git50 fix-to-landed-wave5) · Scope: for the four rows landed in the 2026-12-14 wave-5 batch (hub 10:30:38-10:31:06Z, tier B; probes PASS sampled), what FIX->READY->LANDED path did each row take — how many FIX rounds survived, what were the rework cycle times between dated round stamps — and which single reporting/handling rule keeps the next wave's fix-to-landed numbers honest when per-row hub READY/FIX seconds are not in this clone? Gap-only against the in-flight git41 landed-batch-evidence-wave5 study (cited, not duplicated: this file owns rounds and rework legs only, git41 owns the batch evidence signature).

FILES: studies/git50-fix-to-landed-wave5-1214.md (new; this file only)

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated hub/git evidence and a ranked rule: on the wave-5 landings of 2026-12-14, what are the FIX->READY->LANDED paths (rounds survived, rework cycle times), split by landing form and by whether FIX stamps are dated in-clone? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. Wave-5 squash commits are in this clone at HEAD `16a877b` (committer 2026-12-14T10:28:26Z): git50 `0553e03`, git49 `411c219`, git25 `835694e`, git5 `16a877b`. Per-row FIX round stamps are owned carrier-by-carrier by `tests/test_git50_double_landing_survival_1214.py` (2026-12-14), `tests/test_git49_seat_claim_rhythm_wave2_1214.py` (2026-12-14) and `tests/test_git5_landed_batch_pytest_counts_1214.py` (2026-12-14); git25's landed study `studies/git25-refill-lag-wave-1214.md` (2026-12-14) quotes no `burst_lander round` for its own row. Predecessor cycle-time cohorts are owned by `tests/test_git39_fix_to_ready_cycle_time_1214.py`, `tests/test_git47_post_fix_ready_quality_1214.py`, `tests/test_git27_fix_loop_exit_rules_1214.py` and `tests/test_git33_landed_after_fix_share_1214.py` (all 2026-12-14). Gap owned here: nobody has priced the rounds/rework legs of the 10:30Z batch itself.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `16a877b` (committer 2026-12-14T10:28:26Z), stdlib `datetime` over `git log` committer times (tier M) and branch-carrier stamps quoted in the carrier files above (tier M branch objects in `--all`). Hub batch window 2026-12-14T10:30:38Z-10:31:06Z and probe 2026-12-14T10:33:02Z are tier B from this row's brief (proofs PASS sampled). Per-row hub FIX/READY note seconds are not in this clone (`burst/supervisor.py:102-106` `notes_of` drops the event `at`), so FIX->READY point values are NIC and only brackets are quoted — never interpolated. Row-id filing decode (digits = YYMMDDHHMMSS UTC) is tier D.
- **PLAN:** (1) fix the wave-5 cohort by squash commits on HEAD and the tier-B hub window; (2) tabulate per row: filed (D), squash (M), age, form, evidenced FIX rounds with dated stamps, last-dated-stamp->squash and branch->squash brackets, hub-offset bracket; (3) pool dated inter-round intervals and band the ages; (4) reconcile against the git39/git47/git27/git33 predecessor cohorts without pooling tiers; (5) ranked recipe by deciding numbers; (6) brief CHECK + freshness + full suite via checker; (7) commit only this file by explicit path (harness `opencode.json` edit restored, never staged).
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; `git status` shows only this study file; full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; the house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py`; no door pass is claimed.

## Question

For each of the four rows landed in the wave-5 batch of 2026-12-14 (hub 10:30:38-10:31:06Z, tier B; git squash committers 10:28:13Z-10:28:26Z, tier M), what was its FIX->READY->LANDED path: how many `burst_lander` FIX rounds did it survive before landing, how long were the rework cycles between dated round stamps, and how long from the last dated FIX-related stamp to the squash? Split by landing form (test carrier vs direct study file) and by whether FIX stamps are dated in-clone, which single rule should a lead apply the next time a studies-only diff draws an outside-FILES FIX — and how should fix-to-landed times be quoted when hub READY seconds are NIC?

Three SHAs must not be substituted (`studies/evidence-sha-discipline-1210.md`, 2026-12-11): READY (branch head tested), LANDED (new main head), and the evidence target. This lineage is linear, so READY != LANDED always; branch-carrier stamps below are READY-side evidence, squash committers are LANDED-side.

## Method

Row sets and time fields (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Freeze (tier M):** HEAD `16a877b` at committer 2026-12-14T10:28:26Z (git5 squash). All git times are recomputed from git-clock committer times at that freeze; the four wave-5 squashes are the last four HEAD commits, contiguous.
- **Wave-5 cohort W5 (tier M primary, tier B window):** git50 `t_261214082414343cf8` (`0553e03`, 2026-12-14T10:28:13Z, test carrier, 1 file), git49 `t_26121408241218392c` (`411c219`, 2026-12-14T10:28:17Z, test carrier, 1 file), git25 `t_261214090839afe956` (`835694e`, 2026-12-14T10:28:22Z, direct study `.md`, 1 file), git5 `t_2612140919383f1d37` (`16a877b`, 2026-12-14T10:28:26Z, test carrier, 1 file). Git span 13 s. Hub window 2026-12-14T10:30:38Z-10:31:06Z (28 s span, proofs PASS sampled) and probe 2026-12-14T10:33:02Z are tier B from this row's brief; the two clocks are never pooled, only bracketed against each other. Probe lag: 116 s after hub-window end, 144 s after hub-window start (recomputed 2026-12-14).
- **FIX rounds evidenced (tier M branch objects `--all` + carrier quotes):** git50 rounds 1-3 stamps 2026-12-14T09:17:00Z (`a894e9d` studies-only, outside-FIX), 2026-12-14T09:50:31Z (runner round 2, exit 128), 2026-12-14T09:59:58Z (`360c152` leftover swept into round-3 submission), branch carrier `bd98740` 2026-12-14T10:18:28Z; git49 stamps 2026-12-14T09:18:30Z (`3078d08d` study-only), 2026-12-14T09:40:06Z (`ababdaf6` study-only, round-2 FIX quoted), 2026-12-14T09:58:30Z (`ab3c4b1`), 2026-12-14T10:04:40Z (runner round 3, 1 failed / 5430 passed, exit 128), branch carrier `020bd88` 2026-12-14T10:19:10Z; git5 rounds 1-3 studies-only drew `[burst_lander round 3]` FIX (round stamps NIC), branch `3ededb5` 2026-12-14T10:06:42Z; git25: 0 FIX rounds evidenced in-clone (its study file quotes no `burst_lander round` for its own row) — NIC, never read as 0 occurred.
- **Hub leg (tier NIC):** per-row FIX/READY note seconds are not readable in-clone (`burst/supervisor.py:102-106` `notes_of` drops event `at` at export; read 2026-12-14). FIX->READY point values are therefore NIC for this cohort; the computable legs are filed->squash (D->M), dated-stamp->squash brackets (M), and branch-carrier->squash (M). Predecessor cohorts with quoted hub seconds (git39/git47/git27, below) are cited as context, never pooled with wave-5 brackets.
- **Bands:** landing form (carrier n=3 / direct study n=1); rounds evidenced (>=3 evidenced n=3 / NIC n=1); FIX stamps dated (n=2 fully dated rows git50/git49 / git5 round stamps NIC / git25 NIC); age bands by filed cohort (08:24Z pair git50/git49, 09:08Z git25, 09:19Z git5). Every rate states its denominator; a band with n < 5 is a point, never a headline.

## Results

### Per-row evidence (tier M squash; filed = tier D decode)

| Seat | Row | Filed (D) | Squash (M, UTC 2026-12-14) | Age filed->squash | Form | FIX rounds evidenced | Last dated FIX-related stamp -> squash | Branch carrier -> squash | Hub-offset bracket (B minus M) |
|---|---|---|---|---|---|---|---:|---:|---|
| git50 | t_261214082414343cf8 | 08:24:14Z | `0553e03` 10:28:13Z | 7439 s (124.0 min) | carrier `.py` (608 lines) | >=3 survived (r1 outside-FIX 09:17:00Z; r2 runner 09:50:31Z; r3 leftover 09:59:58Z) | 1695 s (from 09:59:58Z) | 585 s (`bd98740` 10:18:28Z) | 145-173 s |
| git49 | t_26121408241218392c | 08:24:12Z | `411c219` 10:28:17Z | 7445 s (124.1 min) | carrier `.py` (488 lines) | >=3 survived (study-only 09:18:30Z + 09:40:06Z drew FIX; r3 runner 10:04:40Z) | 1417 s (from 10:04:40Z) | 547 s (`020bd88` 10:19:10Z) | 141-169 s |
| git25 | t_261214090839afe956 | 09:08:39Z | `835694e` 10:28:22Z | 4783 s (79.7 min) | direct study `.md` (263 lines) | NIC (0 evidenced in-clone) | NIC | NIC | 136-164 s |
| git5 | t_2612140919383f1d37 | 09:19:38Z | `16a877b` 10:28:26Z | 4128 s (68.8 min) | carrier `.py` (535 lines) | >=3 survived (rounds 1-3 studies-only, round-3 FIX; stamps NIC) | NIC (round stamps NIC) | 1304 s (`3ededb5` 10:06:42Z) | 132-160 s |

All four hub-offset brackets share the intersection 145-160 s: one squash->hub flip lag in that 15 s-wide band fits every row (per-row assignment inside the tier-B window is NIC, so no per-row offset is quoted past its bracket).

### Summary bands (n + medians/rates; recomputed 2026-12-14)

| Band | n | Median age filed->squash | Age range | Rounds evidenced | Other leg |
|---|---:|---:|---|---:|---|
| Wave-5 all | 4 | 6111 s (101.9 min) | 4128-7445 s | >=3 in 3/4 rows (75%); median evidenced rounds = 3 (n=3 evidenced) | git span 13 s; hub span 28 s (B) |
| Carrier form (git50, git49, git5) | 3 | 7439 s (124.0 min) | 4128-7445 s | >=3 in 3/3 | branch->squash median 585 s (547-1304 s) |
| Direct study (git25) | 1 | 4783 s (point) | — | NIC (0 evidenced) | strict `.md` landed; no carrier needed |
| 08:24Z-filed pair (git50, git49) | 2 | 7442 s (point pair) | 7439-7445 s | both >=3, both fully dated | inter-round median below |
| Dated inter-round intervals (git50 + git49 consecutive dated round stamps) | 7 intervals | **1104 s** | 370-2011 s (mean 1046.9 s) | git50: 2011, 567, 1110 s; git49: 1296, 1104, 370, 870 s | first-stamp->squash: git50 4273 s, git49 4187 s |
| Last dated FIX stamp -> squash (git50, git49) | 2 | 1556 s (point pair) | 1417-1695 s | — | FIX->READY point value NIC for both |

Deciding numbers:

- **Rounds survived: at least 3 for 3 of 4 rows (75%).** git50 survived three dated FIX rounds (outside-FILES r1 09:17:00Z, runner r2 09:50:31Z, leftover r3 09:59:58Z) and landed on its round-4 carrier (`bd98740` 10:18:28Z -> squash 10:28:13Z). git49 survived >=3 (two studies-only commits 09:18:30Z/09:40:06Z drew FIX, runner r3 10:04:40Z) and landed on its round-4 carrier. git5 survived rounds 1-3 studies-only (round-3 FIX quoted in its carrier) and landed on round 4. git25's rounds are NIC in-clone — 0 evidenced is a censoring statement, not a clean first-try claim.
- **Rework cycle time is the inter-round interval, median 1104 s (n=7 dated intervals, 370-2011 s).** No dated interval in either fully-dated row is under 370 s; the two longest (2011 s git50 r1->r2, 1296 s git49 study-only pair) are the repeats of the identical studies-only form before the form change. First-stamp->squash totals 4273 s (git50) and 4187 s (git49) — most of each row's total age is rework rounds, not first submission.
- **The last leg is short once the form changes.** Branch-carrier->squash: 547 s (git49), 585 s (git50), 1304 s (git5; its branch stamp is a re-census, not a round-4 carrier quote, so the point is labelled). Median 585 s (n=3). The squash itself follows the final carrier by minutes; the hours sit in the FIX rounds before it.
- **Age does not price rounds in this batch.** git5 (>=3 rounds evidenced) has the shortest age, 4128 s — below git25's 4783 s (rounds NIC). The 08:24Z pair's ~7440 s ages are the longest. With n=4 and git25 censored, rounds-survived and age are not separable here; the predecessor marker-age gradient (git33 below) is a cohort effect, not a per-row rule.
- **Form, not seat or age, separates the batch.** The three carrier rows are exactly the rows whose briefs drew the prose-FILES parser FIX (`files_of` returns `['One']` / `['git50']`, measured 2026-12-14 in the carriers); git25 landed its allocated `.md` directly. Every wave-5 row landed in its final form: 4/4.

### Predecessor cohorts (dated context; never pooled with wave-5 brackets)

| Cohort | n | FIX->READY | FIX->LANDED | Deciding use here |
|---|---:|---:|---:|---|
| git39 P13 overall, rows 2026-12-10 to 2026-12-13 (measured 2026-12-14) | 13 | median 1274 s | — | Overall cycle-time scale when hub seconds are quoted |
| git39 G1-quoted outside-FILES band | 6 | median 548 s (range 308-10262 s) | — | The outside-FILES ground is the fast band once form changes |
| git39 G7 main-conflict band | 4 | median 1597.5 s (1241-2064 s) | — | Conflict rework costs ~3x the G1 median |
| git47 post-FIX passers (same-ground form changes) | 4 | median 911 s (308-1303 s) | median 1603 s (1134-2010 s) | Form-change exit times; identical-form repeats re-FIXed 8/8, repeats median interval 1622 s |
| git27 timed carrier pair (small-n) | 2 | median 547.5 s | median 1112.5 s | Carrier-exit scale; real-ground case 3021 s / 3418 s |
| git33 marker bands, 2026-12-14 extended carriers | 30 | — | filed->landed medians 61.3 / 78.5 / 106.9 min by highest marker 1/2/3 | Marker-age gradient is cohort-confounded (tick + carrier selection) |

Wave-5 readings sit inside these scales without proving them: last-dated-stamp->squash point pair 1417-1695 s (n=2) brackets the git47 FIX->LANDED median 1603 s; branch->squash median 585 s (n=3) sits on the git39 G1 / git27 carrier scale (548 s / 547.5 s); inter-round median 1104 s (n=7) sits below the git47 identical-repeat interval median 1622 s — every wave-5 inter-round interval followed a form or content change (carrier, freeze, leftover removal), none was an identical-form resubmit.

## Findings

1. **At least 3 FIX rounds survived for 3 of 4 wave-5 rows (75%); the fourth is censored, not clean.** git50, git49 and git5 each landed on round 4 after >=3 FIX rounds (median evidenced rounds = 3, n=3 evidenced). git25 (direct study) quotes no round in-clone: its rounds are NIC, and any "wave-5 first-try rate" quoting it as 0/4 or 1/4 is a censoring artefact.
2. **Rework time concentrates in the repeated studies-only rounds.** Dated inter-round intervals pool to median 1104 s (n=7, 370-2011 s); first-stamp->squash totals are 4273 s (git50) and 4187 s (git49), i.e. 55-57% of each row's total filed->squash age. The final form-change leg (branch carrier -> squash) is 547-585 s on the two fully-dated rows.
3. **The form change ended every loop in this batch.** All three rows that drew the prose-FILES outside-FILES FIX landed as one-file test carriers (3/3); git25 landed its allocated study file directly (1/1). No row in wave-5 landed in the exact studies-only form that drew the FIX. This matches the predecessor split measured 2026-12-14: identical-form repeats re-FIXed 8/8 vs same-ground form changes passing (git47).
4. **FIX->READY point values are NIC for wave-5; brackets are the honest quote.** Last dated FIX-related stamp -> squash is 1695 s (git50) and 1417 s (git49); branch carrier -> squash is 585 s / 547 s. Any single "wave-5 FIX->READY median" would be invented from hub seconds this clone does not hold (`burst/supervisor.py:102-106`).
5. **Age is a filed-cohort clock, not a rounds price.** Median age 6111 s (n=4) splits as 7439/7445 s (08:24Z pair), 4783 s (git25), 4128 s (git5 >=3 rounds but shortest age). Quoting rounds-survived from age, or ranking rows by age, misreads this batch.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Answer an outside-FILES FIX on a studies-only diff by changing form on the next submission (test carrier, or a plain-path FILES brief) — never resubmit the identical studies-only form.** | Wave-5: studies-only repeats drew FIX on git50 (r1 09:17:00Z), git49 (09:18:30Z + 09:40:06Z) and git5 (rounds 1-3); carriers then landed 3/3 and the direct study 1/1 (4/4 final forms). Each repeat cost a median 1104 s inter-round interval (n=7, 2026-12-14). Predecessor: identical-form repeats 0/8 PASS vs form changes 7/7 PASS (git47, 2026-12-14). |
| 2 | **Quote fix-to-landed as brackets when hub READY seconds are NIC: [last dated FIX stamp -> squash] and [branch carrier -> squash], each labelled with its stamp's tier.** | Wave-5 brackets: git50 1695 s / 585 s; git49 1417 s / 547 s; git5 branch leg 1304 s. Point FIX->READY medians exist only where hub seconds are quoted (git39 P13 median 1274 s, n=13, 2026-12-14). |
| 3 | **Report rounds survived as an evidenced lower bound with NIC rows named separately — never as a clean count.** | Wave-5: >=3 in 3/4 rows (75%), median evidenced = 3 (n=3); git25 NIC (0 evidenced in-clone, direct study landed `835694e` 2026-12-14T10:28:22Z). A pooled "median rounds = 3 (n=4)" silently reads git25's NIC as 0. |
| 4 (REJECTED) | **Infer rounds survived, or rank rows, from filed->landed age.** | git5 survived >=3 rounds in the shortest age (4128 s) while git25 (rounds NIC) took 4783 s; the 08:24Z pair took ~7440 s each. The git33 marker gradient (61.3/78.5/106.9 min, 2026-12-14) is cohort-confounded and reverses inside this n=4 batch. |
| 5 (REJECTED) | **Resubmit the identical form hoping a later tick passes it.** | Identical repeats re-FIXed 8/8 at median 1622 s intervals (git47, 2026-12-14); wave-5's 7 dated intervals (median 1104 s) all followed a change and all terminated in landing. Cost is measured; benefit is 0/8 in the predecessor cohort. |

Winner: rule 1. It is the only rule that acted on every wave-5 loop (3/3 prose-FILES FIXes closed by form change, 4/4 final-form landings) and it deletes the measured deciding leg — the 1104 s median repeat interval — rather than the short 547-585 s final leg. Rule 2 keeps the timing honest while hub seconds stay NIC; rule 3 keeps the rounds count honest while git25-type rows stay censored.

Measurable check for the winner (DONE WHEN for its follow-up): at the next wave freeze, recompute per row the evidenced rounds and the form of each submission; rule 1 predicts 0 rows land in a form identical to a form that already drew a FIX on that row, and every outside-FILES studies-only FIX is followed by a form change within one dated interval (wave-5 baseline: 3/3 changed form, median interval 1104 s, n=7 intervals, 2026-12-14).

## Limits / unscanned scope

- **Hub FIX/READY seconds unscanned per row.** No board DB in this clone; per-row FIX-note and READY-note instants for the four wave-5 rows cannot be read here (`burst/supervisor.py:102-106` drops event `at`, read 2026-12-14). FIX->READY point values are NIC; all wave-5 cycle times are stamp->squash brackets (tier M) or hub-window brackets (tier B), never pooled with the git39/git47 hub-quoted medians.
- **git25 rounds censored.** 0 evidenced rounds in-clone is not 0 occurred; `studies/git25-refill-lag-wave-1214.md` (2026-12-14) quotes no `burst_lander round` for its own row. If git25 drew FIX rounds hub-side, the wave-5 evidenced rate rises from 3/4 to up to 4/4 — the ">=3 in 3/4" line is a lower bound.
- **git5 round stamps NIC.** Rounds 1-3 and the round-3 FIX are quoted without dated stamps in its carrier (2026-12-14); its inter-round intervals and last-FIX->squash are unscanned. The 1304 s branch leg uses branch `3ededb5` 2026-12-14T10:06:42Z, a re-census stamp, labelled as such.
- **Small n.** n=4 rows; carrier band n=3, dated-row band n=2, direct-study band n=1 (point). Median 6111 s is a 4-point median (101.9 min); no band rate here is headline-grade alone — the strength is the joint reading with the pointer cohorts (git39 n=13, git47 n=4/8, git33 n=30, all 2026-12-14).
- **Sibling overlap, bounded.** git41's in-flight landed-batch-evidence-wave5 study owns the batch evidence signature (L1-L5 legs, sampled proofs) for this same 10:30:38-10:31:06Z window (2026-12-14 brief); this file owns only rounds survived and rework legs. git49's wave5 verdict-ordering study and git5's batch-pytest-variance study (same cycle393 brief) own READY-age ordering and SEEN variance respectively; their hub-timestamp numbers, when landed, supersede the tier-B parts here. Blocked11 HELP rows are cited as context only, not edited.
- **Single batch, single day.** All wave-5 numbers describe 2026-12-14; the portable items are the form-change rule and the bracket/lower-bound reporting, not the 1104 s median.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill4 cycle393, allocation git50 fix-to-landed-wave5): wave-5 rows git50 `t_261214082414343cf8`, git49 `t_26121408241218392c`, git25 `t_261214090839afe956`, git5 `t_2612140919383f1d37` landed git 10:30:38-10:31:06Z, probe 10:33:02Z, proofs PASS sampled | 2026-12-14 | tool (row brief) | Hub window, probe, row set |
| S2 | `git log` HEAD recomputed this run at HEAD `16a877b` (committer 2026-12-14T10:28:26Z): squashes `0553e03` git50 10:28:13Z, `411c219` git49 10:28:17Z, `835694e` git25 10:28:22Z, `16a877b` git5 10:28:26Z, 1 file each; ages 7439/7445/4783/4128 s, median 6111 s | 2026-12-14 | tool (git measurement) | Tier-M landings, ages, forms |
| S3 | `tests/test_git50_double_landing_survival_1214.py` (git50 carrier, row `t_261214082414343cf8`): r1 `a894e9d` 09:17:00Z outside-FILES FIX, r2 runner 09:50:31Z exit 128 (1 failed / 5365 passed), r3 `360c152` 09:59:58Z leftover; branch `bd98740` 2026-12-14T10:18:28Z in `--all` | 2026-12-14 | tool (git measurement) | git50 rounds, intervals 2011/567/1110 s |
| S4 | `tests/test_git49_seat_claim_rhythm_wave2_1214.py` (git49 carrier, row `t_26121408241218392c`): study-only `3078d08d` 09:18:30Z + `ababdaf6` 09:40:06Z drew FIX, `ab3c4b1` 09:58:30Z, r3 runner 10:04:40Z (1 failed / 5430 passed); branch `020bd88` 2026-12-14T10:19:10Z in `--all` | 2026-12-14 | tool (git measurement) | git49 rounds, intervals 1296/1104/370/870 s |
| S5 | `tests/test_git5_landed_batch_pytest_counts_1214.py` (git5 carrier, row `t_2612140919383f1d37`): rounds 1-3 studies-only drew `[burst_lander round 3]` FIX, round-4 carrier exit; branch `3ededb5` 2026-12-14T10:06:42Z in `--all` | 2026-12-14 | tool (git measurement) | git5 rounds >=3, branch leg 1304 s |
| S6 | `studies/git25-refill-lag-wave-1214.md` (git25 landed study, row `t_261214090839afe956`, 263 lines, landed `835694e` 2026-12-14T10:28:22Z): quotes no `burst_lander round` for its own row | 2026-12-14 | tool (git measurement) | git25 form, rounds NIC |
| S7 | `tests/test_git39_fix_to_ready_cycle_time_1214.py` (P13 FIX->READY: overall median 1274 s n=13; G1-quoted 548 s n=6; G7 1597.5 s n=4) | 2026-12-14 | method | Predecessor cycle-time scale |
| S8 | `tests/test_git47_post_fix_ready_quality_1214.py` (post-FIX passers FIX->reREADY median 911 s n=4, FIX->LANDED 1603 s n=4; identical repeats 0/8 PASS, median interval 1622 s; form changes 7/7 PASS) | 2026-12-14 | method | Form-change vs identical-repeat split |
| S9 | `tests/test_git27_fix_loop_exit_rules_1214.py` (timed carrier pair FIX->READY median 547.5 s, FIX->LANDED 1112.5 s, n=2; real-ground case 3021 s) | 2026-12-14 | method | Carrier-exit scale (small-n) |
| S10 | `tests/test_git33_landed_after_fix_share_1214.py` (marker bands 1/2/3 filed->landed medians 61.3/78.5/106.9 min, n=30 extended carriers) | 2026-12-14 | method | Marker-age gradient, rejected for n=4 quoting |
| S11 | `burst/supervisor.py` `notes_of` drops event `at` (:102-106), read 2026-12-14 | 2026-12-14 | tool | Hub-leg NIC evidence |

Dated tally: S1-S11 = 11 dated sources, all 2026-12-14, inside the 60-day tool threshold at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git50-fix-to-landed-wave5-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git50-fix-to-landed-wave5-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git50-fix-to-landed-wave5-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git50-fix-to-landed-wave5-1214.md`; the harness `opencode.json` edit is restored and never staged.

## FILES

studies/git50-fix-to-landed-wave5-1214.md (new, this file only)
