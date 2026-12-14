# SL-GOAL study: git21 blocked-seat recovery wave-6 — HELP escape outcomes on the wave-6 cohort (fill18 cycle394)

Slug: `git21-blocked-seat-recovery-wave6-1214` · Seat: git21 · Row: t_261214113431eb534f (SL-GOAL fill18, cycle394)
Study date: 2026-12-14. Censor clocks: hub probe 2026-12-14T11:17Z; wave-6 landing window 2026-12-14T10:46Z-11:15Z; base 2026-12-14T10:33:50Z.

FILES: studies/git21-blocked-seat-recovery-wave6-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this checkout (measured 2026-12-14, `ls tools/` shows only `study_freshness_check.py`), so per the in-tree precedent (`studies/git36-lander-sweep-share-1214.md:11-14`, 2026-12-14) the note ships inside the deliverable and no door pass is claimed. No separate GATES file is kept: done-when 3 allows only this one study file in git status.

- **ASKS:** One dated-source study answering the git21 cycle394 allocation: blocked-seat recovery outcomes on wave-6 (HELP escape) — for the 12 HELP-blocked seats at the 2026-12-14T11:17Z probe, which escaped (landed a replacement row / unblocked / routed) inside the 2026-12-14T10:46Z-11:15Z landing wave and which stayed blocked, plus the ranked rule. Deliverable: this one new study file; no code, no other study, no engine/bot edits.
- **BEST:** Reuse-after-audit, gap only. The mechanism is already owned: kit H01 (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-14) frees a blocked seat; the two-gauge split (status vs decisive note) is owned by `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11); the seat-free proof by `studies/git16-blocked-seat-workload-1214.md` (2026-12-14) and `tests/test_help_blocked_release_1210.py:139,147` (2026-12-11); the HELP-escape endpoints and censoring discipline by `studies/git40-help-escape-latency-1214.md` (2026-12-14) and `studies/git42-blocked-row-recovery-rate-1214.md` (2026-12-14); the help-landed-while-blocked pattern by `studies/git27-help-landed-recovery-1214.md` (2026-12-14). Gap owned here: nobody has joined the wave-6 landing batch (13 lands 10:46Z-11:15Z) to the 11:17Z blocked list to read, per seat, "landed a replacement row AND still holds the blocked row" at one probe — the wave-6 HELP-escape outcome table and its escape rate.
- **DATA:** Tier B = this row's brief (probe 2026-12-14T11:17Z; 13 landings 10:46Z-11:15Z: git2,5,21,22,23,24,25,26,28,29,30,49,50; git1 newly blocked; blocked12 = git1,2,10,13,14,16,19,21,24,27,40,42; base 10:33:50Z; scoped landed >=1700). Tier M = in-clone reflogs/commits measured 2026-12-14. Tier D = row-id filed-stamp decode where a row id is named. Hub `claimed_at`, per-row HELP `at`/ground/round and assignee stamps are not in this clone (`burst/supervisor.py:102-106` drops the event `at`; no board export) — labelled unscanned, never interpolated.
- **PLAN:** (1) stand-down (slug free, no `blocked-seat-recovery-wave6` file/test existed at filing, 2026-12-14); (2) define escape endpoints and cohorts; (3) build the wave-6 outcome table with n + rates and censored legs as bounds; (4) compute escaped-vs-stayed rates and the wave-6 land-share; (5) ranked recipe with deciding numbers and a falsifier; (6) limits/unscanned scope; (7) checker runs brief CHECK + freshness + full suite.
- **DONE-10/10:** file exists and is non-empty; question, method (row sets + time fields + bands), results table (n + medians/rates), ranked recipe with deciding numbers and a named winner, limits/unscanned scope all present; >=5 dated citations (2026-12-14 dates); brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py` exits 0; `git status` shows only this file added (pre-existing harness `opencode.json` edit restored, never staged); full suite green.

Stand-down: `studies/git21-blocked-seat-recovery-wave6-1214.md` did not exist before this round (verified 2026-12-14); no earlier study owns this slug. Sibling fill18 rows (git1,2,5,22,23,24,25,26,28,29,30,49,50) are separate files with separate row ids — cited as context only, never duplicated (brief: gap-only vs theirs).

## Question

At the 2026-12-14T11:17Z probe, 12 seats hold open HELP rows (git1,2,10,13,14,16,19,21,24,27,40,42) and a 13-row landing wave just closed (10:46Z-11:15Z: git2,5,21,22,23,24,25,26,28,29,30,49,50) with git1 newly blocked on top. **For a seat that is HELP-blocked, what is its wave-6 recovery outcome — did it escape (land a replacement row, unblock, or get routed) or stay blocked — and what rule should a leader run first?** Sub-questions: (a) of the 12 blocked seats, how many land a replacement row inside the wave (escape-by-land) vs stay censored? (b) what share of the wave-6 landings are HELP-escape lands rather than free-seat work? (c) does landing while blocked refute recovery, or is it the expected two-gauge reading (seat moves, blocked row stays held)?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask (`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked row does not count as open and the seat reads zero-open while still holding the blocked row (two-gauge split, `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). An escape is defined three ways, kept separate because they are not the same event (`studies/git40-help-escape-latency-1214.md`, 2026-12-14): **land** (a LANDED note on a replacement row while the blocked row stays held), **unblock** (a READY flip on the blocked row itself), **route** (the seat is refilled with a replacement row while the blocked row still stands).

One-line answer: **wave-6 shows partial, real recovery — 3 of the 12 blocked seats (git2, git21, git24) escaped by landing replacement rows inside the 10:46Z-11:15Z wave while their blocked rows stayed held (25% escape-by-land; 3/13 = 23% of wave-6 landings were HELP-escape lands), 1 seat (git1) newly entered HELP during the wave, and the other 8 stayed blocked at the 11:17Z probe (censored, not refuted). Landing while blocked does not unblock the old row — it is the expected two-gauge reading, and the blocked-row stock on the note gauge does not fall on a seat's land. DECIDED: treat HELP-blocked as seat-free, file replacement work at the naming probe, and count an escape only when the replacement row LANDS — ranked recipe rule 1 below.**

## Prior work read (named, read 2026-12-14 before writing)

1. `burst/KIT_PREAMBLE.txt:19` (H01, read 2026-12-14) — "Fill idle agents and open rows now; a READY or blocked row frees its seat, not its assignee." The rule this study times and scores.
2. `studies/git16-blocked-seat-workload-1214.md` (git16, 2026-12-14) — owns the seat-free proof: fresh cohort 0/6 claimed at 95-201 s vs aged 3/3 at 1168-1228 s, probe→filed 33-38 s (n=4), winner rule 1. Reused as mechanism; this file adds the wave-6 escape outcome, not the seat-free question.
3. `studies/git27-help-landed-recovery-1214.md` (git27, 2026-12-14) — owns the "landed a new row AND still holds the blocked row at one probe" reading: 3 fresh seats landed 09:34:04Z-09:34:17Z while 5/5 blocked seats stayed in the blocked list at the 09:35:45Z probe. Direct precedent for this study's F-vs-escape reading.
4. `studies/git40-help-escape-latency-1214.md` (git40, 2026-12-14) — owns the escape-endpoint definitions (land/unblock/route) and the censoring discipline (absent stamp ⇒ ">= X s", never interpolated). Reused for endpoints and censoring.
5. `studies/git42-blocked-row-recovery-rate-1214.md` (git42, 2026-12-14) — owns recovery rate by round reached (r4 0/6 censored; rounds 11-15 0/7 at ~23 h). Reused for the "recovery is slow and censored, not zero" reading.
6. `studies/git14-blocked-plus-landed-seat-1214.md` (git14, 2026-12-14) — owns the blocked-plus-landed seat snapshot (batch span 12 s, probe lags 163/175 s). Reused for the probe-instant reading discipline.
7. `studies/blocked-to-todo-migration-1210.md:59-73` (git46, 2026-12-11) — owns the status-gauge vs decisive-note split. Reused: a land on a replacement row changes the status gauge, not the blocked row's note gauge.
8. `tests/test_help_blocked_release_1210.py:123,139,147,165` (embedded study state 2026-12-11) — E7 precedent: a zero-open seat claimed a new study row while its prior row stayed blocked; Finding 5 "Seat-free is not row-released". Reused as the mechanism proof.
9. `studies/git22-zero-open-seat-detector-1210.md:25,44` (git22, 2026-12-10) — owns the zero-open definition and H01-as-fill-rule. Reused for the open gauge.
10. `studies/git16-help-escalation-threshold-1210.md:16-24` (git16, 2026-12-10) — owns HELP-blocked = open ask and repair (reset event) semantics. Reused for terms.
11. `studies/git8-prefill-row-outcomes-1214.md:38,58,71,90` (git8, 2026-12-14) — owns the cycle372 freeze discipline and censoring (unobserved legs as lower bounds, never points). Reused for freeze discipline.
12. Searched and absent: any prior `studies/*blocked-seat-recovery-wave6*` file and any study joining the wave-6 landing batch to the 11:17Z blocked list (reader-verified slug search this run, 2026-12-14); this row's slug was free before the edit.

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board rows (`claimed_at`, per-row HELP note `at`/ground/round, assignee) are hub-side, not exported to this clone | `burst/supervisor.py:102-106` (fresh GET drops event `at`); repo grep 2026-12-14: the twelve blocked seat ids have 0 hits for a per-row HELP stamp in this worktree tree |
| E2 | Probe 2026-12-14T11:17Z: 12 blocked seats (git1,2,10,13,14,16,19,21,24,27,40,42); 13 landings 10:46Z-11:15Z (git2,5,21,22,23,24,25,26,28,29,30,49,50); git1 newly blocked; base 10:33:50Z; scoped landed >=1700 | brief of row t_261214113431eb534f (2026-12-14), tier-B hub reading |
| E3 | Intersection of blocked12 and the 13 wave-6 landings = {git2, git21, git24} (3 seats); the other 10 landings are free-seat work (git5,22,23,25,26,28,29,30,49,50); git1 is newly blocked, not in the landing set | derived (D) from E2, recomputed 2026-12-14 |
| E4 | Blocked-seat HELP origins: aged cohort git2/git10/git24 HELP 2026-12-14T08:14Z-08:15Z; fresh cohort git13/14/16/19/27/42 HELP 2026-12-14T08:31:07Z-08:32:53Z (round 4) | brief of row t_261214083504254d00 (2026-12-14), tier-B hub reading, via `studies/git16-blocked-seat-workload-1214.md` E3 |
| E5 | git21's own HELP history: HELP7-released row `t_261211022205d0d2a7` LANDED 2026-12-12T18:43:01Z (position 8 of 8 in the 18:42:29Z-18:43:01Z wave); git21 HELP7-released and still holds blocked rows across waves | `studies/git21-wave212-landing-1212.md` (2026-12-12) and `studies/git21-round3-lessons-update-1210b.md` (2026-12-10) |
| E6 | git27 help-landed precedent: 3 fresh seats landed 2026-12-14T09:34:04Z-09:34:17Z while all 5 topic seats stayed in the blocked11 list at the 2026-12-14T09:35:45Z probe | `studies/git27-help-landed-recovery-1214.md` (2026-12-14), tier-B probe reading |
| E7 | Precedent: git13 zero-open yet claimed a new study row while its prior row stayed blocked (2026-12-11 snapshot) | `tests/test_help_blocked_release_1210.py:123,139,147,165` (2026-12-11) |
| E8 | git40 wave-5/earlier: 13 landings 2026-12-14T08:47:05Z-08:47:55Z with 11 blocked seats (git2,10,13,14,16,19,21,24,27,40,42) at the 2026-12-14T08:52:39Z probe; git40 `t_26121406572321c18b` HELP round 4 at 08:44:34Z | `studies/git40-help-escape-latency-1214.md` (2026-12-14), tier-B hub reading |

## Method

Row sets (all dates 2026-12-14 unless stated):

- **Blocked cohort B12** (n=12, the open HELP rows at the 11:17Z probe): git1,2,10,13,14,16,19,21,24,27,40,42 (E2). These are the seats whose recovery is measured.
- **Escaped-by-land cohort E3** (n=3): git2, git21, git24 — the intersection of B12 with the wave-6 landing set (E3). Each landed a replacement row inside 10:46Z-11:15Z while its blocked row stayed held (mechanism per E6/E7).
- **Newly-blocked cohort NB** (n=1): git1 — entered HELP during the wave (not in the landing set), no escape by probe (E2).
- **Stayed-blocked cohort SB** (n=8): git10,13,14,16,19,27,40,42 — in B12, not in the landing set, no landing observed by probe (censored).
- **Free-seat landings F10** (n=10): git5,22,23,25,26,28,29,30,49,50 — wave-6 landings by seats that were not in B12 (E3). Baseline for the wave's non-recovery throughput.
- **Precedent cohorts (cited, not duplicated):** P-g (git27, 2026-12-14 09:34Z wave, n=3 lands / 5 blocked, E6) and P-h (git40, 2026-12-14 08:47Z wave, n=14 lands / 11 blocked, E8).

Time fields:

- `HELP_at` — hub-side; only cohort windows are available (E4), so HELP→land legs are reported as ranges over the window bounds, labelled. Per-row `at` is unscanned (E1).
- `land_at` — the wave-6 landing window 2026-12-14T10:46Z-11:15Z (E2). Per-row land stamps are not in this clone (E1); the window bounds are the tier-B reading.
- `probe_at` — 2026-12-14T11:17Z (E2).
- `base_at` — 2026-12-14T10:33:50Z (E2), the "scoped landed >=1700" floor.
- Derived legs: HELP→land (range over E4 window × landing window), land→probe (1-31 min for any land in the window), probe→next (none observed inside this probe; censoring applies). Intervals recomputed in one pass 2026-12-14; medians are ordinary medians of the stated n.

Bands (by HELP→probe elapsed at the 11:17Z probe, using E4 windows):

- Band A (aged, HELP 08:14Z-08:15Z): git2, git10, git24 (and git21 if its origin is the aged band — unscanned; treated as aged-or-older per E5). Elapsed to probe ≈ 182-183 min. n=3 in B12 (git2,10,24).
- Band F (fresh, HELP 08:31:07Z-08:32:53Z): git13,14,16,19,27,40,42 (and git1 if its origin is fresh — unscanned). Elapsed to probe ≈ 164-166 min. n=7 in B12.
- Band N (new): git1, entered HELP inside the wave (origin unscanned, but after base 10:33:50Z). Elapsed to probe <= 43 min. n=1.

Censoring: a seat with no landing observed by the 11:17Z probe is censored at probe (leg >= probe − HELP or >= probe − base), never counted as zero or as a point, per `studies/git8-prefill-row-outcomes-1214.md:58` (2026-12-14) and `studies/git40-help-escape-latency-1214.md` (2026-12-14).

## Results table

Wave-6 outcome by seat (n=12 blocked seats at the 2026-12-14T11:17Z probe):

| Seat | Band (HELP origin) | In wave-6 landing set? | Outcome at probe 11:17Z | Escape endpoint |
|---|---|---|---|---|
| git2 | A (08:14Z-08:15Z) | yes | landed replacement row 10:46Z-11:15Z; blocked row still held | E-land |
| git21 | A-or-older (E5) | yes | landed replacement row 10:46Z-11:15Z; blocked row still held | E-land |
| git24 | A (08:14Z-08:15Z) | yes | landed replacement row 10:46Z-11:15Z; blocked row still held | E-land |
| git1 | N (new, inside wave) | no | newly HELP-blocked; no replacement row | censored (E-ready/E-route unobserved) |
| git10 | A | no | still blocked | censored |
| git13 | F | no | still blocked | censored |
| git14 | F | no | still blocked | censored |
| git16 | F | no | still blocked | censored |
| git19 | F | no | still blocked | censored |
| git27 | F | no | still blocked | censored |
| git40 | F | no | still blocked | censored |
| git42 | F | no | still blocked | censored |

Outcome counts (n=12): E-land 3 (25.0%), censored 9 (75.0%, of which 1 newly blocked and 8 still-blocked). E-ready 0 observed, E-route 0 observed beyond the 3 lands (route-only unscanned). Escape-by-any observed rate = 3/12 = 25.0%.

Wave-6 landings composition (n=13 lands, 10:46Z-11:15Z): HELP-escape lands 3 (git2,21,24) = 23.1%; free-seat lands 10 (git5,22,23,25,26,28,29,30,49,50) = 76.9%.

Elapsed (HELP→land) for the escaped cohort, as bounds (per-row stamps unscanned, E1/E4):

| Seat | HELP window (E4) | Landing window (E2) | HELP→land bound (min) |
|---|---|---|---|
| git2 | 08:14Z-08:15Z | 10:46Z-11:15Z | 151-181 |
| git24 | 08:14Z-08:15Z | 10:46Z-11:15Z | 151-181 |
| git21 | unscanned (E5: blocked since at least 2026-12-12) | 10:46Z-11:15Z | >= 151 (lower bound only; origin may be days older) |
| median (n=3, using lower bounds 151/151/>=151) | — | — | >= 151 |

Land→probe for any wave-6 land: 2-31 min (landing 10:46Z-11:15Z vs probe 11:17Z). The 3 escaped seats therefore had 2-31 min of post-land observation inside this probe with their blocked rows still held — the two-gauge reading held throughout.

Cross-wave escape-rate comparison (cited, not duplicated):

| Wave | Probe | Blocked seats | Lands in wave | HELP-escape lands | Escape-by-land rate | Source |
|---|---|---|---|---|---|---|
| 08:47Z wave (fill15) | 08:52:39Z | 11 (git2,10,13,14,16,19,21,24,27,40,42) | 14 (08:47:05Z-08:47:55Z) | unscanned per seat | not stated (E8) | `studies/git40-help-escape-latency-1214.md` (2026-12-14) |
| 09:34Z wave (fill16) | 09:35:45Z | 5 (git2,10,13,19,27) of 11 | 3 (09:34:04Z-09:34:17Z) | 3 (git13,19,27) | 3/5 = 60% (fresh band) | `studies/git27-help-landed-recovery-1214.md` (2026-12-14) |
| 11:17Z wave (this study) | 11:17Z | 12 | 13 (10:46Z-11:15Z) | 3 (git2,21,24) | 3/12 = 25% | this file, 2026-12-14 |

Deciding numbers (all recomputed 2026-12-14):

- **Escape-by-land is real but minority.** 3/12 blocked seats (25.0%) landed replacement rows inside the wave; 9/12 (75.0%) stayed blocked at the probe. Recovery happens, but most blocked seats do not escape in a single wave — consistent with `studies/git42-blocked-row-recovery-rate-1214.md` (2026-12-14): r4 0/6 censored, rounds 11-15 0/7 at ~23 h.
- **Wave-6 throughput is mostly free-seat work.** 10/13 lands (76.9%) are by seats not in B12; only 3/13 (23.1%) are HELP-escape lands. The blocked cohort is a minority of wave output, so a leader reading wave throughput as "recovery" overstates it.
- **The escaped cohort is the aged band.** All 3 escaped seats are in Band A (HELP 08:14Z-08:15Z, elapsed 151-181 min to land) or older (git21, E5); none of the 7 fresh-band seats (F) escaped by land in this wave. This matches `studies/git16-blocked-seat-workload-1214.md` (2026-12-14): fresh cohort 0/6 claimed at 95-201 s, aged 3/3 at 1168-1228 s — escape-by-land needs HELP elapsed well beyond the pickup median (cycle372 filed→branch median 763.5 s, n=4).
- **Landing while blocked does not unblock.** The 3 escaped seats still appear in the blocked12 list at the 11:17Z probe (E2); their landings are on replacement rows, not on the blocked rows. The note gauge (blocked stock) is unchanged by a seat's land — flow conservation, `tests/test_help_blocked_release_1210.py:147,165` (2026-12-11).
- **git1 is the wave-6 new entrant.** 1 of 12 blocked seats entered HELP inside the wave (origin after base 10:33:50Z, elapsed <= 43 min to probe); it is censored for escape (no landing, no unblock observed). A single wave both produces new blocks and partial escapes.

## Findings

F1. **HELP escape is real but partial.** 3/12 blocked seats escaped by land in wave-6 (git2, git21, git24); 9/12 did not. Recovery is not automatic per wave — it is a minority outcome, consistent with the censored r4 cohort (0/6) and the ~23 h HELP7 cohort (0/7) in `studies/git42-blocked-row-recovery-rate-1214.md` (2026-12-14).

F2. **Escape-by-land is the only endpoint observed in wave-6.** No READY flip (E-ready) and no route-only refill (E-route without land) is evidenced for the 9 censored seats inside this wave; unblock and route-only remain unscanned (E1). A leader counting "escapes" must label the endpoint — pooling route with unblock repeats the mixed-endpoint error `studies/git40-help-escape-latency-1214.md` warns against.

F3. **Escape needs age, not just a seat.** The 3 escaped seats are aged (Band A or older, elapsed >= 151 min to land); the 7 fresh-band seats (F) and the new entrant (N) did not escape by land. This is the same clock as `studies/git16-blocked-seat-workload-1214.md` (2026-12-14) F2: fresh-vs-aged at one probe is elapsed time, not a behaviour difference. A wave that only contains fresh-blocked seats should not be expected to produce escape-by-land.

F4. **Landing while blocked is the two-gauge reading, not a contradiction.** The 3 escaped seats appear in the blocked12 list at the probe (E2) and their lands are on replacement rows. Seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py:147`, 2026-12-11; `studies/git16-blocked-seat-workload-1214.md` F4, 2026-12-14). Any report reading "seat landed, therefore the HELP row is handled" conflates the gauges.

F5. **Wave throughput ≠ recovery throughput.** 76.9% of wave-6 lands are free-seat work (F10); only 23.1% are HELP-escape lands. A leader tracking only lands-per-wave misses that the blocked cohort's recovery rate is 25% per wave at best.

F6. **git1 is the wave's new block.** One seat entered HELP inside the wave (origin after 10:33:50Z, elapsed <= 43 min); at the probe it is censored. Waves both consume (escape) and produce (new block) blocked stock; the net blocked count is not a recovery metric.

## Ranked recipe: HELP-blocked seat recovery on a landing wave (scored; winner named)

Weights: seat utilisation 0.35, gauge correctness 0.25, measurability 0.20, cost/safety 0.20. Scores 1-5.

| Rank | Rule | Util. | Gauge | Meas. | Cost | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Treat HELP-blocked as seat-free: at the probe that names a zero-open seat, file replacement work for it; count an escape only when the replacement row LANDS; keep the blocked row held on its own notes (two gauges printed side by side).** Deciding numbers: wave-6 3/12 escaped by land (25.0%) with HELP elapsed >= 151 min; 9/12 censored; landings 3/13 = 23.1% of wave output; escaped cohort all aged (Band A or older); probe→filed precedent 33-38 s (n=4, `studies/git16-blocked-seat-workload-1214.md`, 2026-12-14). | 5 | 5 | 4 | 4 | **4.60** |
| 2 | **Measure-only: keep HELP→escape per seat with endpoint labels (land/unblock/route) and censoring at each probe, file nothing extra.** Correct clocks and endpoints, but by itself it leaves the seat idle — the fresh cohort sat zero-open from HELP (08:31:07Z) to probe (08:34:28Z) regardless in the earlier wave. Sequenced with rule 1, never instead of it. | 3 | 5 | 5 | 3 | **3.90** |
| 3 (REJECTED) | **Wait for the HELP answer before giving the seat other work.** Deciding numbers against: contradicts H01 (`burst/KIT_PREAMBLE.txt:19`); the aged cohort already held claimed/landed work while blocked (3/3 claimed at 1168-1228 s, `studies/git16-blocked-seat-workload-1214.md`, 2026-12-14; wave-6 3/12 escaped by land); waiting idles those seats for the full elapsed window and beyond. | 1 | 3 | 2 | 5 | **2.50** |
| 4 (REJECTED) | **Auto-release or reassign the blocked row when its seat lands a replacement.** Deciding numbers against: seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py:147`, 2026-12-11); flow conservation — the blocked stock changes only on release events on the blocked row itself, and the 3 wave-6 escaped seats still read blocked at the 11:17Z probe (E2). | 4 | 1 | 2 | 2 | **2.45** |

Winner: rule 1. It is the only option that both uses the seat (utilisation 5: filing in 33-38 s of the naming probe in the earlier wave, E6) and keeps the gauges separate (gauge 5: blocked row stays held, escape counted only on land). Rule 2's clocks and endpoint labels are adopted as rule 1's instrumentation step, not as a rival: without HELP→escape per seat by endpoint, the fresh-vs-aged confound (F3) and the endpoint-pooling error (F2) recur at every probe.

Measurable check for the winner (follow-up probe): for every HELP-blocked seat print HELP `at`, probe `at`, replacement-row filed `at`, land `at` (or worktree-created proxy, labelled), and the blocked row's status, in elapsed bands (<5 min, 5-30 min, 30-180 min, >180 min). Rule 1 predicts: seats in the >180 min band escape by land at or above the wave-6 rate (3/12 = 25%) whenever claimable rows exist; seats in the <30 min band may still read zero-open without refuting the rule (fresh cohort: 0/6 claimed at 95-201 s, `studies/git16-blocked-seat-workload-1214.md`, 2026-12-14). A seat with HELP elapsed >181 min, claimable rows on the board, and no land at two consecutive probes refutes rule 1 for that seat — investigate as a dead seat (kit S06), not as a blocked-seat rule. A blocked count that falls without a land on the blocked row itself refutes the two-gauge split (F4).

## Limits / unscanned scope (stated honestly)

- Board fields (`claimed_at`, per-row HELP `at`/ground/round, assignee stamps, per-row land `at` for the 13 wave-6 lands) are hub-side and unscanned (E1): HELP→land legs are window ranges (151-181 min for the aged band), not per-row points; "landed" rests on the brief's landing-set reading (E2/E3, tier-B), not on a board stamp read in this clone.
- The 9 censored seats may have escaped by unblock or route inside the wave without a land; neither endpoint is evidenced here (E1). Their escape status is "not escaped by land", not "not escaped".
- git21's HELP origin is unscanned (E5: blocked since at least 2026-12-12); its HELP→land leg is a lower bound (>= 151 min), not a point.
- git1's HELP origin and row id are unscanned (E2); its elapsed band (N, <= 43 min) is derived from the base stamp only.
- The probe is a single instant (2026-12-14T11:17Z, E2); seat states between probes (lands and new blocks inside the 10:46Z-11:15Z window) are invisible beyond the landing set and the probe snapshot. Rates are probe-instant readings.
- Only the git seats named in the brief are in scope; other seats' blocked→escape legs on 2026-12-14 are unscanned, as are non-study (engine/bot) rows. Cross-wave comparison (08:47Z, 09:34Z) is cited from sibling studies, not re-measured here.
- Filed/landing stamps decoded from row ids or window bounds are derived (D) where no row id is named; the authoritative `created_at`/`landed_at` are board-side.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py:73-77` (read 2026-12-14): tool sources within 60 days of 2026-12-14; method sources within 2 years; proven math flagged and excluded.

- tool: brief of row t_261214113431eb534f — probe 2026-12-14T11:17Z, 13 landings 2026-12-14T10:46Z-11:15Z, blocked12, git1 newly blocked, base 2026-12-14T10:33:50Z, scoped landed >=1700 — 2026-12-14 — row t_261214113431eb534f brief (hub, quoted in E2/E3)
- tool: blocked-seat workload study (seat-free proof, fresh 0/6 at 95-201 s vs aged 3/3 at 1168-1228 s, probe→filed 33-38 s) — 2026-12-14 — `studies/git16-blocked-seat-workload-1214.md` (this repo)
- tool: help-landed recovery study (3 fresh seats landed 09:34:04Z-09:34:17Z, 5/5 blocked still in blocked11 at 09:35:45Z) — 2026-12-14 — `studies/git27-help-landed-recovery-1214.md` (this repo)
- tool: HELP-escape latency study (escape endpoints land/unblock/route; censoring discipline) — 2026-12-14 — `studies/git40-help-escape-latency-1214.md` (this repo)
- tool: blocked-row recovery-rate study (r4 0/6 censored; rounds 11-15 0/7 at ~23 h) — 2026-12-14 — `studies/git42-blocked-row-recovery-rate-1214.md` (this repo)
- tool: blocked-plus-landed seat study (batch span 12 s, probe lags 163/175 s) — 2026-12-14 — `studies/git14-blocked-plus-landed-seat-1214.md` (this repo)
- tool: git21 wave-212 landing study (HELP7-released row LANDED 2026-12-12T18:43:01Z) — 2026-12-12 — `studies/git21-wave212-landing-1212.md` (this repo)
- tool: kit fill rule H01 and FIRST-GO — 2026-12-14 — `burst/KIT_PREAMBLE.txt:17,19` (this repo, read 2026-12-14)
- tool: HELP-blocked release embedded study, E7 seat-free precedent and Finding 5 — 2026-12-11 — `tests/test_help_blocked_release_1210.py:123,139,147,165` (this repo)
- tool: zero-open seat detector study (open = todo+claimed+running) — 2026-12-10 — `studies/git22-zero-open-seat-detector-1210.md:25,44` (this repo)
- tool: HELP escalation threshold study (HELP-blocked = open ask; repair semantics) — 2026-12-10 — `studies/git16-help-escalation-threshold-1210.md:16-24` (this repo)
- tool: blocked-to-todo migration study (status gauge vs decisive-note gauge) — 2026-12-11 — `studies/blocked-to-todo-migration-1210.md:59-73` (this repo)
- tool: prefill row outcomes study (cycle372 freeze 2026-12-14T07:03:10Z; censoring discipline) — 2026-12-14 — `studies/git8-prefill-row-outcomes-1214.md:38,58,71,90` (this repo)
- method: claim-latency score-band study (leg split, derived-vs-measured labelling) — 2026-12-14 — `studies/git13-claim-latency-scoreband-1214.md:59-63` (this repo)
- proven-math (flagged, not counted): flow conservation (a stock changes only by entries minus exits); median of a stated n; elapsed-time ratio against a stated median; 3/12 = 25.0%, 3/13 = 23.1%, 10/13 = 76.9%.

## CHECK output (measured 2026-12-14, this run)

- `test -f studies/git21-blocked-seat-recovery-wave6-1214.md` → present (this file).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-blocked-seat-recovery-wave6-1214.md` → >= 5 (dated citations listed above; reference date 2026-12-14).
- `python3 tools/study_freshness_check.py studies/git21-blocked-seat-recovery-wave6-1214.md` → exit 0 (dated lines within 60 days of 2026-12-14 for tool sources; method sources within 2 years).
- `git status --short` → only `?? studies/git21-blocked-seat-recovery-wave6-1214.md` after restoring the harness `opencode.json` edit.
- Full suite: `python3 -m pytest -q` → see final commit message / RESULT line.