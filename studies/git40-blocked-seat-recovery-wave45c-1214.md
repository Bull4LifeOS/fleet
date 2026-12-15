# SL-GOAL study: git40 blocked-seat recovery wave-45c — HELP escape outcomes, third cohort (fill11 cycle461)

Slug: `git40-blocked-seat-recovery-wave45c-1214` · Seat: git40 · Row: t_261214232718df9c3b (SL-GOAL fill11 cycle461; filed 2026-12-14T23:27:18Z by row-id decode, 573 s after the wave-45 window end)
Study date: 2026-12-14 (wave-45 cohort; persistence legs to 2026-12-15). Censor clocks: wave-45 landing window 2026-12-14T23:17:13Z-23:17:45Z (tier B, brief; 32 s, 12 rows, proofs PASS); wave-46 probe 2026-12-14T23:31:55Z (tier B via siblings, +882 s from wave-45 probe start); wave-47 landing window 2026-12-15T00:01:17Z-00:01:26Z (tier B via `studies/git19-blocked-seat-recovery-wave47-1214.md`).

FILES: studies/git40-blocked-seat-recovery-wave45c-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this checkout (measured 2026-12-14; `ls tools/` holds only `study_freshness_check.py` among study tools), so per the in-tree precedent (`studies/git40-blocked-seat-recovery-wave28-1214.md:10`, 2026-12-14) the note ships inside the deliverable and no door pass is claimed. DECIDED: no separate gates file — the brief allows only this one new study file, so the gates live in DONE-10/10 below and the CHECK section; an extra file would itself fail DONE WHEN 3 (precedent `studies/git19-blocked-seat-recovery-wave47-1214.md:11`, 2026-12-15).

- **ASKS**: one dated-source study answering the git40 fill11-cycle461 allocation: blocked-seat recovery outcomes wave-45 third cohort (HELP escape; study only) — for the 15 HELP-blocked rows on 14 seats at the wave-45 probe, what is git40's own recovery outcome on its fourth same-day reading, how do its escape-recurrence intervals and blocked-row age read against the cohort, and does the outcome persist or repeat at waves 46/47? Deliverable: this one new study file; no code, no other study, no engine/bot edits, no edit to any blocked row.
- **BEST**: reuse-after-audit, gap only. Owned already: first-cohort seat-level escape read, series and wave-43→45 rotation by `studies/git13-blocked-seat-recovery-wave45-1214.md` (2026-12-14); second-cohort join and n=5 median leg by `studies/git16-blocked-seat-recovery-wave45b-1214.md` (2026-12-14); row-level resolution rate plus wave-46 persistence by `studies/git14-help-escape-resolution-rate-wave45-1214.md` (2026-12-14); wave-47 successor cohort by `studies/git19-blocked-seat-recovery-wave47-1214.md` (2026-12-15); git40's own chain (waves 12/15/28 = escapes #1/#2/#3, round-4 HELP stamp 08:44:34Z) by `studies/git40-help-escape-resolution-rate-wave12-1214.md`, `studies/git40-blocked-seat-recovery-wave15-1214.md` and `studies/git40-blocked-seat-recovery-wave28-1214.md` (all 2026-12-14). **Gap owned here (third cohort)**: nobody has extended git40's own-seat ledger to wave-45 (#4), priced its recurrence gaps (#1→#2, #2→#3, #3→#4) and its stamped age bracket at wave-45 against the cohort median, or read git40's non-repetition at waves 46/47 on the same ledger. The a/b/c cohorts are three angles on the identical wave-45 instant, not independent samples (`studies/git16-blocked-seat-recovery-wave45b-1214.md:389-394`, 2026-12-14) — this file re-prints their headline only as denominator context and measures the git40 leg.
- **DATA**: Tier B = this row's brief (2026-12-14): 12 rows landed git at 2026-12-14T23:17:13Z-23:17:45Z (git11,12,13,14,15,16,23,24,25,40,47,49; proofs PASS; git11 still covered); at probe claimed27/todo17/blocked15; doubles git1,2,3,4,8,9,10,19,21,27,34,42; zero-open git12,13,14,15,16,23,24,25,40,47,49; blocked15 rows / 14 seats (HELP originals) git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1881 (12 new since 2026-12-14T23:12:50Z). Tier M = `git log --all` measured this run at HEAD `9f8ddf0` (committer 2026-12-15T00:29:08Z): 0 commits inside the hub window; 12 commits at 2026-12-14T23:13:45Z-23:14:46Z are pushes of pre-wave-45 study commits (subjects waves 27-36, cycle434-440; git40's own wave-28 commit `44bee34` at 23:14:04Z among them), none a wave-45 landing carrier — per-row land seconds remain tier B only. Tier D = stdlib `datetime` recompute this run + row-id decode of my own row (method `tests/test_fill23_claim_to_land_1210.py`, 2026-12-10). Board `claimed_at`, per-row HELP `at`/ground/round and per-row LANDED seconds are hub-side and not in this clone (`burst/supervisor.py:102-106` drops the event `at`; `.superleader/` gitignored/absent) — labelled unscanned (NIC), never interpolated.
- **PLAN**: (1) stand-down (slug free); (2) pin B45/L45/Z/doubles from the brief and re-audit the git clock at this HEAD; (3) read git40's wave-45 endpoint (escape #4) and extend its ledger waves 12→15→28→45→46→47 with gaps and age brackets (both stamps, see Limits); (4) outcome table (n + medians/rates), deciding splits, rotation cumulative waves 43/45/46/47; (5) ranked recipe with deciding numbers and a named winner (git40-chain weights); (6) limits/unscanned scope; (7) checker sub-agent runs brief CHECK + freshness + full suite.
- **DONE-10/10**: this file exists; question, method (row sets + time fields + bands), results tables (n + medians/rates), ranked recipe with deciding numbers and named winner, limits/unscanned scope all present; >=5 dated citations; `git status` shows only this file (harness `opencode.json` edit restored to HEAD at the end, never staged — precedent `studies/git40-blocked-seat-recovery-wave28-1214.md:214`, 2026-12-14); full suite green, pass count on the RESULT line.

Stand-down: `studies/git40-blocked-seat-recovery-wave45c-1214.md` did not exist before this round (verified 2026-12-14, `test -f` negative = the brief CHECK's red state). Sibling wave-45 files git13/git14/git16 and the wave-47 successor git19 are present in this checkout and are cited gap-only.

## Question

At the wave-45 probe (tier B, 2026-12-14), 15 rows sit HELP-blocked on 14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42) and 12 rows landed in a 32 s window (2026-12-14T23:17:13Z-23:17:45Z; seats git11,12,13,14,15,16,23,24,25,40,47,49; proofs PASS). **Third-cohort question: for git40 — in blocked14 AND in the zero-open set because its replacement row landed inside the wave-45 window while its blocked row still stands — what is its wave-45 recovery outcome on its own four-reading ledger (waves 12/15/28/45), what do its recurrence intervals and blocked-row age say, and does the escape repeat at waves 46/47?** Sub-questions: (a) git40's endpoint at wave-45, by which escape number, against the cohort 5/14 and 0/15; (b) gaps #1→#2→#3→#4 and git40's age bracket vs the cohort stamped median; (c) persistence: git40 at the wave-46 probe (+882 s) and wave-47 window, and the cumulative rotation across waves 43/45/46/47.

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask (`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked row does not count as open and the seat reads zero-open while still holding it (two-gauge split, `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). Endpoints kept separate (`studies/git24-help-escape-resolution-rate-wave6-1214.md`, 2026-12-14): **escape-by-land** = LANDED flip on a replacement row while the blocked row stays held; **unblock** = READY flip on the blocked row itself; **route** = seat refilled while the blocked row stands; **retained/censored** = no movement observed by the probe. Resolved = the blocked row's own LANDED flip (`studies/git40-help-escape-resolution-rate-wave12-1214.md:66-70`, 2026-12-14). Self-reading labelled: git40 is in the escape set and this row is that seat's post-wave refill study; its inclusion rests on the brief's tier-B lists, not on this file.

One-line answer: **git40 escapes by land at wave-45 for the fourth time on its own ledger (#1 wave-12, #2 wave-15, #3 wave-28, #4 wave-45 window 2026-12-14T23:17:13Z-23:17:45Z) while its blocked row (round-4 HELP stamp 2026-12-14T08:44:34Z) still stands — cohort context 5/14 = 35.7% seats escaped, 0/15 rows resolved — with recurrence gaps lengthening then settling (2672-2689 s cited, 16107-16111 s cited, 17300-17332 s recomputed; median gap 16109 s), age at escape #4 in [51874, 52391] s across the two stamps on record, 669-1239 s below the cohort stamped median, and no repetition at wave-46 (+882 s, identical blocked15) or wave-47 (sole escaper git19; git40 doubled and non-zero-open there), its blocked row still held at age >= 54518 s. DECIDED: log escapes as a per-seat counter (git40 = 4), print RESOLVED/ROUTE/RETAINED as three lines, refill zero-open blocked seats under H01, and assign a row-level escape to the rows the loop cannot reach.**

## Method

Row sets (all dates 2026-12-14 unless stated; B = brief hub reading, M = git-log measured, D = recomputed):

- **Blocked cohort B45** (n=15 rows / 14 seats, tier B): git1,2,9,10,13,14,16,19,21,24,27,34,40,42 — identical seat list to wave-43 (`studies/git13-blocked-seat-recovery-wave45-1214.md:63`, 2026-12-14).
- **Landing set L45** (n=12 rows/seats, tier B): git11,12,13,14,15,16,23,24,25,40,47,49 in 2026-12-14T23:17:13Z-23:17:45Z, proofs PASS. Per-row hub seconds NIC (E-clock audit in DATA).
- **Escape cohort E45** (n=5 seats, tier D set arithmetic): B45 ∩ L45 = {git13,git14,git16,git24,git40} = B45 ∩ zero-open = B45 \ doubles (first-cohort proof owned by git13/git14, cited not re-derived).
- **Censored cohort** (n=9 seats): git1,2,9,10,19,21,27,34,42 — no landing in-window, censored at probe, not refuted.
- **git40 ledger** (own-seat chain, tier B/M/D as cited per row in Table 2): waves 12, 15, 28 escapes; wave-45 endpoint this file; waves 46/47 non-repetition (tier B via git14/git19).
- **Rotation panel** (waves 43/45/46/47 escape sets, cited per wave in Table 3; never pooled denominators beyond the stated union count).

Time fields: `t_HELP` (git40 round-4 stamp 2026-12-14T08:44:34Z, tier B via wave-12/wave-28 studies; cohort sweep stamp 2026-12-14T08:52:39Z for band S — both carried, bracket reported, see Limits) → `t_escape` (replacement-row land: tier M point for #3, tier B window for #4) → `t_LANDED` (blocked row's own flip: never observed, censored) → probes. Any leg with an absent stamp is censored at the probe and reported as `>=` or as an interval, never interpolated. Board `claimed_at` unscanned everywhere.

Bands:

- **Flag bands** (probe-instant, tier B): zero-open blocked n=5 vs not n=9; doubled blocked n=9 vs un-doubled n=5 (identical partition this wave).
- **HELP-age bands** (rows, from wave-43 sibling via git13 Table 2): F fresh n=6, A aged n=3, S-only stock-era n=2 (git21, git40), E entry n=2, W n=1, U n=1 (15th row, seat NIC). Cohort stamped median 53113 s (n=11 band midpoints, git13) / bound 53060-53166 s (n=13 ordering, git14) — both cited, used as the age ruler for git40's bracket.
- **Own-ledger bands**: escape number (#1-#4) and gap-to-next-escape; ages are lower bounds at each reading.

Censoring: every retained seat and every blocked-row age is a lower bound at its probe; wave-45 rates are probe-instant readings (post-probe growth NIC in this clone, 0 in-window commits at HEAD `9f8ddf0` measured this run).

## Results

### Table 1 — wave-45 outcome groups (n=14 blocked seats / 15 rows; cohort context, git13/git14-owned per-seat table cited)

| Group | Seats | n | git40 | Rate |
|---|---|---:|---|---|
| Escape-by-land (replacement landed in window, blocked row held) | git13,14,16,24,40 | 5 | **yes — escape #4** | 5/14 = 35.7% seats |
| Retained/censored at probe | git1,2,9,10,19,21,27,34,42 | 9 | no | 9/14 = 64.3% (censored) |
| Blocked rows resolved (own LANDED flip) | — | 0 of 15 rows | no | 0/15 = 0% every band |
| Free-seat lands (no blocked row held) | git11,12,15,23,25,47,49 | 7 of 12 lands | — | 7/12 = 58.3% of wave output; escape lands 5/12 = 41.7% |

### Table 2 — git40 own-seat ledger, waves 12→47 (the third-cohort measurement; tier D recompute this run unless cited)

| Reading | Probe / window (UTC) | git40 endpoint | Blocked-row age (round-4 stamp 08:44:34Z) | Age (sweep stamp 08:52:39Z) | Gap from prior escape |
|---|---|---|---|---|---|
| wave-12 #1 | landed 2026-12-14T13:15:50Z-13:16:37Z (cited) | escape-by-land | >=16276 s at window start | >=15791 s | — |
| wave-15 #2 | landed 2026-12-14T14:00:22Z-14:00:26Z (cited) | escape-by-land | 18948-18952 s | 18463-18467 s | #1→#2 2672-2689 s (cited, wave15/wave28) |
| wave-28 #3 | landed 2026-12-14T18:28:53Z pos 6/16 (tier M, cited) | escape-by-land | 35059 s at land; ≈35900 s at ~18:43Z probe | 34574 s at land | #2→#3 16107-16111 s (cited; recompute agrees) |
| **wave-45 #4** | **window 2026-12-14T23:17:13Z-23:17:45Z (tier B)** | **escape-by-land (this file)** | **52359-52391 s at window** | **51874-51906 s at window** | **#3→#4 17300-17332 s (recomputed)** |
| wave-46 | probe 2026-12-14T23:31:55Z (+882 s) | retained (identical blocked15 re-listed; git40 not in wave-46 landing seats) | >=53241 s | >=52756 s | no escape (censored >=850 s after #4 window end) |
| wave-47 | window 2026-12-15T00:01:17Z-00:01:26Z | retained (sole escaper git19; git40 doubled, not zero-open, not landed) | >=55003 s | >=54518 s | no escape (censored >=2612 s after #4 window end) |

Ledger statistics (tier D over the stated legs): escapes on the git40 chain = 4 by wave-45, 0 at waves 46/47; gaps n=3, midpoints 2680.5 / 16109 / 17316 s → **median gap 16109 s, mean 12035 s**; gaps lengthen 6.0x from #1→#2 to #2→#3 (midpoints ratio 16109/2680.5), then #3→#4 is +1207 s (+7.5%) over #2→#3 — recurrence settles near 4.5-4.8 h, it does not accelerate. Blocked row: 0 own-LANDED flips across all six readings; age at escape #4 bracket [51874, 52391] s sits **669 s below the cohort median lower bound (53060 s) at its top end and 1239 s below the 53113 s median point at its bottom end** — the escaper is not the oldest row in the cohort, age does not gate the escape. Full-series seat ranking is unscanned (other seats' ledgers are owned by their own studies; e.g. git14 and git19 recur in waves 22/31/32/47 tables): git40 = 4 is a lower bound on its own chain, not a fleet rank claim.

### Table 3 — rotation cumulative, waves 43/45/46/47 (escape-by-land seats per wave, cited; union tier D)

| Wave | Escape seats (blocked ∩ landed) | Source (dated) |
|---|---|---|
| 43 | {git1, git10, git21} | `studies/git10-help-escape-resolution-rate-wave43-1214.md` via git13 (2026-12-14) |
| 45 | {git13, git14, git16, git24, git40} | this brief + git13/git14 (2026-12-14) |
| 46 | {git1, git10, git34} of 11 lands | `studies/git14-help-escape-resolution-rate-wave45-1214.md` F5 (2026-12-14), tier B lists |
| 47 | {git19} of 5 lands | `studies/git19-blocked-seat-recovery-wave47-1214.md` (2026-12-15) |

Union across the four waves: {git1,10,13,14,16,19,21,24,34,40} = **10/14 = 71.4%** of blocked seats have landed a replacement row at least once; never in 43/45/46/47: {git2, git9, git27, git42} = 4/14 = 28.6%. Row resolutions at the wave-45 and wave-46 probes: 0/15 both times (identical blocked15 re-listed). The cohort rotates and repeats partially (git1/git10 recur 43→46; git40 recurs only via its longer chain) — last wave's escape set does not predict the next wave's.

### Deciding numbers

- **Counter, not flag: git40 = 4 escapes, 0 resolutions.** A boolean "escaped" gauge would read git40 identically at waves 12, 15, 28 and 45 while its blocked row aged 16276 s → 55003 s+ with zero own flips. Counting the route as resolution overstates wave-45 by 35.7 points (5/14 seats vs 0/15 rows).
- **Age does not gate escape; the flags do (association).** git40's age bracket [51874, 52391] s is below the stamped median (53113 s point / 53060-53166 s bound) yet it escaped; cohort split is 5/5 zero-open vs 0/9 and 5/5 un-doubled vs 0/9 (identical sets this wave — neither flag alone is creditable causally).
- **Non-repetition is flag-shaped, censored.** At wave-47 git40 reads doubled + non-zero-open (git19 E2 lists) and does not land; at wave-46 it is absent from the landing seats while git1/git10/git34 land. Two censored readings (>=850 s, >=2612 s past the #4 window end) — association only, mechanism hub-side NIC.
- **Recurrence interval is the planning number.** Median gap 16109 s (n=3): a seat that escaped once is expected to need its next replacement filing on a ~4.5 h clock, not to be "recovered". Refill capacity planned on escape-as-closure undercounts git40-class seats by their full recurrence (4 filings, 0 closures).

## Findings

F1. **git40's wave-45 outcome is escape-by-land #4; the blocked row is untouched.** Replacement landed in the 2026-12-14T23:17:13Z-23:17:45Z window; blocked row still held at the wave-45 probe, at wave-46 (+882 s, identical blocked15), and at wave-47. Cohort: 5/14 = 35.7% seats escaped, 0/15 rows resolved at both 45 and 46 probes.

F2. **Recurrence lengthens then settles; it never closes.** Gaps 2672-2689 s (cited) → 16107-16111 s (cited/recomputed) → 17300-17332 s (recomputed); median 16109 s. A per-seat counter (git40 = 4) is the only gauge that sees this; a flag collapses waves 12-45 into one reading.

F3. **Age is not the gate.** git40 escaped at age bracket [51874, 52391] s, below the cohort stamped median (53113 s; bound 53060-53166 s); the oldest stamped bands (A, 54133-54193 s) split 1/3. Zero-open/doubles flags split 5/5 vs 0/9 this wave. Mechanism unscanned (hub-side), association stated as association.

F4. **Escape does not repeat on schedule.** git40 retained (censored) at waves 46 and 47, coinciding with doubled + non-zero-open flags at 47 — the loop reaches a blocked seat only through the zero-open gauge, and git40's gauge flipped. Two readings, small n, censored: not a law.

F5. **Rotation is broad, resolution is nil.** Waves 43/45/46/47 union 10/14 = 71.4% of blocked seats landed a replacement at least once; rows resolved 0/15 at the 45 and 46 probes; never-escaped {git2,9,27,42}. Seat throughput and row recovery are different gauges at series scale (two-gauge split, `tests/test_help_blocked_release_1210.py`, 2026-12-11).

F6. **Measurement ceiling unchanged at this HEAD.** 0 commits in the hub window at HEAD `9f8ddf0` (2026-12-15T00:29:08Z); the 23:13:45-23:14:46Z commits are pre-wave-45 pushes, not wave-45 carriers, so per-row land seconds and filed→land legs for #4 are NIC. Wave-45 rates remain censored probe-instant readings.

## Ranked recipe: reading and acting on blocked-seat recovery (scored; winner named)

Weights (git40-chain precedent, `studies/git40-blocked-seat-recovery-wave28-1214.md:152`, 2026-12-14, kept for comparability): row-level correctness 0.30, seat utilisation 0.25, measurability 0.20, cost/safety 0.15, falsifiability 0.10. Scores 1-5.

| Rank | Rule | Row-corr | Util | Meas | Cost | Fals | Weighted |
|---|---|---|---|---|---|---|---|
| 1 (WINNER) | **Three-line gauge + per-seat escape counter: print RESOLVED (own LANDED flip) / ROUTE (replacement landed or seat refilled, counted per seat as a counter) / RETAINED at every probe; refill every zero-open blocked seat now under H01 and log the escape as ROUTE; assign an explicit row-level escape (DECIDED / repair / FILES rewrite) to non-zero-open blocked rows this wake.** Deciding numbers: git40 counter = 4 with 0 resolutions and age >= 54518 s at wave-47; cohort 5/14 escaped vs 0/15 resolved at wave-45, still 0/15 at +882 s; flag split 5/5 vs 0/9 twice over; median recurrence gap 16109 s; rotation union 10/14 with 0 closures. | 5 | 5 | 5 | 4 | 5 | **4.85** |
| 2 | **Row-level escape assignment for the non-zero-open blocked rows only** (classify ground per row, then DECIDED/repair/rewrite). The action complement of rule 1; without it 9/14 seats sit outside the refill path at wave-45 (0/9 escaped) and git40's row ages past 54518 s untouched. | 5 | 3 | 3 | 4 | 4 | **3.85** |
| 3 | **Measure-only: per-seat escape ledger and endpoint clocks with censoring at each probe.** Correct clocks (this file's Table 2) but alone leaves rows held. Adopted as rule 1's logging step, never as a rival. | 3 | 3 | 5 | 3 | 5 | **3.70** |
| 4 (REJECTED) | **Count the seat route as recovery (release/auto-close the blocked row when its seat lands a replacement).** Against: 0/15 own flips at waves 45/46; git40's row held through 4 routes over >= 52359 s; flow conservation (0 exits, identical blocked15); the seat-vs-row error in `tests/test_help_blocked_release_1210.py` (2026-12-11). | 1 | 5 | 4 | 2 | 2 | **2.85** |
| 5 (REJECTED) | **Wait for HELP age / re-post count before acting.** Against: git40 escaped below the cohort median age and recurred 4 times with no resolution; HELP7 still 0/7 at 22.92-22.94 h (2026-12-12 census, `studies/git34-pool-health-help-escalation-1212.md`); contradicts H01 (`burst/KIT_PREAMBLE.txt:19`). | 1 | 2 | 2 | 5 | 2 | **2.15** |

Winner: rule 1 (same weighted score 4.85 as the wave-28 chain reading, now on deciding numbers 4-deep: counter 4, gaps to 17332 s, persistence +882 s and wave-47 censoring, rotation 10/14). DECIDED: rule 1 — with rule 2 as its action half and rule 3 as its logging half.

Measurable check (falsifier): at the next probe record per blocked seat: zero-open y/n, doubled y/n, cumulative escape counter, blocked row's own LANDED state, any DECIDED/repair note. Rule 1 predicts: (a) escapes remain zero-open-seat events and the blocked stock falls only on a row-level note; (b) a non-zero-open blocked seat with claimable work and filed replacement work that fails to land at two consecutive probes refutes the gate for that seat — investigate as dead seat, not as block; (c) any blocked row landing with no DECIDED/repair note between HELP and LANDED is a phantom (kit S01), not a rule win; (d) if git40's counter is ever logged as a boolean, waves 12-45 collapse — use the counter.

## Limits / unscanned scope

- **Hub fields unscanned.** Per-row HELP `at`/ground/round, board `claimed_at`, per-row LANDED seconds inside the wave-45 window and gate states are hub-side, not in this clone (`burst/supervisor.py:102-106` drops the event `at`; measured 2026-12-14). git40's #4 land instant is the tier-B 32 s window only; the 23:13:45-23:14:46Z git commits measured this run are pre-wave-45 study pushes (subjects named in DATA), explicitly not used as land stamps — this resolves the git13-vs-git16 carrier discrepancy at this HEAD in favour of "no wave-45 carrier", without re-labelling git16's push-batch times.
- **Two stamps for git40's HELP, bracket carried.** The git40 chain stamps its round-4 HELP at 2026-12-14T08:44:34Z (`studies/git40-help-escape-resolution-rate-wave12-1214.md:147`, 2026-12-14); the cohort banding places git40 S-only under the 2026-12-14T08:52:39Z stock sweep (git13 Table 2). The 485 s difference is reported as an age bracket [sweep, round-4] at every reading; no claim in this file needs the difference resolved (median comparisons use the conservative end).
- **First gap is cited, not recomputed.** #1→#2 2672-2689 s is carried from the wave-15/wave-28 tier-D legs; recomputing from the published tier-B windows alone gives 2625-2676 s (window endpoints move the gap by ≤51 s). The median-gap finding uses midpoints and is insensitive at that scale; the discrepancy is stated, not hidden.
- **Doubles semantics unscanned** (brief-tier word, undefined in-clone, 2026-12-14 precedent `studies/git11-claimed-to-land-cycle-time-wave16-1214.md:415`); the 15th blocked row's seat is NIC (15 rows / 14 seats). Flag splits are probe-instant associations on n=14, one evening (2026-12-14 to 2026-12-15), censored — never fleet constants, never pooled across waves.
- **Cross-wave sets cited, not re-measured** for other seats (waves 43/46/47 sources in Table 3; wave-46 claimed/todo counts disagree between sibling briefs, so only the blocked15 identity and landing-seat list are used, per git14). git40's counter = 4 is a lower bound on its own chain; whether unrecorded escapes happened in waves without a surviving blocked∩landed reading is unscanned.
- **Scope.** Fleet repo only; one new study file; no engine/bot code, keys, account ids, or network. Sibling wave-45 studies (git13 first cohort, git16 second cohort, git14 row-level) and wave-47 (git19) are cited gap-only; their denominators are not pooled into Table 2.

## Sources (dated; reference date 2026-12-14, persistence leg 2026-12-15)

Age classes per `tools/study_freshness_check.py` (read 2026-12-14): tool sources within 60 days; method sources within 2 years; proven math any age. Every file below verified present in this checkout on 2026-12-14 (wave-47 file 2026-12-15).

| # | Source | Date | Use |
|---|---|---|---|
| S1 | This row's brief (t_261214232718df9c3b): window 2026-12-14T23:17:13Z-23:17:45Z, 12 lands (git11,12,13,14,15,16,23,24,25,40,47,49, proofs PASS); probe claimed27/todo17/blocked15; doubles git1,2,3,4,8,9,10,19,21,27,34,42; zero-open git12,13,14,15,16,23,24,25,40,47,49; blocked15/14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped >=1881 | 2026-12-14 | Tier-B cohort, sets, denominators |
| S2 | `studies/git13-blocked-seat-recovery-wave45-1214.md`: first cohort — 5/14 escaped {git13,14,16,24,40}, 0/15 resolved, flag identity, median stamped age 53113 s (n=11), wave-43 rotation | 2026-12-14 | Cohort context, age ruler, rotation leg |
| S3 | `studies/git16-blocked-seat-recovery-wave45b-1214.md`: second cohort — same 5/14, a/b/c are angles on one instant not samples, tier-M push-batch discussion | 2026-12-14 | Cohort labelling, carrier discrepancy |
| S4 | `studies/git14-help-escape-resolution-rate-wave45-1214.md`: row-level 0/15 at probe and at wave-46 +882 s (identical blocked15); wave-46 landing seats; median bound 53060-53166 s | 2026-12-14 | Persistence leg, median bound, wave-46 rotation |
| S5 | `studies/git19-blocked-seat-recovery-wave47-1214.md`: wave-47 window 2026-12-15T00:01:17Z-00:01:26Z, sole escaper git19 1/14, git40 retained/doubled/non-zero-open, blocked15 persists | 2026-12-15 | Wave-47 non-repetition leg |
| S6 | `studies/git40-blocked-seat-recovery-wave28-1214.md`: git40 escapes #1/#2/#3, gaps 2672-2689 s and 16107-16111 s, age legs, recipe weights/winner 4.85 | 2026-12-14 | Own-seat ledger predecessor |
| S7 | `studies/git40-blocked-seat-recovery-wave15-1214.md`: escape #2, age 18948-18952 s at wave-15 | 2026-12-14 | Ledger #2 |
| S8 | `studies/git40-help-escape-resolution-rate-wave12-1214.md:66-70,147`: resolution = own LANDED flip; round-4 HELP stamp 2026-12-14T08:44:34Z; route≠resolution | 2026-12-14 | Definitions, t_HELP stamp |
| S9 | `studies/git10-help-escape-resolution-rate-wave43-1214.md`: wave-43 routed {git1,10,21}, identical blocked list, HELP-age bands F/A/S/E/W/U | 2026-12-14 | Rotation leg, bands (via S2) |
| S10 | `studies/help-release-outcomes-1210.md:24-27`: DECIDED+re-pass 11/11 landed 2026-12-11, sole leg 1258 s | 2026-12-11 | Only observed resolution mechanism |
| S11 | `studies/git34-pool-health-help-escalation-1212.md:11,36-38`: 7 HELP rows still blocked at census 2026-12-12T10:24:31Z, ages 22.92-22.94 h | 2026-12-12 | Waiting rejects |
| S12 | `tests/test_help_blocked_release_1210.py` (2026-12-11); `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11); `studies/git22-zero-open-seat-detector-1210.md:25` (2026-12-10); `studies/git16-help-escalation-threshold-1210.md:16-24` (2026-12-10) | 2026-12-10/11 | Two-gauge split, zero-open definition, HELP term |
| S13 | `burst/KIT_PREAMBLE.txt:19` (H01, read 2026-12-14); `burst/supervisor.py:102-106` (drops event `at`); `tests/test_fill23_claim_to_land_1210.py` (row-id filed decode, 2026-12-10); `tools/study_freshness_check.py` dating rules | 2026-12-10/14 | Rule under test, NIC proof, decode method |
| S14 | `git log --all` measured this run at HEAD `9f8ddf0` (2026-12-15T00:29:08Z): 0 commits in 2026-12-14T23:17:13Z-23:17:45Z; 12 commits 23:13:45Z-23:14:46Z are pre-wave-45 pushes (git40 wave28 `44bee34` 23:14:04Z among them) | 2026-12-14/15 | Tier-M clock audit, carrier ruling |

Proven math (flagged, not counted): set intersections (B45∩L45 = B45∩Z = B45\doubles = {git13,14,16,24,40}); rates (5/14 = 35.7%, 0/15 = 0%, 5/12 = 41.7%, 10/14 = 71.4%, 4/14 = 28.6%); median of 3 gap midpoints (16109 s) and of stated stamps (53113 s cited); censoring as lower bound; interval arithmetic (18948-18952, 35059, 51874-52391, 53241, 55003, 16107-16111, 17300-17332, 485, 669, 722, 850, 882, 2612 s); flow conservation (blocked15 entries-only across waves 43-47). Dated tally: S1-S14, 2026-12-10 to 2026-12-15, inside the 60-day tool threshold at reference date 2026-12-14/15.

## CHECK

```sh
test -f studies/git40-blocked-seat-recovery-wave45c-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git40-blocked-seat-recovery-wave45c-1214.md) -ge 5 && python3 -m pytest -q
```

Freshness: `python3 tools/study_freshness_check.py studies/git40-blocked-seat-recovery-wave45c-1214.md` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this study file added by this row; the pre-existing harness `opencode.json` edit is restored to HEAD at the end and never staged.

## FILES

studies/git40-blocked-seat-recovery-wave45c-1214.md (new, this file only)
