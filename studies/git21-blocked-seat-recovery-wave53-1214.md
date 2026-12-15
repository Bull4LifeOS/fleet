# SL-GOAL study: git21 blocked-seat recovery wave-53 — HELP escape outcomes on the wave-53 landing probe (fill8 cycle472)

Slug: `git21-blocked-seat-recovery-wave53-1214` · Seat: git21 · Row: t_26121501372532a024 (SL-GOAL fill8, cycle472)

Study date: 2026-12-15. Censor clocks: wave-53 landing window 2026-12-15T01:30:59Z–01:31:17Z and probe counts (tier B, brief; exact probe instant unscanned in this clone); my row filed 2026-12-15T01:37:25Z (tier D, row-id decode; 368 s after the window end); branch HEAD `a9c39d3` committer 2026-12-15T01:28:53Z (tier M, measured this run, 126 s before the window start); scoped landed >=1951 (tier B, brief; 8 new since 2026-12-15T01:22:23Z).

FILES: studies/git21-blocked-seat-recovery-wave53-1214.md (new, only changed file)

## STUDY note (FIRST-GO, written before the first body line of this file)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this checkout (measured 2026-12-15: `tools/` holds only `study_freshness_check.py`), so per the in-tree precedent (`studies/git21-blocked-seat-recovery-wave50-1214.md:11`, 2026-12-15) the note ships inside the deliverable and no door pass is claimed. DECIDED: no separate gates file — the brief allows only this one new study file, so the gates live in DONE-10/10 below and the CHECK section; an extra file would itself fail DONE WHEN 3.

- **ASKS**: one dated-source study answering the git21 fill8-cycle472 allocation: blocked-seat recovery outcomes wave-53 (HELP escape; study only) — for the 14 HELP-blocked seats (15 blocked rows) at the wave-53 probe, which escaped (landed a replacement row / unblocked / were routed a refill) and which stayed blocked, how that splits by the probe's zero-open and doubles flags, and the ranked rule with deciding numbers. Deliverable: this one new study file; no code, no engine/bot edits, no other study touched, no edit to any blocked row.
- **BEST**: reuse-after-audit, gap only. The mechanism is owned: H01 (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-15) frees a blocked seat; the two-gauge split by `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11); seat-free is not row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11); escape endpoints (land/unblock/route) and censoring by `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14); this seat's own prior rounds by `studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14) and `studies/git21-blocked-seat-recovery-wave43-1214.md` (2026-12-14); the immediately preceding read on the identical blocked list by `studies/git21-blocked-seat-recovery-wave50-1214.md` (2026-12-15, route-only probe: routed {git21,git24}, land 0/14 evidenced, with a named follow-up prediction that the routed pair lands by the next landing probe). Gap owned here: nobody has read the wave-53 landing window as a blocked-seat recovery outcome — the 8 lands at 2026-12-15T01:30:59Z–01:31:17Z (brief, 2026-12-15) joined against the blocked∩zero-open and blocked∩doubles sets, the wave-50→wave-53 route→land follow-up, and the zero-open list's flip from pre-land emptied set (wave-50) to post-land landed list (wave-53) are unmeasured. Sibling fill8 rows on this same window (git22,23,24,25,26,29,30; allocation in this row's brief, 2026-12-15) own their own files and angles; this file is git21's seat-level read and duplicates none of them.
- **DATA**: Tier B = this row's brief (8 rows landed git 2026-12-15T01:30:59Z–01:31:17Z on seats git21,22,23,24,25,26,29,30, proofs PASS; probe git claimed11 todo33 blocked15; doubles git1,2,3,9,10,13,14,16,19,27,34,40,42; zero-open git21,22,23,24,25,26,29,30; blocked15 rows / 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals — cite, do not edit; scoped landed >=1951, 8 new since 2026-12-15T01:22:23Z). Tier M = in-clone commits measured 2026-12-15 (`git log --all --grep=wave53` → 0 hits; HEAD `a9c39d3` committer 2026-12-15T01:28:53Z). Tier D = set intersections and `datetime` interval arithmetic recomputed 2026-12-15. Hub `claimed_at`, per-row HELP `at`/ground/round, per-row LANDED seconds and row identity of the 8 lands, refill filing stamps beyond my own row, and the probe instant are not in this clone (`burst/supervisor.py:102-106` drops the event `at`; `.superleader/` board DB gitignored/absent) — labelled unscanned (NIC), never interpolated.
- **PLAN**: (1) stand-down (slug free, verified 2026-12-15: no `*wave53*` file in `studies/`); (2) freeze the wave-53 sets from the brief (tier B) and audit the git clock (tier M); (3) join blocked ∩ landed, blocked ∩ zero-open and blocked ∩ doubles; (4) band land rates by flag and by carried HELP-age cohort; (5) cross-wave table extended through wave-53 with recomputed median, land/route endpoints kept apart, and wave-50's follow-up prediction tested seat-level; (6) ranked recipe with deciding numbers and a named winner; (7) limits/unscanned scope; (8) checker sub-agent runs the brief CHECK + freshness + full suite.
- **DONE-10/10**: file exists and is non-empty; question, method (row sets + time fields + bands), results table (n + medians/rates), ranked recipe with deciding numbers and a named winner, limits/unscanned scope all present; >=5 dated citations; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py` exits 0; `git status` shows only this file added by this row (pre-existing harness `opencode.json` modification excepted, never staged — see CHECK); full suite green.

Stand-down: `studies/git21-blocked-seat-recovery-wave53-1214.md` did not exist before this round (verified 2026-12-15; no `blocked-seat-recovery-wave53` file in this worktree). No earlier study owns this slug.

## The board's own goal (quoted, not rewritten by this file)

> "**Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure." — `docs/MASTER_GOAL.md:3-5`, read 2026-12-15.

This study serves that goal through the leader's blocked-seat rule: a seat whose row is HELP-blocked must not idle (H01), and a leader must never read a seat's refill landing as the blocked row's resolution.

## Question

At the wave-53 probe (tier B, 2026-12-15), 15 rows sit HELP-blocked on 14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42 — the identical list read at waves 45, 47, 49 and 50), claimed11/todo33/blocked15, and 8 seats read zero-open (git21,22,23,24,25,26,29,30) — exactly the 8 seats whose rows landed git in the window 2026-12-15T01:30:59Z–01:31:17Z (proofs PASS), with scoped landed >=1951 (8 new since 2026-12-15T01:22:23Z). Unlike wave-50, this probe names a landing window and a landed seat list, so escape-by-land is observable at seat level (tier B). **For a seat that is HELP-blocked, what is its wave-53 recovery outcome — did it escape (land a replacement row, unblock, or stay routed-only) or stay blocked — and what rule should a leader run first?** Sub-questions: (a) of the 14 blocked seats, how many land a replacement row in the wave-53 window (escape-by-land) vs stay censored, and does the landed cohort include any first-ever escapers? (b) does the landed cohort split by the probe's zero-open list and doubles list, and is that split evidence or built into the allocation/window? (c) did wave-50's routed pair {git21,git24} land at this follow-up, as wave-50's rule-1 prediction required, and is the blocked-row stock itself moved?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask (`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked row does not count as open and the seat reads zero-open while still holding the blocked row (two-gauge split, `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). An escape is defined three ways, kept separate because they are not the same event (`studies/git24-help-escape-resolution-rate-wave6-1214.md`, 2026-12-14): **land** (a LANDED event on a replacement row while the blocked row stays held), **unblock** (a READY flip on the blocked row itself), **route** (the seat is refilled with a replacement row while the blocked row still stands). "Doubles" is the brief's word and is undefined in-clone (precedent `studies/git13-blocked-seat-recovery-wave45-1214.md:31`, 2026-12-14), so the second row's kind on a doubled seat is unscanned; only set arithmetic on the flag is claimed here.

One-line answer: **wave-53 is a landing wave — 2 of 14 blocked seats escape by land in the 18 s window (git21, git24 = 14.3%), exactly the pair wave-50 routed and exactly the blocked seats that are zero-open and not doubled (2/2 vs 0/12 on both flags), while 0 of 15 blocked rows resolve (the same 15 HELP originals still list at the probe) and 6 of the 8 lands (75.0%) fall on non-blocked zero-open seats; the zero-open coincidence is post-land by construction this wave (zero-open == landed list, 8/8), so it must not be quoted as a pre-land predictor — the informative delta is the follow-up: wave-50's route→land prediction is confirmed seat-level for both routed seats, the doubles list is byte-identical to wave-50, and the blocked list is unchanged at a fifth consecutive read probe. DECIDED: treat a HELP-blocked seat as seat-free, refill it whenever a claimable row exists (zero-open un-doubled blocked seats first, re-read at each probe), count an escape only when the replacement row LANDS and re-read it at the follow-up probe, print routing as ROUTE and landing-on-the-seat as SEAT-LAND, never as RESOLVED — ranked rule 1 below.**

## Prior work read (named, read 2026-12-15 before writing)

1. `studies/git21-blocked-seat-recovery-wave50-1214.md` (git21, 2026-12-15, read in full this run) — the immediately preceding read on the identical 14-seat blocked list: route 2/14 (git21,git24), land 0/14 evidenced (refill probe, no window named), 0/15 rows resolved, cross-wave median 7.7% (n=13 waves), doubles list of 13, zero-open = 10 emptied seats. Its rule-1 follow-up prediction (land count non-decreasing once git21/git24's refills land; next cohort drawn from that probe's zero-open un-doubled blocked seats) is the hypothesis this file tests (`:200`, 2026-12-15). Template and delta baseline extended here.
2. `studies/git13-blocked-seat-recovery-wave49-1214.md` (git13, 2026-12-15) — the preceding landing wave on the identical blocked list: escape-by-land 5/14 = 35.7% (git1,13,14,16,19), zero-open == landed list, cross-wave median 7.7% (n=11 waves, `:141`, 2026-12-15); its wave-47→wave-49 delta table (`:147-151`, 2026-12-15) is the shape of Table 4 here.
3. `studies/git21-blocked-seat-recovery-wave43-1214.md` (git21, 2026-12-14) — this seat's earlier round: 3/14 escaped by land including git21 itself (S-only band); zero-open 3/3 vs 0/11 there. Reused for this seat's repeat-escaper history.
4. `studies/git21-blocked-seat-recovery-wave6-1214.md` (git21, 2026-12-14) — wave-6 cohort: 3/12 escaped (git2,21,24). Cited via `studies/git21-blocked-seat-recovery-wave50-1214.md:130` (2026-12-15).
5. `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11) — owns the status-gauge vs decisive-note split. Reused for the two-gauge reading.
6. `tests/test_help_blocked_release_1210.py` (2026-12-11) — seat-free is not row-released (its E7 row read 2026-12-15). Reused as the mechanism proof.
7. `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14) — owns the escape-endpoint definitions (land/unblock/route) and censoring discipline.

## Evidence availability (measured 2026-12-15, this run unless dated otherwise)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board fields (`claimed_at`, per-row HELP `at`/ground/round, per-row LANDED seconds within the window, row identity of the 8 lands, refill filing stamps beyond my own row, probe instant) are hub-side, not exported to this clone | `burst/supervisor.py:102-106` drops the event `at`; `.superleader/` gitignored/absent (measured 2026-12-15) |
| E2 | Wave-53 hub facts (tier B): 8 rows landed git 2026-12-15T01:30:59Z–01:31:17Z on git21,22,23,24,25,26,29,30 (proofs PASS); probe git claimed11 todo33 blocked15; doubles git1,2,3,9,10,13,14,16,19,27,34,40,42; zero-open git21,22,23,24,25,26,29,30; scoped landed >=1951 (8 new since 2026-12-15T01:22:23Z) | brief of row t_26121501372532a024 (2026-12-15) |
| E3 | Blocked set (tier B): 15 HELP rows on 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 at the wave-53 probe — the identical seat list to the wave-45 (2026-12-14), wave-47, wave-49 (2026-12-15) and wave-50 (2026-12-15) probes | brief of row t_26121501372532a024 (2026-12-15); `studies/git21-blocked-seat-recovery-wave50-1214.md:29,61,151` (2026-12-15) |
| E4 | Git clock (tier M): `git log --all --grep=wave53` → 0 commits on this branch; HEAD `a9c39d3` committer 2026-12-15T01:28:53Z (2026-12-14T20:28:53-05:00), 126 s before the wave-53 window start — no carrier commit for any wave-53 land is reachable on this branch, so per-seat land ordering inside the window is NIC here and none is invented | `git log --all --format`, measured this run |
| E5 | My own row t_26121501372532a024 filed 2026-12-15T01:37:25Z (368 s after the window end, 902 s after the 01:22:23Z floor base) — a wave-53 refill filing for the emptied, HELP-blocked git21 seat, filed after its seat's land, in flight at filing | row-id decode (first 12 digits as YYMMDDHHMMSS UTC, `tests/test_fill23_claim_to_land_1210.py:147`, 2026-12-10), measured this run (tier D) |
| E6 | Wave-50 reading (tier B via sibling): route 2/14 {git21,git24}, land 0/14 evidenced, 0/15 rows resolved, doubles 13 seats (identical list to E2), zero-open 10 emptied seats {git4,6,21,22,23,24,25,26,29,30}, scoped >=1914, cross-wave median 7.7% | `studies/git21-blocked-seat-recovery-wave50-1214.md:33,62-66,151-156` (2026-12-15) |
| E7 | HELP-age bands and stamped median carried from wave-45 via wave-50: bands F/A/S/E/W; median stamped HELP age 53113 s at the wave-45 window start (n=11 stamped rows), carried by wave-50 to >=59413 s at 2026-12-15T01:02:13Z (tier-D shift) | `studies/git21-blocked-seat-recovery-wave50-1214.md:75,81` (2026-12-15) |

## Method

Row sets (all dates 2026-12-15 unless stated):

- **Blocked cohort B53** (n=15 rows / 14 seats at the wave-53 probe, tier B): git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (E3). These are the seats whose recovery is measured; every seat rate is stated on the 14 seats with the row-gauge figure (0/15 resolved) beside it.
- **Landing set L53** (n=8 seats, tier B): git21,22,23,24,25,26,29,30 — seats whose rows landed git in 2026-12-15T01:30:59Z–01:31:17Z, proofs PASS (E2). Row identity of each land is NIC (E1/E4); seat-level landing is the tier-B reading, and no per-seat ordering inside the 18 s window is claimed.
- **Zero-open set Z53** (n=8 seats, tier B): git21,22,23,24,25,26,29,30 — byte-identical to L53. At this probe zero-open is the post-land reading (the emptied-by-landing set), unlike wave-50 where it was the pre-land emptied refill allocation.
- **Doubles set D53** (n=13 seats, tier B): git1,2,3,9,10,13,14,16,19,27,34,40,42 (E2) — byte-identical to D50 (E6).
- **Escaped-by-land cohort E53** (n=2 seats): B53 ∩ L53 = {git21, git24}. Escape = a replacement row landed on the seat while the blocked row stays held (0/15 rows resolved, E3).
- **Stayed-blocked cohort SB53** (n=12 seats): git1,2,9,10,13,14,16,19,27,34,40,42 — in B53, no land evidenced in the window (censored for the land endpoint at this probe), not refuted.
- **Prior cohorts** (mechanism/series data, never pooled into B53's denominator): wave-43 (escape seats {git1,10,21}), wave-45 (escape seats {git13,14,16,24,40}), wave-47 (escape seat {git19}), wave-49 (escape seats {git1,13,14,16,19}), wave-50 (routed seats {git21,24}, land 0 evidenced), all on the identical or near-identical blocked list.

Time fields:

- `land_at` (wave level only) — window 2026-12-15T01:30:59Z–01:31:17Z, span 18 s over 8 lands (mean gap 18/7 ≈ 2.57 s between successive land stamps as bracketed, tier D; per-seat stamps NIC, E1/E4, so no per-seat ordering or filed→land leg per row is claimed).
- `probe_at` — unstamped in the brief (NIC); the brief's counts are the tier-B reading around it. Dated brackets used (tier D): floor base 2026-12-15T01:22:23Z → window start 516 s; window end → my filing 368 s; wave-50 filing 2026-12-15T01:02:13Z → window end 1744 s.
- `filed_at` — decodable only for my own row (E5), tier D.
- Derived legs (recomputed this run with stdlib `datetime`; each stated with its clocks): stock sweep 2026-12-14T08:52:39Z (wave-45 era, `studies/git21-blocked-seat-recovery-wave50-1214.md:151`, 2026-12-15) → wave-53 window end 59918 s (16h38m38s); sweep → my filing 60286 s (16h44m46s); wave-32 latest probe bound 2026-12-14T19:41:26Z → window end 20991 s (5h49m51s; every B53 seat was already in the wave-32 blocked set per the wave-50 chain, so HELP→land legs for git21/git24 are guaranteed lower bounds ≥20991 s). Carried median stamped HELP age (E7): >=59413 s at 2026-12-15T01:02:13Z (n=11 stamped rows), shifted by the recomputed 1744 s to the window end = ≥61157 s (tier-D shift, labelled bound); at my filing ≥61525 s (shift 2112 s).

Bands (by the brief's per-seat flags, then by carried HELP-age cohort — same shape as the wave-45/47/49/50 siblings so cohorts are comparable):

- Band Z (zero-open at probe): B53 ∩ Z53 = {git21,git24}, n=2 — exactly E53, but post-land by construction (Z53 == L53), so membership cannot be read as a pre-land predictor (see Limits).
- Band D (doubled at probe): B53 ∩ D53 = {git1,2,9,10,13,14,16,19,27,34,40,42}, n=12; B53 \ D53 = {git21,git24}, n=2 — also exactly E53. The two flags coincide on the blocked seats, as at waves 45/47/49/50; at wave-53 the doubles list did not move at all from wave-50 (see Table 4).
- Band F/A/S/E/W (HELP-age cohorts carried from wave-45, E7): F n=6 (git13,14,16,19,27,42), A n=3 (git2,10,24), S-only n=2 (git21,40), E n=2 (git1,9), W n=1 (git34, age NIC). The 15th blocked row (duplicate seat unscanned, E2) cannot be banded and is excluded from seat-level bands.

Censoring: a seat with no landing observed in the window is censored at the probe (its escape-by-land time is > window end, or never), never counted as zero-duration and never as a point, per `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14). A landed seat is likewise censored for the unblock/row-resolution endpoint until its blocked row itself releases. Post-probe legs (wave-29's 23.1% → 38.5% growth, `studies/git13-blocked-seat-recovery-wave45-1214.md:37`, 2026-12-14) are unscanned here (E4), so the wave-53 rate is a probe-instant reading on the cohort's eventual escape-by-land count for the 12 stayed seats.

## Results

### Table 1 — outcome by seat at the wave-53 probe (n=14 blocked seats / 15 rows; tier B flags)

| Seat | Zero-open? | Doubled? | Landed in window? | Outcome at probe |
|---|---|---|---|---|
| git21 | yes | no | yes (this seat, E2) | **escaped by land (seat gauge)**; blocked row still held; 0/15 rows resolved |
| git24 | yes | no | yes (E2) | **escaped by land (seat gauge)**; blocked row still held; 0/15 rows resolved |
| git1 | no | yes | no | still blocked (censored) |
| git2 | no | yes | no | still blocked (censored) |
| git9 | no | yes | no | still blocked (censored) |
| git10 | no | yes | no | still blocked (censored) |
| git13 | no | yes | no | still blocked (censored) |
| git14 | no | yes | no | still blocked (censored) |
| git16 | no | yes | no | still blocked (censored) |
| git19 | no | yes | no | still blocked (censored) |
| git27 | no | yes | no | still blocked (censored) |
| git34 | no | yes | no | still blocked (censored) |
| git40 | no | yes | no | still blocked (censored) |
| git42 | no | yes | no | still blocked (censored) |

Non-blocked landed seats in the same window (not in B53): git22,23,25,26,29,30 — 6/8 lands (75.0%) on seats with no HELP-blocked row; all 8 landed seats are in Z50 (wave-50 zero-open), and Z50 \ L53 = {git4,git6} (no wave-53 land evidenced for those two seats; why is unscanned, E4).

Outcome counts at the probe: E-land 2/14 seats = 14.3% (row gauge: 0/15 blocked rows resolved = 0%); censored for land 12/14 = 85.7%. E-unblock (own-row READY flip) 0 observed. E-route this wave: subsumed by land on the seat gauge (a seat cannot be "routed only" in a window where its row landed); wave-50's route reading for {git21,git24} is the prior-probe state of the same 2 seats (E6). Self-reading labelled: git21 is in E53 and this study is that seat's wave-53 refill (filed 01:37:25Z, E5) — the seat's inclusion rests on the brief's tier-B lists (E2/E3), not on this file.

### Table 2 — probe-endpoint rate by flag and HELP-age band (land and unblock kept apart)

| Band / measure | n | Landed (seat gauge) | Unblocked (row gauge) | Rate |
|---|---:|---:|---:|---|
| Zero-open blocked (Band Z) | 2 | 2 | 0 | land 2/2 = 100.0%; unblock 0/2 = 0% |
| Not zero-open blocked | 12 | 0 | 0 | land 0/12 = 0% (censored); unblock 0% |
| Un-doubled blocked | 2 | 2 | 0 | land 2/2 = 100.0%; unblock 0% |
| Doubled blocked | 12 | 0 | 0 | land 0/12 = 0% (censored); unblock 0% |
| F (fresh round-4) | 6 | 0 | 0 | 0/6 = 0% |
| E (wave-entry) | 2 | 0 | 0 | 0/2 = 0% |
| A (aged) | 3 | 1 (git24) | 0 | land 1/3 = 33.3% |
| S-only (stock-era) | 2 | 1 (git21) | 0 | land 1/2 = 50.0% |
| W (git34, age NIC) | 1 | 0 | 0 | 0/1 = 0% |
| **Total B53** | **14 seats / 15 rows** | **2 seats** | **0 rows** | **land 2/14 = 14.3% seats; 0/15 = 0% rows resolved** |
| Blocked share at probe | 15 of 59 | — | — | 15/(claimed11+todo33+blocked15) = 25.4% |

Band sizes n<=6 are printed for completeness; the only stable readings are the flag splits (2/2 vs 0/12 on land, 0/14 on unblock) and the totals. The duplicate 15th blocked row's seat is unscanned (E2), so the seat rate (land 2/14) is the headline and any row-level landed rate is a bound, not a point. HELP→land median lower bound (n=2 landed seats, both ≥20991 s, tier D) = ≥20991 s; carried median stamped HELP age ≥61157 s at the window end (n=11, tier-D shift, E7). Window geometry: 8 lands in 18 s (mean gap ≈2.57 s), 516 s after the 2026-12-15T01:22:23Z floor base — a batch stamp, not an organic spread; per-seat order inside the window is NIC (E4).

### Table 3 — escape endpoints across the series (probe-instant readings; denominators as published per wave, never pooled)

| Wave | Blocked seats | Escape-by-land (probe) | Land rate | Source |
|---|---:|---|---:|---|
| wave-6 | 12 | 3 (git2,21,24) | 25.0% | `studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14) |
| wave-12 | 13 | 1 (git40) | 7.7% | `studies/git16-blocked-seat-recovery-wave36-1214.md:173` (2026-12-14) |
| wave-16 | 13 | 1 (git13) | 7.7% | `studies/git16-blocked-seat-recovery-wave36-1214.md:172` (2026-12-14) |
| wave-22 | 13 | 2 (git13, git14) | 15.4% | `studies/git19-blocked-seat-recovery-wave32-1214.md:35` (2026-12-14) |
| wave-23 | 13 | 1 (git19) | 7.7% | `studies/git19-blocked-seat-recovery-wave32-1214.md:32` (2026-12-14) |
| wave-24 | 13 | 1 (git16) | 7.7% | `studies/git16-blocked-seat-recovery-wave36-1214.md:93` (2026-12-14) |
| wave-30 | 13 | 0 | 0.0% | `studies/git16-blocked-seat-recovery-wave36-1214.md:171` (2026-12-14) |
| wave-32 | 15 | 3 (git2,14,19) | 20.0% | `studies/git19-blocked-seat-recovery-wave32-1214.md:101` (2026-12-14) |
| wave-36 | 13 | 0 | 0.0% | `studies/git16-blocked-seat-recovery-wave36-1214.md:162` (2026-12-14) |
| wave-43 | 14 | 3 (git1,10,21) | 21.4% | `studies/git21-blocked-seat-recovery-wave43-1214.md:99` (2026-12-14) |
| wave-45 | 14 | 5 (git13,14,16,24,40) | 35.7% | `studies/git13-blocked-seat-recovery-wave45-1214.md:137` (2026-12-14) |
| wave-47 | 14 | 1 (git19) | 7.1% | `studies/git19-blocked-seat-recovery-wave47-1214.md:126` (2026-12-15) |
| wave-49 | 14 seats / 15 rows | 5 (git1,13,14,16,19) | 35.7% seats (0/15 rows) | `studies/git13-blocked-seat-recovery-wave49-1214.md:139` (2026-12-15) |
| wave-50 | 14 seats / 15 rows | 0 evidenced (route 2: git21,24) | 0.0% seats (0/15 rows) | `studies/git21-blocked-seat-recovery-wave50-1214.md:143` (2026-12-15) |
| **wave-53** | **14 seats / 15 rows** | **2 (git21,24)** | **14.3% seats (0/15 rows)** | **this file (2026-12-15)** |

Cross-wave median escape-by-land rate = 7.7% (n=15 waves incl. wave-53's 14.3%, median of the stated rates, recomputed 2026-12-15, tier D; the median is unchanged from wave-50's n=13 reading and wave-49's n=11 reading). Waves 51 and 52 have no file in this checkout (measured 2026-12-15: no `*wave51*`/`*wave52*`/`*wave53*` study in `studies/`) and are unscanned here — they are absent from the median, not read as 0% (see Limits). Wave-53's 14.3% sits just above the median; it is not pooled with wave-50's censored 0% as if the same endpoint had been observed at both probes.

### Table 4 — wave-50 -> wave-53 deltas on the identical blocked list

| Measure | n | Value |
|---|---|---|
| Blocked stock | 15 rows / 14 seats -> 15 / 14 | identical seat lists (E3/E6) at a **fifth** consecutive read probe (waves 45, 47, 49, 50, 53; waves 51/52 unscanned — no file in this checkout); 0 entries, 0 exits across the read probes; core stock age at the wave-53 window end 59918 s (16h38m38s) from the 2026-12-14T08:52:39Z sweep |
| Probe counts | claimed34/todo8/blocked15 -> claimed11/todo33/blocked15 | total 57 -> 59 (+2); blocked unchanged at 15 (share 26.3% -> 25.4%); the claimed/todo shift is a probe-shape change (no per-row read claimed) |
| Doubles list | 13 seats -> 13 seats | **byte-identical** (E2/E6): no rotation this interval; doubled blocked seats 12 -> 12, un-doubled blocked seats {git21,git24} -> {git21,git24} |
| Zero-open list | 10 emptied seats (pre-land) -> 8 landed seats (post-land) | dropped {git4,git6}, added none; meaning flips side of the land event (wave-50: "no git landing since BASE"; wave-53: Z53 == L53 exactly, 8/8) — the same word, opposite sides, as waves 49->50 |
| Endpoint at probe | route 2/14, land 0/14 (censored) -> land 2/14, unblock 0/14 | wave-53 lands exactly wave-50's routed pair at seat level (row identity of the lands NIC, E1/E4); wave-50's rule-1 follow-up prediction (`studies/git21-blocked-seat-recovery-wave50-1214.md:200`, 2026-12-15) is confirmed on seats, untested on rows |
| Escape-cohort overlap | wave-49 {1,13,14,16,19} ∩ wave-53 {21,24} = {} | disjoint; cumulative distinct escape-by-land seats across waves 45+47+49+53 = {1,13,14,16,19,21,24,40} = 8/14 = 57.1% (wave-50 adds 0 lands, E6); both wave-53 escapers are repeat escapers (git21 at waves 6/43, git24 at waves 6/45, Table 3) — no first-ever escaper this wave |
| Scoped landed | >=1914 -> >=1951 | floor +37 between the wave-50 and wave-53 tier-B readings; the brief accounts 8 of them since 2026-12-15T01:22:23Z (the wave-53 window, E2); the remaining interval (wave-50 probe -> 01:22:23Z, incl. any wave-51/52 lands) is unscanned here — floors are minima, not counts (see Limits) |

### Deciding numbers (all recomputed 2026-12-15)

- **Seat land 2/14 = 14.3%; row resolution 0/15 = 0%.** The same probe that lands replacement rows on two blocked seats still lists all 15 blocked HELP originals (E3). Counting the seat lands as blocked-row resolutions would overstate escapes by 14.3 points against 0/15 rows — the exact two-gauge split the tree already owns (`tests/test_help_blocked_release_1210.py`, 2026-12-11; `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11).
- **Both probe flags coincide with landing on B53 — 2/2 vs 0/12, twice** (zero-open and un-doubled; landed/zero-open/un-doubled blocked seats are the same 2-seat set). But at wave-53 zero-open is post-land by construction (Z53 == L53, 8/8, E2), and this wave's fill8 allocation was built from the landed/emptied seats — so the zero-open half of the coincidence is definitional, weaker evidence than wave-49's independent landing coincidence and not a pre-land predictor. The un-doubled half is the same 2-seat set as at wave-50 (D53 == D50), so the flag split carries no new rotation information this interval (Table 4).
- **Wave-50's route→land prediction is confirmed at seat level — 2/2, and it is the wave's whole escape cohort.** Wave-50 routed exactly {git21,git24} and predicted the land-escape count would be non-decreasing once those refills land (`studies/git21-blocked-seat-recovery-wave50-1214.md:200`, 2026-12-15). At wave-53 both seats land a row in-window (E2) and no other blocked seat does: route 2/2 → land 2/2 on the same seats, with HELP→land lower bounds ≥20991 s (5h49m51s, tier D). Row identity of the landed rows is NIC (E1/E4), so the confirmation is seat-level, never row-level.
- **The stock did not move — fifth consecutive read probe.** Identical 15-row/14-seat lists at waves 45, 47, 49, 50 and 53 (waves 51/52 unscanned, no file in this checkout); 0 exits across the read probes; core held 59918 s (16h38m38s) from the 2026-12-14T08:52:39Z sweep to the window end. Eight distinct seats have escaped-by-land cumulatively across waves 45+47+49+53 (8/14 = 57.1%); zero rows have left. Routing and seat lands move work, never the block.
- **Landing rotated to the seats that stayed blocked last landing wave; it minted no first-ever escaper.** Wave-53's {git21,git24} is disjoint from wave-49's escapers {git1,13,14,16,19} (Table 4); git21 previously escaped at waves 6/43 and git24 at waves 6/45 (Table 3, 2026-12-14/15). All 8 landed seats were already in wave-50's zero-open set Z50, and 6/8 lands (75.0%) fell on non-blocked seats — the window is mostly a normal batch landing (18 s span, mean gap ≈2.57 s, 516 s after the floor base), with the blocked-seat escapes a 2-seat subset.
- **Age does not gate landing this wave.** Landed seats span the A (git24) and S-only (git21) bands — the same two bands wave-50 routed — while the fresh F band, 4/6 of which landed at wave-49, lands 0/6 here; all bands carry HELP→land censoring bounds ≥20991 s. With n=2 landed seats, no band rate (A 1/3, S 1/2) ranks bands; the flag set, not the band, is the landing predicate at this probe.
- **Median escape-by-land is unmoved — 7.7% at n=11, n=13 and now n=15 waves.** Adding wave-53's 14.3% to the stated rates (tier D recompute over Table 3, 2026-12-15) leaves the 8th of 15 sorted rates at 7.7%. Wave-53's reading is a mid-pack landing-wave value (below waves 45/49 at 35.7%, above the 7.7% median), not an outlier in either direction.

## Findings

F1. **Wave-53 prints seat lands, not row recovery.** 2/14 blocked seats land a replacement row (14.3%), 0/15 blocked rows resolve, 0/14 unblock at the probe. The reading is censored on the row endpoint: the landed seats' blocked rows still stand (E3).

F2. **Land is the only endpoint observed in wave-53.** No own-row READY flip (unblock) is evidenced for any B53 seat, and no route-only state remains observable for an escaped seat (its row landed). Pooling seat-land with row-resolution repeats the endpoint error the wave-12/wave-15 siblings pin — at wave-53 the pool would be the whole headline (2 seat-lands, 0 row exits).

F3. **Landing while blocked is the two-gauge reading, fifth read probe running.** The probe names both landed seats blocked after their lands; the note gauge holds 0/15 exits; stock identical across waves 45, 47, 49, 50 and 53. Seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11); flow conservation — the stock changes only on release events on the blocked rows themselves, which this clone cannot read (E1).

F4. **Both probe flags perfectly match the landing cohort — for a definitional reason on the zero-open half.** Wave-49: 5/5 vs 0/9 against an independent landing set; wave-50: 2/2 vs 0/12 route against an allocation built from the zero-open list; wave-53: 2/2 vs 0/12 land against a zero-open list that *is* the landed list (8/8). The wave-50→wave-53 outcome change (route 2/14 → land 2/14 on the same seats) tracks no flag delta at all — D53 == D50 byte-identical — so the flags explain nothing new this interval; the follow-up re-read (F5) is the evidence.

F5. **The route→land follow-up is confirmed seat-level, 2/2.** Wave-50's rule-1 prediction named exactly this test (`studies/git21-blocked-seat-recovery-wave50-1214.md:200`, 2026-12-15): the routed pair's refills land by the next landing probe, count non-decreasing. Wave-53 lands {git21,git24} and no other blocked seat. This is the first routed-pair→landed-pair confirmation in the series read here; it is seat-level only (row identity NIC, E1/E4) and does not license counting route as land at the route instant.

F6. **"Zero-open" flips side of the land event again between waves 50 and 53.** Wave-50 zero-open == emptied refill allocation, no git landing since BASE (pre-land); wave-53 zero-open == landed list (post-land). A leader quoting "zero-open blocked seats escaped 2/2" (wave-53) and "2/2 routed" (wave-50) in one breath mixes a post-land observation with a pre-land routing rule — the wave-49→wave-50 trap (wave-50 F6, 2026-12-15), now repeated in the opposite direction.

F7. **The wave-53 measurement ceiling is per-row stamps and waves 51/52.** With 0 wave53 commits on this branch (E4: HEAD `a9c39d3`, 2026-12-15T01:28:53Z, before the window) and no wave51/52 file in this checkout, per-seat ordering inside the 18 s window, filed→land legs per row, the {git4,git6} non-lands, and the >=1914→>=1951 interval lands are all NIC. Any follow-up read of this cohort needs hub stamps or the pushed carrier commits, re-read at a named later instant.

## Ranked recipe: HELP-blocked seat recovery on a landing probe (scored; winner named)

Weights (same as the wave-6/12/15/16/22/24/29/43/45/47/49/50 siblings on this slug): seat utilisation 0.35, gauge correctness 0.25, measurability 0.20, cost/safety 0.20. Scores 1-5.

| Rank | Rule | Util. | Gauge | Meas. | Cost | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Treat HELP-blocked as seat-free: refill it whenever a claimable row exists, zero-open un-doubled blocked seats first (the current probe's flags, not last wave's escapees); count an escape only when the replacement row LANDS, re-read at the follow-up probe rather than the route instant; print routing as ROUTE and a seat's replacement land as SEAT-LAND, never as RESOLVED; keep the blocked row held on its own notes (two gauges side by side).** Deciding numbers: wave-53 lands 2/14 = 14.3% of blocked seats with 0/15 rows resolved (series land median 7.7%, n=15 waves, unmoved); the landed pair is exactly wave-50's routed pair (route→land follow-up confirmed 2/2 seat-level, F5) and exactly the zero-open un-doubled blocked seats (2/2 vs 0/12, definitional on the zero-open half this wave — F4 — so the predicate must be re-read, not extrapolated); blocked list identical at a fifth read probe (0 exits, core 59918 s); 6/8 window lands fell on non-blocked seats, so the blocked-seat escape is the small subset the follow-up re-read exists to isolate. | 5 | 5 | 4 | 4 | **4.60** |
| 2 | **Measure-only: per blocked seat print HELP origin band, probe at, replacement-row filed/land at, zero-open and double flags, and blocked status at each instant (probe, follow-up); file nothing extra.** Correct clocks and endpoint labels, but by itself it leaves the seat idle. Adopted as rule 1's instrumentation, never instead of it. | 3 | 5 | 5 | 3 | **3.90** |
| 3 (REJECTED) | **Count the seat's route filing (or its replacement row's land) as the blocked row's resolution (or as an escape of the row).** Deciding numbers against: would report 2/14 = 14.3% resolved against 0/15 blocked rows landed or released — a 14.3-point overstatement; the probe still lists all 15 blocked HELP originals after the lands; wave-49's 5/14 would overstate by 35.7 points on the same error. | 5 | 1 | 4 | 2 | **3.20** |
| 4 (REJECTED) | **Wait for the HELP answer before giving the seat other work.** Deciding numbers against: contradicts H01 (`burst/KIT_PREAMBLE.txt:19`, 2026-12-15); both wave-53 escapes landed replacement rows while blocked, and wave-50's routings filed theirs without waiting; the 12 un-landed seats stayed censored at the probe. | 1 | 3 | 2 | 5 | **2.50** |
| 5 (REJECTED) | **Auto-release or reassign the blocked row when its seat lands a replacement row.** Deciding numbers against: seat-free ≠ row-released (2026-12-11); flow conservation — the stock was identical (15 rows/14 seats) across waves 45, 47, 49, 50 and 53 while 8 distinct seats escaped-by-land; the gate never reads a HELP block (`superleader/ready_note.py:84-104` recognises READY/LANDED/SEEN/FIX, no HELP kind — via `studies/git21-blocked-seat-recovery-wave50-1214.md:194`, 2026-12-15), so a seat land cannot clear it. | 4 | 1 | 2 | 2 | **2.45** |

Arithmetic (weights 0.35/0.25/0.20/0.20): rule 1 = 1.75+1.25+0.80+0.80 = 4.60. Rule 2 = 1.05+1.25+1.00+0.60 = 3.90. Rule 3 = 1.75+0.25+0.80+0.40 = 3.20. Rule 4 = 0.35+0.75+0.40+1.00 = 2.50. Rule 5 = 1.40+0.25+0.40+0.40 = 2.45.

Winner: rule 1 — the only option that both uses the seat (utilisation 5: the wave-50 routed pair are exactly the wave-53 landed blocked seats, F5, and the refill predicate must be re-read each probe because "zero-open" itself flips side of the land event between probes, F6) and keeps the gauges separate (gauge 5: the filing prints as ROUTE, the seat land as SEAT-LAND, the blocked row stays held until its own release event). Its measurability returns to 4 (wave-50 scored 3 for want of any land leg; wave-49 scored 4) because wave-53 evidences the land leg at seat level (E2) — but only at seat level: per-seat stamps inside the 18 s window and row identity remain NIC (E1/E4), so the follow-up re-read stays mandatory, not optional. Rule 2's clocks are adopted as rule 1's instrumentation.

Measurable check for the winner (follow-up probe): for every HELP-blocked seat print HELP `at` (or band label), probe `at`, replacement-row filed `at` and land `at` (or worktree-created proxy, labelled), zero-open flag, double flag, and the blocked row's status at each instant; re-read the escape count at the follow-up probe, not at the route filing or the seat land. Rule 1 predicts: (a) the seat-land escape count is non-decreasing between the wave-53 probe and the follow-up (wave-29 shape: the reading grew 23.1% → 38.5% over ~2 h once replacement rows landed, `studies/git21-blocked-seat-recovery-wave50-1214.md:166`, 2026-12-15); (b) the next wave's landed/routed cohort is again drawn from that probe's zero-open un-doubled blocked seats, not necessarily from {git21,git24} — wave-53's landed pair were wave-49's censored seats and wave-50's routed pair; (c) the blocked-row stock changes only on release events on the blocked rows themselves. Falsifiers: (a) a blocked seat leaves the list with no release event on its own row — a phantom resolution (kit S01), not a rule win; (b) a blocked row lands with no DECIDED or repair note between HELP and LANDED — the mechanism claim is wrong; (c) at the follow-up probe the seat-land reading falls below 2 while git21/git24's landed rows stand — the land endpoint was misread.

## Limits / unscanned scope (stated honestly)

- Board fields (`claimed_at`, per-row HELP `at`/ground/round, per-row LANDED seconds within the window, row identity of the 8 lands, refill filing stamps beyond my own row, the probe instant, and every blocked-row status after the probe) are hub-side and unscanned (E1): "landed on the seat" rests on the brief's tier-B window list (E2) plus set arithmetic, not on a board stamp or carrier commit read in this clone.
- **No wave-53 carrier commit is reachable on this branch** (E4: 0 wave53 hits; HEAD `a9c39d3` committer 2026-12-15T01:28:53Z, 126 s before the window start). Per-seat ordering inside the 18 s window, per-row filed→land legs, and whether git21/git24's landed rows are their wave-50 refill rows are therefore NIC; the route→land confirmation (F5) is seat-level only.
- **Waves 51 and 52 are unscanned.** No `*wave51*`/`*wave52*` study exists in this checkout (measured 2026-12-15), so the "fifth consecutive read probe" claim covers waves 45, 47, 49, 50 and 53 as read in this series' files — hub probes between wave-50 and wave-53 may have read the same or a different blocked list. For the same reason waves 51/52 are absent from Table 3's median, never read as 0%, and the scoped-floor interval between the wave-50 reading (>=1914) and 2026-12-15T01:22:23Z is unscanned: the >=1951 floor (E2) is a tier-B minimum at the wave-53 probe, not a count, and no finding rests on the +37 delta beyond "8 new since 01:22:23Z per the brief".
- The probe instant is unstamped in the brief: the 368 s window-end → my-filing interval (E5) is a filing lag, not the probe time, and no hub→probe lag is claimed for wave-53.
- 15 rows on 14 seats forces exactly one doubly-blocked seat by arithmetic, but no in-clone source names it (same bound as waves 43/45/47/49/50); if the brief's doubles list is exhaustive for two-row seats, the candidates are bounded to the 12 blocked ∩ doubled seats. Escape rates are therefore stated per seat; the row-gauge figure claimed is 0/15 resolved.
- "Doubles" semantics are unscanned (brief-tier word, undefined in-clone, 2026-12-14 precedent in Prior work): whether a doubled seat's second row is todo, claimed, landed or blocked is not read here; only set bounds on the flag are claimed. The perfect flag coincidence (F4) is weaker evidence than wave-49's because at wave-53 zero-open == landed by construction and the fill8 allocation was built from the landed seats — the zero-open↔land match is partly definitional, and neither flag is credited causally; the mechanism (refill loop eligibility) is hub-side (E1).
- Cross-wave comparison (waves 6-50) is cited from sibling studies with their own denominators and probe shapes, not re-measured here; rates are never pooled across waves, landing-wave and refill-wave endpoints are never pooled (Table 3/4), and wave-32's blocked set (includes git41) differs from B53's 14 seats. Only the median over the cited land rates is recomputed (tier D, 2026-12-15).
- The 12 un-landed seats may escape by unblock, route or land after the probe; their status is "not landed at this probe", not "not escaped". The 2 landed seats' blocked rows may yet release; their status is "seat landed, row censored", not "resolved".
- Sibling fill8 studies on this same wave-53 window (git22,23,24,25,26,29,30, allocation in this row's brief) are absent from this checkout at write time; nothing of theirs is duplicated or anticipated, and if their landed files read the same tier-B sets differently, the discrepancy belongs to the follow-up probe, not to silent edit of either file.
- Only the seats named in the brief are in scope; other seats' blocked→escape legs and non-study (engine/bot) rows are unscanned; the cadence that produced the 18 s batch window is supervisor-side.
- This study is "study only" per the brief: it changes no other file, edits no blocked row, and owns no engine/bot behaviour. Its own seat's recovery (git21 in E53, this row as its wave-53 refill) is reported as a labelled tier-B/D reading (E5, Table 1 note), never scored as proof of the rule.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row t_26121501372532a024 (fill8 cycle472, allocation git21 blocked-seat-recovery-wave53): 8 rows landed git 2026-12-15T01:30:59Z–01:31:17Z on git21,22,23,24,25,26,29,30 (proofs PASS); probe git claimed11 todo33 blocked15; doubles git1,2,3,9,10,13,14,16,19,27,34,40,42; zero-open git21,22,23,24,25,26,29,30; blocked15/14 HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1951 (8 new since 2026-12-15T01:22:23Z) | 2026-12-15 | tool (row brief) | Probe readings, blocked set, both flags, landed set, scoped base |
| S2 | `studies/git21-blocked-seat-recovery-wave50-1214.md` (git21, 2026-12-15): route 2/14 {git21,git24}, land 0/14 evidenced, 0/15 rows resolved, doubles 13 (identical list), zero-open 10 emptied {git4,6,21,22,23,24,25,26,29,30}, scoped >=1914, median 7.7%, follow-up prediction at :200, HELP bands/median-age carry at :75,81 | 2026-12-15 | tool | Preceding probe, route baseline, prediction under test, template |
| S3 | `studies/git13-blocked-seat-recovery-wave49-1214.md` (git13, 2026-12-15): escape-by-land 5/14 (git1,13,14,16,19), identical blocked15/14 list, zero-open == landed list, cross-wave median 7.7% (n=11) at :141 | 2026-12-15 | tool | Preceding landing wave, retention baseline |
| S4 | `studies/git21-blocked-seat-recovery-wave43-1214.md` (git21, 2026-12-14): escape-by-land 3/14 incl. git21 (S-only), zero-open 3/3 vs 0/11 | 2026-12-14 | tool | This seat's prior round, repeat-escaper history |
| S5 | `studies/git13-blocked-seat-recovery-wave45-1214.md` (git13, 2026-12-14): escape-by-land 5/14 (git13,14,16,24,40), perfect flag coincidence 5/5 vs 0/9, 0/15 resolved, stock sweep 2026-12-14T08:52:39Z, median stamped age 53113 s (n=11) | 2026-12-14 | tool | Prior round, stock-age and median-age baselines |
| S6 | `studies/git21-blocked-seat-recovery-wave6-1214.md` (git21, 2026-12-14): wave-6 3/12 escaped (git2,21,24) | 2026-12-14 | tool | Cross-wave rates, git21/git24 early escapes |
| S7 | `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14): escape endpoints land/unblock/route; censoring discipline | 2026-12-14 | tool | Endpoint definitions, censoring |
| S8 | `tests/test_help_blocked_release_1210.py` (2026-12-11) and `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11): seat-free ≠ row-released; status gauge vs decisive-note gauge | 2026-12-11 | tool | Two-gauge split, flow conservation |
| S9 | `burst/supervisor.py:102-106` (read 2026-12-15): `notes_of` drops the event `at` | 2026-12-15 | tool | NIC proof |
| S10 | `git log --all --format` measured this run: 0 hits for `--grep=wave53`; HEAD `a9c39d3` committer 2026-12-15T01:28:53Z; no `*wave51*`/`*wave52*`/`*wave53*` study file in `studies/` | 2026-12-15 | tool (git measurement) | Tier-M absence proof, freeze clock, waves 51/52 unscanned |
| S11 | Row-id decode of t_26121501372532a024 computed this run: filed 2026-12-15T01:37:25Z (368 s after the window end); method `tests/test_fill23_claim_to_land_1210.py:147` (2026-12-10) | 2026-12-15 | tool (row-id decode) | My filing stamp, refill labelling |
| S12 | `burst/KIT_PREAMBLE.txt:19` (H01, read 2026-12-15) and `docs/MASTER_GOAL.md:3-5` (goal quote, read 2026-12-15); `tools/study_freshness_check.py` dating rules (60-day tool / 2-year method windows, read 2026-12-15) | 2026-12-15 | tool | The rule this study times; the board's own goal; freshness classes |

Dated tally: S1-S12 = 12 dated sources, 2026-12-10 to 2026-12-15, all inside the 60-day tool threshold at reference date 2026-12-15.

Foundational methods (not counted in the dated tally; proven math, any age): flow conservation (a stock changes only by entries minus exits); set arithmetic (blocked ∩ landed/zero-open/doubles sets); median of a stated n; elapsed-time arithmetic against stated bounds; 2/14 = 14.3%, 12/14 = 85.7%, 8/14 = 57.1%, 6/8 = 75.0%, 0/15 = 0%, 15/59 = 25.4%, 15/57 = 26.3%, 1/3 = 33.3%, 1/2 = 50.0%, intervals 18 / 368 / 516 / 902 / 1744 / 2112 / 20991 / 59918 / 60286 s, mean window gap 18/7 ≈ 2.57 s, age lower bounds 5h49m51s and 16h38m38s, carried median-age shift 59413 + 1744 = 61157 s.

## CHECK (this run, 2026-12-15)

`test -f studies/git21-blocked-seat-recovery-wave53-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-blocked-seat-recovery-wave53-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git21-blocked-seat-recovery-wave53-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this study file added by this row. The pre-existing harness `opencode.json` modification (present on entry, 2026-12-15, measured before my first edit) is not row work, is reported here, is never staged, and is left for the supervisor — same precedent as the wave-49/wave-50 siblings.

## FILES

studies/git21-blocked-seat-recovery-wave53-1214.md (new, this file only)

Base HEAD at write time: `a9c39d3` (committer 2026-12-15T01:28:53Z). Branch: this row's burst branch.
