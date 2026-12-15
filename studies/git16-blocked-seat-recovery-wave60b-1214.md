# SL-GOAL study: git16 blocked-seat recovery wave-60b — HELP escape outcomes on the wave-60 second cohort (fill25 cycle481)

Slug: `git16-blocked-seat-recovery-wave60b-1214` · Seat: git16 · Row: `t_2612150308258d3731` (SL-GOAL fill25, cycle481; row-id decode filed 2026-12-15T03:08:25Z, tier D)
Study date: 2026-12-15. Censor clocks: wave-60 landing window 2026-12-15T03:02:19Z–2026-12-15T03:03:18Z (tier B, brief; 25 rows landed git, proofs PASS); my row filed 2026-12-15T03:08:25Z (tier D, row-id decode; 347 s after the window end, 366 s after its start); branch HEAD `4379a4c` committer 2026-12-15T03:09:05Z (tier M, measured this run); scoped landed >=2034 (tier B, brief; 25 new since 2026-12-15T02:57:46Z).

FILES: studies/git16-blocked-seat-recovery-wave60b-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first body line of this file)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this clone (measured 2026-12-15: `tools/` holds only `study_freshness_check.py`), so per in-tree precedent (`studies/git10-help-escape-resolution-rate-wave57-1214.md:10`, 2026-12-15) the note ships inside the deliverable and no door pass is claimed. DECIDED: no separate gates file — the brief allows only this one new study file (DONE WHEN 3), so gates live in DONE-10/10 below and the CHECK section.

- **ASKS**: one dated-source study for the git16 fill25-cycle481 allocation, second cohort: blocked-seat recovery outcomes wave-60 second cohort (HELP escape; study only) — of the 15 HELP-blocked rows / 14 seats at the wave-60 probe (claimed16/todo9/blocked15, tier B), which seats escaped by land in the 25-row batch at 2026-12-15T03:02:19Z–2026-12-15T03:03:18Z (proofs PASS), how that splits by the probe's zero-open and doubles flags and by carried HELP-age band, whether pricing escape off landed-25 vs zero-open-25 changes the cohort this wave, whether the wave-56/57 readings predict it, and the ranked rule with deciding numbers. Blocked rows are cited, never edited.
- **BEST**: reuse-after-audit, gap only. Mechanism and legs already owned: escape endpoints land/unblock/route and censoring (`studies/git24-help-escape-resolution-rate-wave6-1214.md`, 2026-12-14); seat-free is not row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11, via `studies/git13-blocked-seat-recovery-wave56b-1214.md`, 2026-12-15); latest pre-wave-60 reads on the identical blocked list: wave-57 (`studies/git10-help-escape-resolution-rate-wave57-1214.md`, 2026-12-15: 0/15 rows, seat-land 4/14, zero-open a disjoint 1/14, doubles named exactly the 14 blocked seats) and wave-56b (`studies/git13-blocked-seat-recovery-wave56b-1214.md`, 2026-12-15: land 7/14, route-only git1, flags 6/7 vs 1/7, landed-vs-zero-open subset disagreement on git1/git2). Gap owned here: no wave-60 study of any facet exists in this clone (measured 2026-12-15: glob `studies/*wave60*` = 0 hits, `git log --all --grep=wave60` = 0 hits), and the sibling wave-60 cohorts (git13 first cohort, git19 third cohort, in this row's allocation, 2026-12-15) are in flight and absent here, cited gap-only. Measured here for the first time at wave-60: the doubles list shrinks to 8 seats (all blocked), un-doubled blocked seats land 6/6, doubled blocked seats land 1/8 (git10, the exception), landed-25 and zero-open-25 are byte-identical again, and cumulative distinct escape-by-land seats since wave-45 reach 13/14 with git27 the only never-land seat.
- **DATA**: Tier B = this row's brief (2026-12-15: 25 rows landed git at 2026-12-15T03:02:19Z–2026-12-15T03:03:18Z on seats git2,3,8,10,11,12,13,14,15,16,17,18,19,20,36,39,41,42,43,44,45,46,47,49,50, proofs PASS; probe git claimed16/todo9/blocked15; doubles git1,9,10,21,24,27,34,40; zero-open git2,3,8,10,11,12,13,14,15,16,17,18,19,20,36,39,41,42,43,44,45,46,47,49,50; blocked15 rows / 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals — cite, do not edit; scoped landed >=2034, 25 new since 2026-12-15T02:57:46Z). Tier M = git clock measured 2026-12-15 (HEAD `4379a4c` committer 2026-12-15T03:09:05Z; no carrier commit for any wave-60 land labelled reachable on this branch). Tier D = row-id decode and stdlib `datetime`/set arithmetic recomputed 2026-12-15. Hub `claimed_at`, per-row HELP `at`/ground, per-row LANDED instants and gate states, the probe instant, and per-seat ordering inside the window are unscanned: not in this clone (`burst/supervisor.py:102-106` drops the event `at`; `.superleader/` board DB gitignored/absent). Resolution is therefore reported as censored bounds, never points. Waves 58 and 59 probes are unscanned (no `*wave58*`/`*wave59*` file in this clone, 2026-12-15).
- **PLAN**: (1) pin B60 (15 rows/14 seats), landed25, zero-open25 and doubles8 from the brief; (2) intersect them and recompute HELP-age band ages at the wave-60 window start; (3) results tables with n + rates/medians, bounds never points; (4) delta tables vs wave-56b and wave-57, cumulative escaper ledger, cross-wave median recomputed; (5) ranked recovery rule with deciding numbers; (6) limits/unscanned scope; (7) checker sub-agent runs the brief CHECK + freshness + full suite.
- **DONE-10/10**: this file exists; >=5 dated citations; question, method (row sets + time fields, bands), results tables (n + medians/rates), ranked recipe with deciding numbers, limits stated; committed diff shows only this file (pre-existing harness `opencode.json` modification, present before this row, is never staged); full suite green.

## The board's own goal (quoted, not rewritten by this file)

> "**Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure." — `docs/MASTER_GOAL.md:3-5`, read 2026-12-15.

This study serves that goal through the leader's blocked-seat rule: a HELP-blocked seat must not idle (H01), and a leader must never read a seat's refill landing as the blocked row's resolution.

## Question

At the wave-60 probe (tier B, 2026-12-15), 15 rows sit HELP-blocked on 14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42) — the identical list read at waves 43, 45, 47, 49, 50, 51, 53, 54, 55, 56 and 57 — while 25 rows landed git at 2026-12-15T03:02:19Z–2026-12-15T03:03:18Z (proofs PASS; scoped landed >=2034, 25 new since 2026-12-15T02:57:46Z) and the probe reads claimed16/todo9/blocked15. **For a HELP-blocked seat, what is its wave-60 recovery outcome — escape by land, route-only, or censored — how does it split by zero-open, doubles and HELP-age band, does pricing escape off the landed list instead of the zero-open list change the answer this wave, and what rule should a leader run first?** Sub-questions: (a) how many of the 14 blocked seats land a replacement row in the batch, and how many of the 15 blocked rows themselves resolve? (b) does the doubles flag split the cohort, and is there an exception? (c) do the landed-25 and zero-open-25 lists agree on the blocked seats this wave, after disagreeing at waves 56 and 57? (d) is any seat's cumulative record changed — who has never escaped by land in the wave-45+ reads now?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask (`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked row does not count as open and the seat reads zero-open while still holding it. Endpoints, kept separate (`studies/git24-help-escape-resolution-rate-wave6-1214.md`, 2026-12-14): **land** = a LANDED event on a replacement row while the blocked row stays held; **unblock** = a READY flip on the blocked row itself; **route** = the seat is refilled while the blocked row still stands. "Doubles" is the brief's word and is undefined in-clone (precedent: `studies/git11-claimed-to-land-cycle-time-wave16-1214.md:415`, 2026-12-14), so only set arithmetic on the flag is claimed.

One-line answer: **wave-60 ties wave-56 as the series' second-strongest land read — 7/14 blocked seats land a replacement row (git2,10,13,14,16,19,42 = 50.0%), 0/15 blocked rows resolve, and the other 7 seats (git1,9,21,24,27,34,40) are censored at the probe; landed-25 and zero-open-25 are byte-identical this wave so the subset choice moves nothing (unlike waves 56 and 57); the doubles flag splits the cohort 6/6 un-doubled landed vs 1/8 doubled landed, the sole doubled exception being git10 — whose land is also its first escape-by-land in the wave-45+ reads, leaving git27 the only never-land seat of the 14 (cumulative 13/14 = 92.9%). DECIDED: refill HELP-blocked seats first from the current probe's un-doubled set, never treating doubled as ineligible (git10 landed doubled; git2 did at wave-56), and print seat-land, zero-open and blocked-row counts as three separate gauges.**

## Method

Row sets (all dates 2026-12-15 unless stated; B = brief hub reading, D = `datetime`/set-derived, recomputed 2026-12-15 with stdlib; M = commit clock):

- **Blocked set B60**: git1,2,9,10,13,14,16,19,21,24,27,34,40,42 — 14 seats carrying 15 blocked rows, tier B, at probe (cite, do not edit). Per-row HELP `at`, grounds and gate states are NIC in this clone. The identical 14-seat list was the blocked set at the wave-57 probe window 2026-12-15T02:33:53Z–02:35:56Z (`studies/git10-help-escape-resolution-rate-wave57-1214.md:30`, 2026-12-15), the wave-56 probe window 2026-12-15T02:17:27Z–02:18:24Z (`studies/git13-blocked-seat-recovery-wave56b-1214.md:29,63`, 2026-12-15), and at waves 43, 45, 47, 49, 50, 51, 53, 54 and 55 (same sources).
- **Landed set L60** (this brief): 25 rows landed 2026-12-15T03:02:19Z–2026-12-15T03:03:18Z on git2,3,8,10,11,12,13,14,15,16,17,18,19,20,36,39,41,42,43,44,45,46,47,49,50 — 25 distinct seats, tier B, proofs PASS. Per-seat instants and row identity per land are NIC; the 59 s window is the only clock.
- **Zero-open set Z60** (this brief): git2,3,8,10,11,12,13,14,15,16,17,18,19,20,36,39,41,42,43,44,45,46,47,49,50 — byte-identical to L60 as a list (tier D, recomputed 2026-12-15). The probe instant is NIC, so no per-seat ordering between land and the zero-open reading is claimed; list identity is set arithmetic, not timing.
- **Doubles set D60** (this brief, semantics unscanned): git1,9,10,21,24,27,34,40 — 8 seats, all of them blocked seats (tier D: D60 ⊂ B60, B60 ∩ D60 = 8, B60 \ D60 = {git2,13,14,16,19,42} n=6).
- **Escaped-by-land E60 = B60 ∩ L60** (n=7 seats, tier D): {git2, git10, git13, git14, git16, git19, git42}. As a share of the batch: 7 of 25 landed rows (28.0%); the other 18 landed seats (git3,8,11,12,15,17,18,20,36,39,41,43,44,45,46,47,49,50) hold no blocked row.
- **Censored C60 = B60 \ L60** (n=7 seats, tier D): {git1, git9, git21, git24, git27, git34, git40} — in neither L60 nor (separately) evidenced as routed this wave; censored for the land endpoint at the probe, not refuted. Every censored seat is doubled (C60 ⊂ D60, tier D).
- **Subset sensitivity (this file's second-cohort gap)**: at wave-56 landed-23 vs zero-open-23 differed on blocked seats git1/git2 and pricing off zero-open misnamed both (`studies/git13-blocked-seat-recovery-wave56b-1214.md:86`, 2026-12-15); at wave-57 the two gauges were disjoint on blocked seats ({git2,14,16,21} vs {git10}, `studies/git10-help-escape-resolution-rate-wave57-1214.md:33-34`, 2026-12-15). At wave-60 L60 == Z60 byte-identical, so B∩L60 = B∩Z60 = E60 and the subset choice moves 0 seats. That agreement is a property of this probe shape (claimed16/todo9), stated as set arithmetic; it is not carried forward as an identity (see ranked rule).

Time fields: `t_HELP` (B; cohort windows/band labels only in this clone, never per-row points) -> `t_escape` (land/route, tier-B window only) -> `t_LANDED` of the blocked row itself (NIC; the row stays listed at probe) -> probe (instant NIC; batch window 2026-12-15T03:02:19Z–2026-12-15T03:03:18Z). A leg whose either stamp is absent is censored at the probe and reported as `>= X s`, never interpolated. Board `claimed_at` is unscanned. This row (git16's wave-60 refill) filed 2026-12-15T03:08:25Z (tier D), 347 s after the window end — a post-batch refill, not part of L60; git16 is itself in E60, labelled as self-reading, never counted as a resolution (as at wave-56, `studies/git13-blocked-seat-recovery-wave56b-1214.md:113`, 2026-12-15).

Bands (HELP-age cohorts carried from waves 45–57, aged to the wave-60 window start 2026-12-15T03:02:19Z, tier D over tier-B stamps; band definitions `studies/git14-help-escape-resolution-rate-wave49-1214.md:40-49`, 2026-12-15, via `studies/git10-help-escape-resolution-rate-wave57-1214.md:41-50`, 2026-12-15):

- **F fresh round-4** (HELP 2026-12-14T08:31:07Z–08:32:53Z): git13,14,16,19,27,42 — age 66566–66672 s (18h29m26s–18h31m12s) at window start, censored. Landed 5/6 (all but git27).
- **A aged** (HELP 2026-12-14T08:14Z–08:15Z): git2,10,24 — age 67639–67699 s (18h47m19s–18h48m19s). Landed 2/3 (git2, git10; git24 censored).
- **S-only stock-era**: git21,40 (sweep 2026-12-14T08:52:39Z, age 65380 s = 18h09m40s) — landed 0/2.
- **E wave-entry**: git1 (HELP window 2026-12-14T13:06Z–13:15Z, age >= 49639 s) and git9 (bounded only by the 2026-12-14T16:58:01Z probe, age >= 36258 s) — landed 0/2.
- **W wave-31-era entry**: git34, age NIC — landed 0/1.
- **U unresolved 15th row**: seat and HELP stamp both NIC; counted in B60's 15 rows without an age or a seat rate. Seat-level bands above partition the 14 seats (F6+A3+S-only2+E2+W1 = 14); the 15th row is excluded from seat rates.

Median stamped HELP age: 13 of the 15 rows carry a dated band stamp; ordering as at wave-57 shifted by 1706 s (2026-12-15T02:33:53Z -> 2026-12-15T03:02:19Z) puts the median (7th of 13) inside the F window — **median stamped age at the wave-60 window start is in 66566–66672 s** (tier D; at the window end 2026-12-15T03:03:18Z, 66625–66731 s). Band sizes n<=6 are printed for completeness; the stable readings are the totals 0/15, 7/14, 6/6 and 1/8.

## Results

### Table 1 — outcome by blocked seat at the wave-60 probe (n=14 seats / 15 rows; tiers B/D)

| Seat (band) | Zero-open? | Doubled? | Landed in batch? | Outcome at probe |
|---|---|---|---|---|
| git2 (A) | yes | no | yes | **escaped by land (seat gauge)**; blocked row still held |
| git13 (F), git14 (F), git16 (F), git19 (F), git42 (F) | yes | no | yes | **escaped by land (seat gauge)**; blocked rows still held (git16 is this seat — self-reading, row filed 2026-12-15T03:08:25Z) |
| git10 (A) | yes | **yes** | yes | **escaped by land (seat gauge) despite doubled** — the wave-60 exception; blocked row still held |
| git1 (E), git9 (E), git21 (S-only), git40 (S-only), git34 (W) | no | yes | no | still blocked (censored) |
| git27 (F), git24 (A) | no | yes | no | still blocked (censored) |
| U 15th row (seat NIC) | n/a | n/a | n/a | still blocked; counted in 0/15, no seat rate |

Non-blocked landed seats in the same window (not in B60): git3,8,11,12,15,17,18,20,36,39,41,43,44,45,46,47,49,50 — 18/25 lands (72.0%) on seats with no HELP-blocked row.

Outcome counts at the probe: seat-land 7/14 seats = 50.0%; row gauge 0/15 blocked rows resolved = 0%; unblock (own-row READY flip) 0 observed; censored for land 7/14 = 50.0%. No route-only blocked seat is evidenced this wave (no routing-out seat is named in the brief, unlike wave-56's git1) — route is unscanned at wave-60, not read as 0%.

### Table 2 — probe-endpoint rate by flag and HELP-age band (land kept apart from row resolution)

| Band / measure | n | Landed (seat gauge) | Rate |
|---|---:|---|---|
| Un-doubled blocked (B60 \ D60) | 6 | 6 (git2,13,14,16,19,42) | **6/6 = 100.0%** |
| Doubled blocked (B60 ∩ D60) | 8 | 1 (git10) | **1/8 = 12.5%** |
| Zero-open blocked (B60 ∩ Z60) | 7 | 7 | 7/7 = 100.0% (Z60 == L60 this wave — definitional, not predictive evidence) |
| Not zero-open blocked | 7 | 0 | 0/7 = 0.0% (same definitional caveat) |
| F fresh round-4 | 6 | 5 (git13,14,16,19,42) | 5/6 = 83.3% |
| A aged | 3 | 2 (git2,10) | 2/3 = 66.7% |
| S-only stock-era | 2 | 0 | 0/2 = 0.0% |
| E wave-entry | 2 | 0 | 0/2 = 0.0% |
| W (git34, age NIC) | 1 | 0 | 0/1 = 0.0% |
| **Total B60** | **14 seats / 15 rows** | **7 seats** | **seat-land 7/14 = 50.0%; rows resolved 0/15 = 0%** |
| Wave-60 lands that are HELP-escape lands | 7 of 25 | — | 28.0% (non-blocked lands 18/25 = 72.0%) |
| Blocked share at probe | 15 of 40 | — | 15/(claimed16+todo9+blocked15) = 37.5% (claimed 40.0%, todo 22.5%) |

The flag split is the wave-60 finding: every un-doubled blocked seat landed, every censored seat is doubled, and exactly one doubled seat (git10) landed anyway. Band rates track the flag, not age per se: F's sole miss (git27) and A's sole miss (git24) are both doubled, and the doubled exception git10 sits in A. With n<=6 per band, no band rate ranks bands; the current probe's doubles flag, re-read each wave, is the landing predicate — and even it admits git10. HELP->land legs are lower bounds only: every E60 seat was already in the blocked list at wave-57 (2026-12-15T02:35:56Z window end), so HELP->seat-land >= 1583 s to that stamp and >= 65380 s from the 2026-12-14T08:52:39Z stock sweep for the S/F/A seats; no point median is claimed. Window geometry: 25 lands in 59 s (mean bracket gap 59/24 ≈ 2.46 s), 273 s after the 2026-12-15T02:57:46Z scoped base — a batch stamp, not an organic spread; per-seat order inside the window is NIC.

### Table 3 — cross-wave escape-by-land series and median (denominators as published per wave, never pooled)

| Wave | Blocked seats | Escape-by-land | Rate | Source |
|---|---:|---|---:|---|
| wave-6 | 12 | 3 (git2,21,24) | 25.0% | `studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14) |
| wave-12 | 13 | 1 (git40) | 7.7% | `studies/git13-blocked-seat-recovery-wave56b-1214.md:142` (2026-12-15) |
| wave-16 | 13 | 1 (git13) | 7.7% | `studies/git13-blocked-seat-recovery-wave56b-1214.md:142` (2026-12-15) |
| wave-22 | 13 | 2 (git13,14) | 15.4% | `studies/git13-blocked-seat-recovery-wave56b-1214.md:143` (2026-12-15) |
| wave-23 | 13 | 1 (git19) | 7.7% | `studies/git13-blocked-seat-recovery-wave56b-1214.md:144` (2026-12-15) |
| wave-24 | 13 | 1 (git16) | 7.7% | `studies/git13-blocked-seat-recovery-wave56b-1214.md:145` (2026-12-15) |
| wave-30 | 13 | 0 | 0.0% | `studies/git13-blocked-seat-recovery-wave56b-1214.md:146` (2026-12-15) |
| wave-32 | 15 | 3 (git2,14,19) | 20.0% | `studies/git13-blocked-seat-recovery-wave56b-1214.md:147` (2026-12-15) |
| wave-36 | 13 | 0 | 0.0% | `studies/git13-blocked-seat-recovery-wave56b-1214.md:148` (2026-12-15) |
| wave-43 | 14 | 3 (git1,10,21) | 21.4% | `studies/git13-blocked-seat-recovery-wave56b-1214.md:149` (2026-12-15) |
| wave-45 | 14 | 5 (git13,14,16,24,40) | 35.7% | `studies/git13-blocked-seat-recovery-wave56b-1214.md:150` (2026-12-15) |
| wave-47 | 14 | 1 (git19) | 7.1% | `studies/git13-blocked-seat-recovery-wave56b-1214.md:151` (2026-12-15) |
| wave-49 | 14 / 15 rows | 5 (git1,13,14,16,19) | 35.7% seats (0/15 rows) | `studies/git13-blocked-seat-recovery-wave56b-1214.md:152` (2026-12-15) |
| wave-50 | 14 / 15 rows | 0 evidenced by land (route 2: git21,24) | 0.0% seats | `studies/git13-blocked-seat-recovery-wave56b-1214.md:153` (2026-12-15) |
| wave-51 | 14 / 15 rows | 8 (git9,13,14,16,19,34,40,42) | 57.1% seats (0/15 rows) | `studies/git13-blocked-seat-recovery-wave56b-1214.md:154` (2026-12-15) |
| wave-53 | 14 / 15 rows | 2 (git21,24) | 14.3% seats (0/15 rows) | `studies/git13-blocked-seat-recovery-wave56b-1214.md:155` (2026-12-15) |
| wave-55 | 14 / 15 rows | 2 (git21,24) | 14.3% seats (0/15 rows) | `studies/git13-blocked-seat-recovery-wave56b-1214.md:156` (2026-12-15) |
| wave-56 | 14 / 15 rows | 7 (git2,9,13,19,34,40,42) | 50.0% seats (0/15 rows) | `studies/git13-blocked-seat-recovery-wave56b-1214.md:157` (2026-12-15) |
| wave-57 | 14 / 15 rows | 4 (git2,14,16,21) seat-land; 1 disjoint zero-open (git10) | 28.6% seats (0/15 rows) | `studies/git10-help-escape-resolution-rate-wave57-1214.md:24,64` (2026-12-15) |
| **wave-60** | **14 / 15 rows** | **7 (git2,10,13,14,16,19,42)** | **50.0% seats (0/15 rows)** | **this file, 2026-12-15** |

Cross-wave median escape-by-land rate = **14.3% (n=20 waves, median of the exact per-wave fractions, recomputed 2026-12-15, tier D)** — unchanged from waves 55/56/57: the 10th and 11th of 20 sorted exact rates are both 2/14 = 14.2857% (waves 53 and 55). Wave-60's 50.0% ties wave-56 as second-highest on the series, below wave-51's 57.1%. Waves 58 and 59 have no blocked-seat facet in this clone and are absent from the median, never read as 0%. Rates are never pooled across waves.

### Table 4 — deltas: wave-57 -> wave-60 and wave-56 -> wave-60 (identical blocked list throughout)

| Measure | Reading |
|---|---|
| Blocked stock | 15 rows / 14 seats, identical list at waves 43–57 and wave-60 (tier B); 0 entries, 0 exits across the named reads; core stock age at the wave-60 window start 65380 s (18h09m40s) from the 2026-12-14T08:52:39Z sweep; median stamped age 66566–66672 s |
| Probe counts | wave-57 claimed17/todo23/blocked15 (55 rows, blocked share 27.3%) -> wave-60 claimed16/todo9/blocked15 (40 rows, blocked share 37.5%); blocked unchanged at 15, share moves on the denominator alone |
| Doubles list | wave-57: 14 seats = exactly B (`studies/git10-help-escape-resolution-rate-wave57-1214.md:36`, 2026-12-15) -> wave-60: 8 seats {git1,9,10,21,24,27,34,40}, dropped {git2,13,14,16,19,42} (exactly the un-doubled landers) — the flag rotation waves 50->51 and 55->56 showed, running again |
| Landed vs zero-open | wave-57: disjoint on blocked seats (land {git2,14,16,21}, zero-open {git10}); wave-56: swapped git1/git2; **wave-60: byte-identical lists, B∩L = B∩Z = 7 seats** — subset pricing moves 0 seats this wave |
| Seat-land cohort overlap | vs wave-57 {git2,14,16,21}: overlap {git2,14,16} (3/4; git21 now censored/doubled; git10,13,19,42 new). Vs wave-56 {git2,9,13,19,34,40,42}: overlap {git2,13,19,42} (4/7; git9,34,40 now censored — all three doubled at wave-60, all three un-doubled at wave-56). Vs wave-55 {git21,24}: overlap empty, both censored/doubled |
| Cumulative distinct escape-by-land seats, waves 45+ reads | wave-57 cumulative 12/14 {git1,2,9,13,14,16,19,21,24,34,40,42} (`studies/git10-help-escape-resolution-rate-wave57-1214.md:116`, 2026-12-15); wave-60 adds **git10 only** -> **13/14 = 92.9%**; never-land in the wave-45+ reads is now **git27 alone** (git10 had escaped at wave-43, 2026-12-14, outside this window) |
| Scoped landed / window | >=2008 (wave-57, 25 new since 2026-12-15T02:28:21Z) -> >=2034 (wave-60, 25 new since 2026-12-15T02:57:46Z); window 123 s/25 lands -> 59 s/25 lands (mean bracket gap 5.125 s -> 2.46 s); wave-57 window end -> wave-60 window start 1583 s; intervening wave-58/59 probes unscanned |

### Deciding numbers (all recomputed 2026-12-15)

- **Seat-land 7/14 = 50.0%; row resolution 0/15 = 0%.** The same probe that lands replacement rows on seven blocked seats still lists all 15 blocked HELP originals (tier B, cite-do-not-edit). Counting seat lands as blocked-row resolutions would overstate escapes by 50.0 points against 0/15 rows — the two-gauge split the tree already owns (`tests/test_help_blocked_release_1210.py`, 2026-12-11; `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11, via wave-56b).
- **Doubles split 6/6 vs 1/8 is the strongest flag split on the series — with git10 as the standing exception.** Un-doubled blocked seats {git2,13,14,16,19,42} all landed; doubled blocked seats {git1,9,10,21,24,27,34,40} landed only git10. Wave-56 printed 6/7 land + 1/7 route vs 1/7 (git2) on the same partition shape; wave-57's doubles list (= all 14 blocked seats) made the predicate vacuous. A leader treating doubled as ineligible would have missed git10's land — and git10 is not a repeat lander but the cumulative window's last-but-one holdout.
- **Subset sensitivity collapses this wave — the opposite of the wave-56/57 gap.** Landed-25 and zero-open-25 are the same list, so land priced off either subset is 7/14 with the same seat set. Waves 56 (swap git1/git2) and 57 (disjoint gauges) falsified carrying that agreement forward; wave-60 shows agreement itself is probe-shape-dependent and must be re-derived, never assumed.
- **Cumulative seat recovery reaches 13/14; row recovery is still zero.** Wave-60 adds git10 to the since-wave-45 distinct landers; only git27 has never escaped by land in those reads. 0/15 blocked rows have resolved at every named read from wave-43 (2026-12-14) through wave-60 (2026-12-15). The seat pool recycles; the HELP stock does not move without a release event on a blocked row itself.
- **Median unchanged at 14.3% (n=20).** Adding wave-60's exact 7/14 to the 19 prior stated rates leaves both middle values at 2/14. Wave-60's 50.0% is the joint second-highest land rate (with wave-56), not an outlier above the series high (wave-51, 57.1%).
- **Age does not gate landing; the current doubles flag does the sorting.** Landed seats span F (5/6), A (2/3 including the doubled git10) and no other band; every censored seat is doubled regardless of band (F git27, A git24, S-only git21/git40, E git1/git9, W git34). With n<=6 per band and the flag confounded with band membership this wave, no causal claim is made for either — the re-read-each-probe flag is the usable predicate.

## Findings

F1. **Wave-60 prints seat lands, not row recovery — at the joint series-second rate.** 7/14 blocked seats land a replacement row (50.0%, tying wave-56, below wave-51's 57.1%), 0/15 blocked rows resolve, 0 unblock observed. The reading is censored on the row endpoint: the landed seats' blocked rows still stand (tier B).

F2. **The doubles flag, re-read at this probe, sorts the cohort almost perfectly.** Un-doubled 6/6 landed; doubled 1/8 landed (git10); all 7 censored seats are doubled. The dropped-from-doubles set since wave-57 ({git2,13,14,16,19,42}) is exactly the un-doubled lander set — the rotation shape of waves 50->51 and 55->56, third occurrence.

F3. **Landed and zero-open agree byte-identically again at wave-60 — after disagreeing at waves 56 and 57.** B∩L = B∩Z = {git2,10,13,14,16,19,42}. The agreement is definitional at this probe shape (the zero-open list is the landed list); quoting 7/7 zero-open landed as predictive evidence would repeat the wave-53/55 error wave-57 falsified. Print both lists; re-derive the overlap each probe.

F4. **Cumulative recovery is 13/14 seats, 0/15 rows.** git10's land removes it from the never-land set of the wave-45+ reads; git27 alone remains. Seat-free != row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11); the stock changed only on release events on the blocked rows themselves, which this clone cannot read.

F5. **Wave-56b's follow-up predictions hold at wave-60 in substance.** (a) Seat-land count next landing probe: non-decreasing holds across 56 (7) -> 57 (4) -> 60 (7) only as a two-step read — wave-57 dipped, so prediction (a) as a per-probe law is falsified by wave-57 and restored opportunistically at wave-60; (b) cohort follows the rotated doubles set, not a repeat of the last cohort: holds (wave-56 censored {git9,34,40} are wave-60 doubled-censored; wave-57's git21 is wave-60 doubled-censored), with git10 the doubled exception wave-56's git2 mirrored; (c) stock moves only on release events: holds, identical 15/14 list. Prediction (d) (git2's doubled land explained by a second-row event) remains unscanned — git2 is un-doubled at wave-60 and landed again, which does not explain its wave-56 state.

F6. **The measurement ceiling is unchanged.** Per-row HELP grounds/times, per-seat land order inside the 59 s window, the probe instant, waves 58/59 intervening probes, and why git10 landed while doubled are all NIC in this clone (no wave-60 carrier commit reachable, tier M, 2026-12-15). Any follow-up must resolve git10's two-row state and git27's continued censoring from hub stamps or pushed carrier commits at a named later instant.

## Ranked recipe: HELP-blocked seat recovery on a landing probe (scored; winner named)

Weights: row-level correctness 0.30, seat utilisation 0.25, measurability 0.20, cost/safety 0.15, falsifiability 0.10 (wave-57 weights). Scores 1-5.

| Rank | Rule | Row-corr | Util | Meas | Cost | Fals | Weighted |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 (WINNER) | **Three-gauge close with current-probe flag priority: at every probe print (a) seat-land count, (b) seat zero-open count, (c) blocked-row count with HELP age censored (`>=`); refill HELP-blocked seats first from the current probe's un-doubled set (re-read each probe — wave-57's doubles list covered all 14 blocked seats, wave-60's covers 8), treating doubled as deprioritised, never ineligible (git10 landed doubled at wave-60, git2 at wave-56); price lands off the landed list and name any landed/zero-open symmetric difference; resolve each blocked row only by its own LANDED flip.** Deciding numbers: 0/15 rows resolved vs 7/14 seat-land at wave-60; un-doubled 6/6 vs doubled 1/8; L60 == Z60 this wave after disjoint gauges at wave-57, so no identity is carried; 0 exits across every named read 2026-12-14T08:52:39Z–2026-12-15T03:02:19Z. | 5 | 5 | 4 | 4 | 5 | **4.65** |
| 2 | **Mechanism-first classification then escape: quote ground + kind on first HELP; FILES -> parser recompute/brief rewrite same wake; real ground -> repair+READY (4849 s) or DECIDED+re-pass (1258 s); kinds 3-5 -> escalation ladder.** Correct mechanism (wave-57 rule 2), but needs per-row grounds, NIC for B60. Adopted as rule 1's next step per blocked row, not instead of it. | 5 | 4 | 3 | 4 | 4 | **4.10** |
| 3 | **Measure-only: per-row HELP->escape clocks with censoring at each probe, bands by age; file nothing extra.** Correct clocks, leaves seats idle and rows held. Adopted as rule 1's instrumentation. | 3 | 3 | 5 | 3 | 5 | **3.60** |
| 4 (REJECTED) | **Count a seat move as resolution (report "landed a replacement" or "reads zero-open" as resolved), or read escape-by-land off the zero-open list as if landed == zero-open by construction.** Against: would report 50.0% resolved against 0/15 rows landed; at wave-57 the zero-open-only reading missed all 4 lands and at wave-56 misnamed git1/git2 — the identity is probe-shape luck, present at wave-60, absent at waves 56/57. | 1 | 5 | 4 | 2 | 2 | **2.85** |
| 5 (REJECTED) | **Treat doubled (or aged-band) seats as ineligible and wait for HELP age to elapse before refilling.** Against: git10 landed doubled at wave-60 and git2 at wave-56; 0 exits across every named probe with median stamped age 66566–66672 s; contradicts H01 (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-14, via wave-57). | 1 | 2 | 2 | 5 | 2 | **2.15** |

Winner: rule 1. It is the only rule consistent with all dated readings: 0/15 vs 7/14 coinciding gauges at wave-60 (2026-12-15), 0/15 vs disjoint 4/14 + 1/14 at wave-57 (2026-12-15), 0/15 vs 7/14 land + 1 route with a git1/git2 swap at wave-56 (2026-12-15), and 0 exits across the retention chain. DECIDED: rule 1, with rule 2's classification as the next step per blocked row and rule 3's clocks as its instrumentation.

Measurable check (falsifier for wave-60): for each of the 15 B60 rows record HELP `at` (or band label), seat's next-row filed `at`, board `claimed_at` (or worktree-created proxy, labelled), LANDED `at` (row-level), zero-open/double flags, and still-blocked y/n, at each probe; re-derive B∩landed, B∩zero-open and B∩doubles from that probe's lists and print all three. Rule 1 predicts: (a) 0/15 rows resolve by age alone; any row LANDED stamp follows a DECIDED note (gate-passing) or a new-sha READY (real ground); (b) if the doubles list rotates again, the next landed cohort follows the new un-doubled set rather than repeating {git2,10,13,14,16,19,42}, with at most a minority doubled exception (precedents: git2 at wave-56, git10 at wave-60); (c) the blocked stock changes only on release events on the blocked rows themselves; (d) git27, the sole never-land seat in the wave-45+ reads, lands only via a current-probe flag change or a mechanism (rule 2), not by age. Falsifiers: (a) a B60 row landing with no escape note between HELP and LANDED — phantom resolution (kit S01), not a rule win; (b) a probe report merging seat-land and zero-open while the lists diverge (as at waves 56/57) — the merge is the falsified habit; (c) git10's second row turns out claimable-and-open at the wave-60 probe — the flag reading, not the land, was wrong, and the doubles predicate needs repricing. No persistence leg exists yet for wave-60 in this clone: the next probe after 2026-12-15T03:03:18Z carrying the blocked list is the first test (see Limits).

## Limits / unscanned scope

- **Hub fields unscanned.** Per-row HELP `at`/ground, board `claimed_at`, per-row LANDED instants for all 15 blocked rows, gate states, the probe instant, and per-seat ordering inside the 59 s window are hub-side and not in this clone (`burst/supervisor.py:102-106` drops note `at`; `.superleader/` board DB gitignored/absent, read 2026-12-15). Claims are set arithmetic over tier-B lists at the probe reading, not per-seat timings.
- **Waves 58 and 59 are unscanned.** No `*wave58*`/`*wave59*` study and no `--grep=wave58/wave59` commit exists in this clone (measured 2026-12-15); the retention chain runs over the named reads only (through wave-57 at 2026-12-15T02:35:56Z, then wave-60 at 2026-12-15T03:02:19Z, a 1583 s gap). Intervening probes may have read the same or a different blocked list; "0 exits" covers the named reads, not every instant between them.
- **No wave-60 sibling read in this clone.** The git13 wave-60 first-cohort and git19 wave-60c third-cohort studies (this brief's allocation, 2026-12-15) are in flight in parallel seats and absent here (glob `studies/*wave60*` = 0 hits, 2026-12-15), cited gap-only; if they read the same tier-B sets differently, the discrepancy belongs to the follow-up probe, not to silent edit of either file.
- **No carrier commit reachable.** Tier-M grep for wave-60 lands returns 0 hits on this branch (HEAD `4379a4c`, 2026-12-15T03:09:05Z), so no HELP->land point median is claimed; the 2.46 s mean gap is window arithmetic over 25 stamps as bracketed, not per-seat order.
- **"Doubles" semantics are unscanned**, and the list changed shape three waves running (13 seats at wave-55, 8 at wave-56, 14 = all blocked at wave-57, 8 all-blocked at wave-60; all 2026-12-15). Only tier-D set identities are claimed; what a double's second row is (todo/claimed/landed/blocked) and why git10 landed doubled are NIC. The 15th blocked row's seat is likewise NIC (15 rows on 14 seats forces one doubly-blocked seat by arithmetic; candidates bounded to B60, seats in D60 only if the list is exhaustive).
- **Route endpoint unscanned at wave-60.** No routing-out blocked seat is named in the brief (contrast wave-56's git1, 2026-12-15), so route is reported absent-evidence, never as a 0% rate; land-or-route is not quoted for wave-60.
- **Small n, one evening, censored.** B60 n=15 rows on 14 seats (F6, A3, S-only2, E2, W1, U1), 7 seat-lands and 0 resolutions observed; rates are probe-instant readings around 2026-12-15T03:02:19Z–03:03:18Z, not fleet constants; the 0/15 is a censored lower bound (median stamped age >= 66566 s), not a final rate.
- **Cohorts are not pooled.** Waves 43–57 are cited as mechanism, retention and persistence evidence with their own stamps; no historical row enters B60's denominator; the cross-wave median (14.3%, n=20) is a median of stated per-wave exact rates, recomputed, not a pooled rate.
- **Self-reading declared.** This row is git16's wave-60 refill, filed 2026-12-15T03:08:25Z after git16 landed a replacement row in E60; git16's status rests on the brief's tier-B lists, and this file is not counted as its resolution.
- **Proven math (flagged, not counted):** flow conservation (a stock changes only by entries minus exits); ordinary median of stated exact rates (20 values, middle two both 2/14); set intersections B∩L60 = B∩Z60 = {git2,10,13,14,16,19,42}, D60 ⊂ B60, un-doubled 6/6 vs doubled 1/8, cumulative union 13/14; censoring as lower bound; interval arithmetic over the probe windows (66566–66672, 67639–67699, 65380, 49639, 36258, 1706, 1583, 273, 59, 347, 366 s); ratios 7/14 = 50.0%, 6/6, 1/8 = 12.5%, 13/14 = 92.9%, 15/40 = 37.5%, 7/25 = 28.0%, 5/6 = 83.3%, 2/3 = 66.7%; subtraction across UTC timestamps.

In-threshold tally: 10 dated sources, 2026-12-10 to 2026-12-15 (all within 60 days for tool rows; method rows within 2 years).

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py` (read 2026-12-15): tool sources within 60 days of 2026-12-15; method sources within 2 years; proven math any age.

| # | Source | Date | Use |
|---|---|---|---|
| S1 | This row's brief (`t_2612150308258d3731`, SL-GOAL fill25 cycle481; row-id decode filed 2026-12-15T03:08:25Z): 25 rows landed 2026-12-15T03:02:19Z–03:03:18Z seats git2,3,8,10,11,12,13,14,15,16,17,18,19,20,36,39,41,42,43,44,45,46,47,49,50 (proofs PASS); probe claimed16/todo9/blocked15; doubles git1,9,10,21,24,27,34,40; zero-open = landed list; blocked15/14-seat HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=2034 (25 new since 2026-12-15T02:57:46Z) | 2026-12-15 | Tier-B probe + batch + blocked set + flags + scoped base; sibling wave-60 cohorts git13/git19 named gap-only |
| S2 | `studies/git10-help-escape-resolution-rate-wave57-1214.md:10,24,30-36,41-50,64,116` (window 2026-12-15T02:33:53–02:35:56Z; claimed17/todo23/blocked15; doubles = 14 blocked seats; land {git2,14,16,21} disjoint from zero-open {git10}; 0/15 rows; cumulative distinct landers 12/14; bands F/A/S/E/W/U aged here) | 2026-12-15 | Latest pre-wave-60 cohort; delta + cumulative baseline; band stamps |
| S3 | `studies/git13-blocked-seat-recovery-wave56b-1214.md:29,33,63-86,113,142-157,159` (window 2026-12-15T02:17:27–02:18:24Z; land 7/14 {git2,9,13,19,34,40,42}, route-only git1, flags 6/7 vs 1/7, landed/zero-open swap, cross-wave table waves 6–56, median 14.3% n=18) | 2026-12-15 | Preceding landing cohort (same facet, this seat's predecessor read); cross-wave series; subset-sensitivity precedent |
| S4 | `studies/git21-blocked-seat-recovery-wave55-1214.md` (2026-12-15: land 2/14 {git21,git24}; 0/15 rows; zero-open == landed; doubles 13 seats) via S3 `:156` | 2026-12-15 | Wave-55 precedent cohort; rotation baseline |
| S5 | `studies/git42-help-escape-resolution-rate-wave51c-1214.md` (2026-12-15: 0/15 resolved; 8/14 routed; identity routed = B∩zero-open = B∩landed = B\doubles) via S2 | 2026-12-15 | Wave-51 identity the later waves broke (series high 57.1%) |
| S6 | `studies/git14-help-escape-resolution-rate-wave49-1214.md:22,40-49` (probe 2026-12-15T00:31:16–43Z; blocked15 identical list; 0/15; bands F/A/S/E/W/U with cohort stamps) | 2026-12-15 | Band definitions and HELP cohort stamps aged here |
| S7 | `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14: land/unblock/route endpoint definitions, censoring discipline) | 2026-12-14 | Endpoint terms |
| S8 | `studies/git11-claimed-to-land-cycle-time-wave16-1214.md:415` (2026-12-14: "'doubles' is the brief's word and is undefined in-clone"); `studies/git16-help-escalation-threshold-1210.md:16-24` (2026-12-10: HELP-blocked = open HELP ask); `studies/git22-zero-open-seat-detector-1210.md:25` (2026-12-10: open = todo+claimed+running) | 2026-12-10 to 2026-12-14 | Doubles limitation; HELP and zero-open definitions |
| S9 | `docs/MASTER_GOAL.md:3-5` (read 2026-12-15: board's own goal); `burst/KIT_PREAMBLE.txt:19` H01 via S2 (2026-12-15: "a READY or blocked row frees its seat, not its assignee") | 2026-12-14 to 2026-12-15 | Goal quoted in C13 form; rule under test |
| S10 | `burst/supervisor.py:102-106` (read 2026-12-15: `notes_of` keeps `by` + note, drops event `at`); `ls tools/` 2026-12-15 = `study_freshness_check.py` only (door test absent); tier-M git clock measured this run 2026-12-15 (HEAD `4379a4c` committer 2026-12-15T03:09:05Z; glob `studies/*wave60*` = 0 hits; `--grep=wave58/wave59/wave60` = 0 hits) | 2026-12-15 (read) | Why hub instants are unscanned; door-test absence; freeze point |

## CHECK

`test -f studies/git16-blocked-seat-recovery-wave60b-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-blocked-seat-recovery-wave60b-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git16-blocked-seat-recovery-wave60b-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: committed diff shows only this study file; the pre-existing harness `opencode.json` modification (present before this row) is never staged.

## FILES

studies/git16-blocked-seat-recovery-wave60b-1214.md (new, this file only)
