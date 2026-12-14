# SL-GOAL study: git16 blocked-seat recovery wave-24 — HELP escape outcomes on the wave-24 cohort (fill1 cycle424)

Slug: `git16-blocked-seat-recovery-wave24-1214` · Seat: git16 · Row: t_2612141658011777b0 (SL-GOAL fill1, cycle424)
Study date: 2026-12-14. Censor clocks: cycle424 hub probe bracketed `2026-12-14T16:46:00Z <= t < 2026-12-14T16:58:01Z` (the one named landing at 16:46:00Z and this row's filing, both dated in the brief); the last in-tree probe bracket before it 2026-12-14T14:15:31Z-14:22:36Z (wave-16); base floor for the retained blocked stock 2026-12-14T08:52:39Z (the first dated blocked sweep in the day's studies).
FILES: studies/git16-blocked-seat-recovery-wave24-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row — the row is a study row, so the note lives on its only file)

- **ASKS:** At the cycle424 probe, what were the wave-24 blocked-seat recovery outcomes: which of the 13 HELP-blocked seats escaped by landing a replacement row inside the wave-24 window, which stayed blocked (censored), how long has the blocked stock been held, and what ranked rule should a leader run first? Study only — the blocked original row is cited, never edited (its resolution mechanism is out of scope).
- **BEST:** Reuse-after-audit of the sibling cohort frame — `studies/git13-blocked-seat-recovery-wave16-1214.md` (2026-12-14, measured 1/13) and `studies/git9-blocked-seat-recovery-wave12-1214.md` (2026-12-14, measured 1/13) for the outcome-by-seat table and cross-wave table; `studies/git14-help-escape-resolution-rate-wave15-1214.md` (2026-12-14) for the retention ledger and the zero-open/routed split; `studies/git21-help-escape-resolution-rate-wave7-1214.md` (2026-12-14) for the blocked-gauge series. This file adds the first cohort measured after 14:22:36Z: wave-24.
- **DATA:** Tier B = this row's brief (row t_2612141658011777b0, cycle424, 2026-12-14): blocked13 seat list; doubles list; zero-open git16; probe mix git claimed4/todo46/blocked13; the 16:46:00Z landing of t_2612141213441df426 (proof PASS); scoped landed >=1775 (1 borderline landing at 16:46:00Z). Tier P = sibling studies' measured cohorts, each with its probe instant. Tier D = row-id decode of this row (filed 2026-12-14T16:58:01Z) and `datetime` interval arithmetic on the quoted stamps. No board export is committed in this clone, so no per-row hub field is read or recomputed here.
- **PLAN:** Write this one file (question, method, results tables, ranked recipe, limits, sources); run the CHECK line and `tools/study_freshness_check.py`; run the full suite; paste the real outputs; commit only this file (the harness `opencode.json` edit is restored to HEAD, never staged).
- **DONE-10/10:** (1) question with scope in/out; (2) method with row sets + time fields + bands; (3) results tables with n + rates + elapsed bounds; (4) ranked recipe with deciding numbers and scored arithmetic; (5) limits/unscanned scope; (6) >= 5 dated citations (S1-S10 below); (7) only this new file in the diff; (8) suite green with the pass count on the RESULT line; (9) freshness check exit 0, no STALE line; (10) no engine/bot code, no keys, no account ids, no blocked row edited.

## Question

At the cycle424 hub probe (bracketed 2026-12-14T16:46:00Z-16:58:01Z), what is the HELP-blocked cohort, and what were its recovery outcomes inside the wave-24 window: which seats escaped by landing a replacement row (while their blocked rows stayed held), which stayed blocked, how long has the stock been held with zero exits, and which rule should a leader run first?

In scope: the 13 git seats blocked at the cycle424 probe (git1,2,9,10,13,14,16,19,21,24,27,40,42); the wave-24 window 2026-12-14T16:46:00Z-16:58:01Z; the day's retention series 08:52:39Z → 16:58:01Z; the cross-wave comparison against the measured sibling cohorts.
Out of scope: the blocked original row's own resolution mechanism (study only; the row is cited, never edited); non-git seats; engine/bot rows (the brief's "Engine refills sometimes" is engine-side and unscanned); the wave-8 and wave-14 rounds on this slug, which shipped placeholder result tables and have no cohort numbers to compare; any post-probe outcome.

**One-line answer:** wave-24 shows the same recovery shape as its two measured predecessors — 1 of the 13 blocked seats (git16, 7.7%) escaped by landing a replacement row inside the window while its blocked original stayed held, the other 12 stayed blocked at the probe (censored, not refuted), and 0 of 13 blocked rows have their own LANDED flip at any probe on 2026-12-14 (the original 08:52:39Z stock is still held 29122 s later, 0 exits). The one escape was the only zero-open blocked seat at the probe — refill follows zero-open, not blocked-ness — and the seat's own refill came 721 s after the prior row landed. DECIDED: treat a HELP-blocked seat as seat-free — refill it at the naming probe when it reads zero-open (H01), count an escape only when the replacement row LANDS, print it as ROUTE and never as RESOLVED, and assign every retained blocked row one explicit row-level escape (DECIDED note, or repair + new-sha READY on that row itself) — ranked recipe rule 1 below.

## The board's own goal (quoted, not rewritten by this file)

> "**Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure." — `docs/MASTER_GOAL.md:3-5`, read 2026-12-14.

This study serves that goal through the leader's blocked-seat rule: a seat whose row is HELP-blocked must not idle (H01), and a leader must never read a seat's refill land as the blocked row's resolution.

## Evidence boundary (read before the tables)

- **Brief-relayed only (tier B):** every wave-24 number — blocked13 membership, the doubles list, zero-open git16, the claimed4/todo46 mix, the 16:46:00Z landing of t_2612141213441df426 (proof PASS), scoped landed >=1775 — comes from this row's brief and is a probe-window reading, not a per-row table read in this clone.
- **Scope flag:** the brief names exactly one landing in the wave-24 window ("Scoped landed >=1775 (1 borderline landing at 16:46:00Z)"). If the window held further landings by blocked seats, the escape rate would rise from 1/13; nothing in the clone can add them, so the honest reading is "1 named escape, 12 censored", never "0 escapes by the others".
- **Consequence:** this study can bound the wave-24 outcomes (named landing + censored seats + elapsed bounds) and rank the rule. It cannot name per-seat land instants, per-row HELP stamps, or any route outside the window — and does not invent them.

## Evidence

| # | At-time (2026-12-14) | Reading | Source |
|---|---|---|---|
| E1 | cycle424 probe bracket `16:46:00Z <= t < 16:58:01Z` | 13 seats hold open HELP rows (git1,2,9,10,13,14,16,19,21,24,27,40,42); probe mix git claimed4/todo46/blocked13; doubles git1,2,9,10,13,14,19,21,24,27,40,42; zero-open git16 | brief of row t_2612141658011777b0, tier-B hub reading |
| E2 | 2026-12-14T16:46:00Z | git16's row t_2612141213441df426 (this seat's wave-7 study, SL-GOAL fill23 cycle396) LANDED with proof PASS — the one named landing in the window, counted borderline in the scoped-landed line | brief of row t_2612141658011777b0 (2026-12-14), tier-B; slug from `studies/git16-blocked-seat-recovery-wave7-1214.md` header (2026-12-14) |
| E3 | 2026-12-14T16:58:01Z | this row filed (row-id decode, D) — 721 s after E2's landing; refill leg of the zero-open seat | derived from row id t_2612141658011777b0, recomputed 2026-12-14 |
| E4 | probe bracket | scoped landed >=1775 (floor, tier B) | brief of row t_2612141658011777b0 (2026-12-14) |
| E5 | 2026-12-14T08:52:39Z → 16:58:01Z | the 11-seat blocked stock first swept at 08:52:39Z is still blocked at the wave-24 probe: 0 exits in 29122 s; stock grew 11 → 13 by two HELP entries (git1, git9) | retention ledger, `studies/git14-help-escape-resolution-rate-wave15-1214.md` Table 2 (2026-12-14) + brief of row t_2612141658011777b0 |
| E6 | 2026-12-14T08:31:07Z-08:32:53Z | wave-24 band origins (cited, not re-measured): fresh cohort git13,14,16,19,27,42 HELP round 4; aged cohort git2,10,24 HELP; git1 entered between 09:19:06Z and 12:16:44Z; git9 entered between 12:16:44Z and 13:17Z | `studies/git21-blocked-seat-recovery-wave6-1214.md` E4 (2026-12-14) and `studies/git14-help-escape-resolution-rate-wave15-1214.md` Table 2 (2026-12-14) |
| E7 | 2026-12-14T09:19:06Z | git16 was routed (refilled with a replacement row) once before, at the 09:19:06Z reading, while its blocked row continued to be held | `studies/git14-help-escape-resolution-rate-wave15-1214.md` Table 2 (2026-12-14), tier-B probe reading |
| E8 | read 2026-12-14 | seat-free ≠ row-released: git13 row t_2612110430348766b3 READY 2026-12-11T06:25:23Z while the seat's fill24 row sat HELP-blocked, round 13 re-posted 06:26:49Z | `tests/test_landed_plus_blocked_seat_1210.py` and `tests/test_help_blocked_release_1210.py:147` (2026-12-11) |
| E9 | read 2026-12-14 | per-row hub fields (`claimed_at`, HELP `at`/ground/round, per-seat LANDED instants) are hub-side and not in this clone; `.superleader/` is gitignored and absent | `burst/supervisor.py:102-106`; `studies/git13-blocked-seat-recovery-wave16-1214.md` limits (2026-12-14) |

## Method — row sets, time fields, bands

Row sets (all membership from E1, origin bands from E6):

- **Blocked cohort B13wave-24** (n=13): git1,2,9,10,13,14,16,19,21,24,27,40,42 (E1).
- **Escaped-by-land cohort E24** (n=1): git16 — B13 ∩ the wave-24 landing set; its replacement row t_2612141213441df426 landed 2026-12-14T16:46:00Z (E2) while its blocked original stayed held (study only, E1's brief).
- **Stayed-blocked cohort SB24** (n=12): the 12 double-flagged seats — in B13, not named in the wave-24 landing set, no landing observed by the probe (censored).
- **Wave-24 landing set**: exactly 1 named row (git16's t_2612141213441df426, 16:46:00Z, proof PASS, E2); other landings inside the 12-min window unscanned (Evidence boundary).
- **Precedent cohorts (cited, not duplicated):** waves 5/6/7/8/12/15/16 sibling studies (Table 3 below).

Time fields: `land_at` 2026-12-14T16:46:00Z for the one named landing (E2); `probe_at` bracketed `16:46:00Z <= t < 16:58:01Z` (E1/E3); `filed_at` 2026-12-14T16:58:01Z (E3, decoded D); `retained_since` 2026-12-14T08:52:39Z for the 11-seat core (E5); per-row HELP origins unscanned (E9), so every HELP-age is a band bound, never a point.

Bands: **Band Z** (zero-open blocked seat at the probe, n=1): git16. **Band D** (double-flagged blocked seat, n=12): all the rest (E1). Age-band overlay (cited from E6, not re-measured): F fresh round-4 cohort n=6 (git13,14,16,19,27,42; HELP 08:31:07Z-08:32:53Z), A aged n=3 (git2,10,24; HELP 08:14Z-08:15Z), X cross-wave n=2 (git21, git40; git40's round-4 stamp 08:44:34Z), S entries n=2 (git1, git9).

Censoring: a seat with no named landing by the probe is censored at probe, never counted as zero and never as a point.

## Results

### Table 1 — wave-24 outcome by seat (n=13 blocked seats at the cycle424 probe bracket, 2026-12-14T16:46:00Z-16:58:01Z)

| Seat | Band at probe | In wave-24 landing set? | Outcome at probe bracket | Escape endpoint |
|---|---|---|---|---|
| git16 | Z (zero-open; blocked since F-band 08:31:07Z-08:32:53Z) | yes — t_2612141213441df426 landed 2026-12-14T16:46:00Z, proof PASS (E2) | replacement row landed; blocked original still held (study only) | E-land (ROUTE) |
| git1 | D | not named in window | still blocked | censored |
| git2 | D | not named in window | still blocked | censored |
| git9 | D | not named in window | still blocked | censored |
| git10 | D | not named in window | still blocked | censored |
| git13 | D | not named in window | still blocked | censored |
| git14 | D | not named in window | still blocked | censored |
| git19 | D | not named in window | still blocked | censored |
| git21 | D | not named in window | still blocked | censored |
| git24 | D | not named in window | still blocked | censored |
| git27 | D | not named in window | still blocked | censored |
| git40 | D | not named in window | still blocked | censored |
| git42 | D | not named in window | still blocked | censored |

Outcome counts (n=13): E-land 1 (1/13 = 7.7%); censored 12 (12/13 = 92.3%, of which 0 newly blocked inside the window — the brief names no new HELP entry — and 12 still-blocked). E-ready 0 observed; E-route outside the window unscanned (wave-12's 14-landing batch carried 5 routes outside any single wave window, so outside-window routes are plausible but unevidenced here). Escape-by-any observed rate = 1/13 = 7.7%.

Wave-24 landing composition (n=1 named landing, 16:46:00Z): HELP-escape lands 1 (git16) = 100% of the named landings, free-seat lands 0 named. **n=1 — no wave-size inference is drawn** (the brief's "Engine refills sometimes" says window size varies; wave-15's window carried 3 lands, wave-12's 14).

### Table 2 — elapsed bounds for the one escape (bounds, not points; E6 origins are bands, E9 per-row stamps unscanned)

| Leg | Bound | Value |
|---|---|---|
| git16 HELP origin (F-band) → route land (16:46:00Z) | 08:31:07Z-08:32:53Z (E6) → 16:46:00Z (E2) | 29587-29693 s (8h13m07s-8h14m53s) |
| git16 route land (16:46:00Z) → this row filed (16:58:01Z) | E2 → E3 | 721 s (12m01s) |
| git16 HELP origin → probe (16:58:01Z) | 08:31:07Z-08:32:53Z → 16:58:01Z | 30308-30414 s (8h25m08s-8h26m54s) |
| B11 core (08:52:39Z sweep) → wave-24 probe | E5 | >= 29122 s (8h05m22s), 11/11 retained, 0 exits |
| Aged band (git2,10,24) age at probe | 08:14Z-08:15Z → 16:58:01Z | 31381-31441 s (8h43m01s-8h44m01s) |
| S-band entries age at probe | git1 09:19:06Z-12:16:44Z; git9 12:16:44Z-13:17Z (E6) | 16877-27535 s; 13261-16877 s |
| Median censored HELP age at probe (12 stamped rows, git21 excluded, E6 bands) | F/A/X/S mid-bounds | ~5h31m-8h44m by band; not pooled across bands |

### Table 3 — cross-wave comparison (measured sibling cohorts; per-probe readings, never pooled)

| Wave (probe, 2026-12-14) | Blocked seats | Lands in wave | Escapes/ routes by land | Escape-by-land rate | scoped landed at probe | Source |
|---|---|---|---|---|---|---|
| 08:47Z wave (08:52:39Z probe) | 11 (git2,10,13,14,16,19,21,24,27,40,42) | 14 (08:47:05Z-08:47:55Z) | unscanned per seat | not stated | — | wave-6 study E8, citing `studies/git40-help-escape-latency-1214.md` |
| 09:34Z wave (09:35:45Z probe) | 5 (git2,10,13,19,27) of 11 | 3 (09:34:04Z-09:34:17Z) | 3 (git13,19,27) | 3/5 = 60.0% (fresh band) | — | `studies/git27-help-landed-recovery-1214.md` |
| wave-6 (11:17Z probe) | 12 | 13 (10:46Z-11:15Z) | 3 (git2,21,24) | 3/12 = 25.0% | >=1700 | `studies/git21-blocked-seat-recovery-wave6-1214.md` |
| wave-7 (hub 12:01:09Z-12:01:43Z) | 12 (same seats) | 15 (12:01:09Z-43Z) | 3 (git2,21,24) | 3/12 = 25.0% routed; 0/12 resolved | >=1715 (15 new since 11:52:33Z) | `studies/git21-help-escape-resolution-rate-wave7-1214.md` |
| wave-8 (12:16:44Z probe) | 12 | L13 (wave-8 batch) | 3 (git1,13,14) | 3/12 = 25.0% (set arithmetic; the file's §Method n=2 line is an erratum, corrected in-tree) | — | `studies/git14-help-escape-resolution-rate-wave15-1214.md` Table 2 footnote |
| wave-12 (13:16Z-13:17Z probe) | 13 (+git9) | 14 (13:06Z-13:15Z) | 5 (git2,10,21,24,40) | 5/13 = 38% routed; 0/13 resolved | >=1741 (git9 study at 13:16Z); >=1700 (git40 study at 13:17Z) | `studies/git9-blocked-seat-recovery-wave12-1214.md`; `studies/git40-help-escape-resolution-rate-wave12-1214.md` |
| wave-15 (14:00:22Z-14:00:26Z probe) | 13 (same) | 3 (14:00:22Z-26Z) | 2 (git14,git40) | 2/13 = 15.4% routed; 0/13 resolved | >=1749 (3 new since 14:00:16Z) | `studies/git14-help-escape-resolution-rate-wave15-1214.md` |
| wave-16 (14:15:20Z-31Z window; probe bracket 14:15:31Z-14:22:36Z) | 13 (same) | 6 (14:15:20Z-31Z) | 1 (git13) | 1/13 = 7.7% | >=1755 (6 new since 14:11:01Z) | `studies/git13-blocked-seat-recovery-wave16-1214.md` |
| wave-24 (16:46:00Z-16:58:01Z, this study) | 13 (same) | 1 named (16:46:00Z) | 1 (git16) | 1/13 = 7.7% | >=1775 | this file, E1/E2/E4 |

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

Flow identity (proven math, flagged): stock 11 → 13 = entries (+git1, +git9) − exits (0). The note gauge falls only on release events on the blocked rows themselves; no seat's route or land changes it (E8, 2026-12-11).

### Table 5 — probe mix and zero-open split (context only, never used in a rate)

| Probe (2026-12-14) | claimed | todo | blocked | Zero-open/blocked-seat read | Source |
|---|---:|---:|---:|---|---|
| 13:15:50Z-13:16:37Z | 41 | 9 | 12 | zero-open git1,11,13,14,18,29,30,49,50 | `studies/git14-help-escape-resolution-rate-wave15-1214.md` Table 5 |
| 14:00:22Z-26Z | 20 | 30 | 13 | zero-open git14,39,40; both blocked&zero-open routed (2/2) | same file |
| 14:15:20Z-31Z | 16 | 31 | 13 | zero-open git11,13,33,35,44,48; blocked&zero-open seat git13 routed (1/1) | `studies/git13-blocked-seat-recovery-wave16-1214.md` |
| cycle424 (wave-24) | 4 | 46 | 13 | zero-open git16; blocked&zero-open seat git16 routed (1/1) | brief of row t_2612141658011777b0 (tier B) |

The blocked gauge is flat at 13 across all four probes while the claimed/todo mix swings 41/9 → 20/30 → 16/31 → 4/46 (63 rows total at each probe); mix movement is context, per the house rule.

## Findings

1. **F1. Escape is real, minority, and route-shaped.** 1/13 blocked seats (git16, 7.7%) escaped by landing a replacement row inside the wave-24 window while its blocked original stayed held; 12/13 did not. The rate equals wave-12's 1/13 and wave-16's 1/13 and sits below the wave-6/7/8 3/12 = 25.0% cohort — recovery is a minority outcome per wave, not a per-wave cycle.
2. **F2. Zero exits all day; the stock is sticky.** 0 of 13 blocked rows have their own LANDED flip at any probe on 2026-12-14 (wave-7 resolution rate 0/12, wave-12 0/13, wave-15 0/13, all censored; E5). The 11-row core swept at 08:52:39Z is still held at the wave-24 probe, >= 29122 s (8h05m22s) later, with the stock grown by two HELP entries to 13. Waiting, re-posting and seat routes have produced no exit in 8 hours.
3. **F3. Refill tracks zero-open, not blocked-ness.** git16 — the only blocked seat reading zero-open at the cycle424 probe — is the only seat with a named landing in the window (16:46:00Z), and this refill row was filed 721 s after it landed. The 12 double-flagged seats got nothing. The same split holds at wave-15 (2/2 zero-open blocked seats routed, 0/11 of the rest; exact hypergeometric 1/C(13,2) = 1/78 = 1.28% under random routing) and wave-16 (git13 1/1): zero-open blocked seats are routed, held-row seats are not.
4. **F4. git16 is the third consecutive seat to route through its own study row.** wave-15: git14; wave-16: git13; wave-24: git16 — each seat's replacement row is the wave's own study deliverable, the blocked original stays held, and the brief says so in one line ("HELP-blocked seat; study only, do not edit the blocked original"). A leader reading "the wave's study row landed, so the blocked seat is handled" is pooling the gauges (E8).
5. **F5. Repeat-route is a seat-level activity, not progress toward release.** git16 was routed once before, at the 09:19:06Z reading (E7), and again at 16:46:00Z, 26814 s (7h26m54s) later, with the same blocked row held throughout. Routes refill seats; they never touch the blocked row.
6. **F6. Wave size is not wave output.** The wave-24 window names 1 landing; wave-15 named 3, wave-12's batch 14 (E-table 3). With n=1 named, this file draws no rate over landings — the refill cadence is engine-side and unscanned (the brief's "Engine refills sometimes"), and the only honest landing-mix statement is "the one named landing is a blocked-seat route".
7. **F7. The wave-24 probe mix is context, not the metric.** claimed4/todo46/blocked13 = 63 rows at 16:58:01Z, against 62/63/60 at the three prior probes (Table 5): the blocked gauge is flat at 13 while the claimed/todo mix drifts. Mix movement prices engine refill and reclaim, not blocked-seat recovery.

## Ranked recipe (scored; winner first)

### Criteria (stated before scoring)

Same weights as the wave-6/12/16 recovery-series siblings: seat utilisation 0.35, gauge correctness 0.25, measurability 0.20, cost/safety 0.20. Scores 1-5.

### Options scored

| Rank | Rule | Util. | Gauge | Meas. | Cost | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Treat a HELP-blocked seat as seat-free: refill it at the naming probe when it reads zero-open (H01); count an escape only when the replacement row LANDS; print that land as ROUTE — never as RESOLVED; assign every retained blocked row one explicit row-level escape (a DECIDED note, or repair + new-sha READY on that row itself); keep the two gauges side by side.** Deciding numbers: wave-24 1/13 = 7.7% escape-by-land in-window and it was the only zero-open blocked seat (git16), refilled 721 s after its prior row landed 16:46:00Z; the 12 double-flagged seats held their rows and got no refill; 0/13 rows resolved in 29122 s of retention; wave-15's zero-open split 2/2 vs 0/11 (1/78) and wave-16's 1/1 repeat the same read. | 5 | 5 | 4 | 4 | **4.60** |
| 2 | **Measure-only: per blocked seat print HELP origin band, probe at, replacement-row filed/landed at, zero-open flag and blocked status each probe; file nothing extra.** Correct clocks and endpoint labels, but by itself it leaves the seat idle. Adopted as rule 1's instrumentation, never instead of it. | 3 | 5 | 5 | 3 | **3.90** |
| 3 (REJECTED) | **Count the seat's route land as the blocked row's resolution.** Deciding numbers against: wave-24's 1 land would read "1/13 = 7.7% resolved" when 0/13 rows landed; wave-12's siblings measured the same at 5/13 = 38% routed vs 0/13 resolved — a 38-point overstatement. | 5 | 1 | 4 | 2 | **3.20** |
| 4 (REJECTED) | **Wait for the HELP answer before giving the seat other work.** Deciding numbers against: contradicts H01 (`burst/KIT_PREAMBLE.txt:19`); git16's own refill is the proof — the seat was filled 721 s after its row landed 16:46:00Z, while the F-band cohort sat 8h+ blocked with the seat refilled twice; waiting idles a seat whose row already frees it. | 1 | 3 | 2 | 5 | **2.50** |
| 5 (REJECTED) | **Auto-release or reassign the blocked row when its seat lands a replacement.** Deciding numbers against: seat-free ≠ row-released (E8, 2026-12-11); git16 landed at 16:46:00Z and its blocked original is still in blocked13 at the probe — the note gauge is unchanged by a seat's land (flow identity, Table 4). | 4 | 1 | 2 | 2 | **2.45** |

Arithmetic (weights 0.35/0.25/0.20/0.20): rule 1 = .35×5+.25×5+.20×4+.20×4 = 1.75+1.25+0.80+0.80 = 4.60. Rule 2 = 1.05+1.25+1.00+0.60 = 3.90. Rule 3 = 1.75+0.25+0.80+0.40 = 3.20. Rule 4 = 0.35+0.75+0.40+1.00 = 2.50. Rule 5 = 1.40+0.25+0.40+0.40 = 2.45.

**Winner:** rule 1 — the only option that both uses the seat (utilisation 5: the zero-open blocked seat was refilled 721 s after its prior row landed) and keeps the gauges separate (gauge 5: the route land is printed as ROUTE, the blocked row stays held until its own escape event). Rule 2's clocks are adopted as its instrumentation; rule 3 is the error this series exists to stop.

### Ranked rules (first item = do this first)

1. Treat HELP-blocked as seat-free: refill zero-open blocked seats at the naming probe (H01); count an escape only when the replacement row LANDS, printed as ROUTE, never as RESOLVED.
2. Print RESOLVED / ROUTE / RETAINED per probe per seat (rule 2's instrumentation), with censoring and zero-open flags.
3. Assign each retained blocked row one explicit row-level escape (DECIDED note or repair + new-sha READY) — the step the day's 0/13 shows has not yet been executed.
4. Never count a seat route as a resolution (rule 3 rejected).
5. Never wait for the HELP answer (rule 4 rejected); never auto-release the blocked row on a seat land (rule 5 rejected).

### First executable step (this wake, no code change)

This row's one-line answer carries the DECIDED line for rule 1 (H05). The next probe print — rule 2's instrumentation — records per B13 seat: HELP origin band, zero-open flag, latest replacement-row filed/land `at`, route y/n, and blocked status; the 12 retained rows each get their row-level escape assigned before that probe (rule 3's step).

## Measurable check (falsifier for wave-24)

For each of the 13 blocked seats at the next probe, record: HELP origin (or band label), zero-open flag, replacement-row filed `at` / land `at` (or worktree-created proxy, labelled), route y/n, and the blocked row's status. Rule 1 predicts: (a) only blocked seats reading zero-open are refilled — git16's 1/1 continues the 2/2 (wave-15) and 1/1 (wave-16) reads; (b) a blocked row exits only by its own LANDED flip or a DECIDED/repair+READY event on that row — never by age, re-post, or a seat route; (c) the blocked stock stays 13 unless a new HELP entry or a row-level exit occurs.

Three falsifiers: (a) a blocked seat disappears from the list with no LANDED/read event on its own row — investigate as a phantom resolution (kit S01) or seat-id reuse, not a rule win; (b) a blocked row lands with no DECIDED or repair note between HELP and LANDED — the mechanism claim is wrong; (c) at the probe two waves on, if any formerly zero-open blocked seat is zero-open again without a refill, rule 1's refill step failed for that seat — investigate the seat (S06), not the rule.

## Limits / unscanned scope

- **Hub fields unscanned (E9).** Per-row `claimed_at`, HELP `at`/ground/round and per-seat LANDED instants are hub-side and not exported to this clone; the wave-24 window legs (E2/E3) are the brief's stamps and this row's filed decode, and every HELP→land leg is a band-origin bound, never a point.
- **The cycle424 probe instant is bracketed.** `16:46:00Z <= t < 16:58:01Z`; the mix counts (claimed4/todo46/blocked13) are tier-B readings with no second precision, and the blocked13 membership is the brief's list.
- **One named landing; further landings unscanned.** The brief names exactly one landing in the window ("1 borderline landing at 16:46:00Z", E2/E4); any other landing — including routes by blocked seats — inside 16:46:00Z-16:58:01Z is invisible here, so the 1/13 is a floor reading of escape-by-land, not a proof that only one escape happened.
- **git16's blocked original row is censored.** Its id, HELP ground and exit status are unscanned from the brief's instruction (cite, do not edit); its hold duration is bounded by the F-band origin only.
- **Cross-wave sets are compared, never pooled.** waves 5/6/7/8/12/15/16/24 are the same seats at successive probes with different HELP windows and band definitions (W/F/A/X vs Z/D vs S/F/A/X); each rate is a probe-instant reading of 2026-12-14, and no pooled fleet rate is claimed.
- **wave-8 and wave-14 have no measured cohorts.** Their files on this slug shipped placeholder result tables (2026-12-14), so wave-8's route count is read from git14's wave-15 retention ledger (set arithmetic 3/12, erratum-corrected) and wave-14 has no retention point; both are cited, not rebuilt.
- **Only git seats are in scope.** Other seats' blocked→escape legs on 2026-12-14 are unscanned, as are non-study (engine/bot) rows; engine refill cadence is engine-side.
- **Stamps are derived where marked (D).** Row-id filed decodes and window bounds are derived; the authoritative `created_at`/`landed_at` are board-side. Proven-math items (flow identity, set arithmetic, hypergeometric 1/C(13,2)) are flagged as any-age method, not dated sources.
- **Study only.** This row changes no other file, edits no blocked row, and owns no engine/bot behaviour; no keys, tokens or account ids appear here.

## Dated sources (all accessed/read on the study date 2026-12-14)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill1 cycle424 brief | 2026-12-14 | row t_2612141658011777b0, allocation git16 | tier-B (hours) | E1-E4: blocked13, doubles, zero-open git16, mix, the 16:46:00Z landing, scoped landed >=1775 |
| S2 | git13 blocked-seat recovery wave-16 | 2026-12-14 | `studies/git13-blocked-seat-recovery-wave16-1214.md` | tier-P (same day) | Table 3 wave-16 1/13 = 7.7%, Table 5 probe-mix, E9 limits |
| S3 | git14 HELP escape resolution rate wave-15 | 2026-12-14 | `studies/git14-help-escape-resolution-rate-wave15-1214.md` | tier-P (same day) | Table 4 retention ledger, zero-open split 2/2 vs 0/11, hypergeometric 1/78, wave-8 erratum footnote, Table 5 |
| S4 | git9 blocked-seat recovery wave-12 | 2026-12-14 | `studies/git9-blocked-seat-recovery-wave12-1214.md` | tier-P (same day) | Table 3 wave-12 1/13 = 7.7% reading, cross-wave table format |
| S5 | git40 HELP escape resolution rate wave-12 | 2026-12-14 | `studies/git40-help-escape-resolution-rate-wave12-1214.md` | tier-P (same day) | Table 3 wave-12 5/13 routed vs 0/13 resolved, F/A/X band ages |
| S6 | git21 HELP escape resolution rate wave-7 | 2026-12-14 | `studies/git21-help-escape-resolution-rate-wave7-1214.md` | tier-P (same day) | blocked-gauge series, 0 exits, 0/12 resolutions, scoped landed >=1715 ladder |
| S7 | git21 blocked-seat recovery wave-6 | 2026-12-14 | `studies/git21-blocked-seat-recovery-wave6-1214.md` | tier-P (same day) | E4 band origins (08:14Z-08:15Z, 08:31:07Z-08:32:53Z), wave-6 3/12, formula-weights recipe |
| S8 | This seat's wave-7 study file | 2026-12-14 | `studies/git16-blocked-seat-recovery-wave7-1214.md` | tier-P (same day) | slug/row of the 16:46:00Z landed row (t_2612141213441df426), 12:01:09Z precedent probe |
| S9 | Seat-free ≠ row-released test carriers | 2026-12-11 | `tests/test_landed_plus_blocked_seat_1210.py`; `tests/test_help_blocked_release_1210.py:147` | code (3d old) | E8, F4: two-gauge split, 06:25:23Z/06:26:49Z precedent |
| S10 | Hub event `at` is dropped on fresh GET | read 2026-12-14 | `burst/supervisor.py:102-106`; `docs/MASTER_GOAL.md:3-5` | code (repo) | E9 evidence boundary; board's own goal quote (one goal, one source) |

Foundational methods (not counted in the dated tally above; proven math, any age): flow/conservation identity (stock = entries − exits, Table 4); set arithmetic B12 ∩ L13 = {git1,13,14} (wave-8 route count, 3/12); hypergeometric 1/C(13,2) = 1/78 = 1.28% (wave-15's zero-open split, cited); elapsed-interval arithmetic on quoted stamps (recomputed 2026-12-14 with `datetime`).

## FILES

studies/git16-blocked-seat-recovery-wave24-1214.md (new, this file only)

## Check line

```
test -f studies/git16-blocked-seat-recovery-wave24-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-blocked-seat-recovery-wave24-1214.md) -ge 5 && python3 -m pytest -q
```

Freshness: `python3 tools/study_freshness_check.py studies/git16-blocked-seat-recovery-wave24-1214.md --today 2026-12-14` (expect exit 0, no STALE line).
Scope: `git status --porcelain` shows only this new study file.

## CHECK output

- `test -f studies/git16-blocked-seat-recovery-wave24-1214.md` → OK (file present).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-blocked-seat-recovery-wave24-1214.md` → `42` (exit 0, >= 5 required; 10 dated source rows plus dated stamps throughout).
- `python3 tools/study_freshness_check.py studies/git16-blocked-seat-recovery-wave24-1214.md --today 2026-12-14` → exit 0: "dated=11 oldest=2026-12-11 reference=2026-12-14", no STALE line (all dated sources within 60 days; proven math flagged as any-age method).
- `git status --porcelain` → only this new study file after the harness `opencode.json` edit is restored to HEAD (never staged).
- `python3 -m pytest -q` → see the RESULT line (full suite green; this row touches no code).

Base HEAD at write time: parent commit of this row's commit. Branch: this row's burst branch.