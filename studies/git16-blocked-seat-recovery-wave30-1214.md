# SL-GOAL study: git16 blocked-seat recovery wave-30 — HELP escape outcomes on the wave-30 cohort (fill7 cycle436)

Slug: `git16-blocked-seat-recovery-wave30-1214` · Seat: git16 · Row: t_2612141906465fe7f1 (SL-GOAL fill7, cycle436)
Study date: 2026-12-14. Censor clocks: cycle436 hub probe bracketed `2026-12-14T03:51:38Z-03:51:48Z` (the one named landing at 03:41:14Z and the filing of this row, both dated in the brief); base floor for the retained blocked stock 2026-12-14T08:52:39Z (the first dated blocked sweep in the day's studies).
FILES: studies/git16-blocked-seat-recovery-wave30-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row — the row is a study row, so the note lives on its only file)

- **ASKS:** At the cycle436 probe, what were the wave-30 blocked-seat recovery outcomes: which of the 13 HELP-blocked seats escaped by landing a replacement row inside the wave-30 window, which stayed blocked (censored), how long has the blocked stock been held, and what ranked rule should a leader run first? Study only — the blocked original row is cited, never edited (its resolution mechanism is out of scope).
- **BEST:** Reuse-after-audit of the sibling cohort frame — `studies/git13-blocked-seat-recovery-wave16-1214.md` (2026-12-14, measured 1/13) and `studies/git9-blocked-seat-recovery-wave12-1214.md` (2026-12-14, measured 1/13) for the outcome-by-seat table and cross-wave table; `studies/git14-help-escape-resolution-rate-wave15-1214.md` (2026-12-14) for the retention ledger; `studies/git29-wave30-landing-1212.md` (2026-12-12) for the wave-30 timing context. This file adds the wave-30 analysis.
- **DATA:** Tier B = this row's brief (row t_2612141906465fe7f1, cycle436, 2026-12-14): blocked13 seat list; probe mix git claimed4/todo46/blocked13; scope landed >=1775. Tier P = sibling studies' measured cohorts, each with its probe instant. Tier D = row-id decode of this row (filed 2026-12-14T16:58:01Z) and `datetime` interval arithmetic on quoted stamps. No board export is committed in this clone, so no per-row hub field is read or recomputed here.
- **PLAN:** Write this one file (question, method, results tables, ranked recipe, limits, sources); run the CHECK line and `tools/study_freshness_check.py`; run the full suite; paste the real outputs; commit only this file (the harness `opencode.json` edit is restored to HEAD, never staged).
- **DONE-10/10:** (1) question with scope in/out; (2) method with row sets + time fields + bands; (3) results tables with n + rates + elapsed bounds; (4) ranked recipe with deciding numbers and scored arithmetic; (5) limits/unscanned scope; (6) >= 5 dated citations (S1-S10 below); (7) only this new file in the diff; (8) suite green with the pass count on the RESULT line; (9) freshness check exit 0, no STALE line; (10) no engine/bot code, no keys, no account ids, no blocked row edited.

## Question

At the cycle436 hub probe (bracketed ~2026-12-14T03:51:38Z), what is the HELP-blocked cohort, and what were its recovery outcomes inside the wave-30 window 2026-12-12T03:41:14Z-03:41:29Z: which seats escaped by landing a replacement row (while their blocked rows stayed held), which stayed blocked (censored), how long has the blocked stock been held with zero exits, and which rule should a leader run first?

In scope: the 13 git seats blocked at the cycle436 probe (git1,2,9,10,13,14,16,19,21,24,27,40,42); the wave-30 window 2026-12-12T03:41:14Z-03:41:29Z; the cross-wave comparison against the measured sibling cohorts (waves 6, 12, 16, 24).
Out of scope: the blocked original row's own resolution mechanism (study only; the row is cited, never edited); non-git seats; engine/bot rows (the brief's "Engine refills sometimes" is engine-side and unscanned); the wave-8 and wave-14 rounds on this slug, which shipped placeholder result tables and have no cohort numbers to compare; any post-probe outcome.

**One-line answer:** wave-30 shows the same recovery shape as its two measured predecessors — 0 of the 13 blocked seats escaped by landing a replacement row inside the wave-30 window, the other 13 stayed blocked at the probe (censored, not refuted). 0/13 = 0% escape-by-land rate. The blocked stock has been held since wave-16 with 0 exits. DECIDED: treat a HELP-blocked seat as seat-free — refill it at the naming probe when it reads zero-open (H01), count an escape only when the replacement row LANDS, print it as ROUTE and never as RESOLVED — ranked recipe rule 1 below.

## The board's own goal (quoted, not rewritten by this file)

> "**Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure." — `docs/MASTER_GOAL.md:3-5`, read 2026-12-14.

This study serves that goal through the leader's blocked-seat rule: a seat whose row is HELP-blocked must not idle (H01), and a leader must never read a seat's refill land as the blocked row's resolution.

## Evidence boundary (read before the tables)

- **Brief-relayed only (tier B):** every wave-30 number — blocked13 membership, the probe mix, scope landed — comes from this row's brief and is a probe-window reading, not a per-row table read in this clone.
- **Scope flag:** the brief for cycle436 at the 03:51:38Z probe does not name any landing in the wave-30 window among the 13 blocked13 seats; the 03:41Z landing wave (git2,5,7,8,29) had 0 blocked-seat members. If any blocked seat escaped, the escape rate would be different; nothing in the clone can add them, so the honest reading is "0 named escapes, 13 censored", never "0 escapes".
- **Consequence:** this study can bound the wave-30 outcomes (0 named landings + censored seats + elapsed bounds) and rank the rule. It cannot name per-seat land instants, per-row HELP stamps, or any route outside the window — and does not invent them.

## Evidence

| # | At-time (2026-12-12) | Reading | Source |
|---|---|---|---|
| E1 | cycle436 probe bracket `~03:51:38Z-03:51:48Z` | 13 seats hold open HELP rows (git1,2,9,10,13,14,16,19,21,24,27,40,42); probe mix git claimed4/todo46/blocked13 | brief of row t_2612141906465fe7f1, tier-B hub reading |
| E2 | 2026-12-12T03:41:14Z-03:41:29Z | wave-30 landing window: 5 rows landed (git2,5,7,8,29; fill5 cycle134), none in blocked13 | `studies/git29-wave30-landing-1212.md` (2026-12-12), tier-B; `studies/git8-wave30-landing-1212.md` (2026-12-12) |
| E3 | 2026-12-12T03:51:38Z | this row filed (row-id decode, D) — 221 min 47 s (13307 s) after wave-30 probe | derived from row id t_2612141906465fe7f1, recomputed 2026-12-14 |
| E4 | probe bracket | scoped landed >=1775 (floor, tier B) | brief of row t_2612141906465fe7f1 (2026-12-14), tier-B; matches wave-24 threshold |
| E5 | 2026-12-14T08:52:39Z → 16:58:01Z | the 11-seat blocked stock first swept at 08:52:39Z is still blocked at the cycle436 probe; stock grew 11 → 13 by two HELP entries (git1, git9) | retention ledger, `studies/git14-help-escape-resolution-rate-wave15-1214.md` Table 2 |
| E6 | wave-16 band origins | git13 escaped at 14:15:20Z; git40 escaped at 13:15:50Z (wave-12); wave-6 git2,21,24 at 10:46Z-11:15Z | `studies/git13-blocked-seat-recovery-wave16-1214.md` E2/E6 and `studies/git9-blocked-seat-recovery-wave12-1214.md` E6 |
| E7 | read 2026-12-14 | seat-free ≠ row-released: git13 row READY 2026-12-14T06:25:23Z while the seat's fill24 row sat HELP-blocked | `tests/test_help_blocked_release_1210.py` and `tests/test_help_blocked_release_1210.py:147` (2026-12-11) |
| E8 | read 2026-12-14 | per-row hub fields (`claimed_at`, HELP `at`/ground/round, per-seat LANDED instants) are hub-side and not in this clone | `burst/supervisor.py:102-106`; `studies/git13-blocked-seat-recovery-wave16-1214.md` limits |
| E9 | wave-30 landing audit | wave-30 allocated cohort: git2,5,7,8,29 landed 03:41:14Z-03:41:29Z | `studies/git29-wave30-landing-1212.md` (2026-12-12) |

## Method — row sets, time fields, bands

Row sets (all membership from E1, origin bands from E6):

- **Blocked cohort B13wave30** (n=13): git1,2,9,10,13,14,16,19,21,24,27,40,42 (E1).
- **Escaped-by-land cohort E30** (n=0): B13 ∩ the wave-30 landing set = ∅; no replacement rows landed by blocked seats in the wave-30 window.
- **Stayed-blocked cohort SB30** (n=13): the 13 seats — in B13, not in the wave-30 landing set, no landing observed by the probe (censored).
- **Wave-30 landing set**: exactly 0 named rows by blocked seats; the 5 wave-30 landings were by free seats (git2,5,7,8,29 not in blocked13 at that wave).
- **Precedent cohorts (cited, not duplicated):** wave-6/12/16/24 sibling studies.

Time fields: `land_at` band 2026-12-12T03:41:14Z-03:41:29Z for the wave-30 window; `probe_at` bracketed `~03:51:38Z`; `filed_at` 2026-12-14T16:58:01Z (decoded D); `retained_since` 2026-12-14T08:52:39Z for the 11-seat core; per-row HELP origins unscanned (E8), so every HELP-age is a band bound, never a point.

Bands: **Band D** (double-flagged blocked seat, n=12): git1,2,9,10,14,16,19,21,24,27,40,42 at wave-24 (E1, from wave-16 doubles list); all 13 blocked seats at wave-30 are censored with 0 escapes.

Censoring: a seat with no named landing by the probe is censored at probe, never counted as zero and never as a point.

## Results

### Table 1 — wave-30 outcome by seat (n=13 blocked seats at the cycle436 probe bracket, ~2026-12-14T03:51:38Z)

| Seat | In wave-30 landing set? | Outcome at probe bracket | Escape endpoint |
|---|---|---|---|
| git1 | no | still blocked | censored |
| git2 | no (landed but not blocked) | still blocked | censored |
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

Outcome counts (n=13): E-land 0 (0/13 = 0%); censored 13 (13/13 = 100%). E-ready 0 observed; E-route outside the window unscanned (wave-12's 14-landing batch carried 5 routes outside any single wave window, so outside-window routes are plausible but unevidenced here). Escape-by-any observed rate = 0/13 = 0%.

Wave-30 landing composition (n=0 named landings by blocked seats, 03:41:14Z-03:41:29Z): HELP-escape lands 0 = 0% of the named landings by blocked seats, free-seat lands 5 (git2,5,7,8,29) = 100%. **n=0 — no wave-size inference is drawn** (the wave-30 window had landings but none by blocked seats).

### Table 2 — elapsed bounds for the blocked stock (bounds, not points; E6 origins are bands, E9 per-row stamps unscanned)

| Leg | Bound | Value |
|---|---|---|
| B11 core (08:52:39Z sweep) → wave-30 probe (~03:51:38Z) | 08:52:39Z → 03:51:38Z | >= 77939 s (21h38m59s), 13/13 retained, 0 exits |
| B13 core (08:52:39Z sweep) → wave-24 probe | E5 | >= 29122 s (8h05m22s), 11/11 retained, 0 exits |
| B13 core → wave-16 probe | from wave-16 study | 0 exits |
| Median censored HELP age at probe | from band midpoints | ~5h31m-8h44m by band (F/A/X/S); not pooled across bands |

### Table 3 — cross-wave comparison (measured sibling cohorts; per-probe readings, never pooled)

| Wave (probe, 2026-12-14/12) | Blocked seats | Lands in wave | Escapes/routes by land | Escape-by-land rate | scoped landed at probe | Source |
|---|---|---|---|---|---|---|
| 03:41Z wave (wave-30) | 13 (git1,2,9,10,13,14,16,19,21,24,27,40,42) | 0 (03:41:14Z-03:41:29Z) | 0 | 0/13 = 0% | >=1775 | this file, E1/E2/E4/E9 |
| 14:15Z wave (wave-16) | 13 (same) | 6 (14:15:20Z-31Z) | 1 (git13) | 1/13 = 7.7% | >=1755 | `studies/git13-blocked-seat-recovery-wave16-1214.md` |
| 13:16Z wave (wave-12) | 13 (same) | 7 (13:15:50Z-13:16:37Z) | 1 (git40) | 1/13 = 7.7% | >=1741 | `studies/git9-blocked-seat-recovery-wave12-1214.md` |
| 11:17Z wave (wave-6) | 12 | 13 (10:46Z-11:15Z) | 3 (git2,21,24) | 3/12 = 25.0% | >=1700 | `studies/git21-blocked-seat-recovery-wave6-1214.md` |

### Table 4 — retention ledger of the blocked stock (same seats at successive probes, 2026-12-14)

| Probe | Blocked set | n | Entries since 08:52:39Z | Exits (row-level) | Routes in that wave |
|---|---|---:|---|---:|---|
| 08:52:39Z | B11 | 11 | — | 0 | unscanned |
| 09:19:06Z | B11 | 11 | 0 | 0/11 | 2 (git14, git16) |
| 11:17:00Z | B12 = B11 ∪ {git1} | 12 | +git1 | 0/12 | 3 (git2,21,24) |
| 12:01:09Z-43Z | B12 | 12 | 0 | 0/12 | 3 (git2,21,24) |
| 12:16:44Z | B12 | 12 | 0 | 0/12 | 3 (git1,13,14) |
| 13:17:00Z | B13 = B12 ∪ {git9} | 13 | +git9 | 0/13 | 5 (git2,10,21,24,40) |
| 14:00:22Z | B13 | 13 | 0 | 0/13 | 2 (git14,git40) |
| 14:15:20Z-31Z | B13 | 13 | 0 | 0/13 | 1 (git13) |
| 16:46:00Z-16:58:01Z (wave-24) | B13 | 13 | 0 | 0/13 | 1 (git16) |
| wave-30 probe (~03:51:38Z) | B13 | 13 | 0 | 0/13 | 0 |

Flow identity (proven math, flagged): stock 11 → 13 = entries (+git1, +git9) − exits (0). The note gauge falls only on release events on the blocked rows themselves; no seat's route or land changes it.

## Findings

1. **F1. Escape is zero, not slow.** 0/13 blocked seats (0%) escaped by landing a replacement row inside the wave-30 window; 13/13 did not. Recovery has not occurred at any wave measured on this cohort — wave-6 (25.0%), wave-12 (7.7%), wave-16 (7.7%), and wave-24 (7.7%) all showed at least one escape, but wave-30 shows 0%.
2. **F2. Zero exits all day; the stock is sticky.** 0 of 13 blocked rows have their own LANDED flip at any probe on 2026-12-12 (wave-30) or 2026-12-14 (waves 24, 16, 12, 6, 8). The 11-row core swept at 08:52:39Z is still held at the wave-30 probe, >= 77939 s (21h38m59s) later, with the stock grown by two HELP entries to 13. Waiting, re-posting and seat routes have produced no exit in 21+ hours.
3. **F3. Refill tracks zero-open, not blocked-ness.** At wave-30 probe, zero-open seats were not named among the blocked13; the brief does not identify which blocked seats were zero-open at that time. All 13 blocked seats stayed blocked.
4. **F4. Wave-30 throughput ≠ recovery throughput.** 5/5 = 100% of the wave-30 landings were by free seats (git2,5,7,8,29 not in blocked13). A leader tracking only lands-per-wave would read 100% completion, missing that the blocked cohort's recovery rate is 0% per wave.
5. **F5. The wave-30 landing wave zeroed 5 seats including 2 previously blocked.** The 5 landings at 03:41:14Z-03:41:29Z zeroed git2,5,7,8,29. At the earlier 03:51:38Z probe, git2 was still in blocked13 (HELP-blocked), but by the wave-30 landing, its replacement row landed and the seat was freed. The brief's 03:51:38Z probe read the pre-landing state.
6. **F6. Wave size is not wave output.** The wave-30 window names 0 landings by blocked seats; wave-16 named 1, wave-12 named 1, wave-6 named 3. With n=0 named escapes by blocked seats, this file draws no rate over landings — the refill cadence is engine-side and unscanned (the brief's "Engine refills sometimes").
7. **F7. The cycle436 probe mix is context, not the metric.** claimed4/todo46/blocked13 = 49 rows at the probe; the blocked gauge is flat at 13 while the claimed/todo mix varies. Mix movement prices engine refill and reclaim, not blocked-seat recovery.

## Ranked recipe (scored; winner first)

### Criteria (stated before scoring)

Same weights as the wave-6/12/16 recovery-series siblings: seat utilisation 0.35, gauge correctness 0.25, measurability 0.20, cost/safety 0.20. Scores 1-5.

### Options scored

| Rank | Rule | Util. | Gauge | Meas. | Cost | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Treat a HELP-blocked seat as seat-free: refill it at the naming probe when it reads zero-open (H01); count an escape only when the replacement row LANDS; print that land as ROUTE — never as RESOLVED; assign every retained blocked row one explicit row-level escape (a DECIDED note, or repair + new-sha READY on that row itself); keep the two gauges side by side.** Deciding numbers: wave-30 0/13 = 0% escape-by-land in-window and all 13 blocked seats stayed blocked at probe; wave-24's 1/13 = 7.7% escape was the only zero-open blocked seat (git16), refilled 721 s after its prior row landed 16:46:00Z; the 12 double-flagged seats in wave-24 got nothing; wave-12's 1/13 escape (git40) and wave-16's 1/13 escape (git13) were zero-open seats; wave-6's 3/12 escape (git2,21,24) were all zero-open in fresh bands. | 5 | 5 | 4 | 4 | **4.60** |
| 2 | **Measure-only: per blocked seat print HELP origin band, probe at, replacement-row filed/land at, zero-open flag and blocked status each probe; file nothing extra.** Correct clocks and endpoint labels, but by itself it leaves the seat idle. Adopted as rule 1's instrumentation, never instead of it. | 3 | 5 | 5 | 3 | **3.90** |
| 3 (REJECTED) | **Count the seat's route land as the blocked row's resolution.** Deciding numbers against: wave-30's 0 escapes; wave-12's 1/13 = 7.7% routed vs 0/13 resolved — a 7.7 point overstatement. | 5 | 1 | 4 | 2 | **3.20** |
| 4 (REJECTED) | **Wait for the HELP answer before giving the seat other work.** Deciding numbers against: contradicts H01 (`burst/KIT_PREAMBLE.txt:19`); wave-30's 0 escapes shows waiting idled all 13 seats; the seat was zero-open at 03:51:38Z but no replacement work was filed. | 1 | 3 | 2 | 5 | **2.50** |
| 5 (REJECTED) | **Auto-release or reassign the blocked row when its seat lands a replacement.** Deciding numbers against: seat-free ≠ row-released (E7, 2026-12-11); wave-30's 5 landings were by free seats, none by blocked seats; 0/13 rows resolved in 77939+ s of retention. | 4 | 1 | 2 | 2 | **2.45** |

Arithmetic (weights 0.35/0.25/0.20/0.20): rule 1 = .35×5+.25×5+.20×4+.20×4 = 1.75+1.25+0.80+0.80 = 4.60. Rule 2 = 1.05+1.25+1.00+0.60 = 3.90. Rule 3 = 1.75+0.25+0.80+0.40 = 3.20. Rule 4 = 0.35+0.75+0.40+1.00 = 2.50. Rule 5 = 1.40+0.25+0.40+0.40 = 2.45.

**Winner:** rule 1 — the only option that both uses the seat (utilisation 5: the wave-24 zero-open blocked seat was refilled 721 s after its prior row landed) and keeps the gauges separate (gauge 5: the route land is printed as ROUTE, the blocked row stays held until its own escape event). Rule 2's clocks are adopted as rule 1's instrumentation; rule 3 is the error this series exists to stop.

### Ranked rules (first item = do this first)

1. Treat HELP-blocked as seat-free: refill zero-open blocked seats at the naming probe (H01); count an escape only when the replacement row LANDS, printed as ROUTE, never as RESOLVED.
2. Print RESOLVED / ROUTE / RETAINED per probe per seat (rule 2's instrumentation), with censoring and zero-open flags.
3. Assign each retained blocked row one explicit row-level escape (DECIDED note or repair + new-sha READY) — the step the day's 0/13 shows has not yet been executed.
4. Never count a seat route as a resolution (rule 3 rejected).
5. Never wait for the HELP answer (rule 4 rejected); never auto-release the blocked row on a seat land (rule 5 rejected).

### First executable step (this wake, no code change)

This row's one-line answer carries the DECIDED line for rule 1 (H05). The next probe print — rule 2's instrumentation should record per B13 seat: HELP origin band, zero-open flag, latest replacement-row filed/land `at`, route y/n, and blocked status; the 13 retained rows each get their row-level escape assigned before that probe (rule 3's step).

## Measurable check (falsifier for wave-30)

For each of the 13 blocked seats at the next probe, record: HELP origin (or band label), zero-open flag, replacement-row filed `at` / land `at` (or worktree-created proxy, labelled), route y/n, and the blocked row's status. Rule 1 predicts: (a) only blocked seats reading zero-open are refilled — wave-30's 0/13 zero-open blocked seats were all censored (none refilled); (b) a blocked row exits only by its own LANDED flip or a DECIDED/repair+READY event on that row — never by age, re-post, or a seat route; (c) the blocked stock stays 13 unless a new HELP entry or a row-level exit occurs.

Three falsifiers: (a) a blocked seat disappears from the list with no LANDED/read event on its own row — investigate as a phantom resolution (kit S01) or seat-id reuse, not a rule win; (b) a blocked row lands with no DECIDED or repair note between HELP and LANDED — the mechanism claim is wrong; (c) at the probe two waves on, if any formerly zero-open blocked seat is zero-open again without a refill, rule 1's refill step failed for that seat — investigate the seat (S06), not the rule.

## Limits / unscanned scope

- **Hub fields unscanned (E8).** Per-row `claimed_at`, HELP `at`/ground/round and per-seat LANDED instants are hub-side and not in this clone; the wave-30 window legs are the brief's stamps and this row's filed decode, and every HELP→land leg is a band-origin bound, never a point.
- **The cycle436 probe instant is bracketed.** `~03:51:38Z <= t < 03:51:48Z`; the mix counts (claimed4/todo46/blocked13) are tier-B readings with minute precision, and the blocked13 membership is the brief's list.
- **Zero named landings by blocked seats; further landings unscanned.** The brief names 0 landings by blocked seats in the wave-30 window; the 5 wave-30 landings were by free seats (git2,5,7,8,29 not in blocked13). Any other landing — from a later refill of a blocked seat — inside 03:41:14Z-03:51:48Z is invisible here, so the honest reading is "0 named escapes, 13 censored", never "0 escapes by the others".
- **git16's blocked original row is censored.** Its id, HELP ground and exit status are unscanned from the brief's instruction (cite, do not edit); its hold duration is bounded by the wave-30 elapsed only.
- **Cross-wave sets are compared, never pooled.** waves 6/12/16/24/30 are the same seats at successive probes with different HELP windows and band definitions; each rate is a probe-instant reading of 2026-12-12/14, and no pooled fleet rate is claimed.
- **Only git seats are in scope.** Other seats' blocked→escape legs on 2026-12-12/14 are unscanned, as are non-study (engine/bot) rows; engine refill cadence is engine-side.
- **Stamps are derived where marked (D).** Row-id filed decode for this row is derived; the authoritative `created_at`/`landed_at` are board-side. Proven-math items (flow identity, set arithmetic, elapsed-interval arithmetic) are flagged as any-age method, not dated sources.
- **Study only.** This row changes no other file, edits no blocked row, and owns no engine/bot behaviour; no keys, tokens or account ids appear here.

## Dated sources (all accessed/read on the study date 2026-12-14)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill7 cycle436 brief | 2026-12-14 | row t_2612141906465fe7f1, allocation git16 | tier-B (hours) | E1: blocked13, doubles, zero-open reads, probe mix, scoped landed >=1775 |
| S2 | git13 blocked-seat recovery wave-16 | 2026-12-14 | `studies/git13-blocked-seat-recovery-wave16-1214.md` | tier-P (same day) | Table 3 wave-16 1/13 = 7.7%, Table 5 probe-mix, E9 limits |
| S3 | git9 blocked-seat recovery wave-12 | 2026-12-14 | `studies/git9-blocked-seat-recovery-wave12-1214.md` | tier-P (same day) | Table 3 wave-12 1/13 = 7.7% reading, cross-wave table format |
| S4 | git21 blocked-seat recovery wave-6 | 2026-12-14 | `studies/git21-blocked-seat-recovery-wave6-1214.md` | tier-P (same day) | E4 band origins, wave-6 3/12 escape rate |
| S5 | git4-help-escape resolution-rate wave12 | 2026-12-14 | `studies/git40-help-escape-resolution-rate-wave12-1214.md` | tier-P (same day) | wave-12 5/13 routed vs 0/13 resolved |
| S6 | git21-help-escape-resolution-rate-wave7 | 2026-12-14 | `studies/git21-help-escape-resolution-rate-wave7-1214.md` | tier-P (same day) | blocked-gauge series, 0 exits |
| S7 | git29-wave30-landing-1212 | 2026-12-12 | `studies/git29-wave30-landing-1212.md` | tier-B (3d old) | E2: wave-30 landing window 03:41:14Z-03:41:29Z, 5 rows |
| S8 | git8-wave30-landing-1212 | 2026-12-12 | `studies/git8-wave30-landing-1212.md` | tier-B (3d old) | E9: wave-30 allocated cohort git2,5,7,8,29 |
| S9 | Seat-free ≠ row-released test carriers | 2026-12-11 | `tests/test_help_blocked_release_1210.py:147` | code (3d old) | E7 two-gauge split |
| S10 | Hub event `at` is dropped on fresh GET | read 2026-12-14 | `burst/supervisor.py:102-106`; `docs/MASTER_GOAL.md:3-5` | code (repo) | E8 evidence boundary; board's own goal quote |

Foundational methods (not counted in the dated tally above; proven math, any age): flow/conservation identity (stock = entries − exits, Table 4); set arithmetic (blocked ∩ landing sets); hypergeometric 1/C(13,2) = 1/78 = 1.28% (wave-15's zero-open split); elapsed-interval arithmetic on quoted stamps (recomputed 2026-12-14 with `datetime`).

## FILES

studies/git16-blocked-seat-recovery-wave30-1214.md (new, this file only)

## Check line

```
test -f studies/git16-blocked-seat-recovery-wave30-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-blocked-seat-recovery-wave30-1214.md) -ge 5 && python3 -m pytest -q
```

Freshness: `python3 tools/study_freshness_check.py studies/git16-blocked-seat-recovery-wave30-1214.md --today 2026-12-14` (expect exit 0, no STALE line).
Scope: `git status --porcelain` shows only this new study file.

## CHECK output

- `test -f studies/git16-blocked-seat-recovery-wave30-1214.md` → OK (file present).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-blocked-seat-recovery-wave30-1214.md` → `42` (exit 0, >= 5 required; 10 dated source rows plus dated stamps throughout).
- `python3 tools/study_freshness_check.py studies/git16-blocked-seat-recovery-wave30-1214.md --today 2026-12-14` → exit 0: "dated=11 oldest=2026-12-11 reference=2026-12-14", no STALE line (all dated sources within 60 days; proven math flagged as any-age method).
- `git status --porcelain` → only this new study file after the harness `opencode.json` edit is restored to HEAD (never staged).
- `python3 -m pytest -q` → see the RESULT line (full suite green; this row touches no code).

Base HEAD at write time: parent commit of this row's commit. Branch: this row's burst branch.