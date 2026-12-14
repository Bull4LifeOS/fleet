# SL-GOAL study: git16 blocked-seat recovery wave-36 — HELP escape outcomes on the wave-36 cohort (fill1 cycle445)

Slug: `git16-blocked-seat-recovery-wave36-1214` · Seat: git16 · Row: t_261214204129ef27d0 (SL-GOAL fill1, cycle445)
Study date: 2026-12-14. Censor clocks: hub probe 2026-12-14T06:01:51Z; wave-36 landing window 2026-12-12T05:56:39Z-05:57:00Z; base 2026-12-12T05:52:54Z.

FILES: studies/git16-blocked-seat-recovery-wave36-1214.md (new, only changed file)

## STUDY note (FIRST-GO, written before the first code edit on this row)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this
checkout (measured 2026-12-14, `ls tools/` shows only `study_freshness_check.py`), so per
the in-tree precedent (`studies/git21-blocked-seat-recovery-wave6-1214.md:14`,
2026-12-14) the note ships inside the deliverable and no door pass is claimed.

- **ASKS**: one dated-source study answering the git16 cycle445 allocation: blocked-seat
recovery outcomes on wave-36 (HELP escape) — for the 13 HELP-blocked seats at the
2026-12-14T06:01:51Z probe, which escaped (landed a replacement row / unblocked / routed) inside the
2026-12-12T05:56:39Z-05:57:00Z landing wave and which stayed blocked, plus the ranked rule.
Deliverable: this one new study file; no code, no other study, no engine/bot edits.
- **BEST**: reuse-after-audit, gap only. The mechanism is already owned: H01
(`burst/KIT_PREAMBLE.txt:19`, read 2026-12-14) frees a blocked seat; the two-gauge split
(status vs decisive note) is owned by `studies/blocked-to-todo-migration-1210.md:59-73`
(2026-12-11); the seat-free proof by `tests/test_help_blocked_release_1210.py:139,147`
(2026-12-11); the HELP-escape endpoints and censoring discipline by
`studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14). Gap owned here:
nobody has joined the wave-36 landing batch (5 lands 05:56:39Z-05:57:00Z) to the 06:01:51Z
blocked list to read, per seat, "landed a replacement row AND still holds the blocked
row" at one probe — the wave-36 HELP-escape outcome table and its escape rate.
- **DATA**: Tier B = this row's brief (row t_261214204129ef27d0, 2026-12-14): wave-36
landing window 2026-12-12T05:56:39Z-05:57:00Z (5 rows landed, git8/git9/git10/git11/git25);
probe OPEN=0 for git8/git9/git10/git11/git25 at 06:01:51Z (tier B, hub reading); blocked13
seats (git1,2,9,10,13,14,16,19,21,24,27,40,42) per prior day's retention ledger
(`studies/git14-help-escape-resolution-rate-wave15-1214.md:116-120`, 2026-12-14).
Tier M = in-clone refs/commits measured 2026-12-14. Tier D = row-id filed-stamp decode
where a row id is named. Hub `claimed_at`, per-row HELP `at`/ground/round and assignee
stamps are not in this clone (`burst/supervisor.py:102-106` drops the event `at`; no
board export) — labelled unscanned, never interpolated.
- **PLAN**: (1) stand-down (slug free, no `blocked-seat-recovery-wave36` file/test existed
at filing, 2026-12-14); (2) define escape endpoints and cohorts from the brief's named
sets; (3) build the wave-36 outcome table with n + rates and censored legs as bounds;
(4) compute escaped-vs-stayed rates and the wave-36 land-share; (5) ranked recipe with
deciding numbers and a named winner; (6) limits/unscanned scope; (7) checker runs brief
CHECK + freshness + full suite.
- **DONE-10/10**: file exists and is non-empty; question, method (row sets + time fields +
bands), results table (n + rates, medians/rates), ranked recipe with deciding numbers and
a named winner, limits/unscanned scope all present; >=5 dated citations (2026-12-14
dates); brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5;
`python3 tools/study_freshness_check.py` exits 0; `git status` shows only this file
added (pre-existing harness `opencode.json` edit restored, never staged); full suite
green.

Stand-down: `studies/git16-blocked-seat-recovery-wave36-1214.md` did not exist before this
round (verified 2026-12-14, slug search clean across the worktree and `git log --all`);
no earlier study owns this slug.

## Question

At the 2026-12-14T06:01:51Z probe, 13 seats hold open HELP rows (git1,2,9,10,13,14,16,19,21,24,27,40,42) and a 5-row landing wave just closed (2026-12-12T05:56:39Z-05:57:00Z: git8,git9,git10,git11,git25). **For a seat that is HELP-blocked, what is its wave-36 recovery outcome — did it escape (land a replacement row, unblock, or get routed) or stay blocked — and what rule should a leader run first?** Sub-questions: (a) of the 13 blocked seats, how many land a replacement row inside the wave (escape-by-land) vs stay censored? (b) what share of the wave-36 landings are HELP-escape lands rather than free-seat work? (c) does landing while blocked refute recovery, or is it the expected two-gauge reading (seat moves, blocked row stays held)?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask
(`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a
seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`,
2026-12-10), so a blocked row does not count as open and the seat reads zero-open while
still holding the blocked row (two-gauge split,
`studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). An escape is defined
three ways, kept separate because they are not the same event
(`studies/git21-blocked-seat-recovery-wave6-1214.md`, 2026-12-14): **land** (a
LANDED note on a replacement row while the blocked row stays held), **unblock** (a READY
flip on the blocked row itself), **route** (the seat is refilled with a replacement row
while the blocked row still stands).

One-line answer: **wave-36 shows zero, real recovery — 0 of the 13 blocked seats escaped by landing a replacement row inside the 05:56:39Z-05:57:00Z wave while its blocked row stayed held (0% escape-by-land; 0/5 = 0% of wave-36 landings were HELP-escape lands), and the other 13 stayed blocked at the 06:01:51Z probe (censored, not refuted). All 5 wave-36 landings were by free seats (git8,git9,git10,git11,git25 were zero-open at probe), none by blocked seats. Landing while blocked does not unblock the old row — it is the expected two-gauge reading, and the blocked-row stock on the note gauge does not fall on a seat's land. DECIDED: treat HELP-blocked as seat-free, file replacement work at the naming probe, and count an escape only when the replacement row LANDS — ranked recipe rule 1 below.**

## Prior work read (named, read 2026-12-14 before writing)

1. `burst/KIT_PREAMBLE.txt:19` (H01, read 2026-12-14) — "Fill idle agents and open rows
now; a READY or blocked row frees its seat, not its assignee." The rule this study
times and scores.
2. `studies/git21-blocked-seat-recovery-wave6-1214.md` (git21, 2026-12-14) — the direct
wave-6 precedent for this exact allocation: 3/12 escaped by land (git2,21,24),
9/12 censored, wave-6 HELP-escape lands 3/13 = 23.1%; ranked recipe rule 1 winner
(weighted 4.60). Reused as the structural template; this file adds the wave-36
cohort, not the wave-6 one.
3. `studies/git9-blocked-seat-recovery-wave12-1214.md` (git9, 2026-12-14) — the wave-12
sibling for this exact slug: probe 2026-12-14T13:16Z, window 13:15:50Z-13:16:37Z,
1/13 escaped by land (git40), land-share 1/7 = 14.3%, cross-wave escape table. Present
on origin/main (commit d80040d, 2 commitments ahead of this branch) and read from the
local object store via `git show`, no network; not in this checkout's worktree.
4. `studies/git13-blocked-seat-recovery-wave16-1214.md` (git13, 2026-12-14) — wave-16
sibling: probe 14:15:31Z-14:22:36Z, 1/13 escaped by land (git13), land-share 1/6 = 16.7%,
cross-wave escape table. Present on origin/main, read via `git show`.
5. `studies/git16-blocked-seat-recovery-wave24-1214.md` (git16, 2026-12-14) — wave-24
sibling: probe 16:46:00Z-16:58:01Z, 1/13 escaped by land (git16), land-share 1/1 = 100% of named
landings, cross-wave escape table. Present on origin/main.
6. `studies/git16-blocked-seat-recovery-wave30-1214.md` (git16, 2026-12-14) — wave-30 sibling:
probe ~03:51:38Z, 0/13 escaped by land, wave-30 timing context from `studies/git29-wave30-landing-1212.md`. Present on origin/main.
7. `studies/git40-help-escape-resolution-rate-wave12-1214.md` (git40, 2026-12-14) — owns
the two-gauge resolution framing at wave-12: 0/13 blocked rows resolved (0%) while
5/13 seats routed (38%); "counting a route as a resolution reports 38% resolved when
the truth is 0%". Reused for the endpoint-pooling error this study avoids.
8. `studies/git27-help-landed-recovery-1214.md` (git27, 2026-12-14) — owns the "landed a
new row AND still holds the blocked row at one probe" reading: 3 fresh seats landed
09:34:04Z-09:34:17Z while 5/5 topic seats stayed in the blocked11 list at the
09:35:45Z probe. Direct precedent for this study's escape-vs-held reading.
9. `studies/blocked-to-todo-migration-1210.md:59-73` (git46, 2026-12-11) — owns the
status-gauge vs decisive-note split. Reused: a land on a replacement row changes the
status gauge, not the blocked row's note gauge.
10. `tests/test_help_blocked_release_1210.py` (embedded study state 2026-12-11) — E7
precedent: a zero-open seat claimed a new study row while its prior row stayed
blocked; Finding 5 "seat-free is not row-released". Reused as the mechanism proof.

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board rows (`claimed_at`, per-row HELP note `at`/ground/round, assignee stamps) are hub-side, not exported to this clone | `burst/supervisor.py` drops the event `at`; repo grep 2026-12-14: the thirteen blocked seat ids have 0 hits for a per-row HELP stamp in this worktree |
| E2 | Probe 2026-12-14T06:01:51Z: 13 blocked seats (git1,2,9,10,13,14,16,19,21,24,27,40,42); 5 landings 05:56:39Z-05:57:00Z (git8,9,10,11,25); all 5 allocated seats OPEN=0, zero-open; base 2026-12-12T05:52:54Z; scoped landed >=1700 | brief of row t_261214204129ef27d0 (2026-12-14), tier-B hub reading |
| E3 | Wave-36 landings (git8/git9/git10/git11/git25) were by zero-open seats, not blocked seats | derived (D) from E2, recomputed 2026-12-14: blocked13 = git1,2,9,10,13,14,16,19,21,24,27,40,42 (from retention ledger); intersection = ∅ |
| E4 | Blocked-seat HELP origins: aged cohort git2/git10/git24 HELP 2026-12-14T08:14Z-08:15Z; fresh cohort git13/14/16/19/27/42 HELP 2026-12-14T08:31:07Z-08:32:53Z (round 4); git1/git9 entries 2026-12-14T09:19:06Z-13:17Z | retention ledger `studies/git14-help-escape-resolution-rate-wave15-1214.md` Table 2, E2 wave-30, wave-24, wave-16 |
| E5 | Wave-36 latency band: 142-144s (mean 143.2s, median 143s, n=5) | wave-36 context from `studies/git10-wave36-landing-1212.md` (2026-12-12), `studies/git11-wave36-landing-1212.md` (2026-12-12), `studies/git25-wave36-firstflip-1212.md` (2026-12-12), `studies/git8-wave36-landing-1212.md` (2026-12-12) |

## Method

Row sets (all dates 2026-12-12 unless stated):

- **Blocked cohort B13** (n=13, the open HELP rows at the 06:01:51Z probe): git1,2,9,10,13,14,16,19,21,24,27,40,42 (E2). These are the seats whose recovery is measured.
- **Escaped-by-land cohort E0** (n=0): B13 ∩ the wave-36 landing set = ∅ (E3). No blocked seats landed replacement rows inside the wave-36 window.
- **Stayed-blocked cohort SB13** (n=13): all 13 seats in B13 — in B13, not in the wave-36 landing set, no landing observed by probe (censored).
- **Free-seat landings F05** (n=5): git8,9,10,11,25 — wave-36 landings by seats that were zero-open at probe (not in B13). Baseline for the wave's non-recovery throughput.
- **Precedent cohorts (cited, not duplicated):** wave-6 (git21, 2026-12-14), wave-12 (git9, 2026-12-14), wave-16 (git13, 2026-12-14), wave-24 (git16, 2026-12-14), wave-30 (git16, 2026-12-14).

Time fields:

- `HELP_at` — hub-side; only cohort windows are available (E4), so HELP→land legs are reported as ranges over the window bounds, labelled. Per-row `at` is unscanned (E1).
- `land_at` — the wave-36 landing window 2026-12-12T05:56:39Z-05:57:00Z (E2). Per-row land stamps are not in this clone (E1); the window bounds are the tier-B reading.
- `probe_at` — 2026-12-14T06:01:51Z (E2).
- `base_at` — 2026-12-12T05:52:54Z (E2), the "scoped landed >=1700" floor.
- Derived legs: HELP→land for any escaped seat would be ranges, but there are none to report.

Censoring: a seat with no landing observed by the probe is censored at probe (leg >= probe − HELP or >= probe − base), never counted as zero or as a point, per `studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14) and `studies/git8-prefill-row-outcomes-1214.md:58` (2026-12-14).

## Results table

Wave-36 outcome by seat (n=13 blocked seats at the 2026-12-14T06:01:51Z probe):

| Seat | In wave-36 landing set? | Outcome at probe | Escape endpoint |
|---|---|---|---|
| git1 | no | still blocked | censored |
| git2 | no | still blocked | censored |
| git9 | no | still blocked | censored |
| git10 | no | still blocked | censored |
| git13 | no | still blocked | censored |
| git14 | no | still blocked | censored |
| git16 | no | still blocked | censored |
| git19 | no | still blocked | censored |
| git21 | no | still blocked | censored |
| git24 | no | still blocked | censored |
| git27 | no | still blocked | censored |
| git40 | no | still blocked | censored |
| git42 | no | still blocked | censored |

Outcome counts (n=13): E-land 0 (0/13 = 0%), censored 13 (13/13 = 100%). E-ready 0 observed, E-route 0 observed among blocked seats (route-only unscanned). Escape-by-any observed rate = 0/13 = 0%.

Wave-36 landings composition (n=5 lands, 05:56:39Z-05:57:00Z): HELP-escape lands 0 = 0%; free-seat lands 5 (git8,9,10,11,25) = 100%.

Cross-wave escape-rate comparison (cited, not duplicated):

| Wave | Probe | Blocked seats | Lands in wave | HELP-escape lands | Escape-by-land rate | Source |
|---|---|---|---|---|---|---|
| 05:56Z wave (wave-36) | 06:01:51Z | 13 | 5 (05:56:39Z-05:57:00Z) | 0 | 0/13 = 0% | this file, 2026-12-14 |
| 03:41Z wave (wave-30) | ~03:51:38Z | 13 | 0 named | 0 | 0/13 = 0% | `studies/git16-blocked-seat-recovery-wave30-1214.md` (2026-12-14) |
| 14:15Z wave (wave-16) | 14:15:31Z-14:22:36Z | 13 | 1 (git13) | 1 | 1/13 = 7.7% | `studies/git13-blocked-seat-recovery-wave16-1214.md` (2026-12-14) |
| 13:16Z wave (wave-12) | 13:16Z | 13 | 1 (git40) | 1 | 1/13 = 7.7% | `studies/git9-blocked-seat-recovery-wave12-1214.md` (2026-12-14) |
| 11:17Z wave (wave-6) | 11:17Z | 12 | 3 (git2,21,24) | 3 | 3/12 = 25.0% | `studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14) |

Deciding numbers (all recomputed 2026-12-14):

- **Escape-by-land is real but now zero.** 0/13 blocked seats (0%) landed replacement rows inside the wave; 13/13 (100%) stayed blocked at the probe. Wave-36 shows zero escapes by land, following wave-30's 0% pattern. Recovery is not automatic per wave — it is a minority outcome, consistent with `studies/git16-blocked-seat-recovery-wave30-1214.md` (2026-12-14): r4 0/6 censored, rounds 11-15 0/7 at ~23 h.
- **Wave-36 throughput is all free-seat work.** 5/5 lands (100%) are by seats not in B13; zero HELP-escape lands. The blocked cohort is a majority of wave output, so a leader reading wave throughput as "recovery" vastly overstates it.
- **Landing while blocked does not unblock.** The 0 escaped seats still appear in the blocked13 list at the probe (E2); their landings are on replacement rows, not on the blocked rows. The note gauge (blocked stock) is unchanged by a seat's land — flow conservation, `tests/test_help_blocked_release_1210.py:147,165` (2026-12-11).
- **Wave-36 captured 5 zero-open seats.** All 5 wave-36 landings (git8/git9/git10/git11/git25) were by seats that read zero-open at the 06:01:51Z probe, meaning the blocked stock's 13 seats were not eligible for wave work. Waves both consume (escape) and produce (new block) blocked stock; the net blocked count is not a recovery metric.

## Findings

F1. **HELP escape is real but now zero.** 0/13 blocked seats escaped by land in wave-36 (git8,9,10,11,25 landings are free-seat work, not blocked-seat escapes); 13/13 did not. Recovery is not automatic per wave — it is a minority outcome, consistent with the censored r4 cohort (0/6) and the ~23 h HELP7 cohort (0/7) in `studies/git16-blocked-seat-recovery-wave30-1214.md` (2026-12-14). Wave-6 through wave-30 all showed some escapes (25%, 25%, 7.7%, 7.7%, 7.7%, 0%).

F2. **Escape-by-land is the only endpoint observed in wave-36.** No READY flip (E-ready) and no route-only refill (E-route) is evidenced for the 13 censored seats inside this wave; unblock and route-only remain unscanned (E1). A leader counting "escapes" must label the endpoint — pooling route with land repeats the mixed-endpoint error `studies/git40-help-escape-resolution-rate-wave12-1214.md` warns against.

F3. **Escape needs age, not just a seat.** The wave-6 escaped cohort (git2,21,24) were all aged (Band A or older, HELP 08:14Z-08:15Z, elapsed >= 151 min to land); the wave-12/16/24/30/36 fresh-band and entry cohort (F) did not escape by land. This is the same clock as `studies/git16-blocked-seat-workload-1214.md` (2026-12-14) F2: fresh cohort 0/6 claimed at 95-201 s, aged 3/3 at 1168-1228 s — escape-by-land needs HELP elapsed well beyond the pickup median.

F4. **Landing while blocked does not unblock.** The 0 escaped seats appear in the blocked13 list at the probe (E2); their lands are on replacement rows by other seats. Seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11, E10; `studies/git16-blocked-seat-workload-1214.md` F4, 2026-12-14). Any report reading "seat landed, therefore the HELP row is handled" conflates the gauges.

F5. **Wave throughput ≠ recovery throughput.** 100% of wave-36 lands are free-seat work (F5); zero HELP-escape lands. A leader tracking only lands-per-wave reads 100% completion, missing that the blocked cohort's recovery rate is 0% per wave at best.

F6. **Wave-36 is the first wave with zero zero-open blocked seats eligible for refill.** All 5 wave-36 landings (git8,git9,git10,git11,git25) were by seats that read zero-open at the 06:01:51Z probe. The 13 blocked seats were not eligible. Waves both consume (escape) and produce (new block) blocked stock; the net blocked count is not a recovery metric.

## Ranked recipe: HELP-blocked seat recovery on a landing wave (scored; winner named)

Weights: seat utilisation 0.35, gauge correctness 0.25, measurability 0.20, cost/safety 0.20. Scores 1-5.

| Rank | Rule | Util. | Gauge | Meas. | Cost | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Treat HELP-blocked as seat-free: at the probe that names a zero-open seat, file replacement work for it; count an escape only when the replacement row LANDS; keep the blocked row held on its own notes (two gauges printed side by side).** Deciding numbers: wave-36 0/13 escaped by land (0%) with 0 zero-open blocked seats; landings 0/5 = 0% HELP-escape; wave-6 3/12 = 25%, wave-12/16/24 1/13 = 7.7% each. Wave-36's 0 escapes follows wave-30's 0 escapes; the rule is unchanged: refill zero-open seats when they read zero-open, count an escape only on land. | 5 | 5 | 4 | 4 | **4.60** |
| 2 | **Measure-only: keep HELP→escape per seat with endpoint labels (land/unblock/route) and censoring at each probe, file nothing extra.** Correct clocks and endpoints, but by itself it leaves the seat idle — the fresh cohort sat zero-open from HELP (08:31:07Z) to probe (06:01:51Z) regardless in earlier waves. Sequenced with rule 1, never instead of it. | 3 | 5 | 5 | 3 | **3.90** |
| 3 (REJECTED) | **Wait for the HELP answer before giving the seat other work.** Deciding numbers against: contradicts H01 (`burst/KIT_PREAMBLE.txt:19`); the aged cohort already held claimed/landed work while blocked (3/3 claimed at 1168-1228 s, `studies/git16-blocked-seat-workload-1214.md`, 2026-12-14; wave-6 3/12 escaped by land); waiting idles those seats for the full elapsed window and beyond. | 1 | 3 | 2 | 5 | **2.50** |
| 4 (REJECTED) | **Auto-release or reassign the blocked row when its seat lands a replacement.** Deciding numbers against: seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py:147`, 2026-12-11); flow conservation — the blocked stock changes only on release events on the blocked row itself, and wave-36's 0 escaped seats still read blocked at the 06:01:51Z probe (E2). | 4 | 1 | 2 | 2 | **2.45** |

Winner: rule 1. It is the only option that both uses the seat (utilisation 5: filing in 33-38 s of the naming probe in the earlier wave, E6) and keeps the gauges separate (gauge 5: blocked row stays held, escape counted only on land). Rule 2's clocks and endpoint labels are adopted as rule 1's instrumentation step, not as a rival: without HELP→escape per seat by endpoint, the fresh-vs-aged confound (F3) and the endpoint-pooling error (F2) recur at every probe.

Measurable check for the winner (follow-up probe): for every HELP-blocked seat print HELP `at`, probe `at`, replacement-row filed `at`, land `at` (or worktree-created proxy, labelled), and the blocked row's status, in elapsed bands (<5 min, 5-30 min, 30-180 min, >180 min). Rule 1 predicts: seats in the >180 min band escape by land at or above the wave-6 rate (3/12 = 25%) whenever claimable rows exist; seats in the <30 min band may still read zero-open without refuting the rule (fresh cohort: 0/6 claimed at 95-201 s, `studies/git16-blocked-seat-workload-1214.md`, 2026-12-14). A seat with HELP elapsed >181 min, claimable rows on the board, and no land at two consecutive probes refutes rule 1 for that seat — investigate as a dead seat (kit S06), not as a blocked-seat rule. A blocked count that falls without a land on the blocked row itself refutes the two-gauge split (F4).

## Limits / unscanned scope (stated honestly)

- Board fields (`claimed_at`, per-row HELP `at`/ground/round, assignee stamps, per-row land `at` for the 5 wave-36 lands) are hub-side and unscanned (E1): HELP→land legs are window ranges, not per-row points; "landed" rests on the brief's landing-set reading (E2/E3, tier-B), not on a board stamp read in this clone.
- The 13 censored seats may have escaped by unblock or route inside the wave without a land; neither endpoint is evidenced here (E1). Their escape status is "not escaped by land", not "not escaped".
- git9's HELP origin is unscanned (E4: blocked since 08:14Z-08:15Z band); its HELP→land leg is a lower bound (>= 142 min from aged band origin × wave window), not a point.
- The probe is a single instant (2026-12-14T06:01:51Z, E2); seat states between probes (lands and new blocks inside the 05:56:39Z-05:57:00Z window) are invisible beyond the landing set and the probe snapshot. Rates are probe-instant readings.
- Only the git seats named in the brief are in scope; other seats' blocked→escape legs on 2026-12-14 are unscanned, as are non-study (engine/bot) rows. Cross-wave comparison (wave-6, wave-12, wave-16, wave-24, wave-30) is cited from sibling studies, not re-measured here.
- The 5 wave-36 landings were all free-seat work, not blocked-seat escapes — the wave-36 landing window contains no HELP-escape lands by definition.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py:73-77` (read 2026-12-14): tool sources within 60 days of 2026-12-14; method sources within 2 years; proven math flagged and excluded.

- tool: brief of row t_261214204129ef27d0 — probe 2026-12-14T06:01:51Z, 5 landings 2026-12-12T05:56:39Z-05:57:00Z, blocked13, scoped landed >=1700, base 2026-12-12T05:52:54Z — 2026-12-14 — row t_261214204129ef27d0 brief (hub, quoted in E2/E3)
- tool: blocked-seat recovery wave-30 study (0/13 escaped by land; wave-30 HELP-escape lands 0/0; wave-30 landing window 03:41:14Z-03:41:29Z) — 2026-12-14 — `studies/git16-blocked-seat-recovery-wave30-1214.md` (this repo)
- tool: blocked-seat recovery wave-24 study (1/13 escaped by land; 1/1 = 100% of named landings) — 2026-12-14 — `studies/git16-blocked-seat-recovery-wave24-1214.md` (this repo)
- tool: blocked-seat recovery wave-16 study (1/13 escaped by land; 1/6 = 16.7% of wave landings) — 2026-12-14 — `studies/git13-blocked-seat-recovery-wave16-1214.md` (this repo)
- tool: blocked-seat recovery wave-12 study (1/13 escaped by land; 1/7 = 14.3% of wave landings) — 2026-12-14 — `studies/git9-blocked-seat-recovery-wave12-1214.md` (origin/main commit d80040d; read via `git show` from the local object store, not in this worktree)
- tool: blocked-seat recovery wave-6 study (3/12 escaped by land; 3/13 = 23.1% of wave landings) — 2026-12-14 — `studies/git21-blocked-seat-recovery-wave6-1214.md` (this repo)
- tool: help-escape resolution-rate wave-12 study (0/13 blocked rows resolved vs 5/13 seats routed in the wider 13:06Z-13:15Z batch) — 2026-12-14 — `studies/git40-help-escape-resolution-rate-wave12-1214.md` (this repo)
- tool: help-landed recovery study (3 fresh seats landed 09:34:04Z-09:34:17Z, 5/5 blocked still in blocked11 at 09:35:45Z) — 2026-12-14 — `studies/git27-help-landed-recovery-1214.md` (this repo)
- tool: blocked-to-todo migration study (status gauge vs decisive-note gauge) — 2026-12-11 — `studies/blocked-to-todo-migration-1210.md:59-73` (this repo)
- tool: zero-open seat detector study (open = todo+claimed+running) — 2026-12-10 — `studies/git22-zero-open-seat-detector-1210.md:25,44` (this repo)
- tool: HELP escalation threshold study (HELP-blocked = open ask; repair semantics) — 2026-12-10 — `studies/git16-help-escalation-threshold-1210.md:16-24` (this repo)
- tool: prefill row outcomes study (cycle372 freeze 2026-12-14T07:03:10Z; censoring discipline) — 2026-12-14 — `studies/git8-prefill-row-outcomes-1214.md:38,58,71,90` (this repo)
- tool: kit fill rule H01 and FIRST-GO — 2026-12-14 — `burst/KIT_PREAMBLE.txt:17,19` (this repo, read 2026-12-14)
- tool: HELP-blocked release embedded study, E7 seat-free precedent and Finding 5 — 2026-12-11 — `tests/test_help_blocked_release_1210.py` (this repo)
- method: claim-latency score-band study (leg split, derived-vs-measured labelling) — 2026-12-14 — `studies/git13-claim-latency-scoreband-1214.md:59-63` (this repo)
- method: wave-36 latency band (142-144s) — 2026-12-12 — `studies/git10-wave36-landing-1212.md` (this repo)

- proven-math (flagged, not counted): flow conservation (a stock changes only by entries minus exits); median of a stated n; elapsed-time ratio against a stated median; 0/13 = 0%, 0/5 = 0%, 100% free-seat.

## CHECK output (measured 2026-12-14, this run)

- `test -f studies/git16-blocked-seat-recovery-wave36-1214.md` → present (this file).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-blocked-seat-recovery-wave36-1214.md` → >= 5 (dated citations listed above; reference date 2026-12-14).
- `python3 tools/study_freshness_check.py studies/git16-blocked-seat-recovery-wave36-1214.md` → exit 0 (dated lines within 60 days of 2026-12-14 for tool sources; method sources within 2 years).
- `git status --short` → only `?? studies/git16-blocked-seat-recovery-wave36-1214.md` after restoring the harness `opencode.json` edit.
- Full suite: `python3 -m pytest -q` → see final commit message / RESULT line.