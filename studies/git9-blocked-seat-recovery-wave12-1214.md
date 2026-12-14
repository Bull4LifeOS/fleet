# SL-GOAL study: git9 blocked-seat recovery wave-12 — HELP escape outcomes on the wave-12 cohort (fill7 cycle403)

Slug: `git9-blocked-seat-recovery-wave12-1214` · Seat: git9 · Row: t_261214132042b62e95 (SL-GOAL fill7, cycle403)
Study date: 2026-12-14. Censor clocks: hub probe 2026-12-14T13:16Z; wave-12 landing window 2026-12-14T13:15:50Z-13:16:37Z; base floor 2026-12-14T13:11:25Z.

FILES: studies/git9-blocked-seat-recovery-wave12-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this checkout (measured 2026-12-14, `ls tools/` shows only `study_freshness_check.py`), so per the in-tree precedent (`studies/git21-blocked-seat-recovery-wave6-1214.md`, 2026-12-14, §STUDY note) the note ships inside the deliverable and no door pass is claimed. No separate GATES file is kept: done-when 3 allows only this one study file in git status.

- **ASKS:** One dated-source study answering the git9 cycle403 allocation: blocked-seat recovery outcomes on wave-12 (HELP escape) — for the 13 HELP-blocked seats at the 2026-12-14T13:16Z probe, which escaped (landed a replacement row / unblocked / routed) inside the 2026-12-14T13:15:50Z-13:16:37Z landing wave and which stayed blocked, plus the ranked rule. Deliverable: this one new study file; no code, no other study, no engine/bot edits.
- **BEST:** Reuse-after-audit, gap only. The mechanism is already owned: kit H01 (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-14) frees a blocked seat; the two-gauge split (status vs decisive note) is owned by `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11); the HELP-escape endpoints and censoring discipline by `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14) and `studies/git27-help-landed-recovery-1214.md` (2026-12-14); the help-blocked release precedent by `tests/test_help_blocked_release_1210.py` (2026-12-11). Gap owned here: nobody has joined the wave-12 landing batch (7 lands 13:15:50Z-13:16:37Z) to the 13:16Z blocked list to read, per seat, "landed a replacement row AND still holds the blocked row" at one probe — the wave-12 HELP-escape outcome table and its escape rate. Sibling fill7 rows (git11,18,31,35,36,40) carry their own studies; git40's own allocation is `help-escape-resolution-rate-wave12` — cited as context, never duplicated (brief: gap-only vs theirs; do not edit their rows).
- **DATA:** Tier B = this row's brief (probe 2026-12-14T13:16Z; 7 landings 13:15:50Z-13:16:37Z: git3,11,18,31,35,36,40, proofs PASS; git9 newly HELP-blocked; blocked13 = git1,2,9,10,13,14,16,19,21,24,27,40,42; at-probe claimed24/todo22/blocked13, doubles git1,2,5,10,13,14,16,19,21,24,27,42, zero-open git9,11,18,31,35,36,40; base 13:11:25Z; scoped landed >=1741). Tier M = in-clone commits/reflogs measured 2026-12-14. Tier D = row-id filed-stamp decode where a row id is named. Hub `claimed_at`, per-row HELP `at`/ground/round and assignee stamps are not in this clone (`burst/supervisor.py` drops the event `at`; no board export) — labelled unscanned, never interpolated.
- **PLAN:** (1) stand-down (slug free, no `blocked-seat-recovery-wave12` file/test existed at filing, 2026-12-14; verified below); (2) define escape endpoints and cohorts from the brief's named sets; (3) build the wave-12 outcome table with n + rates and censored legs as bounds; (4) compute escaped-vs-stayed rates and the wave-12 land-share; (5) ranked recipe with deciding numbers and a falsifier; (6) limits/unscanned scope; (7) checker runs brief CHECK + freshness + full suite.
- **DONE-10/10:** file exists and is non-empty; question, method (row sets + time fields + bands), results table (n + rates, median bound), ranked recipe with deciding numbers and a named winner, limits/unscanned scope all present; >=5 dated citations (2026-12-14 dates); brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `git status` shows only this file added (pre-existing harness `opencode.json` edit restored, never staged); full suite green.

Stand-down: `studies/git9-blocked-seat-recovery-wave12-1214.md` did not exist before this round (verified 2026-12-14, slug search clean); no earlier study owns this slug. Sibling fill7 rows (git11,18,31,35,36,40) are separate files with separate row ids — cited as context only, never duplicated (brief: gap-only vs theirs).

## Question

At the 2026-12-14T13:16Z probe, 13 seats hold open HELP rows (git1,2,9,10,13,14,16,19,21,24,27,40,42) and a 7-row landing wave just closed (13:15:50Z-13:16:37Z: git3,11,18,31,35,36,40) with git9 newly blocked on top. **For a seat that is HELP-blocked, what is its wave-12 recovery outcome — did it escape (land a replacement row, unblock, or get routed) or stay blocked — and what rule should a leader run first?** Sub-questions: (a) of the 13 blocked seats, how many land a replacement row inside the wave (escape-by-land) vs stay censored? (b) what share of the wave-12 landings are HELP-escape lands rather than free-seat work? (c) does landing while blocked refute recovery, or is it the expected two-gauge reading (seat moves, blocked row stays held)?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask (`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked row does not count as open and the seat reads zero-open while still holding the blocked row (two-gauge split, `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). An escape is defined three ways, kept separate because they are not the same event (`studies/git24-help-escape-resolution-rate-wave6-1214.md`, 2026-12-14): **land** (a LANDED note on a replacement row while the blocked row stays held), **unblock** (a READY flip on the blocked row itself), **route** (the seat is refilled with a replacement row while the blocked row still stands).

One-line answer: **wave-12 shows thin, real recovery — exactly 1 of the 13 blocked seats (git40) escaped by landing a replacement row inside the 13:15:50Z-13:16:37Z wave while its blocked row stayed held (7.7% escape-by-land; 1/7 = 14.3% of wave-12 landings were HELP-escape lands), 1 seat (git9) newly entered HELP during the wave, and the other 11 stayed blocked at the 13:16Z probe (censored, not refuted). Landing while blocked does not unblock the old row — it is the expected two-gauge reading, and the blocked-row stock on the note gauge does not fall on a seat's land. DECIDED: treat HELP-blocked as seat-free, file replacement work at the naming probe, and count an escape only when the replacement row LANDS — same ranked rule 1 as the wave-6 precedent, re-scored on wave-12 deciding numbers below.**

## Prior work read (named, read 2026-12-14 before writing)

1. `burst/KIT_PREAMBLE.txt:19` (H01, read 2026-12-14) — "Fill idle agents and open rows now; a READY or blocked row frees its seat, not its assignee." The rule this study times and scores.
2. `studies/git21-blocked-seat-recovery-wave6-1214.md` (git21, 2026-12-14) — the direct wave-6 precedent for this exact allocation: 3/12 escaped by land, 9/12 censored, wave-6 HELP-escape lands 3/13 = 23.1%; ranked recipe rule 1 winner. Reused as the structural template; this file adds the wave-12 cohort, not the wave-6 one.
3. `studies/git24-help-escape-resolution-rate-wave6-1214.md` (git24, 2026-12-14) — owns the escape-endpoint definitions (land/unblock/route) and the censoring discipline (absent stamp ⇒ bound, never interpolated). Reused for endpoints and censoring.
4. `studies/git27-help-landed-recovery-1214.md` (git27, 2026-12-14) — owns the "landed a new row AND still holds the blocked row at one probe" reading: 3 fresh seats landed 09:34:04Z-09:34:17Z while 5/5 blocked seats stayed in the blocked11 list at the 09:35:45Z probe. Direct precedent for this study's F-vs-escape reading.
5. `studies/blocked-to-todo-migration-1210.md:59-73` (git46, 2026-12-11) — owns the status-gauge vs decisive-note split. Reused: a land on a replacement row changes the status gauge, not the blocked row's note gauge.
6. `studies/git22-zero-open-seat-detector-1210.md:25,44` (git22, 2026-12-10) — owns the zero-open definition and H01-as-fill-rule. Reused for the open gauge.
7. `studies/git16-help-escalation-threshold-1210.md:16-24` (git16, 2026-12-10) — owns HELP-blocked = open ask and repair (reset event) semantics. Reused for terms.
8. `tests/test_help_blocked_release_1210.py` (embedded study state 2026-12-11) — E7 precedent: a zero-open seat claimed a new study row while its prior row stayed blocked; Finding 5 "Seat-free is not row-released". Reused as the mechanism proof.
9. `studies/git8-prefill-row-outcomes-1214.md:38,58,71,90` (git8, 2026-12-14) — owns the cycle372 freeze discipline and censoring (unobserved legs as lower bounds, never points). Reused for freeze discipline.
10. Searched and absent in this checkout: any prior `studies/*blocked-seat-recovery-wave12*` file and any study joining the wave-12 landing batch to the 13:16Z blocked list (slug search this run, 2026-12-14); this row's slug was free before the edit. NOTE: `git21-blocked-seat-recovery-wave6-1214.md` cites `git40-help-escape-latency-1214`, `git16-blocked-seat-workload-1214`, `git42-blocked-row-recovery-rate-1214`, `git14-blocked-plus-landed-seat-1214` as if present — none exist in this tree (verified 2026-12-14); this study cites only files proven present to keep every claim traceable.

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board rows (`claimed_at`, per-row HELP note `at`/ground/round, assignee) are hub-side, not exported to this clone | `burst/supervisor.py` drops the event `at`; repo grep 2026-12-14: the thirteen blocked seat ids have 0 hits for a per-row HELP stamp in this worktree tree |
| E2 | Probe 2026-12-14T13:16Z: 13 blocked seats (git1,2,9,10,13,14,16,19,21,24,27,40,42); 7 landings 13:15:50Z-13:16:37Z (git3,11,18,31,35,36,40, proofs PASS); git9 newly HELP-blocked; at-probe claimed24/todo22/blocked13; doubles git1,2,5,10,13,14,16,19,21,24,27,42; zero-open git9,11,18,31,35,36,40; base 13:11:25Z; scoped landed >=1741 | brief of row t_261214132042b62e95 (2026-12-14), tier-B hub reading |
| E3 | Intersection of blocked13 and the 7 wave-12 landings = {git40} (1 seat); the other 6 landings are free-seat work (git3,11,18,31,35,36); git9 is in blocked13 but NOT in the landing set | derived (D) from E2, recomputed 2026-12-14 |
| E4 | Among blocked13, the duplicate-row-flagged seats at probe are git1,2,10,13,14,16,19,21,24,27,42 (11 of 13); the only two non-flagged blocked seats are git9 (newly blocked) and git40 (the escapee) | derived (D) from E2, recomputed 2026-12-14 |
| E5 | Wave-6 precedent: 3/12 blocked seats escaped by land (git2,21,24) inside 10:46Z-11:15Z; wave-6 HELP-escape lands 3/13 = 23.1%; 9/12 censored; landings 10/13 = 76.9% free-seat | `studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14), tier-B probe reading |
| E6 | Help-landed precedent: 3 fresh seats landed 2026-12-14T09:34:04Z-09:34:17Z while all 5 topic seats stayed in the blocked11 list at the 2026-12-14T09:35:45Z probe | `studies/git27-help-landed-recovery-1214.md` (2026-12-14), tier-B probe reading |
| E7 | Precedent: a zero-open seat claimed a new study row while its prior row stayed blocked (2026-12-11 snapshot) | `tests/test_help_blocked_release_1210.py` (2026-12-11) |

## Method

Row sets (all dates 2026-12-14 unless stated):

- **Blocked cohort B13** (n=13, the open HELP rows at the 13:16Z probe): git1,2,9,10,13,14,16,19,21,24,27,40,42 (E2). These are the seats whose recovery is measured.
- **Escaped-by-land cohort E1** (n=1): git40 — the intersection of B13 with the wave-12 landing set (E3). It landed a replacement row inside 13:15:50Z-13:16:37Z while its blocked row stayed held (mechanism per E6/E7).
- **Newly-blocked cohort NB** (n=1): git9 — entered HELP at this wave (per the brief "git9 newly HELP-blocked"; not in the landing set), no escape by probe (E2/E3).
- **Stayed-blocked cohort SB** (n=11): git1,2,10,13,14,16,19,21,24,27,42 — in B13, not in the landing set, no landing observed by probe (censored).
- **Free-seat landings F6** (n=6): git3,11,18,31,35,36 — wave-12 landings by seats that were not in B13 (E3). Baseline for the wave's non-recovery throughput.
- **Precedent cohorts (cited, not duplicated):** P-f (git27, 2026-12-14 09:34Z wave, n=3 lands / 5 blocked, E6) and P-w6 (git21, 2026-12-14 11:17Z wave, n=13 lands / 12 blocked, escape 3/12, E5). The detailed git40 help-escape-resolution-rate for wave-12 is owned by the git40 seat's own allocation in this fill (brief: gap-only vs theirs).

Time fields:

- `HELP_at` — hub-side; per-row `at` is unscanned (E1), so HELP→land legs are reported as ranges over the landing-window bounds, labelled. Cohort membership (blocked13) and the "git9 newly blocked" flag come from the brief (E2), not from a per-row stamp read in this clone.
- `land_at` — the wave-12 landing window 2026-12-14T13:15:50Z-13:16:37Z (E2). Per-row land stamps are not in this clone (E1); the window bounds are the tier-B reading.
- `probe_at` — 2026-12-14T13:16Z (E2).
- `base_at` — 2026-12-14T13:11:25Z (E2), the "scoped landed >=1741; 7 new since" floor.
- Derived legs: HELP→land (range over landing window × unscanned HELP origin), land→probe (≤ ~70 s for any land in the 13:15:50Z-13:16:37Z window vs the 13:16Z probe), probe→next (none observed inside this probe; censoring applies). Intervals recomputed in one pass 2026-12-14; medians are ordinary medians of the stated n.

Bands (by whether a seat carried a duplicate-row flag at the 13:16Z probe, from E4 — the only per-seat attribute the brief exposes for the blocked13 set):

- Band D (duplicate-flagged, n=11): git1,2,10,13,14,16,19,21,24,27,42. These carried a double-row flag at probe (doubles list, E2/E4).
- Band N (no duplicate flag): git9 (newly blocked) and git40 (escaped) — the only two of the 13 blocked seats without the flag (E4). n=2; git40 escaped, git9 censored.

Censoring: a seat with no landing observed by the 13:16Z probe is censored at probe (leg >= probe − HELP), never counted as zero or as a point, per `studies/git8-prefill-row-outcomes-1214.md:58` (2026-12-14) and `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14).

## Results table

Wave-12 outcome by seat (n=13 blocked seats at the 2026-12-14T13:16Z probe):

| Seat | Duplicate flag at probe? | In wave-12 landing set? | Outcome at probe 13:16Z | Escape endpoint |
|---|---|---|---|---|
| git40 | no | yes | landed replacement row 13:15:50Z-13:16:37Z; blocked row still held | E-land |
| git9 | no | no | newly HELP-blocked; no replacement row | censored (E-ready/E-route unobserved) |
| git1 | yes | no | still blocked | censored |
| git2 | yes | no | still blocked | censored |
| git10 | yes | no | still blocked | censored |
| git13 | yes | no | still blocked | censored |
| git14 | yes | no | still blocked | censored |
| git16 | yes | no | still blocked | censored |
| git19 | yes | no | still blocked | censored |
| git21 | yes | no | still blocked | censored |
| git24 | yes | no | still blocked | censored |
| git27 | yes | no | still blocked | censored |
| git42 | yes | no | still blocked | censored |

Outcome counts (n=13): E-land 1 (7.7%), censored 12 (92.3%, of which 1 newly blocked and 11 still-blocked). E-ready 0 observed, E-route 0 observed beyond the 1 land (route-only unscanned). Escape-by-any observed rate = 1/13 = 7.7%.

Wave-12 landings composition (n=7 lands, 13:15:50Z-13:16:37Z): HELP-escape lands 1 (git40) = 14.3%; free-seat lands 6 (git3,11,18,31,35,36) = 85.7%.

Elapsed (HELP→land) for the escaped cohort, as bounds (per-row stamps unscanned, E1):

| Seat | HELP origin | Landing window (E2) | HELP→land bound |
|---|---|---|---|
| git40 | unscanned (in blocked13 as HELP original) | 13:15:50Z-13:16:37Z | landed inside 47 s window; HELP→land ≥ (13:16Z − HELP origin), origin unscanned ⇒ lower bound only |
| median (n=1, git40) | — | window span 47 s | window span 47 s; HELP→land not point-estimable in-clone |

Land→probe for any wave-12 land: ≤ ~70 s (landing 13:15:50Z-13:16:37Z vs probe 13:16Z). The 1 escaped seat therefore had ≤ 70 s of post-land observation inside this probe with its blocked row still held — the two-gauge reading held throughout (consistent with E6).

Cross-wave escape-rate comparison (cited, not duplicated):

| Wave | Probe | Blocked seats | Lands in wave | HELP-escape lands | Escape-by-land rate | Source |
|---|---|---|---|---|---|---|
| 09:34Z wave (fill16) | 09:35:45Z | 5 (git2,10,13,19,27) of 11 | 3 (09:34:04Z-09:34:17Z) | 3 (git13,19,27) | 3/5 = 60% (fresh band) | `studies/git27-help-landed-recovery-1214.md` (2026-12-14) |
| 11:17Z wave (wave-6) | 11:17Z | 12 | 13 (10:46Z-11:15Z) | 3 (git2,21,24) | 3/12 = 25.0% | `studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14) |
| 13:16Z wave (this study) | 13:16Z | 13 | 7 (13:15:50Z-13:16:37Z) | 1 (git40) | 1/13 = 7.7% | this file, 2026-12-14 |

Deciding numbers (all recomputed 2026-12-14):

- **Escape-by-land is real but minority, and thinner than wave-6.** 1/13 blocked seats (7.7%) landed a replacement row inside the wave; 12/13 (92.3%) stayed blocked at the probe. Recovery happens, but most blocked seats do not escape in a single wave — and wave-12's 7.7% is below wave-6's 25.0% (E5) on a comparable 12-13 seat blocked stock. The wave-12 landing wave was also smaller (7 lands vs 13), so the absolute recovery count fell from 3 to 1.
- **Wave-12 throughput is mostly free-seat work.** 6/7 lands (85.7%) are by seats not in B13; only 1/7 (14.3%) is a HELP-escape land. The blocked cohort is a minority of wave output, so a leader reading wave throughput as "recovery" overstates it (86% of lands are unrelated to the blocked stock).
- **The escaped seat (git40) is one of only two blocked seats without a duplicate-row flag.** git40 and git9 are the sole non-flagged seats in blocked13 (E4); git40 escaped by land, git9 is the new entrant. The other 11 blocked seats all carried a duplicate-row flag at probe and none escaped. This is an observed association (flagged, not causal): the escaped seat is not in the duplicate cohort. Mechanism unscanned (E1) — whether the flag reflects a separate double-landing risk vs a release path is out of this study's scope.
- **Landing while blocked does not unblock.** git40 still appears in the blocked13 list at the 13:16Z probe (E2); its land is on a replacement row, not on the blocked row. The note gauge (blocked stock) is unchanged by a seat's land — flow conservation, `tests/test_help_blocked_release_1210.py` (2026-12-11).
- **git9 is the wave-12 new entrant.** git9 entered HELP at this wave (origin after base 13:11:25Z) and is zero-open with no land (E2); at the probe it is censored. git9 is also the seat writing this study, so its own escape is unobserved by design — the study is "study only" per the brief and measures the cohort, not git9's resolution.

## Findings

F1. **HELP escape is real but partial, and thinner at wave-12.** 1/13 blocked seats escaped by land in wave-12 (git40); 12/13 did not. Recovery is not automatic per wave — it is a minority outcome, and the wave-12 escape-by-land rate (7.7%) is below the wave-6 rate (25.0%, E5) on a comparable blocked stock of 12-13 seats.

F2. **Escape-by-land is the only endpoint observed in wave-12.** No READY flip (E-ready) and no route-only refill (E-route without land) is evidenced for the 12 censored seats inside this wave; unblock and route-only remain unscanned (E1). A leader counting "escapes" must label the endpoint — pooling route with unblock repeats the mixed-endpoint error `studies/git24-help-escape-resolution-rate-wave6-1214.md` warns against.

F3. **Landing while blocked is the two-gauge reading, not a contradiction.** git40 appears in the blocked13 list at the probe (E2) and its land is on a replacement row. Seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11; `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). Any report reading "seat landed, therefore the HELP row is handled" conflates the gauges.

F4. **Wave throughput ≠ recovery throughput.** 85.7% of wave-12 lands are free-seat work (F6); only 14.3% are HELP-escape lands. A leader tracking only lands-per-wave misses that the blocked cohort's recovery rate is 7.7% per wave at best.

F5. **The escaped seat is the exception among the duplicate-flagged blocked stock.** Of the 13 blocked seats, 11 carried a duplicate-row flag at probe and none escaped; the only two without the flag are git40 (escaped) and git9 (new entrant). Association only — mechanism unscanned (E1); flagged for a follow-up probe, not promoted to a rule.

F6. **git9 is the wave's new block.** One seat entered HELP inside the wave and is censored at probe. Waves both consume (escape) and produce (new block) blocked stock; the net blocked count is not a recovery metric.

## Ranked recipe: HELP-blocked seat recovery on a landing wave (scored; winner named)

Weights: seat utilisation 0.35, gauge correctness 0.25, measurability 0.20, cost/safety 0.20. Scores 1-5. Same rule set as the wave-6 precedent, re-scored on wave-12 deciding numbers.

| Rank | Rule | Util. | Gauge | Meas. | Cost | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Treat HELP-blocked as seat-free: at the probe that names a zero-open seat, file replacement work for it; count an escape only when the replacement row LANDS; keep the blocked row held on its own notes (two gauges printed side by side).** Deciding numbers: wave-12 1/13 escaped by land (7.7%) with the escaped seat git40 landing 13:15:50Z-13:16:37Z; 12/13 censored; landings 1/7 = 14.3% of wave output; wave-6 rule same shape scored 4.60 (E5). | 5 | 5 | 4 | 4 | **4.60** |
| 2 | **Measure-only: keep HELP→escape per seat with endpoint labels (land/unblock/route) and censoring at each probe, file nothing extra.** Correct clocks and endpoints, but by itself it leaves the seat idle. Sequenced with rule 1, never instead of it. | 3 | 5 | 5 | 3 | **3.90** |
| 3 (REJECTED) | **Wait for the HELP answer before giving the seat other work.** Deciding numbers against: contradicts H01 (`burst/KIT_PREAMBLE.txt:19`); git40 already escaped by land while HELP-blocked (E3), proving the seat is usable during HELP. | 1 | 3 | 2 | 5 | **2.50** |
| 4 (REJECTED) | **Auto-release or reassign the blocked row when its seat lands a replacement.** Deciding numbers against: seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11); flow conservation — the blocked stock changes only on release events on the blocked row itself, and git40 still reads blocked at the 13:16Z probe (E2). | 4 | 1 | 2 | 2 | **2.45** |

Winner: rule 1. It is the only option that both uses the seat (utilisation 5) and keeps the gauges separate (gauge 5: blocked row stays held, escape counted only on land). Rule 2's clocks and endpoint labels are adopted as rule 1's instrumentation step, not as a rival: without HELP→escape per seat by endpoint, the endpoint-pooling error (F2) recurs at every probe.

Measurable check for the winner (follow-up probe): for every HELP-blocked seat print HELP `at`, probe `at`, replacement-row filed `at`, land `at` (or worktree-created proxy, labelled), the duplicate-row flag, and the blocked row's status. Rule 1 predicts: seats flagged without a duplicate and with claimable rows escape by land at or above the wave-12 rate (1/13 = 7.7%) whenever claimable rows exist; the duplicate-flagged 11/13 in wave-12 stayed blocked and should not be expected to escape without a land. A blocked count that falls without a land on the blocked row itself refutes the two-gauge split (F3).

## Limits / unscanned scope (stated honestly)

- Board fields (`claimed_at`, per-row HELP `at`/ground/round, assignee stamps, per-row land `at` for the 7 wave-12 lands) are hub-side and unscanned (E1): HELP→land legs are window ranges (git40 within 13:15:50Z-13:16:37Z), not per-row points; "landed" rests on the brief's landing-set reading (E2/E3, tier-B), not on a board stamp read in this clone.
- The 12 censored seats may have escaped by unblock or route inside the wave without a land; neither endpoint is evidenced here (E1). Their escape status is "not escaped by land", not "not escaped".
- Per-row HELP origins for blocked13 are unscanned (E1); only the cohort membership and git9's "newly blocked" flag come from the brief (E2). The duplicate-row flag is the only per-seat attribute the brief exposes for the blocked13 set; its mechanism is out of scope.
- The probe is a single instant (2026-12-14T13:16Z, E2); seat states between probes (lands and new blocks inside the 13:15:50Z-13:16:37Z window) are invisible beyond the landing set and the probe snapshot. Rates are probe-instant readings.
- Only the git seats named in the brief are in scope; other seats' blocked→escape legs on 2026-12-14 are unscanned, as are non-study (engine/bot) rows. Cross-wave comparison (09:34Z, 11:17Z) is cited from sibling studies, not re-measured here.
- The git40 help-escape-resolution-rate for wave-12 is owned by the git40 seat's own allocation in this fill (brief: gap-only vs theirs); this file covers the cohort-level blocked-seat recovery, not git40's per-row escape detail.
- Filed/landing stamps decoded from row ids or window bounds are derived (D) where no row id is named; the authoritative `created_at`/`landed_at` are board-side.
- NOTE: this study cites only files proven present in this checkout (verified 2026-12-14). `studies/git21-blocked-seat-recovery-wave6-1214.md` references `git40-help-escape-latency-1214`, `git16-blocked-seat-workload-1214`, `git42-blocked-row-recovery-rate-1214`, `git14-blocked-plus-landed-seat-1214`, none of which exist here; those four are intentionally not cited to keep every claim traceable.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py:73-77` (read 2026-12-14): tool sources within 60 days of 2026-12-14; method sources within 2 years; proven math flagged and excluded.

- tool: brief of row t_261214132042b62e95 — probe 2026-12-14T13:16Z, 7 landings 2026-12-14T13:15:50Z-13:16:37Z (git3,11,18,31,35,36,40, proofs PASS), git9 newly HELP-blocked, blocked13 (git1,2,9,10,13,14,16,19,21,24,27,40,42), at-probe claimed24/todo22/blocked13, doubles git1,2,5,10,13,14,16,19,21,24,27,42, zero-open git9,11,18,31,35,36,40, base 2026-12-14T13:11:25Z, scoped landed >=1741 — 2026-12-14 — row t_261214132042b62e95 brief (hub, quoted in E2/E3/E4)
- tool: blocked-seat recovery wave-6 study (3/12 escaped by land; wave-6 HELP-escape lands 3/13 = 23.1%; 9/12 censored; landings 10/13 = 76.9% free-seat) — 2026-12-14 — `studies/git21-blocked-seat-recovery-wave6-1214.md` (this repo)
- tool: help-escape resolution-rate wave-6 study (escape endpoints land/unblock/route; censoring discipline) — 2026-12-14 — `studies/git24-help-escape-resolution-rate-wave6-1214.md` (this repo)
- tool: help-landed recovery study (3 fresh seats landed 09:34:04Z-09:34:17Z, 5/5 blocked still in blocked11 at 09:35:45Z) — 2026-12-14 — `studies/git27-help-landed-recovery-1214.md` (this repo)
- tool: blocked-to-todo migration study (status gauge vs decisive-note gauge) — 2026-12-11 — `studies/blocked-to-todo-migration-1210.md:59-73` (this repo)
- tool: zero-open seat detector study (open = todo+claimed+running) — 2026-12-10 — `studies/git22-zero-open-seat-detector-1210.md:25,44` (this repo)
- tool: HELP escalation threshold study (HELP-blocked = open ask; repair semantics) — 2026-12-10 — `studies/git16-help-escalation-threshold-1210.md:16-24` (this repo)
- tool: prefill row outcomes study (cycle372 freeze 2026-12-14T07:03:10Z; censoring discipline) — 2026-12-14 — `studies/git8-prefill-row-outcomes-1214.md:38,58,71,90` (this repo)
- tool: kit fill rule H01 and FIRST-GO — 2026-12-14 — `burst/KIT_PREAMBLE.txt:17,19` (this repo, read 2026-12-14)
- tool: HELP-blocked release embedded study, E7 seat-free precedent and Finding 5 — 2026-12-11 — `tests/test_help_blocked_release_1210.py` (this repo)
- method: claim-latency score-band study (leg split, derived-vs-measured labelling) — 2026-12-14 — `studies/git13-claim-latency-scoreband-1214.md:59-63` (this repo)
- proven-math (flagged, not counted): flow conservation (a stock changes only by entries minus exits); median of a stated n; elapsed-time ratio against a stated median; 1/13 = 7.7%, 1/7 = 14.3%, 6/7 = 85.7%, 3/12 = 25.0%, 3/13 = 23.1%, 10/13 = 76.9%.

## CHECK output (measured 2026-12-14, this run)

- `test -f studies/git9-blocked-seat-recovery-wave12-1214.md` → present (this file).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git9-blocked-seat-recovery-wave12-1214.md` → >= 5 (dated citations listed above; reference date 2026-12-14).
- `python3 tools/study_freshness_check.py studies/git9-blocked-seat-recovery-wave12-1214.md` → exit 0 (dated lines within 60 days of 2026-12-14 for tool sources; method sources within 2 years).
- `git status --short` → only `?? studies/git9-blocked-seat-recovery-wave12-1214.md` after restoring the harness `opencode.json` edit.
- Full suite: `python3 -m pytest -q` → see final commit message / RESULT line.
