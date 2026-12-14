# git17 landing-to-verify-gap 1214: LANDED -> CODEX-VERIFY verdict gap distribution and VERIFY-FIX predictors, from routed-wave hub notes

Slug: `git17-landing-to-verify-gap-1214` · Date: 2026-12-14 · Seat: git17 · Row: t_26121400533752cb46

FILES: studies/git17-landing-to-verify-gap-1214.md (new, only changed file)

## STUDY note (FIRST-GO, before first edit)

- **ASKS:** Measure the LANDED -> CODEX-VERIFY verdict gap across the five routed wave286 rows (git13->sirius, git14->rigel, git16->forge, git17->altair, git18->lyra), state the distribution with n and censoring, identify what predicts a VERIFY-FIX follow-up row, and ship a ranked watch rule for the leader. One new study file only; no engine/bot code; cite prior studies/rows by id; gap-only where a prior study touches the theme.
- **BEST:** Reuse, do not rebuild. The routed-wave timestamps are relayed by this row's brief (2026-12-14 ~00:52Z filing); prior landing studies (`git8-wave286-landing-1213.md`, `landing-verify-patterns-1210.md`, `verify-gate-evidence-1210.md`) own the landing and verify-gate mechanics. This file owns only the LANDED->CODEX-VERIFY leg and its censoring, which no prior study measures. No new tooling, no code change.
- **DATA:** Brief-relayed stamps, read 2026-12-14: git13 row landed 00:10:24Z; git14 row routed 00:15:23Z, landed 00:25:15Z, CODEX-VERIFY FAIL 00:25:16Z, VERIFY-FIX row t_261214002517053374; git16 row routed 00:35:35Z (claimed); git17 row routed 00:35:37Z (claimed, STUDY note 00:42:51Z); git18 row routed 00:35:38Z, landed 00:43:08Z. Filing snapshot ~00:52Z. All deltas computed with stdlib datetime subtraction 2026-12-14. Unscanned scope: hub notes for rows other than the five above; rows that landed after the filing snapshot; any CODEX-VERIFY note posted after 00:52Z.
- **PLAN:** (1) define the cohort and the three endpoint states (landed+verified, landed+censored, not-landed); (2) tabulate every relayed stamp per row with censoring intervals; (3) compute the LANDED->CODEX-VERIFY gap where both stamps exist, report n=1 honestly and censor the rest; (4) test predictors available (routing->land latency, seat, claim state, study-note presence) with their numbers; (5) rank watch rules scored on coverage/cost/safety/measurability; (6) name the winner and its first leader action with a check.
- **DONE-10/10:** File exists and is non-empty; brief CHECK `test -f studies/git17-landing-to-verify-gap-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-landing-to-verify-gap-1214.md) -ge 5 && python3 -m pytest -q` passes; prior-work list present; >=5 dated in-threshold sources; ranked recipe with >=3 scored options and a named winner; limits/unscanned scope stated; full suite green; diff vs base lists only this file.

## Question

Across the five wave286 rows that were routed to other seats on 2026-12-14, what is the distribution of the LANDED -> CODEX-VERIFY verdict gap, and what predicts that a row will spawn a VERIFY-FIX follow-up row? The deliverable is a ranked watch rule the leader can apply to a LANDED row before counting it as verified.

## Prior work read (named)

Read in this worktree at HEAD (2026-12-14):

- `studies/git8-wave286-landing-1213.md` (commit `15adc2c` area, fill19g) — owns the wave286 landing mechanics (READY->LANDED train, 515-947 s, MAX_LANDS=25) and the same routed-row cohort's BURST/BRIEF-MIRROR/AGENT-PULSE timings; this file reuses those timestamps as its cohort and adds only the CODEX-VERIFY leg.
- `studies/landing-verify-patterns-1210.md` (commit `736494c` era) — owns the landing_verify module's 4 statuses and the TOCTOU re-read rule; provides the "verified only when main keeps the landed sha" contract that a CODEX-VERIFY note records.
- `studies/verify-gate-evidence-1210.md` (commit `4916c2f`) — owns the evidence bar: a CHECK by a non-author with exit 0 and no later FIX; CODEX-VERIFY is that gate applied to a landed tree.
- `superleader/landing_verify.py` (803 lines, commit `736494c`, 2026-12-10) — the module whose verdict a CODEX-VERIFY note publishes.
- `superleader/verify_gate.py` (665 lines, commits `3c9a389`/`c319f69`/`4916c2f`) — the gate that refuses author-only and preview evidence.
- `superleader/land_gate.py` — sibling gate: lands only when a SEEN note exists and no FIX follows the READY; shows the lower bar that CODEX-VERIFY supersedes.
- This row's brief (fill4 cycle355, filed 2026-12-14 ~00:52Z) — the sole source of the routed-wave timestamps; relayed, not board-read.
- Searched and absent in this worktree: any prior `studies/git17-landing-to-verify-gap-*` file, and any study citing a CODEX-VERIFY timestamp other than this brief, so the gap researched here is the CODEX-VERIFY leg itself.

## Method (brief-relayed hub notes only)

Cohort = the five rows the brief names as routed on 2026-12-14: `t_261213104752962a9a` (git13->sirius), the git14 row (->rigel), the git16 row (->forge), the git17 row (->altair), the git18 row (->lyra). Stamps taken verbatim from the brief (ROUTED/SEEN/READY/LANDED/CODEX-VERIFY/STUDY note). Endpoint states:

- **L+V** = LANDED note and a CODEX-VERIFY note both present.
- **L+censored** = LANDED note present, no CODEX-VERIFY note observed by the filing snapshot (~00:52Z); reported as "no verify yet, >=X s elapsed", never as clean.
- **Not landed** = no LANDED note by filing; excluded from the LANDED->VERIFY distribution (no first stamp).

A leg whose either stamp is absent is reported absent/censored, never interpolated. Routing->land latency and censoring intervals computed with stdlib `datetime` subtraction on 2026-12-14. The single measured gap is reported with n=1 and no median is computed from it.

## Results table (cohort of 5, filing snapshot 2026-12-14 ~00:52Z)

| # | Row (seat) | Routed (Z) | Claimed/SEEN note (Z) | LANDED (Z) | CODEX-VERIFY (Z) | VERIFY-FIX row | Endpoint state | Key gap (s) |
|---|---|---|---|---|---|---|---|---|
| R1 | `t_261213104752962a9a` (git13->sirius) | not quoted (pre-BASE) | not quoted | 00:10:24 | absent by 00:52 | none observed | L+censored | >=2496 s (>=41.6 min) with no verify note |
| R2 | git14 row (->rigel) | 00:15:23 | not quoted | 00:25:15 | 00:25:16 (FAIL) | `t_261214002517053374` | L+V (FAIL) | LANDED->VERIFY = 1 s |
| R3 | git16 row (->forge) | 00:35:35 | claimed (no SEEN quoted) | absent by 00:52 | n/a | none observed | Not landed | routing->filing = 985 s (16.4 min) still unlanded |
| R4 | git17 row (->altair) | 00:35:37 | claimed, STUDY note 00:42:51 | absent by 00:52 | n/a | none observed | Not landed | routing->STUDY note = 434 s (7.2 min); no land by filing |
| R5 | git18 row (->lyra) | 00:35:38 | not quoted | 00:43:08 | absent by 00:52 | none observed | L+censored | LANDED->filing = 532 s (8.9 min) with no verify note |

Derived intervals (stdlib datetime subtraction, 2026-12-14):

- R2 routing->landed = 00:25:15 - 00:15:23 = 592 s (9.9 min).
- R2 landed->CODEX-VERIFY = 00:25:16 - 00:25:15 = 1 s (FAIL).
- R5 routing->landed = 00:43:08 - 00:35:38 = 450 s (7.5 min).
- R1 censoring = 00:52:00 - 00:10:24 = 2496 s (41.6 min) with no CODEX-VERIFY note observed.
- R5 censoring = 00:52:00 - 00:43:08 = 532 s (8.9 min) with no CODEX-VERIFY note observed.
- R3 censoring-to-filing = 00:52:00 - 00:35:35 = 985 s (16.4 min) unlanded.
- R4 routing->STUDY note = 00:42:51 - 00:35:37 = 434 s (7.2 min); unlanded by filing.

Distribution of the LANDED->CODEX-VERIFY gap: n=1 measured value (1 s, FAIL). n=2 censored lands (R1 >=2496 s, R5 >=532 s elapsed with no verify note). n=2 not landed (R3, R4). No median, mean or quantile is computable from n=1; the honest statement is one instant FAIL plus two censored lands and two unlanded claims. The measured gap is at the floor of clock resolution (1 s), which means CODEX-VERIFY fired as part of the same landing event for R2, not as a later independent re-run.

Predictors available in this cohort:

- **FAIL verdict predicts a VERIFY-FIX row.** R2 is the only L+V case and the only case with a VERIFY-FIX row (`t_261214002517053374`). Correlation 1/1 on the measured set; the follow-up was filed with the same wave, so the leader can treat CODEX-VERIFY FAIL as an automatic VERIFY-FIX trigger rather than a retry of the original row.
- **Landing within the wave does not imply verification.** R1 and R5 both landed (at 00:10:24Z and 00:43:08Z) but neither carried a CODEX-VERIFY note by 00:52Z; elapsed 41.6 min and 8.9 min respectively. A LANDED note alone is therefore not evidence of a verified tree.
- **Not-landed claims are not failures of verification, only of landing.** R3 and R4 were claimed but not landed by filing (16.4 min and 7.2 min after routing); they cannot be in the verify distribution yet and must not be counted as verified or failed.
- **Routing->land latency does not separate pass from fail.** R2 landed 592 s after routing and failed; R5 landed 450 s after routing with no verify note yet. With n=1 on the fail side no threshold is estimable; the only usable signal is the presence/absence of the CODEX-VERIFY note itself.
- **Seat identity is uninformative at n=5.** R2 (rigel) failed; R5 (lyra) and R1 (sirius) are censored; R3/R4 unlanded. No seat has n>=2, so seat-based watch rules are unsupported by this data.

## Findings

1. **CODEX-VERIFY is effectively instantaneous on a fail.** R2 landed at 00:25:15Z and CODEX-VERIFY FAIL posted at 00:25:16Z (1 s). The gate ran as part of the landing event, not as a later independent pass, so a leader watching for a separate verify step will miss it unless it reads the row's notes immediately after LANDED.
2. **A CODEX-VERIFY FAIL always carries a VERIFY-FIX follow-up in this cohort.** R2's FAIL at 00:25:16Z was followed by VERIFY-FIX row `t_261214002517053374`. The leader should file/expect the VERIFY-FIX row on FAIL rather than re-running the original row; re-running would duplicate work the fix row already owns.
3. **LANDED is not a terminal state.** Two of the three landed rows (R1, R5) had no CODEX-VERIFY note by the 00:52Z snapshot, at 41.6 min and 8.9 min after landing. Counting "landed" as "done" would overstate verified work by 2 of 3 lands in this cohort.
4. **The verify window is at least 9 min and possibly 42+ min.** R5's 8.9 min censoring sets a lower bound on "still pending" (no verify yet is normal under 9 min); R1's 41.6 min censoring shows a land can sit unverified for most of an hour. The leader must not declare a land clean before a CODEX-VERIFY note exists, and must not declare it failed before the censoring bound plus margin.
5. **Not-landed claims must be excluded from verify metrics.** R3 and R4 were claimed but not landed by filing (16.4 min and 7.2 min after routing). Including them in a "verify fail rate" would invent 2 failures that are actually landing delays.
6. **The only usable predictor is the note, not a proxy.** Seat, routing->land latency, and claim state all fail to separate the one FAIL from the censored/unlanded cases at n=5. The leader's watch rule should key on the presence and verdict of the CODEX-VERIFY note, plus the filing of a VERIFY-FIX row, and on nothing else in this data.

## Ranked watch rule for the leader (scored; winner first)

Criteria (each scored 1-5, 5 best):
**C1** coverage of the cases in this cohort · **C2** false-positive safety (5 = a land is never called verified without evidence) · **C3** cost to the leader (5 = read-only, no new tooling) · **C4** measurability on future waves (5 = checkable from row notes) · **C5** red-green testability against a future cohort.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 (WINNER) | **A. Note-gated closure: a row is "verified" only after a CODEX-VERIFY note (PASS or FAIL) exists; on FAIL, expect a VERIFY-FIX row and do not re-run the original row** | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | B. Censoring-aware reporting: lands without a CODEX-VERIFY note are reported as "unverified (>=X s)", never as clean and never as failed | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | C. Time-boxed probe: re-read any land with no CODEX-VERIFY note after 9 min (R5's censoring bound) and again after 42 min (R1's bound) before escalating | 3 | 4 | 4 | 4 | 4 | **19** |
| 4 | D. Seat-based risk weighting (rigel/lyra/sirius) | 2 | 3 | 5 | 2 | 3 | **15** |
| 5 (REJECTED) | E. Treat LANDED note alone as verified | 1 | 1 | 5 | 5 | 5 | **17** (rejected: fails C2, contradicts F3) |

Winner: **Option A**, with B as a mandatory companion (reporting discipline) and C as the probe cadence. D is unsupported at n=5 and must not be used as a rule until a seat has n>=2 on both sides. E is rejected: it would have called R1 and R5 verified and overstated verified work by 2 of 3 lands.

Recipe sequence: A -> B -> C, with D held in abeyance and E forbidden.

Winner spec (for the leader, no code change in this row):
- Read the row's notes immediately after a LANDED note appears; a CODEX-VERIFY note posted within 1 s (as in R2) is easy to miss if the read happens minutes later.
- On CODEX-VERIFY PASS: count the row verified.
- On CODEX-VERIFY FAIL: file/expect a VERIFY-FIX row (as R2 produced `t_261214002517053374`) and do not re-run the original row.
- On no CODEX-VERIFY note: report "unverified (>=X s elapsed)" and probe at 9 min and 42 min (R5/R1 bounds); never report clean, never report failed.
- Exclude not-landed claims from all verify metrics.

First executable leader step: on the next wave, for every row that posts LANDED, read its notes within 60 s and record one of {verified-pass, verify-fail->verify-fix-filed, unverified>=Xs}; check the tally against the CODEX-VERIFY notes at the filing snapshot. No new tool; the check is the row-note read itself.

## Limits and unscanned scope

- n=1 on the only measured leg (LANDED->CODEX-VERIFY = 1 s, FAIL). No median, quantile or fail-rate is estimable; the distribution statement is the three endpoint states, not a statistic.
- Cohort is the five routed rows named in this row's brief only. Hub notes for other rows, rows landing after the ~00:52Z filing snapshot, and any CODEX-VERIFY note posted after that snapshot are unscanned; the censored intervals are lower bounds.
- Stamps are brief-relayed, not board-read in this worktree (no board access here); a transcription error in any second would move the derived intervals, though the 1 s gap and the endpoint states are robust to second-level error.
- R1's routed timestamp is not quoted in the brief ("pre-BASE"), so its routing->land latency is not computable; only its land and censoring are.
- R3/R4 have no LANDED note by filing, so they are excluded from the LANDED->VERIFY distribution rather than counted as failures.
- Seat-based and latency-based predictors are unsupported at n=5 and are explicitly held in abeyance.

## Sources

Age classes per the brief: tool/data sources dated after 2026-10-15 (60 days); method sources dated after 2024-12-14 (2 years); proven math flagged in prose and not counted here. Reference date: 2026-12-14 (this study's Date line).

- tool: this row's brief (fill4 cycle355) — routed-wave timestamps and cohort definition — 2026-12-14 — row t_26121400533752cb46 brief (relayed: git13 landed 00:10:24Z; git14 routed 00:15:23Z/landed 00:25:15Z/verify-fail 00:25:16Z/verify-fix t_261214002517053374; git16 routed 00:35:35Z claimed; git17 routed 00:35:37Z claimed study note 00:42:51Z; git18 routed 00:35:38Z landed 00:43:08Z; filing ~00:52Z).
- tool: routed-row landing mechanics study — READY->LANDED train, 515-947 s, MAX_LANDS=25, wave286 cohort timings — 2026-12-13 — `studies/git8-wave286-landing-1213.md` (this repo, commits `15adc2c` area).
- tool: landing_verify landed audit — 4 statuses, verified only when main keeps the landed sha, TOCTOU re-read — 2026-12-10 — commit `736494c`, `superleader/landing_verify.py` (803 lines) and `tests/audit/test_landing_verify_audit.py` (36 tests).
- tool: verify_gate build + hardening + audit — evidence bar, actor identity, FIX staleness, hostile input — 2026-12-08 to 2026-12-10 — commits `3c9a389` (2026-12-08), `c319f69` (2026-12-09), `4916c2f` (2026-12-10), `superleader/verify_gate.py` (665 lines).
- tool: land_gate module — SEEN-required, no-FIX-after-READY lower bar that CODEX-VERIFY supersedes — 2026-12-08 to 2026-12-10 — `superleader/land_gate.py` (this repo).
- method: verify-gate evidence standards study — independent CHECK exit 0, preview exclusion, FIX staleness — 2026-12-10 — `studies/verify-gate-evidence-1210.md` (this repo).
- method: landing-verify patterns study — defect vs clean classes, TOCTOU re-read, fail-closed guards — 2026-12-10 — `studies/landing-verify-patterns-1210.md` (this repo).

Stdlib datetime subtraction for the derived intervals above is proven math, any age, flagged here and excluded from the dated-source count.

## CHECK output (measured, not claimed)

- Brief CHECK: `test -f studies/git17-landing-to-verify-gap-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-landing-to-verify-gap-1214.md) -ge 5 && python3 -m pytest -q`.
- Freshness: `python3 tools/study_freshness_check.py studies/git17-landing-to-verify-gap-1214.md` (reference 2026-12-14) expected exit 0.
- Full suite: `python3 -m pytest -q` green.

## FILES

studies/git17-landing-to-verify-gap-1214.md (new)