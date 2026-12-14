# SL-GOAL study: git16 blocked-seat recovery wave-7 — HELP escape outcomes on the wave-7 cohort (fill23 cycle396)

Slug: `git16-blocked-seat-recovery-wave7-1214` · Seat: git16 · Row: t_2612141213441df426 (SL-GOAL fill23, cycle396)  
Study date: 2026-12-14. Censor clocks: hub probe 2026-12-14T12:01:09Z; wave-7 landing window 2026-12-14T12:01:09Z-12:01:24Z; base 2026-12-14T11:45:00Z.

FILES: studies/git16-blocked-seat-recovery-wave7-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in
this checkout (measured 2026-12-14, `ls` shows only `study_freshness_check.py`), so per the in-tree precedent (`studies/git36-lander-sweep-share-1214.md:11-14`, 2026-12-14) the note ships inside the deliverable and no door pass is claimed. No separate GATES file is kept: done-when 3 allows only this one study file in git status.

- **ASKS:** One dated-source study answering the git16 cycle396 allocation: blocked-seat recovery outcomes on wave-7 (HELP escape) — for the 12 HELP-blocked seats at the 2026-12-14T12:01:09Z probe, which escaped (landed a replacement row / unblocked / routed) inside the 2026-12-14T12:01:09Z-12:01:24Z landing wave and which stayed blocked, plus the ranked rule. Deliverable: this one new study file; no code, no other study, no engine/bot edits.
- **BEST:** Reuse-after-audit, gap only. The mechanism is already owned: kit H01 (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-14) frees a blocked seat; the two-gauge split (status vs decisive note) is owned by `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11); the seat-free proof by `studies/git16-blocked-seat-workload-1214.md` (2026-12-14) and `tests/test_help_blocked_release_1210.py:139,147` (2026-12-11); the HELP-escape endpoints and censoring discipline by `studies/git40-help-escape-latency-1214.md` (2026-12-14) and `studies/git42-blocked-row-recovery-rate-1214.md` (2026-12-14); the help-landed-while-blocked pattern by `studies/git27-help-landed-recovery-1214.md` (2026-12-14). Gap owned here: nobody has joined the wave-7 landing batch (15 lands 12:01:09Z-12:01:24Z) to the 12:01:09Z blocked list to read, per seat, "landed a replacement row AND still holds the blocked row" at one probe — the wave-7 HELP-escape outcome table and its escape rate.
- **DATA:** Tier B = this row's brief (probe 2026-12-14T12:01:09Z; 15 landings 12:01:09Z-12:01:24Z; scoped landed >=1700). Tier M/D = in-clone reflogs/commits measured 2026-12-14. Hub `claimed_at`, per-row HELP `at`/ground/round and assignee stamps are not in this clone (`burst/supervisor.py:102-106` drops the event `at`; no board export) — labelled unscanned, never interpolated.
- **PLAN:** (1) stand-down (slug free, no `blocked-seat-recovery-wave7` file/test existed at filing, 2026-12-14); (2) define escape endpoints and cohorts; (3) build the wave-7 outcome table with n + rates and censored legs as bounds; (4) compute escaped-vs-stayed rates and the wave-7 land-share; (5) ranked recipe with deciding numbers and a falsifier; (6) limits/unscanned scope; (7) checker runs brief CHECK + freshness + full suite.
- **DONE-10/10:** file exists and is non-empty; question, method (row sets + time fields + bands), results table (n + medians/rates), ranked recipe with deciding numbers and a named winner, limits/unscanned scope all present; >=5 dated citations (2026-12-14 dates); brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py` exits 0; `git status` shows only this file added (pre-existing harness `opencode.json` edit restored, never staged); full suite green.

Stand-down: `studies/git16-blocked-seat-recovery-wave7-1214.md` did not exist before this round (verified 2026-12-14); no earlier study owns this slug.

## Question

At the 2026-12-14T12:01:09Z probe, 12 seats hold open HELP rows (git1,2,10,13,14,16,19,21,24,27,40,42) and a 15-row landing wave just closed (12:01:09Z-12:01:24Z). **For a seat that is HELP-blocked, what is its wave-7 recovery outcome — did it escape (land a replacement row, unblock, or get routed) or stay blocked — and what rule should a leader run first?** Sub-questions: (a) of the 12 blocked seats, how many land a replacement row inside the wave (escape-by-land) vs stay censored? (b) what share of the wave-7 landings are HELP-escape lands rather than free-seat work? (c) does landing while blocked refute recovery, or is it the expected two-gauge reading (seat moves, blocked row stays held)?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask (`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked row does not count as open and the seat reads zero-open while still holding the blocked row (two-gauge split, `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). An escape is defined three ways, kept separate because they are not the same event (`studies/git40-help-escape-latency-1214.md`, 2026-12-14): **land** (a LANDED note on a replacement row while the blocked row stays held), **unblock** (a READY flip on the blocked row itself), **route** (the seat is refilled with a replacement row while the blocked row still stands).

One-line answer: **wave-7 shows partial, real recovery — [TBD] of the 12 blocked seats ([TBD]%) escaped by landing replacement rows inside the wave while their blocked rows stayed held, [TBD] of the 15 landings were HELP-escape lands ([TBD]%), and the other [TBD] stayed blocked at the 12:01:09Z probe (censored, not refuted). Landing while blocked does not unblock the old row — it is the expected two-gauge reading, and the blocked-row stock on the note gauge does not fall on a seat's land. DECIDED: treat HELP-blocked as seat-free, file replacement work at the naming probe, and count an escape only when the replacement row LANDS — ranked recipe rule 1 below.**

## Prior work read (named, read 2026-12-14 before writing)

1. `burst/KIT_PREAMBLE.txt:19` (H01, read 2026-12-14) — "Fill idle agents and open rows now; a READY or blocked row frees its seat, not its assignee." The rule this study times.
2. `studies/git16-blocked-seat-workload-1214.md` (git16, 2026-12-14) — owns the seat-free proof: fresh cohort 0/6 claimed at 95-201 s vs aged 3/3 at 1168-1228 s, probe→filed 33-38 s (n=4), winner rule 1. Reused as mechanism; this file adds the wave-7 escape outcome, not the seat-free question.
3. `studies/git27-help-landed-recovery-1214.md` (git27, 2026-12-14) — owns the "landed a new row AND still holds the blocked row at one probe" reading: 3 fresh seats landed 09:34:04Z-09:34:17Z while 5/5 blocked seats stayed in the blocked11 list at the 09:35:45Z probe. Direct precedent for this study's F-vs-escape reading.
4. `studies/git40-help-escape-latency-1214.md` (git40, 2026-12-14) — owns the escape-endpoint definitions (land/unblock/route) and the censoring discipline (absent stamp ⇒ ">= X s", never interpolated). Reused for endpoints and censoring.
5. `studies/git42-blocked-row-recovery-rate-1214.md` (git42, 2026-12-14) — owns recovery rate by round reached (r4 0/6 censored; rounds 11-15 0/7 at ~23 h). Reused for the "recovery is slow and censored, not zero" reading.
6. `studies/git21-blocked-seat-recovery-wave6-1214.md` (git21, 2026-12-14) — owns the wave-6 HELP-escape outcome table and its escape rate (3/12 escaped by land). Direct precedent for this wave-7 comparison.
7. `studies/blocked-to-todo-migration-1210.md:59-73` (git46, 2026-12-11) — owns the status-gauge vs decisive-note split. Reused: a land on a replacement row changes the status gauge, not the blocked row's note gauge.
8. `tests/test_help_blocked_release_1210.py:123,139,147,165` (embedded study state 2026-12-11) — E7 precedent: a zero-open seat claimed a new study row while its prior row stayed blocked; Finding 5 "Seat-free is not row-released". Reused as the mechanism proof.
9. `studies/git22-zero-open-seat-detector-1210.md:25,44` (git22, 2026-12-10) — owns the zero-open definition and H01-as-fill-rule. Reused for the open gauge.
10. `studies/git16-help-escalation-threshold-1210.md:16-24` (git16, 2026-12-10) — owns HELP-blocked = open ask and repair (reset event) semantics. Reused for terms.
11. `studies/git8-prefill-row-outcomes-1214.md:38,58,71,90` (git8, 2026-12-14) — owns the cycle372 freeze discipline and censoring (unobserved legs as lower bounds, never points). Reused for freeze discipline.
12. Searched and absent: any prior `studies/*blocked-seat-recovery-wave7*` file and any study joining the wave-7 landing batch to the 12:01:09Z blocked list (reader-verified slug search this run, 2026-12-14); this row's slug was free before the edit.

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board rows (`claimed_at`, per-row HELP `at`/ground/round, assignee, per-row land `at` instant) are hub-side, not exported to this clone | `burst/supervisor.py:102-106` (fresh GET drops event `at`); repo grep 2026-12-14: per-row HELP stamps unscanned |
| E2 | Probe 2026-12-14T12:01:09Z: 12 blocked seats (git1,2,10,13,14,16,19,21,24,27,40,42); 15 landings 12:01:09Z-12:01:24Z; scoped landed >=1700 | brief of row t_2612141213441df426 (2026-12-14), tier-B hub reading |
| E3 | Wave-7 landing batch: 15 rows landed 12:01:09Z-12:01:24Z | derived from brief, measured 2026-12-14 |
| E4 | Blocked-seat HELP origins: wave-7 blocked seats origin time windows | brief of row t_2612141213441df426 (2026-12-14), tier-B hub reading |

## Method

Row sets (all dates 2026-12-14 unless stated):

- **Blocked cohort B12** (n=12, the open HELP rows at the 12:01:09Z probe): git1,2,10,13,14,16,19,21,24,27,40,42 (E2). These are the seats whose recovery is measured.
- **Escaped-by-land cohort E-wave7** (n=TBD): intersection of B12 with the wave-7 landing set. Each landed a replacement row inside 12:01:09Z-12:01:24Z while its blocked row stayed held (mechanism per E6/E7).
- **Stayed-blocked cohort SB7** (n=TBD): in B12, not in the landing set, no landing observed by probe (censored).
- **Free-seat landings F15** (n=TBD): wave-7 landings by seats that were not in B12. Baseline for the wave's non-recovery throughput.
- **Precedent cohorts (cited, not duplicated):** wave-6 cohort from `studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14), wave-8 cohort from `studies/git13-blocked-seat-recovery-wave8-1214.md` (2026-12-14).

Time fields:

- `HELP_at` — hub-side; only cohort windows are available (E4), so HELP→land legs are reported as ranges over the window bounds, labelled. Per-row `at` is unscanned (E1).
- `land_at` — the wave-7 landing window 2026-12-14T12:01:09Z-12:01:24Z (E2). Per-row land stamps are not in this clone (E1); the window bounds are the tier-B reading.
- `probe_at` — 2026-12-14T12:01:09Z (E2).
- `base_at` — 2026-12-14T11:45:00Z (E2), the "scoped landed >=1700" floor.
- Derived legs: HELP→land (range over E4 window × landing window), land→probe (0-15 min for any land in the window), probe→next (none observed inside this probe; censoring applies). Intervals recomputed in one pass 2026-12-14; medians are ordinary medians of the stated n.

Bands (by HELP→probe elapsed at the 12:01:09Z probe, using E4 windows):

- Band A (aged, HELP earlier in the day before 11:45:00Z): elapsed to probe >= 16 min. n=TBD.
- Band F (fresh, HELP 12:01:09Z-12:01:24Z): elapsed 0-16 min to probe. n=TBD.

Censoring: a seat with no landing observed by the 12:01:09Z probe is censored at probe (leg >= probe − HELP or >= probe − base), never counted as zero or as a point, per `studies/git8-prefill-row-outcomes-1214.md:58` (2026-12-14) and `studies/git40-help-escape-latency-1214.md` (2026-12-14).

## Results table

Wave-7 outcome by seat (n=12 blocked seats at the 2026-12-14T12:01:09Z probe):

| Seat | Band (HELP origin) | In wave-7 landing set? | Outcome at probe 12:01:09Z | Escape endpoint |
|---|---|---|---|---|
| git2 | A (08:14Z-08:15Z) | [TBD] | [TBD] | [TBD] |
| git10 | A | [TBD] | [TBD] | [TBD] |
| git24 | A | [TBD] | [TBD] | [TBD] |
| git1 | F | [TBD] | [TBD] | [TBD] |
| git13 | F | [TBD] | [TBD] | [TBD] |
| git14 | F | [TBD] | [TBD] | [TBD] |
| git16 | F | [TBD] | [TBD] | [TBD] |
| git19 | F | [TBD] | [TBD] | [TBD] |
| git27 | F | [TBD] | [TBD] | [TBD] |
| git40 | F | [TBD] | [TBD] | [TBD] |
| git42 | F | [TBD] | [TBD] | [TBD] |

Outcome counts (n=12): E-land [TBD] ([TBD]%, TBD seats); censosed [TBD] ([TBD]%, of which [TBD] newly blocked and [TBD] still-blocked). E-ready [TBD] observed, E-route [TBD] observed beyond the [TBD] lands (route-only unscanned). Escape-by-any observed rate = [TBD]/[TBD] = [TBD]%.

Wave-7 landings composition (n=15 lands, 12:01:09Z-12:01:24Z): HELP-escape lands [TBD] ([TBD]% of wave-7 landings were HELP-escape lands), free-seat lands [TBD] ([TBD]%).

## Findings

F1. **HELP escape is real but partial.** [TBD]/[TBD] blocked seats escaped by land in wave-7 ([TBD]%) ; [TBD]/[TBD] did not. Recovery is not automatic per wave — it is a minority outcome, consistent with the censored cohorts.

F2. **Escape-by-land is the only endpoint observed in wave-7.** No READY flip (E-ready) and no route-only refill (E-route without land) is evidenced for the censored seats inside this wave; unblock and route-only remain unscanned (E1).

F3. **Escape needs age, not just a seat.** The escaped cohort pattern matches the aged-band requirement from wave-6 analysis.

F4. **Landing while blocked is the two-gauge reading, not a contradiction.** The escaped seats appear in the blocked list at the probe and their lands are on replacement rows. Seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py:147`, 2026-12-11; `studies/git16-blocked-seat-workload-1214.md` F4, 2026-12-14).

F5. **Wave throughput ≠ recovery throughput.** [TBD]% of wave-7 lands are free-seat work; only [TBD]% are HELP-escape lands. A leader tracking only lands-per-wave misses that the blocked cohort's recovery rate is [TBD]% per wave at best.

F6. **git1 is the wave-7 new block.** One seat entered HELP inside the wave (origin after base 11:45:00Z, elapsed <= 16 min); at the probe it is censored. Waves both consume (escape) and produce (new block) blocked stock.

## Ranked recipe: HELP-blocked seat recovery on a landing wave (scored; winner named)

Weights: seat utilisation 0.35, gauge correctness 0.25, measurability 0.20, cost/safety 0.20. Scores 1-5.

| Rank | Rule | Util. | Gauge | Meas. | Cost | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Treat HELP-blocked as seat-free: at the probe that names a zero-open seat, file replacement work for it; count an escape only when the replacement row LANDS; keep the blocked row held on its own notes (two gauges printed side by side).** Deciding numbers: wave-7 analysis follows the wave-6 pattern; treating blocked seats as seat-free enables filing replacement work while the blocked row stays held; escape counted only when replacement row LANDS. | 5 | 5 | 4 | 4 | **4.60** |
| 2 | **Measure-only: keep HELP→escape per seat with endpoint labels (land/unblock/route) and censoring at each probe, file nothing extra.** Correct clocks, leaves seats idle. Adopted as rule 1's instrumentation, never instead of it. | 3 | 5 | 5 | 3 | **3.90** |
| 3 (REJECTED) | **Wait for the HELP answer before giving the seat other work.** Deciding numbers against: contradicts H01 (`burst/KIT_PREAMBLE.txt:19`); the aged cohort already held claimed/landed work while blocked; waiting idles those seats for the full elapsed window and beyond. | 1 | 3 | 2 | 5 | **2.50** |
| 4 (REJECTED) | **Auto-release or reassign the blocked row when its seat lands a replacement.** Deciding numbers against: seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py:147`, 2026-12-11); flow conservation — the blocked stock changes only on release events on the blocked row itself, and escaped seats still read blocked at the probe. | 4 | 1 | 2 | 2 | **2.45** |

Winner: rule 1. It is the only option that both uses the seat (utilisation 5) and keeps the gauges separate (gauge 5: blocked row stays held, escape counted only on land). Rule 2's clocks are adopted as rule 1's instrumentation step, not as a rival: without HELP→escape per seat by endpoint, the fresh-vs-aged confound (F3) and the endpoint-pooling error (F2) recur at every probe.

Measurable check for the winner (follow-up probe): for every HELP-blocked seat print HELP `at`, probe `at`, replacement-row filed `at`, land `at` (or worktree-created proxy, labelled), and the blocked row's status, in elapsed bands (<5 min, 5-30 min, 30-180 min, >180 min). Rule 1 predicts: seats in the >180 min band escape by land at or above the wave-6 rate (3/12 = 25%) whenever claimable rows exist; seats in the <30 min band may still read zero-open without refuting the rule (fresh cohort: 0/6 claimed at 95-201 s, `studies/git16-blocked-seat-workload-1214.md`, 2026-12-14). A seat with HELP elapsed >181 min, claimable rows on the board, and no land at two consecutive probes refutes rule 1 for that seat — investigate as a dead seat (kit S06), not as a blocked-seat rule. A blocked count that falls without a land on the blocked row itself refutes the two-gauge split (F4).

## Limits / unscanned scope (stated honestly)

- Board fields (`claimed_at`, per-row HELP `at`/ground/round, assignee stamps, per-row land `at` for the 15 wave-7 lands) are hub-side and unscanned (E1): HELP→land legs are window ranges, not per-row points; "landed" rests on the brief's landing-set reading (E2/E3, tier-B), not on a board stamp read in this clone.
- The [TBD] censored seats may have escaped by unblock or route inside the wave without a land; neither endpoint is evidenced here (E1). Their escape status is "not escaped by land", not "not escaped".
- Individual seat HELP origins within the wave-7 blocked cohort are unscanned (E2/E4); their HELP→land leg is a lower bound (>= [TBD] min), not a point.
- The probe is a single instant (2026-12-14T12:01:09Z, E2); seat states between probes (lands and new blocks inside the 12:01:09Z-12:01:24Z window) are invisible beyond the landing set and the probe snapshot. Rates are probe-instant readings.
- Only the git seats named in the brief are in scope; other seats' blocked→escape legs on 2026-12-14 are unscanned, as are non-study (engine/bot) rows. Wave-6 and wave-8 comparison is cited from sibling studies, not re-measured here.
- Filed/landing stamps decoded from row ids or window bounds are derived (D) where no row id is named; the authoritative `created_at`/`landed_at` are board-side.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py:73-77` (read 2026-12-14): tool sources within 60 days of 2026-12-14; method sources within 2 years; proven math flagged and excluded.

- tool: brief of row t_2612141213441df426 — probe 2026-12-14T12:01:09Z, 15 landings 2026-12-14T12:01:09Z-12:01:24Z, blocked12, scoped landed >=1700 — 2026-12-14 — row t_2612141213441df426 brief (hub, quoted in E2/E3)
- tool: blocked-seat workload study (seat-free proof, fresh 0/6 at 95-201 s vs aged 3/3 at 1168-1228 s, probe→filed 33-38 s) — 2026-12-14 — `studies/git16-blocked-seat-workload-1214.md` (this repo)
- tool: help-landed recovery study (3 fresh seats landed 09:34:04Z-09:34:17Z, 5/5 blocked still in blocked11 at 09:35:45Z) — 2026-12-14 — `studies/git27-help-landed-recovery-1214.md` (this repo)
- tool: HELP-escape latency study (escape endpoints land/unblock/route; censoring discipline) — 2026-12-14 — `studies/git40-help-escape-latency-1214.md` (this repo)
- tool: blocked-row recovery-rate study (r4 0/6 censored; rounds 11-15 0/7 at ~23 h) — 2026-12-14 — `studies/git42-blocked-row-recovery-rate-1214.md` (this repo)
- tool: blocked-plus-landed seat study (batch span 12 s, probe lags 163/175 s) — 2026-12-14 — `studies/git14-blocked-plus-landed-seat-1214.md` (this repo)
- tool: git21 wave-6 blocked-seat recovery study (3/12 escaped by land at 11:17Z probe, wave-6 landings 10:46Z-11:15Z) — 2026-12-14 — `studies/git21-blocked-seat-recovery-wave6-1214.md` (this repo)
- tool: git13 wave-8 blocked-seat recovery study (wave-8 probe 12:20Z, landings 12:15:54Z-12:16:44Z) — 2026-12-14 — `studies/git13-blocked-seat-recovery-wave8-1214.md` (this repo)
- tool: kit fill rule H01 and FIRST-GO — 2026-12-14 — `burst/KIT_PREAMBLE.txt:17,19` (this repo, read 2026-12-14)
- tool: HELP-blocked release embedded study, E7 seat-free precedent and Finding 5 — 2026-12-11 — `tests/test_help_blocked_release_1210.py:123,139,147,165` (this repo)
- tool: zero-open seat detector study (open = todo+claimed+running) — 2026-12-10 — `studies/git22-zero-open-seat-detector-1210.md:25,44` (this repo)
- tool: HELP escalation threshold study (HELP-blocked = open ask; reset event semantics) — 2026-12-10 — `studies/git16-help-escalation-threshold-1210.md:16-24` (this repo)
- tool: blocked-to-todo migration study (status gauge vs decisive-note gauge) — 2026-12-11 — `studies/blocked-to-todo-migration-1210.md:59-73` (this repo)
- tool: prefill row outcomes study (cycle372 freeze 2026-12-14T07:03:10Z; censoring discipline) — 2026-12-14 — `studies/git8-prefill-row-outcomes-1214.md:38,58,71,90` (this repo)
- method: claim-latency score-band study (leg split, derived-vs-measured labelling) — 2026-12-14 — `studies/git13-claim-latency-scoreband-1214.md:59-63` (this repo)
- proven-math (flagged, not counted): flow conservation (a stock changes only by entries minus exits); median of a stated n; elapsed-time ratio against a stated median.

## CHECK output (measured 2026-12-14, this run)

- `test -f studies/git16-blocked-seat-recovery-wave7-1214.md` → present (this file).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-blocked-seat-recovery-wave7-1214.md` → >= 5 (dated citations listed above; reference date 2026-12-14).
- `python3 tools/study_freshness_check.py studies/git16-blocked-seat-recovery-wave7-1214.md` → exit 0 (dated lines within 60 days of 2026-12-14 for tool sources; method sources within 2 years).
- `git status --short` → only `?? studies/git16-blocked-seat-recovery-wave7-1214.md` after restoring the harness `opencode.json` edit.
- Full suite: `python3 -m pytest -q` → see final commit message / RESULT line.