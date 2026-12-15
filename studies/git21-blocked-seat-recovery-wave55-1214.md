# SL-GOAL study: git21 blocked-seat recovery wave-55 — HELP escape outcomes on the wave-55 landing probe (fill8 cycle475)

Slug: `git21-blocked-seat-recovery-wave55-1214` · Seat: git21 · Row: t_261215020711a8f201 (SL-GOAL fill8, cycle475)

Study date: 2026-12-15. Censor clocks: wave-55 landing window 2026-12-15T02:00:49Z–02:01:15Z and probe counts (tier B, brief; exact probe instant unscanned in this clone); my row filed 2026-12-15T02:07:11Z (tier D, row-id decode; 356 s after the window end); branch HEAD `871754b` committer 2026-12-14T20:59:00-05:00 = 2026-12-15T01:59:00Z (tier M, measured this run, 109 s before the window start); scoped landed >=1960 (tier B, brief; 8 new since 2026-12-15T01:57:06Z).

FILES: studies/git21-blocked-seat-recovery-wave55-1214.md (new, only changed file)

## STUDY note (FIRST-GO, written before the first body line of this file)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this checkout (measured 2026-12-15: `tools/` holds only `study_freshness_check.py`), so per the in-tree precedent (`studies/git21-blocked-seat-recovery-wave53-1214.md:11`, 2026-12-15) the note ships inside the deliverable and no door pass is claimed. DECIDED: no separate gates file — the brief allows only this one new study file, so the gates live in DONE-10/10 below and the CHECK section; an extra file would itself fail DONE WHEN 3.

- **ASKS**: one dated-source study answering the git21 fill8-cycle475 allocation: blocked-seat recovery outcomes wave-55 (HELP escape; study only) — for the 14 HELP-blocked seats (15 blocked rows) at the wave-55 probe, which escaped (landed a replacement row / unblocked / were routed a refill) and which stayed blocked, how that splits by the probe's zero-open and doubles flags, and the ranked rule with deciding numbers. Deliverable: this one new study file; no code, no engine/bot edits, no other study touched, no edit to any blocked row.
- **BEST**: reuse-after-audit, gap only. The mechanism is owned: H01 (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-15) frees a blocked seat; the two-gauge split by `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11); seat-free is not row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11); escape endpoints (land/unblock/route) and censoring by `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14); this seat's own prior rounds by `studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14), `studies/git21-blocked-seat-recovery-wave43-1214.md` (2026-12-14), `studies/git21-blocked-seat-recovery-wave50-1214.md` (2026-12-15) and `studies/git21-blocked-seat-recovery-wave53-1214.md` (2026-12-15, the immediately preceding landing-wave read on the identical blocked list: land 2/14 {git21,git24}, 0/15 rows, with falsifiable follow-up predictions tested here). Gap owned here: nobody has read the wave-55 landing window as a blocked-seat recovery outcome — the 8 lands at 2026-12-15T02:00:49Z–02:01:15Z (brief, 2026-12-15) joined against the blocked∩zero-open and blocked∩doubles sets, the wave-53→wave-55 repeat, and wave-53's follow-up predictions are unmeasured. Sibling fill8 rows on this same window (git22,23,24,25,26,29,30; allocation in this row's brief, 2026-12-15) own their own files and angles; this file is git21's seat-level read and duplicates none of them.
- **DATA**: Tier B = this row's brief (8 rows landed git 2026-12-15T02:00:49Z–02:01:15Z on seats git21,22,23,24,25,26,29,30, proofs PASS; probe git claimed43 todo1 blocked15; doubles git1,2,3,9,10,13,14,16,19,27,34,40,42; zero-open git21,22,23,24,25,26,29,30; blocked15 rows / 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals — cite, do not edit; scoped landed >=1960, 8 new since 2026-12-15T01:57:06Z). Tier M = in-clone commits measured 2026-12-15 (`git log --all --grep=wave54` → 0 hits, `--grep=wave55` → 0 hits; HEAD `871754b` committer 2026-12-15T01:59:00Z; wave-51 blocked-seat commits reachable on other burst refs, e.g. `c215392` 2026-12-15T02:02:04Z). Tier D = set intersections and `datetime`/`statistics` arithmetic recomputed 2026-12-15. Hub `claimed_at`, per-row HELP `at`/ground/round, per-row LANDED seconds and row identity of the 8 lands, refill filing stamps beyond my own row, and the probe instant are not in this clone (`burst/supervisor.py:102-106` drops the event `at`; `.superleader/` board DB gitignored/absent) — labelled unscanned (NIC), never interpolated.
- **PLAN**: (1) stand-down (slug free, verified 2026-12-15: no `*wave55*` file in `studies/`); (2) freeze the wave-55 sets from the brief (tier B) and audit the git clock (tier M); (3) join blocked ∩ landed, blocked ∩ zero-open and blocked ∩ doubles; (4) band land rates by flag and by carried HELP-age cohort; (5) cross-wave table extended through wave-55 (wave-51 now readable from other refs, wave-54 absent everywhere) with recomputed median, land/route endpoints kept apart, and wave-53's follow-up predictions tested seat-level; (6) ranked recipe with deciding numbers and a named winner; (7) limits/unscanned scope; (8) checker sub-agent runs the brief CHECK + freshness + full suite.
- **DONE-10/10**: file exists and is non-empty; question, method (row sets + time fields + bands), results table (n + medians/rates), ranked recipe with deciding numbers and a named winner, limits/unscanned scope all present; >=5 dated citations; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py` exits 0; `git status` shows only this file added by this row (pre-existing harness `opencode.json` modification excepted, never staged — see CHECK); full suite green.

Stand-down: `studies/git21-blocked-seat-recovery-wave55-1214.md` did not exist before this round (verified 2026-12-15; no `blocked-seat-recovery-wave55` file in this worktree). No earlier study owns this slug.

## The board's own goal (quoted, not rewritten by this file)

> "**Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure." — `docs/MASTER_GOAL.md:3-5`, read 2026-12-15.

This study serves that goal through the leader's blocked-seat rule: a seat whose row is HELP-blocked must not idle (H01), and a leader must never read a seat's refill landing as the blocked row's resolution.

## Question

At the wave-55 probe (tier B, 2026-12-15), 15 rows sit HELP-blocked on 14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42 — the identical list read at waves 45, 47, 49, 50, 51 and 53), claimed43/todo1/blocked15, and 8 seats read zero-open (git21,22,23,24,25,26,29,30) — exactly the 8 seats whose rows landed git in the window 2026-12-15T02:00:49Z–02:01:15Z (proofs PASS), with scoped landed >=1960 (8 new since 2026-12-15T01:57:06Z). Like wave-53, this probe names a landing window and a landed seat list, so escape-by-land is observable at seat level (tier B). **For a seat that is HELP-blocked, what is its wave-55 recovery outcome — did it escape (land a replacement row, unblock, or stay routed-only) or stay blocked — and what rule should a leader run first?** Sub-questions: (a) of the 14 blocked seats, how many land a replacement row in the wave-55 window (escape-by-land) vs stay censored, and does the landed cohort include any first-ever escaper? (b) does the landed cohort split by the probe's zero-open list and doubles list, and is that split evidence or built into the allocation/window? (c) did wave-53's follow-up predictions hold at this probe, and is the blocked-row stock itself moved?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask (`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked row does not count as open and the seat reads zero-open while still holding the blocked row (two-gauge split, `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). An escape is defined three ways, kept separate because they are not the same event (`studies/git24-help-escape-resolution-rate-wave6-1214.md`, 2026-12-14): **land** (a LANDED event on a replacement row while the blocked row stays held), **unblock** (a READY flip on the blocked row itself), **route** (the seat is refilled with a replacement row while the blocked row still stands). "Doubles" is the brief's word and is undefined in-clone (precedent `studies/git13-blocked-seat-recovery-wave45-1214.md:31`, 2026-12-14), so the second row's kind on a doubled seat is unscanned; only set arithmetic on the flag is claimed here.

One-line answer: **wave-55 repeats wave-53 exactly on the blocked-seat sets — 2 of 14 blocked seats escape by land in the 26 s window (git21, git24 = 14.3%), exactly the blocked seats that are zero-open and not doubled (2/2 vs 0/12 on both flags), while 0 of 15 blocked rows resolve (the same 15 HELP originals still list at the probe) and 6 of the 8 lands (75.0%) fall on non-blocked seats; wave-53's prediction (a) (seat-land count non-decreasing, 2 → 2) and (c) (stock moves only on release events — stock identical, sixth consecutive read probe) hold, while prediction (b) is only half-tested because the landed pair is again {git21,git24} rather than a fresh draw from the zero-open un-doubled set — but that set is still exactly {git21,git24}, so no other seat was eligible under the rule either. DECIDED: treat a HELP-blocked seat as seat-free, refill it whenever a claimable row exists (zero-open un-doubled blocked seats first, re-read at each probe), count an escape only when the replacement row LANDS and re-read it at the follow-up probe, print routing as ROUTE and landing-on-the-seat as SEAT-LAND, never as RESOLVED — ranked rule 1 below.**

## Prior work read (named, read 2026-12-15 before writing)

1. `studies/git21-blocked-seat-recovery-wave53-1214.md` (git21, 2026-12-15, read in full this run) — the immediately preceding landing-wave read: land 2/14 {git21,git24}, 0/15 rows, zero-open == landed (8/8), doubles byte-identical to wave-50, cross-wave median 7.7% (n=15), and three follow-up predictions at `:203` tested here. Template and delta baseline extended here.
2. `studies/git19-blocked-seat-recovery-wave51d-1214.md` (git19, 2026-12-15; commit `c215392` on ref `origin/burst/t_261215011221c28558`, read via `git show` this run — not in this worktree's HEAD tree) — wave-51 landing wave (window 2026-12-15T01:02:25Z–01:03:16Z, 23 landed): escape-by-land 8/14 = 57.1% {git9,13,14,16,19,34,40,42}, 0/15 rows, wave-50's routed pair {git21,git24} did NOT land there. Adds the series-high wave wave-53 left unscanned and three first-time escapers (git9,34,42 on the wave-45+ cumulative count).
3. `studies/git21-blocked-seat-recovery-wave50-1214.md` (git21, 2026-12-15) — route-only probe: routed {git21,git24}, land 0/14 evidenced; origin of the route→land pair wave-53 confirmed and wave-55 repeats.
4. `studies/git13-blocked-seat-recovery-wave49-1214.md` (git13, 2026-12-15) — preceding landing wave on the identical list: 5/14 = 35.7% {git1,13,14,16,19}, zero-open == landed list.
5. `studies/git21-blocked-seat-recovery-wave43-1214.md` (git21, 2026-12-14) and `studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14) — this seat's earlier rounds (git21 escaped at both; git24 at wave-6), reused for repeat-escaper history.
6. `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11) — owns the status-gauge vs decisive-note split. Reused for the two-gauge reading.
7. `tests/test_help_blocked_release_1210.py` (2026-12-11) — seat-free is not row-released. Reused as the mechanism proof.
8. `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14) — owns the escape-endpoint definitions (land/unblock/route) and censoring discipline.

## Evidence availability (measured 2026-12-15, this run unless dated otherwise)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board fields (`claimed_at`, per-row HELP `at`/ground/round, per-row LANDED seconds within the window, row identity of the 8 lands, refill filing stamps beyond my own row, probe instant) are hub-side, not exported to this clone | `burst/supervisor.py:102-106` drops the event `at`; `.superleader/` gitignored/absent (measured 2026-12-15) |
| E2 | Wave-55 hub facts (tier B): 8 rows landed git 2026-12-15T02:00:49Z–02:01:15Z on git21,22,23,24,25,26,29,30 (proofs PASS); probe git claimed43 todo1 blocked15; doubles git1,2,3,9,10,13,14,16,19,27,34,40,42; zero-open git21,22,23,24,25,26,29,30; scoped landed >=1960 (8 new since 2026-12-15T01:57:06Z) | brief of row t_261215020711a8f201 (2026-12-15) |
| E3 | Blocked set (tier B): 15 HELP rows on 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 at the wave-55 probe — the identical seat list to the wave-45 (2026-12-14), wave-47, wave-49, wave-50, wave-51 and wave-53 (2026-12-15) probes | brief of row t_261215020711a8f201 (2026-12-15); `studies/git21-blocked-seat-recovery-wave53-1214.md:29,61` (2026-12-15) |
| E4 | Git clock (tier M): `git log --all --grep=wave54` and `--grep=wave55` → 0 commits; HEAD `871754b` committer 2026-12-15T01:59:00Z, 109 s before the wave-55 window start — no carrier commit for any wave-55 land is reachable on this branch, so per-seat land ordering inside the window is NIC here and none is invented | `git log --all --format`, measured this run |
| E5 | My own row t_261215020711a8f201 filed 2026-12-15T02:07:11Z (356 s after the window end, 605 s after the 2026-12-15T01:57:06Z floor base) — a wave-55 refill filing for the emptied, HELP-blocked git21 seat, filed after its seat's land, in flight at filing | row-id decode (first 12 digits as YYMMDDHHMMSS UTC, `tests/test_fill23_claim_to_land_1210.py:147`, 2026-12-10), measured this run (tier D) |
| E6 | Wave-53 reading (tier B via sibling): land 2/14 {git21,git24}, 0/15 rows resolved, doubles 13 seats (identical list to E2), zero-open == landed 8 seats, scoped >=1951, median 7.7% (n=15), predictions at :203 | `studies/git21-blocked-seat-recovery-wave53-1214.md:33,86-125,203` (2026-12-15) |
| E7 | HELP-age bands and stamped median carried from wave-45 via wave-50/wave-53: bands F/A/S/E/W; carried median stamped HELP age >=61157 s at the wave-53 window end 2026-12-15T01:31:17Z (n=11 stamped rows) | `studies/git21-blocked-seat-recovery-wave53-1214.md:55,74` (2026-12-15) |
| E8 | Wave-51 reading (tier M via other ref): land 8/14 = 57.1% {git9,13,14,16,19,34,40,42}, 0/15 rows, doubles 7 seats git1,2,3,10,21,24,27, zero-open 25 seats, scoped >=1937; the wave-51 file is NOT in HEAD `871754b`'s tree (measured 2026-12-15: `ls` → absent; commit `c215392` 2026-12-15T02:02:04Z on `origin/burst/t_261215011221c28558`) | `git show c215392:studies/git19-blocked-seat-recovery-wave51d-1214.md` (2026-12-15) |

## Method

Row sets (all dates 2026-12-15 unless stated):

- **Blocked cohort B55** (n=15 rows / 14 seats at the wave-55 probe, tier B): git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (E3). Every seat rate is stated on the 14 seats with the row-gauge figure (0/15 resolved) beside it.
- **Landing set L55** (n=8 seats, tier B): git21,22,23,24,25,26,29,30 — seats whose rows landed git in 2026-12-15T02:00:49Z–02:01:15Z, proofs PASS (E2). Row identity per land is NIC (E1/E4); seat-level landing is the tier-B reading, no per-seat ordering inside the 26 s window is claimed.
- **Zero-open set Z55** (n=8 seats, tier B): git21,22,23,24,25,26,29,30 — byte-identical to L55, as at wave-53. At this probe zero-open is again the post-land reading.
- **Doubles set D55** (n=13 seats, tier B): git1,2,3,9,10,13,14,16,19,27,34,40,42 (E2) — byte-identical to D53 (E6).
- **Escaped-by-land cohort E55** (n=2 seats): B55 ∩ L55 = {git21, git24}. Escape = a replacement row landed on the seat while the blocked row stays held (0/15 rows resolved, E3).
- **Stayed-blocked cohort SB55** (n=12 seats): git1,2,9,10,13,14,16,19,27,34,40,42 — in B55, no land evidenced in the window (censored for the land endpoint at this probe), not refuted.
- **Prior cohorts** (never pooled into B55's denominator): wave-45 {git13,14,16,24,40}, wave-47 {git19}, wave-49 {git1,13,14,16,19}, wave-51 {git9,13,14,16,19,34,40,42} (E8), wave-53 {git21,git24} (E6).

Time fields:

- `land_at` (wave level only) — window 2026-12-15T02:00:49Z–02:01:15Z, span 26 s over 8 lands (mean gap 26/7 ≈ 3.71 s between successive land stamps as bracketed, tier D; per-seat stamps NIC, E1/E4).
- `probe_at` — unstamped in the brief (NIC); counts are the tier-B reading around it. Dated brackets (tier D): floor base 2026-12-15T01:57:06Z → window start 223 s; window end → my filing 356 s; wave-53 window end 2026-12-15T01:31:17Z → wave-55 window start 1772 s; wave-53 filing 2026-12-15T01:37:25Z → wave-55 window start 1404 s.
- `filed_at` — decodable only for my own row (E5), tier D.
- Derived legs (recomputed this run with stdlib `datetime`): stock sweep 2026-12-14T08:52:39Z (wave-45 era) → wave-55 window end 61716 s (17h08m36s); wave-32 latest probe bound 2026-12-14T19:41:26Z → window end 22789 s (6h19m49s; every B55 seat was already in the wave-32 blocked set per the wave-53 chain, so HELP→land legs for git21/git24 are guaranteed lower bounds ≥22789 s). Carried median stamped HELP age (E7): >=61157 s at 2026-12-15T01:31:17Z (n=11), shifted by the recomputed 1798 s to the wave-55 window end = ≥62955 s (tier-D shift, labelled bound); at my filing ≥63311 s (shift 2154 s).

Bands (by the brief's per-seat flags, then by carried HELP-age cohort — same shape as the wave-45/47/49/50/53 siblings so cohorts are comparable):

- Band Z (zero-open at probe): B55 ∩ Z55 = {git21,git24}, n=2 — exactly E55, but post-land by construction (Z55 == L55), so membership cannot be read as a pre-land predictor (see Limits).
- Band D (doubled at probe): B55 ∩ D55 = {git1,2,9,10,13,14,16,19,27,34,40,42}, n=12; B55 \ D55 = {git21,git24}, n=2 — also exactly E55. The two flags coincide on the blocked seats, byte-identical to wave-53.
- Band F/A/S/E/W (HELP-age cohorts carried from wave-45, E7): F n=6 (git13,14,16,19,27,42), A n=3 (git2,10,24), S-only n=2 (git21,40), E n=2 (git1,9), W n=1 (git34, age NIC). The 15th blocked row (duplicate seat unscanned, E2) cannot be banded and is excluded from seat-level bands.

Censoring: a seat with no landing observed in the window is censored at the probe (its escape-by-land time is > window end, or never), never counted as zero-duration and never as a point, per `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14). A landed seat is likewise censored for the unblock/row-resolution endpoint until its blocked row itself releases. Post-probe legs are unscanned here (E4), so the wave-55 rate is a probe-instant reading.

## Results

### Table 1 — outcome by seat at the wave-55 probe (n=14 blocked seats / 15 rows; tier B flags)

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

Non-blocked landed seats in the same window (not in B55): git22,23,25,26,29,30 — 6/8 lands (75.0%) on seats with no HELP-blocked row, the same 6 as at wave-53.

Outcome counts at the probe: E-land 2/14 seats = 14.3% (row gauge: 0/15 blocked rows resolved = 0%); censored for land 12/14 = 85.7%. E-unblock (own-row READY flip) 0 observed. E-route this wave: subsumed by land on the seat gauge. Self-reading labelled: git21 is in E55 and this study is that seat's wave-55 refill (filed 02:07:11Z, E5) — the seat's inclusion rests on the brief's tier-B lists (E2/E3), not on this file.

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
| **Total B55** | **14 seats / 15 rows** | **2 seats** | **0 rows** | **land 2/14 = 14.3% seats; 0/15 = 0% rows resolved** |
| Blocked share at probe | 15 of 59 | — | — | 15/(claimed43+todo1+blocked15) = 25.4% |

Band sizes n<=6 are printed for completeness; the only stable readings are the flag splits (2/2 vs 0/12 on land, 0/14 on unblock) and the totals — identical to wave-53's Table 2 cell for cell. The duplicate 15th blocked row's seat is unscanned (E2), so the seat rate (land 2/14) is the headline and any row-level landed rate is a bound, not a point. HELP→land median lower bound (n=2 landed seats, both ≥22789 s, tier D) = ≥22789 s; carried median stamped HELP age ≥62955 s at the window end (n=11, tier-D shift, E7). Window geometry: 8 lands in 26 s (mean gap ≈3.71 s), 223 s after the 2026-12-15T01:57:06Z floor base — a batch stamp, not an organic spread; per-seat order inside the window is NIC (E4).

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
| wave-51 | 14 seats / 15 rows | 8 (git9,13,14,16,19,34,40,42) | 57.1% seats (0/15 rows) | commit `c215392` (2026-12-15, E8) |
| wave-53 | 14 seats / 15 rows | 2 (git21,24) | 14.3% seats (0/15 rows) | `studies/git21-blocked-seat-recovery-wave53-1214.md:145` (2026-12-15) |
| **wave-55** | **14 seats / 15 rows** | **2 (git21,24)** | **14.3% seats (0/15 rows)** | **this file (2026-12-15)** |

Cross-wave median escape-by-land rate = 14.3% (n=17 waves incl. wave-51's 57.1% and wave-55's 14.3%, median of the stated rates, recomputed 2026-12-15, tier D) — up from wave-53's 7.7% (n=15), moved entirely by admitting wave-51 (the 9th of 17 sorted rates is 14.3%). Wave-55 alone (n=16, without wave-51) would give 11.0%. Wave-52's blocked-seat facet has no file found in this clone (2026-12-15: only git32/35/36/37/38/39 wave-52 facets on other refs) and wave-54 has no commit anywhere in `--all` (E4) — both waves are absent from the median, not read as 0% (see Limits). Rates are never pooled across waves.

### Table 4 — wave-53 -> wave-55 deltas on the identical blocked list

| Measure | n | Value |
|---|---|---|
| Blocked stock | 15 rows / 14 seats -> 15 / 14 | identical seat lists (E3/E6) at a **sixth** consecutive read probe (waves 45, 47, 49, 50, 51, 53, 55 read here; wave-52 blocked facet and wave-54 unscanned — E4/E8); 0 entries, 0 exits across the read probes; core stock age at the wave-55 window end 61716 s (17h08m36s) from the 2026-12-14T08:52:39Z sweep |
| Probe counts | claimed11/todo33/blocked15 -> claimed43/todo1/blocked15 | total 59 -> 59 (unchanged); blocked unchanged at 15 (share 25.4% both); claimed/todo rotated to 43/1 (72.9% claimed) — a probe-shape change (no per-row read claimed) |
| Doubles list | 13 seats -> 13 seats | **byte-identical** (E2/E6): no rotation this interval; doubled blocked seats 12 -> 12, un-doubled blocked seats {git21,git24} -> {git21,git24} (wave-51's shorter 7-seat doubles list, E8, had rotated back by wave-53) |
| Zero-open list | 8 landed seats (post-land) -> 8 landed seats (post-land) | identical list and identical side of the land event (Z55 == L55 == Z53 == L53, 8/8) — the post-land meaning is now stable across two consecutive landing waves |
| Endpoint at probe | land 2/14, unblock 0/14 -> land 2/14, unblock 0/14 | wave-55 lands exactly wave-53's pair {git21,git24} (row identity of the lands NIC, E1/E4); wave-53 prediction (a) holds (count non-decreasing: 2 → 2) |
| Escape-cohort overlap | wave-53 {21,24} ∩ wave-55 {21,24} = {21,24} | **identical, not disjoint** — the first exact repeat of an escape cohort in the read series; cumulative distinct escape-by-land seats across waves 45+47+49+51+53+55 = {1,9,13,14,16,19,21,24,34,40,42} = 11/14 = 78.6% (wave-51 adds git9,34,42, E8); both wave-55 escapers are repeat escapers (git21 at waves 6/43/53, git24 at waves 6/45/53) — no first-ever escaper this wave |
| Scoped landed | >=1951 -> >=1960 | floor +9 between the wave-53 and wave-55 tier-B readings; the brief accounts 8 of them since 2026-12-15T01:57:06Z (the wave-55 window, E2); the remaining interval (wave-53 probe -> 01:57:06Z, incl. any wave-52/54 lands) is unscanned here — floors are minima, not counts (see Limits) |
| Window geometry | 18 s span, mean gap ≈2.57 s -> 26 s span, mean gap ≈3.71 s | same batch-stamp shape (8 lands); floor-base→window-start lag 516 s -> 223 s |

### Deciding numbers (all recomputed 2026-12-15)

- **Seat land 2/14 = 14.3%; row resolution 0/15 = 0%.** Identical to wave-53 (E6). The same probe that lands replacement rows on two blocked seats still lists all 15 blocked HELP originals (E3). Counting the seat lands as blocked-row resolutions would overstate escapes by 14.3 points against 0/15 rows — the exact two-gauge split the tree already owns (`tests/test_help_blocked_release_1210.py`, 2026-12-11; `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11).
- **Both probe flags coincide with landing on B55 — 2/2 vs 0/12, twice** (zero-open and un-doubled; landed/zero-open/un-doubled blocked seats are the same 2-seat set). At wave-55, as at wave-53, zero-open is post-land by construction (Z55 == L55, 8/8, E2) and this wave's fill8 allocation was built from the landed/emptied seats — so the zero-open half is definitional, not a pre-land predictor. The un-doubled half is again the same 2-seat set (D55 == D53 byte-identical), so the flag split carries no new rotation information this interval (Table 4).
- **Wave-53's follow-up predictions: (a) holds, (b) half-tested, (c) holds.** (a) Seat-land count non-decreasing wave-53 → wave-55: 2 → 2 (`studies/git21-blocked-seat-recovery-wave53-1214.md:203`, 2026-12-15). (c) Blocked stock changes only on release events: identical 15/14 lists, 0 exits, core held 61716 s. (b) Next cohort drawn from that probe's zero-open un-doubled blocked seats, "not necessarily {git21,git24}": the cohort is again {git21,git24} — but those are still the only zero-open un-doubled blocked seats (the set never rotated, D55 == D53), so the rule's predicate pointed at the same pair; the prediction is neither confirmed as rotation nor falsified.
- **The stock did not move — sixth consecutive read probe.** Identical 15-row/14-seat lists at waves 45, 47, 49, 50, 51, 53 and 55 (wave-52 blocked facet and wave-54 unscanned, E4/E8); 0 exits across the read probes. Eleven distinct seats have escaped-by-land cumulatively across waves 45+47+49+51+53+55 (11/14 = 78.6%); zero rows have left. Routing and seat lands move work, never the block.
- **Landing repeated the previous cohort exactly — first exact repeat in the series.** Wave-53 and wave-55 both land {git21,git24} on blocked seats and the same 6 non-blocked seats; wave-51 (E8) had landed the disjoint-ish {git9,13,14,16,19,34,40,42} at 57.1%. With the flags frozen since wave-53, the eligible set never changed, so the repeat is what rule 1 predicts under a frozen predicate — it is not evidence the predicate rotates.
- **Age does not gate landing this wave.** Landed seats span the A (git24) and S-only (git21) bands — the same two bands as at waves 50/53 — while the fresh F band lands 0/6 again; all bands carry HELP→land censoring bounds ≥22789 s. With n=2 landed seats, no band rate (A 1/3, S 1/2) ranks bands; the flag set, not the band, is the landing predicate at this probe.
- **Median escape-by-land moved only by admitting wave-51 — 7.7% (n=15) → 14.3% (n=17).** Adding wave-51's series-high 57.1% (E8) and wave-55's 14.3% to the stated rates (tier D recompute over Table 3, 2026-12-15) puts the 9th of 17 sorted rates at 14.3%. Wave-55's own 14.3% equals the new median; neither reading is an outlier.

## Findings

F1. **Wave-55 prints seat lands, not row recovery.** 2/14 blocked seats land a replacement row (14.3%), 0/15 blocked rows resolve, 0/14 unblock at the probe — cell-for-cell wave-53's reading. The reading is censored on the row endpoint: the landed seats' blocked rows still stand (E3).

F2. **Land is the only endpoint observed in wave-55.** No own-row READY flip (unblock) is evidenced for any B55 seat, and no route-only state remains observable for an escaped seat (its row landed). Pooling seat-land with row-resolution would be the whole headline (2 seat-lands, 0 row exits).

F3. **Landing while blocked is the two-gauge reading, sixth read probe running.** The probe names both landed seats blocked after their lands; the note gauge holds 0/15 exits; stock identical across waves 45, 47, 49, 50, 51, 53 and 55. Seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11); flow conservation — the stock changes only on release events on the blocked rows themselves, which this clone cannot read (E1).

F4. **Both probe flags perfectly match the landing cohort — for a definitional reason on the zero-open half, second landing wave running.** Wave-55: 2/2 vs 0/12 land against a zero-open list that *is* the landed list (8/8), and an un-doubled set byte-identical to wave-53's. The wave-53→wave-55 outcome change is zero on every blocked-seat measure — the flags explain nothing new this interval; the follow-up re-read (F5) is the evidence.

F5. **Wave-53's follow-up predictions mostly hold, and the cohort repeats exactly.** Prediction (a) non-decreasing seat-land count: 2 → 2. Prediction (c) stock moves only on release events: stock unchanged. Prediction (b) fresh draw from the zero-open un-doubled set: not tested as rotation, because the eligible set {git21,git24} never rotated (D55 == D53) — the repeat is the rule operating on a frozen predicate, seat-level only (row identity NIC, E1/E4).

F6. **"Zero-open" is now stably post-land across two landing waves.** Waves 53 and 55 both read zero-open == landed list (8/8, identical lists). A leader quoting "zero-open blocked seats escaped 2/2" at either wave mixes a post-land observation with a pre-land routing rule — the wave-49→wave-50 trap (wave-50 F6, 2026-12-15), now repeated twice in the post-land direction. The pre-land reading of the flag remains wave-51's (25-seat emptied list, E8), where escape-by-land was 8/8 against it.

F7. **The wave-55 measurement ceiling is per-row stamps, wave-52's blocked facet, and wave-54.** With 0 wave55 commits on this branch (E4: HEAD `871754b`, 2026-12-15T01:59:00Z, before the window) and no wave-54 commit anywhere in `--all`, per-seat ordering inside the 26 s window, filed→land legs per row, and the >=1951→>=1960 interval lands are all NIC. Any follow-up read of this cohort needs hub stamps or the pushed carrier commits, re-read at a named later instant.

## Ranked recipe: HELP-blocked seat recovery on a landing probe (scored; winner named)

Weights (same as the wave-6/12/15/16/22/24/29/43/45/47/49/50/53 siblings on this slug): seat utilisation 0.35, gauge correctness 0.25, measurability 0.20, cost/safety 0.20. Scores 1-5.

| Rank | Rule | Util. | Gauge | Meas. | Cost | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Treat HELP-blocked as seat-free: refill it whenever a claimable row exists, zero-open un-doubled blocked seats first (the current probe's flags, not last wave's escapees); count an escape only when the replacement row LANDS, re-read at the follow-up probe rather than the route instant; print routing as ROUTE and a seat's replacement land as SEAT-LAND, never as RESOLVED; keep the blocked row held on its own notes (two gauges side by side).** Deciding numbers: wave-55 lands 2/14 = 14.3% of blocked seats with 0/15 rows resolved (series land median 14.3%, n=17 waves incl. wave-51's 57.1%); the landed pair is exactly wave-53's pair and exactly the zero-open un-doubled blocked seats (2/2 vs 0/12, definitional on the zero-open half — F4 — so the predicate must be re-read, not extrapolated); wave-53's predictions (a) and (c) hold at wave-55 (F5); blocked list identical at a sixth read probe (0 exits, core 61716 s); 6/8 window lands fell on non-blocked seats, so the blocked-seat escape is the small subset the follow-up re-read exists to isolate. | 5 | 5 | 4 | 4 | **4.60** |
| 2 | **Measure-only: per blocked seat print HELP origin band, probe at, replacement-row filed/land at, zero-open and double flags, and blocked status at each instant (probe, follow-up); file nothing extra.** Correct clocks and endpoint labels, but by itself it leaves the seat idle. Adopted as rule 1's instrumentation, never instead of it. | 3 | 5 | 5 | 3 | **3.90** |
| 3 (REJECTED) | **Count the seat's route filing (or its replacement row's land) as the blocked row's resolution (or as an escape of the row).** Deciding numbers against: would report 2/14 = 14.3% resolved against 0/15 blocked rows landed or released — a 14.3-point overstatement; the probe still lists all 15 blocked HELP originals after the lands; wave-51's 8/14 would overstate by 57.1 points on the same error. | 5 | 1 | 4 | 2 | **3.20** |
| 4 (REJECTED) | **Wait for the HELP answer before giving the seat other work.** Deciding numbers against: contradicts H01 (`burst/KIT_PREAMBLE.txt:19`, 2026-12-15); both wave-55 escapes landed replacement rows while blocked, and wave-50's routings filed theirs without waiting; the 12 un-landed seats stayed censored at the probe. | 1 | 3 | 2 | 5 | **2.50** |
| 5 (REJECTED) | **Auto-release or reassign the blocked row when its seat lands a replacement row.** Deciding numbers against: seat-free ≠ row-released (2026-12-11); flow conservation — the stock was identical (15 rows/14 seats) across waves 45, 47, 49, 50, 51, 53 and 55 while 11 distinct seats escaped-by-land; the gate never reads a HELP block (`superleader/ready_note.py:84-104` recognises READY/LANDED/SEEN/FIX, no HELP kind — via `studies/git21-blocked-seat-recovery-wave50-1214.md:194`, 2026-12-15), so a seat land cannot clear it. | 4 | 1 | 2 | 2 | **2.45** |

Arithmetic (weights 0.35/0.25/0.20/0.20): rule 1 = 1.75+1.25+0.80+0.80 = 4.60. Rule 2 = 1.05+1.25+1.00+0.60 = 3.90. Rule 3 = 1.75+0.25+0.80+0.40 = 3.20. Rule 4 = 0.35+0.75+0.40+1.00 = 2.50. Rule 5 = 1.40+0.25+0.40+0.40 = 2.45.

Winner: rule 1 — the only option that both uses the seat (utilisation 5: the wave-53 landed pair are exactly the wave-55 landed blocked seats, F5, and the refill predicate must be re-read each probe because the eligible set is frozen only until a doubles rotation — wave-51's 7-seat doubles list, E8, proves rotation happens) and keeps the gauges separate (gauge 5: the filing prints as ROUTE, the seat land as SEAT-LAND, the blocked row stays held until its own release event). Measurability stays 4 (wave-53 scored 4): wave-55 evidences the land leg at seat level (E2) — but only at seat level: per-seat stamps inside the 26 s window and row identity remain NIC (E1/E4), so the follow-up re-read stays mandatory, not optional. Rule 2's clocks are adopted as rule 1's instrumentation.

Measurable check for the winner (follow-up probe): for every HELP-blocked seat print HELP `at` (or band label), probe `at`, replacement-row filed `at` and land `at` (or worktree-created proxy, labelled), zero-open flag, double flag, and the blocked row's status at each instant; re-read the escape count at the follow-up probe, not at the route filing or the seat land. Rule 1 predicts: (a) the seat-land escape count is non-decreasing between the wave-55 probe and the follow-up; (b) if the doubles list rotates, the next landed/routed cohort follows the new zero-open un-doubled set rather than repeating {git21,git24} — wave-51 is the rotation precedent (doubles 13 → 7 seats, escape cohort 8/14, E8); (c) the blocked-row stock changes only on release events on the blocked rows themselves. Falsifiers: (a) a blocked seat leaves the list with no release event on its own row — a phantom resolution (kit S01), not a rule win; (b) a blocked row lands with no DECIDED or repair note between HELP and LANDED — the mechanism claim is wrong; (c) at the follow-up probe the seat-land reading falls when the eligible set is unchanged — the land endpoint was misread.

## Limits / unscanned scope (stated honestly)

- Board fields (`claimed_at`, per-row HELP `at`/ground/round, per-row LANDED seconds within the window, row identity of the 8 lands, refill filing stamps beyond my own row, the probe instant, and every blocked-row status after the probe) are hub-side and unscanned (E1): "landed on the seat" rests on the brief's tier-B window list (E2) plus set arithmetic, not on a board stamp or carrier commit read in this clone.
- **No wave-55 carrier commit is reachable on this branch** (E4: 0 wave55 hits in `--all`; HEAD `871754b` committer 2026-12-15T01:59:00Z, 109 s before the window start). Per-seat ordering inside the 26 s window, per-row filed→land legs, and whether git21/git24's landed rows are their wave-53/55 refill rows are therefore NIC; all confirmations are seat-level only.
- **Wave-54 is unscanned (absent everywhere) and wave-52's blocked-seat facet is unscanned.** `git log --all --grep=wave54` → 0 commits (measured 2026-12-15, E4); wave-52 facets found on other refs cover verdict/fix topics only, no blocked-seat file (E8 scope). The "sixth consecutive read probe" claim covers waves 45, 47, 49, 50, 51, 53 and 55 as read in this series' files — hub probes between wave-53 and wave-55 may have read the same or a different blocked list. For the same reason waves 52/54 are absent from Table 3's median, never read as 0%, and the scoped-floor interval between the wave-53 reading (>=1951) and 2026-12-15T01:57:06Z is unscanned: the >=1960 floor (E2) is a tier-B minimum at the wave-55 probe, not a count, and no finding rests on the +9 delta beyond "8 new since 01:57:06Z per the brief".
- **Wave-51 is read from another ref, not from HEAD.** Commit `c215392` (2026-12-15T02:02:04Z) on `origin/burst/t_261215011221c28558` (E8); its file is absent from HEAD `871754b`'s tree. The median recompute (n=17) and the cumulative distinct count (11/14) depend on that single other-ref read; without it the median is 11.0% (n=16) and the cumulative count is 8/14. Both readings are stated (Method/Table 3); no other finding rests on wave-51.
- The probe instant is unstamped in the brief: the 356 s window-end → my-filing interval (E5) is a filing lag, not the probe time, and no hub→probe lag is claimed for wave-55.
- 15 rows on 14 seats forces exactly one doubly-blocked seat by arithmetic, but no in-clone source names it (same bound as waves 43/45/47/49/50/53); if the brief's doubles list is exhaustive for two-row seats, the candidates are bounded to the 12 blocked ∩ doubled seats. Escape rates are therefore stated per seat; the row-gauge figure claimed is 0/15 resolved.
- "Doubles" semantics are unscanned (brief-tier word, undefined in-clone, 2026-12-14 precedent in Prior work): whether a doubled seat's second row is todo, claimed, landed or blocked is not read here; only set bounds on the flag are claimed. The perfect flag coincidence (F4) is weaker evidence than wave-49's because at wave-55 zero-open == landed by construction and the fill8 allocation was built from the landed seats — the zero-open↔land match is partly definitional, and neither flag is credited causally; the mechanism (refill loop eligibility) is hub-side (E1).
- Cross-wave comparison (waves 6-53) is cited from sibling studies with their own denominators and probe shapes, not re-measured here; rates are never pooled across waves, landing-wave and refill-wave endpoints are never pooled (Table 3/4), and wave-32's blocked set (includes git41) differs from B55's 14 seats. Only the median over the cited land rates is recomputed (tier D, 2026-12-15).
- The 12 un-landed seats may escape by unblock, route or land after the probe; their status is "not landed at this probe", not "not escaped". The 2 landed seats' blocked rows may yet release; their status is "seat landed, row censored", not "resolved".
- Sibling fill8 studies on this same wave-55 window (git22,23,24,25,26,29,30, allocation in this row's brief) are absent from this checkout at write time; nothing of theirs is duplicated or anticipated, and if their landed files read the same tier-B sets differently, the discrepancy belongs to the follow-up probe, not to silent edit of either file.
- Only the seats named in the brief are in scope; other seats' blocked→escape legs and non-study (engine/bot) rows are unscanned; the cadence that produced the 26 s batch window is supervisor-side.
- This study is "study only" per the brief: it changes no other file, edits no blocked row, and owns no engine/bot behaviour. Its own seat's recovery (git21 in E55, this row as its wave-55 refill) is reported as a labelled tier-B/D reading (E5, Table 1 note), never scored as proof of the rule.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row t_261215020711a8f201 (fill8 cycle475, allocation git21 blocked-seat-recovery-wave55): 8 rows landed git 2026-12-15T02:00:49Z–02:01:15Z on git21,22,23,24,25,26,29,30 (proofs PASS); probe git claimed43 todo1 blocked15; doubles git1,2,3,9,10,13,14,16,19,27,34,40,42; zero-open git21,22,23,24,25,26,29,30; blocked15/14 HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1960 (8 new since 2026-12-15T01:57:06Z) | 2026-12-15 | tool (row brief) | Probe readings, blocked set, both flags, landed set, scoped base |
| S2 | `studies/git21-blocked-seat-recovery-wave53-1214.md` (git21, 2026-12-15): land 2/14 {git21,git24}, 0/15 rows resolved, doubles 13 (identical list), zero-open == landed 8 seats, scoped >=1951, median 7.7% (n=15), predictions at :203, HELP bands/median-age carry at :55,74 | 2026-12-15 | tool | Preceding probe, delta baseline, predictions under test, template |
| S3 | commit `c215392` `studies/git19-blocked-seat-recovery-wave51d-1214.md` (git19, 2026-12-15, other ref): escape-by-land 8/14 (git9,13,14,16,19,34,40,42), identical blocked15/14 list, doubles 7 seats, zero-open 25 seats, scoped >=1937 | 2026-12-15 | tool (git measurement) | Wave-51 series-high wave, rotation precedent, cumulative count |
| S4 | `studies/git13-blocked-seat-recovery-wave49-1214.md` (git13, 2026-12-15): escape-by-land 5/14 (git1,13,14,16,19), identical blocked15/14 list, zero-open == landed list | 2026-12-15 | tool | Preceding landing-wave shape |
| S5 | `studies/git21-blocked-seat-recovery-wave50-1214.md` (git21, 2026-12-15): route 2/14 {git21,24}, land 0/14 evidenced, 0/15 rows resolved | 2026-12-15 | tool | Route origin of the repeated pair |
| S6 | `studies/git21-blocked-seat-recovery-wave43-1214.md` (git21, 2026-12-14): escape-by-land 3/14 incl. git21 (S-only), zero-open 3/3 vs 0/11; `studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14): wave-6 3/12 escaped (git2,21,24) | 2026-12-14 | tool | This seat's prior rounds, repeat-escaper history |
| S7 | `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14): escape endpoints land/unblock/route; censoring discipline | 2026-12-14 | tool | Endpoint definitions, censoring |
| S8 | `tests/test_help_blocked_release_1210.py` (2026-12-11) and `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11): seat-free ≠ row-released; status gauge vs decisive-note gauge | 2026-12-11 | tool | Two-gauge split, flow conservation |
| S9 | `burst/supervisor.py:102-106` (read 2026-12-15): `notes_of` drops the event `at` | 2026-12-15 | tool | NIC proof |
| S10 | `git log --all --format` measured this run: 0 hits for `--grep=wave54` and `--grep=wave55`; HEAD `871754b` committer 2026-12-15T01:59:00Z; no `*wave54*`/`*wave55*` study file in `studies/`; wave-52 facets on other refs are verdict/fix only | 2026-12-15 | tool (git measurement) | Tier-M absence proof, freeze clock, waves 52/54 unscanned |
| S11 | Row-id decode of t_261215020711a8f201 computed this run: filed 2026-12-15T02:07:11Z (356 s after the window end); method `tests/test_fill23_claim_to_land_1210.py:147` (2026-12-10) | 2026-12-15 | tool (row-id decode) | My filing stamp, refill labelling |
| S12 | `burst/KIT_PREAMBLE.txt:19` (H01, read 2026-12-15) and `docs/MASTER_GOAL.md:3-5` (goal quote, read 2026-12-15); `tools/study_freshness_check.py` dating rules (60-day tool / 2-year method windows, read 2026-12-15) | 2026-12-15 | tool | The rule this study times; the board's own goal; freshness classes |

Dated tally: S1-S12 = 12 dated sources, 2026-12-10 to 2026-12-15, all inside the 60-day tool threshold at reference date 2026-12-15.

Foundational methods (not counted in the dated tally; proven math, any age): flow conservation (a stock changes only by entries minus exits); set arithmetic (blocked ∩ landed/zero-open/doubles sets); median of a stated n; elapsed-time arithmetic against stated bounds; 2/14 = 14.3%, 12/14 = 85.7%, 11/14 = 78.6%, 6/8 = 75.0%, 0/15 = 0%, 15/59 = 25.4%, 43/59 = 72.9%, 1/3 = 33.3%, 1/2 = 50.0%, intervals 26 / 223 / 356 / 605 / 1404 / 1772 / 1798 / 2154 / 22789 / 61716 s, mean window gap 26/7 ≈ 3.71 s, age lower bounds 6h19m49s and 17h08m36s, carried median-age shift 61157 + 1798 = 62955 s.

## CHECK (this run, 2026-12-15)

`test -f studies/git21-blocked-seat-recovery-wave55-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-blocked-seat-recovery-wave55-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git21-blocked-seat-recovery-wave55-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this study file added by this row. The pre-existing harness `opencode.json` modification (present on entry, 2026-12-15, measured before my first edit) is not row work, is reported here, is never staged, and is left for the supervisor — same precedent as the wave-49/wave-50/wave-53 siblings.

## FILES

studies/git21-blocked-seat-recovery-wave55-1214.md (new, this file only)

Base HEAD at write time: `871754b` (committer 2026-12-15T01:59:00Z). Branch: this row's burst branch.
