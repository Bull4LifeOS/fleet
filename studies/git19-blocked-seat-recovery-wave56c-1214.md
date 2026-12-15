# SL-GOAL study: git19 blocked-seat recovery wave-56c — HELP escape outcomes on the wave-56 landing probe (fill24 cycle477)

Slug: `git19-blocked-seat-recovery-wave56c-1214` · Seat: git19 · Row: t_261215022758605fce (SL-GOAL fill24, cycle477)

Study date: 2026-12-15. Censor clocks: wave-56 landing window 2026-12-15T02:17:27Z–02:18:24Z and probe counts (tier B, brief; exact probe instant unscanned in this clone); my row filed 2026-12-15T02:27:58Z (tier D, row-id decode; 574 s after the window end); branch HEAD `59f18ce` committer 2026-12-15T02:39:30Z (tier M, measured this run, 1266 s after the window end); scoped landed >=1983 (tier B, brief; 23 new since 2026-12-15T02:17:25Z).

FILES: studies/git19-blocked-seat-recovery-wave56c-1214.md (new, only changed file)

## STUDY note (FIRST-GO, written before the first body line of this file)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this checkout (measured 2026-12-15: `tools/` holds only `study_freshness_check.py`), so per the in-tree precedent (`studies/git21-blocked-seat-recovery-wave55-1214.md:11`, 2026-12-15) the note ships inside the deliverable and no door pass is claimed. DECIDED: no separate gates file — the brief allows only this one new study file, so the gates live in DONE-10/10 below and the CHECK section; an extra file would itself fail DONE WHEN 3.

- **ASKS**: one dated-source study answering the git19 fill24-cycle477 allocation: blocked-seat recovery outcomes wave-56 third cohort (HELP escape; study only) — for the 14 HELP-blocked seats (15 blocked rows) at the wave-56 probe, which escaped (landed a replacement row / unblocked / were routed a refill) and which stayed blocked, how that splits by the probe's zero-open and doubles flags, and the ranked rule with deciding numbers. Deliverable: this one new study file; no code, no engine/bot edits, no other study touched, no edit to any blocked row.
- **BEST**: reuse-after-audit, gap only. The mechanism is owned: H01 (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-15) frees a blocked seat; the two-gauge split by `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11); seat-free is not row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11); escape endpoints (land/unblock/route) and censoring by `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14); this seat's own prior rounds by `studies/git19-blocked-seat-recovery-wave51d-1214.md` (2026-12-15) and the immediately preceding landing-wave read `studies/git21-blocked-seat-recovery-wave55-1214.md` (2026-12-15, identical blocked list: land 2/14 {git21,git24}, 0/15 rows, with three follow-up predictions tested here). Gap owned here: nobody has read the wave-56 landing window as a blocked-seat recovery outcome — the 23 lands at 2026-12-15T02:17:27Z–02:18:24Z (brief, 2026-12-15) joined against the blocked∩zero-open and blocked∩doubles sets, the wave-55→wave-56 doubles rotation, and wave-55's follow-up predictions are unmeasured. Sibling fill24 rows on this same window (git9 wave56, git13 wave56b and the other wave-56 allocations in this row's brief, 2026-12-15) own their own files and angles; this file is git19's third-cohort seat-level read and duplicates none of them.
- **DATA**: Tier B = this row's brief (23 rows landed git 2026-12-15T02:17:27Z–02:18:24Z on seats git2,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50, proofs PASS, plus git1 routing-out; probe git claimed27 todo0 blocked15; doubles git2,3,10,14,16,21,24,27; zero-open git1,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50; blocked15 rows / 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals — cite, do not edit; scoped landed >=1983, 23 new since 2026-12-15T02:17:25Z). Tier M = in-clone commits measured 2026-12-15 (`git log --all --grep=wave56` → 0 hits; HEAD `59f18ce` committer 2026-12-15T02:39:30Z). Tier D = set intersections and `datetime`/`statistics` arithmetic recomputed 2026-12-15. Hub `claimed_at`, per-row HELP `at`/ground/round, per-row LANDED seconds and row identity of the 23 lands, refill filing stamps beyond my own row, and the probe instant are not in this clone (`burst/supervisor.py:102-106` drops the event `at`; `.superleader/` board DB gitignored/absent) — labelled unscanned (NIC), never interpolated.
- **PLAN**: (1) stand-down (slug free, verified 2026-12-15: no `*wave56*` file in `studies/`); (2) freeze the wave-56 sets from the brief (tier B) and audit the git clock (tier M); (3) join blocked ∩ landed, blocked ∩ zero-open and blocked ∩ doubles; (4) band land rates by flag and by carried HELP-age cohort; (5) cross-wave table extended through wave-56 with recomputed median, land/route endpoints kept apart, and wave-55's follow-up predictions tested seat-level; (6) ranked recipe with deciding numbers and a named winner; (7) limits/unscanned scope; (8) checker sub-agent runs the brief CHECK + freshness + full suite.
- **DONE-10/10**: file exists and is non-empty; question, method (row sets + time fields + bands), results table (n + medians/rates), ranked recipe with deciding numbers and a named winner, limits/unscanned scope all present; >=5 dated citations; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py` exits 0; `git status` shows only this file added by this row (pre-existing harness `opencode.json` modification excepted, never staged — see CHECK); full suite green.

Stand-down: `studies/git19-blocked-seat-recovery-wave56c-1214.md` did not exist before this round (verified 2026-12-15; no `*wave56*` file in this worktree). No earlier study owns this slug. Suffix `c` denotes the third parallel cohort on the wave-56 event (git9 wave56 first, git13 wave56b second, this file third), per the wave-51/51b/51c/51d precedent (`studies/git19-blocked-seat-recovery-wave51d-1214.md:19`, 2026-12-15) — not a later wave.

## The board's own goal (quoted, not rewritten by this file)

> "**Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure." — `docs/MASTER_GOAL.md:3-5`, read 2026-12-15.

This study serves that goal through the leader's blocked-seat rule: a seat whose row is HELP-blocked must not idle (H01), and a leader must never read a seat's refill landing as the blocked row's resolution.

## Question

At the wave-56 probe (tier B, 2026-12-15), 15 rows sit HELP-blocked on 14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42 — the identical list read at waves 45, 47, 49, 50, 51, 53 and 55), claimed27/todo0/blocked15, and 23 seats read zero-open (git1,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50) — the 23 seats whose rows landed git in the window 2026-12-15T02:17:27Z–02:18:24Z (proofs PASS) with git2 swapped for git1, which is listed routing-out, with scoped landed >=1983 (23 new since 2026-12-15T02:17:25Z). Like wave-55, this probe names a landing window and a landed seat list, so escape-by-land is observable at seat level (tier B). **For a seat that is HELP-blocked, what is its wave-56 recovery outcome — did it escape (land a replacement row, unblock, or stay routed-only) or stay blocked — and what rule should a leader run first?** Sub-questions: (a) of the 14 blocked seats, how many land a replacement row in the wave-56 window (escape-by-land) vs stay censored, and does the landed cohort include any first-ever escaper in the wave-45+ window? (b) does the landed cohort split by the probe's zero-open list and doubles list, and is that split now still perfect or rotated? (c) did wave-55's follow-up predictions hold at this probe, and is the blocked-row stock itself moved?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask (`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked row does not count as open and the seat reads zero-open while still holding the blocked row (two-gauge split, `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). An escape is defined three ways, kept separate because they are not the same event (`studies/git24-help-escape-resolution-rate-wave6-1214.md`, 2026-12-14): **land** (a LANDED event on a replacement row while the blocked row stays held), **unblock** (a READY flip on the blocked row itself), **route** (the seat is refilled with a replacement row while the blocked row still stands). "Doubles" is the brief's word and is undefined in-clone (precedent `studies/git13-blocked-seat-recovery-wave45-1214.md:31`, 2026-12-14), so the second row's kind on a doubled seat is unscanned; only set arithmetic on the flag is claimed here.

One-line answer: **wave-56 rotates away from wave-55's frozen pair — 7 of 14 blocked seats escape by land in the 57 s window (git2,9,13,19,34,40,42 = 50.0%), 0 of 15 blocked rows resolve (the same 15 HELP originals still list at the probe), and 16 of the 23 lands (69.6%) fall on non-blocked seats; the flags no longer perfectly coincide with landing — zero-open / un-doubled blocked seats land 6/7 (85.7%; git1 is zero-open un-doubled but routing-out, not landed) against 1/7 (14.3%) for not-zero-open / doubled blocked seats (git2 lands despite both flags) — so wave-55's prediction (b) direction holds (the new cohort follows the new flags, not the repeated {git21,git24}, both now doubled and censored) but its strict perfect-split form is falsified by git2 and git1, while predictions (a) (seat-land count non-decreasing, 2 → 7) and (c) (stock moves only on release events — stock identical again) hold. DECIDED: treat a HELP-blocked seat as seat-free, refill it whenever a claimable row exists (zero-open un-doubled blocked seats first, re-read at each probe), count an escape only when the replacement row LANDS and re-read it at the follow-up probe, print routing as ROUTE and landing-on-the-seat as SEAT-LAND, never as RESOLVED — ranked rule 1 below.**

## Prior work read (named, read 2026-12-15 before writing)

1. `studies/git21-blocked-seat-recovery-wave55-1214.md` (git21, 2026-12-15, read in full this run) — the immediately preceding landing-wave read on the identical blocked list: land 2/14 {git21,git24}, 0/15 rows, zero-open == landed (8/8), doubles byte-identical to wave-53, cross-wave median 14.3% (n=17), and three follow-up predictions at `:208` tested here. Template and delta baseline extended here.
2. `studies/git19-blocked-seat-recovery-wave51d-1214.md` (git19, 2026-12-15, read in full this run) — this seat's own prior cohort (fourth cohort, landing wave, window 2026-12-15T01:02:25Z–01:03:16Z, 23 landed): escape-by-land 8/14 = 57.1% {git9,13,14,16,19,34,40,42}, 0/15 rows, doubles 7 seats, zero-open 25 seats. Wave-56's doubles list (8 seats) and landed-blocked cohort closely resemble wave-51's, not wave-55's frozen 13-seat doubles.
3. `studies/git21-blocked-seat-recovery-wave50-1214.md` (git21, 2026-12-15) — route-only probe: routed {git21,git24}, land 0/14 evidenced.
4. `studies/git13-blocked-seat-recovery-wave49-1214.md` (git13, 2026-12-15) — preceding landing wave on the identical list: 5/14 = 35.7% {git1,13,14,16,19}, zero-open == landed list.
5. `studies/git21-blocked-seat-recovery-wave43-1214.md` (git21, 2026-12-14) and `studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14) — earlier rounds (git21 escaped at both, git24 at wave-6, git2 at wave-6), reused for repeat-escaper history.
6. `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11) — owns the status-gauge vs decisive-note split. Reused for the two-gauge reading.
7. `tests/test_help_blocked_release_1210.py` (2026-12-11) — seat-free is not row-released. Reused as the mechanism proof.
8. `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14) — owns the escape-endpoint definitions (land/unblock/route) and censoring discipline.

## Evidence availability (measured 2026-12-15, this run unless dated otherwise)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board fields (`claimed_at`, per-row HELP `at`/ground/round, per-row LANDED seconds within the window, row identity of the 23 lands, refill filing stamps beyond my own row, probe instant) are hub-side, not exported to this clone | `burst/supervisor.py:102-106` drops the event `at`; `.superleader/` gitignored/absent (measured 2026-12-15) |
| E2 | Wave-56 hub facts (tier B): 23 rows landed git 2026-12-15T02:17:27Z–02:18:24Z on git2,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50 (proofs PASS) plus git1 routing-out; probe git claimed27 todo0 blocked15; doubles git2,3,10,14,16,21,24,27; zero-open git1,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50; scoped landed >=1983 (23 new since 2026-12-15T02:17:25Z) | brief of row t_261215022758605fce (2026-12-15) |
| E3 | Blocked set (tier B): 15 HELP rows on 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 at the wave-56 probe — the identical seat list to the wave-45 (2026-12-14), wave-47, wave-49, wave-50, wave-51, wave-53 and wave-55 (2026-12-15) probes | brief of row t_261215022758605fce (2026-12-15); `studies/git21-blocked-seat-recovery-wave55-1214.md:29,63` (2026-12-15) |
| E4 | Git clock (tier M): `git log --all --grep=wave56` → 0 commits; HEAD `59f18ce` committer 2026-12-15T02:39:30Z, 1266 s after the wave-56 window end — no carrier commit for any wave-56 land is reachable on this branch, so per-seat land ordering inside the window is NIC here and none is invented | `git log --all --format`, measured this run |
| E5 | My own row t_261215022758605fce filed 2026-12-15T02:27:58Z (574 s after the window end, 572 s after the window start) — a wave-56 refill filing for the emptied, HELP-blocked git19 seat, filed after its seat's land, in flight at filing | row-id decode (first 12 digits as YYMMDDHHMMSS UTC, `tests/test_fill23_claim_to_land_1210.py:147`, 2026-12-10), measured this run (tier D) |
| E6 | Wave-55 reading (tier B via sibling): land 2/14 {git21,git24}, 0/15 rows resolved, doubles 13 seats (list in Table 4), zero-open == landed 8 seats, scoped >=1960, median 14.3% (n=17), predictions at :208 | `studies/git21-blocked-seat-recovery-wave55-1214.md:33,86-125,208` (2026-12-15) |
| E7 | HELP-age bands and stamped median carried from wave-45 via wave-53/wave-55: bands F/A/S/E/W; carried median stamped HELP age >=61157 s at the wave-53 window end 2026-12-15T01:31:17Z (n=11 stamped rows) | `studies/git21-blocked-seat-recovery-wave55-1214.md:56,76` (2026-12-15) |
| E8 | Wave-51 reading (tier B/M via sibling): land 8/14 = 57.1% {git9,13,14,16,19,34,40,42}, 0/15 rows, doubles 7 seats git1,2,3,10,21,24,27, zero-open 25 seats (landed 23 + git11,28 routing-out), scoped >=1937 | `studies/git19-blocked-seat-recovery-wave51d-1214.md:33,62-68` (2026-12-15) |

## Method

Row sets (all dates 2026-12-15 unless stated):

- **Blocked cohort B56** (n=15 rows / 14 seats at the wave-56 probe, tier B): git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (E3). Every seat rate is stated on the 14 seats with the row-gauge figure (0/15 resolved) beside it.
- **Landing set L56** (n=23 seats, tier B): git2,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50 — seats whose rows landed git in 2026-12-15T02:17:27Z–02:18:24Z, proofs PASS (E2). Row identity per land is NIC (E1/E4); seat-level landing is the tier-B reading, no per-seat ordering inside the 57 s window is claimed.
- **Zero-open set Z56** (n=23 seats, tier B): git1,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50 — L56 with git2 replaced by git1 (routing-out, E2). Unlike waves 53/55, Z56 != L56 this wave (symmetric difference {git1,git2}); the swap is stated, its mechanism is NIC (E1).
- **Doubles set D56** (n=8 seats, tier B): git2,3,10,14,16,21,24,27 (E2) — rotated from D55's 13 seats (Table 4).
- **Escaped-by-land cohort E56** (n=7 seats): B56 ∩ L56 = {git2, git9, git13, git19, git34, git40, git42}. Escape = a replacement row landed on the seat while the blocked row stays held (0/15 rows resolved, E3). git1 is routed (routing-out, E2) but not landed, so it is not in E56.
- **Stayed-blocked cohort SB56** (n=7 seats): git1,10,14,16,21,24,27 — in B56, no land evidenced in the window (censored for the land endpoint at this probe), not refuted. git1 within SB56 is additionally routed-out (E2).
- **Prior cohorts** (never pooled into B56's denominator): wave-45 {git13,14,16,24,40}, wave-47 {git19}, wave-49 {git1,13,14,16,19}, wave-51 {git9,13,14,16,19,34,40,42} (E8), wave-53 {git21,git24}, wave-55 {git21,git24} (E6).

Time fields:

- `land_at` (wave level only) — window 2026-12-15T02:17:27Z–02:18:24Z, span 57 s over 23 lands (mean gap 57/22 ≈ 2.59 s between successive land stamps as bracketed, tier D; per-seat stamps NIC, E1/E4).
- `probe_at` — unstamped in the brief (NIC); counts are the tier-B reading around it. Dated brackets (tier D): floor base 2026-12-15T02:17:25Z → window start 2 s; window end → my filing 574 s; wave-55 window end 2026-12-15T02:01:15Z → wave-56 window start 972 s; wave-53 window end 2026-12-15T01:31:17Z → wave-56 window start 2770 s.
- `filed_at` — decodable only for my own row (E5), tier D.
- Derived legs (recomputed this run with stdlib `datetime`): stock sweep 2026-12-14T08:52:39Z (wave-45 era) → wave-56 window end 62745 s (17h25m45s); wave-32 latest probe bound 2026-12-14T19:41:26Z → window start 23761 s (6h36m1s; every B56 seat was already in the wave-32 blocked set per the wave-55 chain, so HELP→land legs for the E56 seats are guaranteed lower bounds ≥23761 s). Carried median stamped HELP age (E7): >=61157 s at 2026-12-15T01:31:17Z (n=11), shifted by the recomputed 2827 s to the wave-56 window end = ≥63984 s (tier-D shift, labelled bound); at my filing ≥64558 s (shift 3401 s).

Bands (by the brief's per-seat flags, then by carried HELP-age cohort — same shape as the wave-45/47/49/50/53/55 siblings so cohorts are comparable):

- Band Z (zero-open at probe): B56 ∩ Z56 = {git1,9,13,19,34,40,42}, n=7 — 6 of the 7 land; git1 is routing-out only (E2). Z56 membership is post-land for the 6 landed seats but not for git1, and git2 lands from outside Z56, so the wave-53/55 identity (zero-open == landed) breaks this wave.
- Band D (doubled at probe): B56 ∩ D56 = {git2,10,14,16,21,24,27}, n=7; B56 \ D56 = {git1,9,13,19,34,40,42}, n=7 — identical as a set to Band Z. The flags still coincide on the blocked seats, but landing no longer coincides with them (6/7 vs 1/7, Table 2).
- Band F/A/S/E/W (HELP-age cohorts carried from wave-45, E7): F n=6 (git13,14,16,19,27,42), A n=3 (git2,10,24), S-only n=2 (git21,40), E n=2 (git1,9), W n=1 (git34, age NIC). The 15th blocked row (duplicate seat unscanned, E2) cannot be banded and is excluded from seat-level bands.

Censoring: a seat with no landing observed in the window is censored at the probe (its escape-by-land time is > window end, or never), never counted as zero-duration and never as a point, per `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14). A landed seat is likewise censored for the unblock/row-resolution endpoint until its blocked row itself releases. Post-probe legs are unscanned here (E4), so the wave-56 rate is a probe-instant reading.

## Results

### Table 1 — outcome by seat at the wave-56 probe (n=14 blocked seats / 15 rows; tier B flags)

| Seat | Band | Zero-open? | Doubled? | Landed in window? | Outcome at probe |
|---|---|---|---|---|---|
| git2 | A | no | yes | yes (E2) | **escaped by land (seat gauge)** despite both flags; blocked row still held; 0/15 rows resolved |
| git9 | E | yes | no | yes (E2) | **escaped by land (seat gauge)**; blocked row still held |
| git13 | F | yes | no | yes (E2) | **escaped by land (seat gauge)**; blocked row still held |
| git19 | F | yes | no | yes (E2) | **escaped by land (seat gauge)**; blocked row still held (this study is that seat's wave-56 refill, E5 — self-reading labelled) |
| git34 | W | yes | no | yes (E2) | **escaped by land (seat gauge)**; blocked row still held |
| git40 | S-only | yes | no | yes (E2) | **escaped by land (seat gauge)**; blocked row still held |
| git42 | F | yes | no | yes (E2) | **escaped by land (seat gauge)**; blocked row still held |
| git1 | E | yes | no | no (routing-out, E2) | still blocked (censored for land); routed only |
| git10 | A | no | yes | no | still blocked (censored) |
| git14 | F | no | yes | no | still blocked (censored) |
| git16 | F | no | yes | no | still blocked (censored) |
| git21 | S-only | no | yes | no | still blocked (censored; wave-53/55 escaper, now doubled) |
| git24 | A | no | yes | no | still blocked (censored; wave-53/55 escaper, now doubled) |
| git27 | F | no | yes | no | still blocked (censored) |

Non-blocked landed seats in the same window (not in B56): git4,5,6,7,8,11,20,32,35,39,43,45,46,47,49,50 — 16/23 lands (69.6%) on seats with no HELP-blocked row.

Outcome counts at the probe: E-land 7/14 seats = 50.0% (row gauge: 0/15 blocked rows resolved = 0%); censored for land 7/14 = 50.0% (one of them, git1, routed-only). E-unblock (own-row READY flip) 0 observed. Self-reading labelled: git19 is in E56 and this study is that seat's wave-56 refill (filed 02:27:58Z, E5) — the seat's inclusion rests on the brief's tier-B lists (E2/E3), not on this file.

### Table 2 — probe-endpoint rate by flag and HELP-age band (land and unblock kept apart)

| Band / measure | n | Landed (seat gauge) | Unblocked (row gauge) | Rate |
|---|---:|---:|---:|---|
| Zero-open blocked (Band Z) | 7 | 6 | 0 | land 6/7 = 85.7%; unblock 0/7 = 0% |
| Not zero-open blocked | 7 | 1 (git2) | 0 | land 1/7 = 14.3% (censored rest); unblock 0% |
| Un-doubled blocked | 7 | 6 | 0 | land 6/7 = 85.7%; unblock 0% |
| Doubled blocked | 7 | 1 (git2) | 0 | land 1/7 = 14.3% (censored rest); unblock 0% |
| F (fresh round-4) | 6 | 3 (git13,19,42) | 0 | land 3/6 = 50.0% |
| E (wave-entry) | 2 | 1 (git9; git1 routing-out) | 0 | land 1/2 = 50.0% |
| A (aged) | 3 | 1 (git2) | 0 | land 1/3 = 33.3% |
| S-only (stock-era) | 2 | 1 (git40) | 0 | land 1/2 = 50.0% |
| W (git34, age NIC) | 1 | 1 | 0 | land 1/1 = 100.0% |
| **Total B56** | **14 seats / 15 rows** | **7 seats** | **0 rows** | **land 7/14 = 50.0% seats; 0/15 = 0% rows resolved** |
| Blocked share at probe | 15 of 42 | — | — | 15/(claimed27+todo0+blocked15) = 35.7% |

Band sizes n<=6 are printed for completeness; the stable readings are the flag splits (6/7 vs 1/7 on land, 0/14 on unblock) and the totals. The duplicate 15th blocked row's seat is unscanned (E2), so the seat rate (land 7/14) is the headline and any row-level landed rate is a bound, not a point. HELP→land median lower bound (n=7 landed seats, all ≥23761 s, tier D) = ≥23761 s; carried median stamped HELP age ≥63984 s at the window end (n=11, tier-D shift, E7). Window geometry: 23 lands in 57 s (mean gap ≈2.59 s), 2 s after the 2026-12-15T02:17:25Z floor base — a batch stamp, not an organic spread; per-seat order inside the window is NIC (E4).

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
| wave-51 | 14 seats / 15 rows | 8 (git9,13,14,16,19,34,40,42) | 57.1% seats (0/15 rows) | `studies/git19-blocked-seat-recovery-wave51d-1214.md:161` (2026-12-15) |
| wave-53 | 14 seats / 15 rows | 2 (git21,24) | 14.3% seats (0/15 rows) | `studies/git21-blocked-seat-recovery-wave53-1214.md:145` (2026-12-15) |
| wave-55 | 14 seats / 15 rows | 2 (git21,24) | 14.3% seats (0/15 rows) | `studies/git21-blocked-seat-recovery-wave55-1214.md:149` (2026-12-15) |
| **wave-56** | **14 seats / 15 rows** | **7 (git2,9,13,19,34,40,42)** | **50.0% seats (0/15 rows)** | **this file (2026-12-15)** |

Cross-wave median escape-by-land rate = 14.3% (n=18 waves incl. wave-56's 50.0%, median of the stated rates, recomputed 2026-12-15, tier D) — unchanged from wave-55's 14.3% (n=17): the 9th and 10th of 18 sorted rates are both 14.3%. Wave-56's 50.0% is the second-highest probe reading after wave-51's 57.1% (E8). Waves 52 and 54 remain absent from the median (no blocked-seat file found in this clone, 2026-12-15; wave-55 E4) — absent, not read as 0% (see Limits). Rates are never pooled across waves.

### Table 4 — wave-55 -> wave-56 deltas on the identical blocked list

| Measure | n | Value |
|---|---|---|
| Blocked stock | 15 rows / 14 seats -> 15 / 14 | identical seat lists (E3/E6) at every read probe waves 45, 47, 49, 50, 51, 53, 55 and 56; 0 entries, 0 exits across the read probes; core stock age at the wave-56 window end 62745 s (17h25m45s) from the 2026-12-14T08:52:39Z sweep |
| Probe counts | claimed43/todo1/blocked15 -> claimed27/todo0/blocked15 | total 59 -> 42 (−17); blocked unchanged at 15 (share 25.4% -> 35.7%); claimed/todo rotated to 27/0 (64.3% claimed) — a probe-shape change (no per-row read claimed) |
| Doubles list | 13 seats -> 8 seats | **rotated**: dropped {git1,9,13,19,34,40,42} (exactly B56 ∩ Z56), added {git21,24} (wave-55's escapers, now doubled); retained {git2,3,10,14,16,27}; doubled blocked seats 12 -> 7, un-doubled blocked seats 2 -> 7. The wave-56 list closely resembles wave-51's 7-seat list (E8), differing by git2/git3 retention pattern, not wave-55's frozen 13 |
| Zero-open list | 8 landed seats (post-land, == landed) -> 23 seats (landed with git2 swapped for routing-out git1) | Z56 != L56 for the first read landing wave in this series segment: symmetric difference {git1,git2}; the wave-53/55 identity zero-open == landed list breaks (wave-51 pattern, where routing-out seats also sat in zero-open without landing, E8) |
| Endpoint at probe | land 2/14, unblock 0/14 -> land 7/14, unblock 0/14 | wave-56 lands a near-disjoint cohort (overlap with wave-55 = 0 seats); wave-55 prediction (a) holds (count non-decreasing: 2 → 7) |
| Escape-cohort overlap | wave-55 {21,24} ∩ wave-56 {2,9,13,19,34,40,42} = {} | **disjoint** — the rotation wave-55's prediction (b) named; cumulative distinct escape-by-land seats across waves 45+47+49+51+53+55+56 = {1,2,9,13,14,16,19,21,24,34,40,42} = 12/14 = 85.7% (wave-56 adds git2 in the wave-45+ window — git2 had escaped earlier at waves 6 and 32 — leaving git10 and git27 never landed in waves 45-56); six of seven wave-56 escapers are repeat escapers in that window |
| Scoped landed | >=1960 -> >=1983 | floor +23 between the wave-55 and wave-56 tier-B readings, equal to the brief's "23 new since 2026-12-15T02:17:25Z" (E2); floors are minima, not counts (see Limits) |
| Window geometry | 26 s span, mean gap ≈3.71 s -> 57 s span, mean gap ≈2.59 s | same batch-stamp shape (wider window, more lands); floor-base→window-start lag 223 s -> 2 s |

### Deciding numbers (all recomputed 2026-12-15)

- **Seat land 7/14 = 50.0%; row resolution 0/15 = 0%.** The same probe that lands replacement rows on seven blocked seats still lists all 15 blocked HELP originals (E3). Counting the seat lands as blocked-row resolutions would overstate escapes by 50.0 points against 0/15 rows — the exact two-gauge split the tree already owns (`tests/test_help_blocked_release_1210.py`, 2026-12-11; `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11).
- **The flags now split 6/7 vs 1/7, not 2/2 vs 0/12 — the perfect coincidence is ended, with two named counterexamples.** Landed blocked seats are zero-open and un-doubled for 6 seats ({git9,13,19,34,40,42}); git2 lands while doubled and not zero-open (1/7 on both complements), and git1 is zero-open and un-doubled yet only routing-out (the 1/7 non-land inside the favoured set). At waves 53/55 the zero-open half was definitional (zero-open == landed list); at wave-56 the lists differ by exactly {git1,git2} (E2), so the flag reading is now partly independent evidence and partly the same swap — neither flag is credited causally (Limits).
- **Wave-55's follow-up predictions: (a) and (c) hold, (b) holds in direction, falsified in strict form.** (a) Seat-land count non-decreasing wave-55 → wave-56: 2 → 7 (`studies/git21-blocked-seat-recovery-wave55-1214.md:208`, 2026-12-15). (c) Blocked stock changes only on release events: identical 15/14 lists, 0 exits, core held 62745 s. (b) "If the doubles list rotates, the next cohort follows the new zero-open un-doubled set rather than repeating {git21,git24}": the doubles list rotated (13 → 8, dropped exactly B56∩Z56, added {git21,24}), the cohort is disjoint from {git21,git24} and 6/7 of it is drawn from the new zero-open un-doubled set — but git2 (doubled, not zero-open) also lands and git1 (zero-open un-doubled) does not, so the strict "exactly the zero-open un-doubled seats" predicate is falsified at this probe; the direction (follow the current flags, not last wave's escapers) is confirmed.
- **The stock did not move — eighth read probe on the identical list.** Identical 15-row/14-seat lists at waves 45, 47, 49, 50, 51, 53, 55 and 56 (waves 52/54 unscanned, E6 scope); 0 exits across the read probes. Twelve distinct seats have escaped-by-land cumulatively across waves 45+47+49+51+53+55+56 (12/14 = 85.7%), git10 and git27 never in that window; zero rows have left. Routing and seat lands move work, never the block.
- **Landing rotated completely — disjoint from wave-55, near-identical to wave-51.** Wave-56 {git2,9,13,19,34,40,42} vs wave-55 {git21,git24} = disjoint; vs wave-51 {git9,13,14,16,19,34,40,42} = 6-seat overlap (all except git2 vs git14,git16). git19 has now escaped by land at waves 23, 32, 47, 49, 51 and 56 (cited series, `studies/git19-blocked-seat-recovery-wave51d-1214.md:185`, 2026-12-15, plus this probe, E2). With the flags rotated, the eligible set changed and the cohort followed it — the repeat-under-frozen-flags pattern of waves 53/55 did not recur once the predicate moved.
- **Age does not gate landing this wave.** Landed seats span E (git9), F (git13,19,42), A (git2), S-only (git40) and W (git34) — every band lands at least once; no band rate (W 1/1, F 3/6, E 1/2, S 1/2, A 1/3) ranks bands with n<=6. All bands carry HELP→land censoring bounds ≥23761 s. The flag set, not the band, is the landing predicate at this probe — and even it is now 6/7 vs 1/7, not perfect.
- **Median escape-by-land unchanged by wave-56 — 14.3% (n=17 → n=18).** Adding wave-56's 50.0% (the second-highest reading, after wave-51's 57.1%, E8) to the stated rates (tier D recompute over Table 3, 2026-12-15) leaves the 9th/10th of 18 sorted rates at 14.3% each. Wave-56's own 50.0% is a rotation-window reading, not a new normal: the median wave still lands only about 1 in 7 blocked seats.

## Findings

F1. **Wave-56 prints seat lands, not row recovery.** 7/14 blocked seats land a replacement row (50.0%), 0/15 blocked rows resolve, 0/14 unblock at the probe. The reading is censored on the row endpoint: the landed seats' blocked rows still stand (E3).

F2. **Land is the only completion endpoint observed in wave-56; route is observed exactly once, separately.** git1 routes out without landing (E2) and is counted in SB56 for land, never pooled into E56. Pooling seat-land with row-resolution would be the whole headline (7 seat-lands, 0 row exits); pooling git1's route into land would add a false 8th.

F3. **Landing while blocked is the two-gauge reading, eighth read probe running.** The probe names all seven escaped seats blocked after their lands; the note gauge holds 0/15 exits; stock identical across waves 45, 47, 49, 50, 51, 53, 55 and 56. Seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11); flow conservation — the stock changes only on release events on the blocked rows themselves, which this clone cannot read (E1).

F4. **Both probe flags now match landing only 6/7 vs 1/7 — the first imperfect read landing wave in this segment.** Waves 53/55 printed 2/2 vs 0/12 with zero-open == landed by construction; wave-56's zero-open and landed lists differ by the {git1,git2} swap (E2), git2 lands from the doubled/not-zero-open side and git1 does not land from the favoured side. The flags retain strong association (85.7% vs 14.3%) but the strict predicate "landed == zero-open un-doubled blocked seats" is falsified this wave by those two seats — a leader must re-read flags per probe and must not treat the favoured set as a guarantee (git1) nor its complement as ineligible (git2).

F5. **Wave-55's follow-up predictions mostly hold, and the cohort rotates exactly as its rotation clause named.** (a) Non-decreasing seat-land count: 2 → 7. (c) Stock moves only on release events: stock unchanged. (b) Rotation clause: doubles rotated 13 → 8 (dropped B56∩Z56, added {git21,24}), the landed cohort is disjoint from wave-55's {git21,git24} (both now doubled and censored) and drawn 6/7 from the new zero-open un-doubled set — direction confirmed, strict form falsified by git2/git1 (F4), seat-level only (row identity NIC, E1/E4).

F6. **"Zero-open" is no longer stably == landed.** At waves 53/55 zero-open was the landed list exactly (8/8); at wave-56 zero-open is the landed list with git2 replaced by routing-out git1 (23 seats each, E2) — the wave-51 shape (routing-out seats in zero-open without a hub land flip, E8). A leader quoting wave-56's "zero-open blocked seats landed 6/7" must not mix it with wave-55's definitional "2/2": the denominators and the side of the land event differ.

F7. **The wave-56 measurement ceiling is per-row stamps and carrier commits.** With 0 wave56 commits in `--all` (E4: HEAD `59f18ce`, 2026-12-15T02:39:30Z, after the window) per-seat ordering inside the 57 s window, filed→land legs per row, the mechanism that landed git2 from outside zero-open and routed git1 without landing, and any post-probe growth are all NIC. Any follow-up read of this cohort needs hub stamps or the pushed carrier commits, re-read at a named later instant.

## Ranked recipe: HELP-blocked seat recovery on a landing probe (scored; winner named)

Weights (same as the wave-6/12/15/16/22/24/29/43/45/47/49/50/53/55 siblings on this slug): seat utilisation 0.35, gauge correctness 0.25, measurability 0.20, cost/safety 0.20. Scores 1-5.

| Rank | Rule | Util. | Gauge | Meas. | Cost | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Treat HELP-blocked as seat-free: refill it whenever a claimable row exists, zero-open un-doubled blocked seats first (the current probe's flags, not last wave's escapees); count an escape only when the replacement row LANDS, re-read at the follow-up probe rather than the route instant; print routing as ROUTE and a seat's replacement land as SEAT-LAND, never as RESOLVED; keep the blocked row held on its own notes (two gauges side by side).** Deciding numbers: wave-56 lands 7/14 = 50.0% of blocked seats with 0/15 rows resolved (series land median 14.3%, n=18 waves; wave-56 second-highest after wave-51's 57.1%); the landed cohort rotated disjointly from wave-55's {git21,git24} following the rotated flags (doubles 13 → 8, Table 4) — 6/7 from the zero-open un-doubled set with git2 as the doubled counter-example and git1 routing-out only, so the predicate must be re-read each probe, never extrapolated as perfect; wave-55's predictions (a) and (c) hold and (b) holds in direction (F5); blocked list identical at the eighth read probe (0 exits, core 62745 s); 16/23 window lands fell on non-blocked seats, so the blocked-seat escape is the subset the follow-up re-read exists to isolate. | 5 | 5 | 4 | 4 | **4.60** |
| 2 | **Measure-only: per blocked seat print HELP origin band, probe at, replacement-row filed/land at, zero-open and double flags, and blocked status at each instant (probe, follow-up); file nothing extra.** Correct clocks and endpoint labels, but by itself it leaves the seat idle. Adopted as rule 1's instrumentation, never instead of it. | 3 | 5 | 5 | 3 | **3.90** |
| 3 (REJECTED) | **Count the seat's route filing (or its replacement row's land) as the blocked row's resolution (or as an escape of the row).** Deciding numbers against: would report 7/14 = 50.0% resolved (8/14 = 57.1% if git1's route is pooled in) against 0/15 blocked rows landed or released — a 50.0-point (57.1-point pooled) overstatement; the probe still lists all 15 blocked HELP originals after the lands; wave-51's 8/14 would overstate by 57.1 points on the same error. | 5 | 1 | 4 | 2 | **3.20** |
| 4 (REJECTED) | **Wait for the HELP answer before giving the seat other work.** Deciding numbers against: contradicts H01 (`burst/KIT_PREAMBLE.txt:19`, 2026-12-15); all seven wave-56 escapes landed replacement rows while blocked, and git1 was routed without waiting; the 7 un-landed seats stayed censored at the probe. | 1 | 3 | 2 | 5 | **2.50** |
| 5 (REJECTED) | **Auto-release or reassign the blocked row when its seat lands a replacement row.** Deciding numbers against: seat-free ≠ row-released (2026-12-11); flow conservation — the stock was identical (15 rows/14 seats) across waves 45, 47, 49, 50, 51, 53, 55 and 56 while 12 distinct seats escaped-by-land in that window; the gate never reads a HELP block (`superleader/ready_note.py:84-104` recognises READY/LANDED/SEEN/FIX, no HELP kind — via `studies/git21-blocked-seat-recovery-wave55-1214.md:202`, 2026-12-15), so a seat land cannot clear it. | 4 | 1 | 2 | 2 | **2.45** |

Arithmetic (weights 0.35/0.25/0.20/0.20): rule 1 = 1.75+1.25+0.80+0.80 = 4.60. Rule 2 = 1.05+1.25+1.00+0.60 = 3.90. Rule 3 = 1.75+0.25+0.80+0.40 = 3.20. Rule 4 = 0.35+0.75+0.40+1.00 = 2.50. Rule 5 = 1.40+0.25+0.40+0.40 = 2.45.

Winner: rule 1 — the only option that both uses the seat (utilisation 5: the wave-56 landed cohort followed the rotated flags disjointly from wave-55's pair, and the refill predicate must be re-read each probe because wave-56 falsified its strict form — git2 landed doubled/not-zero-open, git1 stayed unlanded zero-open un-doubled) and keeps the gauges separate (gauge 5: the filing prints as ROUTE, the seat land as SEAT-LAND, the blocked row stays held until its own release event). Measurability stays 4 (wave-55 scored 4): wave-56 evidences the land leg at seat level (E2) — but only at seat level: per-seat stamps inside the 57 s window and row identity remain NIC (E1/E4), so the follow-up re-read stays mandatory, not optional. Rule 2's clocks are adopted as rule 1's instrumentation.

Measurable check for the winner (follow-up probe): for every HELP-blocked seat print HELP `at` (or band label), probe `at`, replacement-row filed `at` and land `at` (or worktree-created proxy, labelled), zero-open flag, double flag, and the blocked row's status at each instant; re-read the escape count at the follow-up probe, not at the route filing or the seat land. Rule 1 predicts: (a) the seat-land escape count is non-decreasing between the wave-56 probe and the follow-up; (b) the next landed/routed cohort follows the then-current zero-open un-doubled set in direction (not necessarily exactly — wave-56 printed 6/7 vs 1/7), rather than repeating wave-56's or wave-55's cohort when the flags rotate again; (c) the blocked-row stock changes only on release events on the blocked rows themselves. Falsifiers: (a) a blocked seat leaves the list with no release event on its own row — a phantom resolution (kit S01), not a rule win; (b) a blocked row lands with no DECIDED or repair note between HELP and LANDED — the mechanism claim is wrong; (c) at the follow-up probe the seat-land reading falls when the eligible set is unchanged — the land endpoint was misread.

## Limits / unscanned scope (stated honestly)

- Board fields (`claimed_at`, per-row HELP `at`/ground/round, per-row LANDED seconds within the window, row identity of the 23 lands, refill filing stamps beyond my own row, the probe instant, and every blocked-row status after the probe) are hub-side and unscanned (E1): "landed on the seat" rests on the brief's tier-B window list (E2) plus set arithmetic, not on a board stamp or carrier commit read in this clone.
- **No wave-56 carrier commit is reachable on this branch** (E4: 0 wave56 hits in `--all`; HEAD `59f18ce` committer 2026-12-15T02:39:30Z). Per-seat ordering inside the 57 s window, per-row filed→land legs, the mechanism behind the git1/git2 swap between Z56 and L56 (E2), and whether the seven landed rows are the seats' refill rows are therefore NIC; all confirmations are seat-level only.
- **Waves 52 and 54 remain unscanned.** No blocked-seat file for wave-52 was found in this clone and `--grep=wave54` → 0 commits (wave-55 E4/S10, 2026-12-15). The "eighth read probe" claim covers waves 45, 47, 49, 50, 51, 53, 55 and 56 as read in this series' files — hub probes between waves may have read the same or a different blocked list. For the same reason waves 52/54 are absent from Table 3's median, never read as 0%. The scoped floor >=1983 (E2) is a tier-B minimum at the wave-56 probe, not a count; the +23 delta against wave-55's >=1960 is consistent with the brief's "23 new since 2026-12-15T02:17:25Z" (E2/E6) and no finding rests on it beyond that.
- The probe instant is unstamped in the brief: the 574 s window-end → my-filing interval (E5) is a filing lag, not the probe time, and no hub→probe lag is claimed for wave-56.
- 15 rows on 14 seats forces exactly one doubly-blocked seat by arithmetic, but no in-clone source names it (same bound as waves 43/45/47/49/50/53/55); if the brief's doubles list is exhaustive for two-row seats, the candidates are bounded to the 7 blocked ∩ doubled seats. Escape rates are therefore stated per seat; the row-gauge figure claimed is 0/15 resolved.
- "Doubles" semantics are unscanned (brief-tier word, undefined in-clone, 2026-12-14 precedent in Prior work): whether a doubled seat's second row is todo, claimed, landed or blocked is not read here; only set bounds on the flag are claimed. The flag split (F4) is weaker evidence than a perfect split would be and is partly definitional where zero-open tracks the landed list; neither flag is credited causally; the mechanism (refill loop eligibility, and why git2 landed from outside zero-open) is hub-side (E1).
- Cross-wave comparison (waves 6-55) is cited from sibling studies with their own denominators and probe shapes, not re-measured here; rates are never pooled across waves, landing-wave and refill-wave endpoints are never pooled (Table 3/4), and wave-32's blocked set (includes git41) differs from B56's 14 seats. Only the median over the cited land rates is recomputed (tier D, 2026-12-15).
- The 7 un-landed seats may escape by unblock, route or land after the probe (git1 is already routed); their status is "not landed at this probe", not "not escaped". The 7 landed seats' blocked rows may yet release; their status is "seat landed, row censored", not "resolved".
- Sibling fill24 studies on this same wave-56 window (git9 wave56, git13 wave56b and the other allocations in this row's brief, 2026-12-15) are absent from this checkout at write time (no `*wave56*` file, E4 scope); nothing of theirs is duplicated or anticipated, and if their landed files read the same tier-B sets differently, the discrepancy belongs to the follow-up probe, not to silent edit of either file.
- Only the seats named in the brief are in scope; other seats' blocked→escape legs and non-study (engine/bot) rows are unscanned; the cadence that produced the 57 s batch window is supervisor-side.
- This study is "study only" per the brief: it changes no other file, edits no blocked row, and owns no engine/bot behaviour. Its own seat's recovery (git19 in E56, this row as its wave-56 refill) is reported as a labelled tier-B/D reading (E5, Table 1 note), never scored as proof of the rule.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row t_261215022758605fce (fill24 cycle477, allocation git19 blocked-seat-recovery-wave56c): 23 rows landed git 2026-12-15T02:17:27Z–02:18:24Z on git2,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50 (proofs PASS) plus git1 routing-out; probe git claimed27 todo0 blocked15; doubles git2,3,10,14,16,21,24,27; zero-open git1,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50; blocked15/14 HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1983 (23 new since 2026-12-15T02:17:25Z) | 2026-12-15 | tool (row brief) | Probe readings, blocked set, both flags, landed set, scoped base |
| S2 | `studies/git21-blocked-seat-recovery-wave55-1214.md` (git21, 2026-12-15): land 2/14 {git21,git24}, 0/15 rows resolved, doubles 13 (list in Table 4 source), zero-open == landed 8 seats, scoped >=1960, median 14.3% (n=17), predictions at :208, HELP bands/median-age carry at :56,76 | 2026-12-15 | tool | Preceding probe, delta baseline, predictions under test, template |
| S3 | `studies/git19-blocked-seat-recovery-wave51d-1214.md` (git19, 2026-12-15): escape-by-land 8/14 (git9,13,14,16,19,34,40,42), identical blocked15/14 list, doubles 7 seats, zero-open 25 seats, scoped >=1937, git19 escape history waves 23/32/47/49/51 at :185 | 2026-12-15 | tool | Wave-51 high wave, routing-out precedent, git19 history |
| S4 | `studies/git13-blocked-seat-recovery-wave49-1214.md` (git13, 2026-12-15): escape-by-land 5/14 (git1,13,14,16,19), identical blocked15/14 list, zero-open == landed list | 2026-12-15 | tool | Preceding landing-wave shape |
| S5 | `studies/git21-blocked-seat-recovery-wave50-1214.md` (git21, 2026-12-15): route 2/14 {git21,24}, land 0/14 evidenced, 0/15 rows resolved | 2026-12-15 | tool | Route origin of the wave-53/55 pair |
| S6 | `studies/git21-blocked-seat-recovery-wave43-1214.md` (git21, 2026-12-14): escape-by-land 3/14 incl. git21 (S-only); `studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14): wave-6 3/12 escaped (git2,21,24) | 2026-12-14 | tool | Prior rounds, repeat-escaper history (git2 pre-window-45) |
| S7 | `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14): escape endpoints land/unblock/route; censoring discipline | 2026-12-14 | tool | Endpoint definitions, censoring |
| S8 | `tests/test_help_blocked_release_1210.py` (2026-12-11) and `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11): seat-free ≠ row-released; status gauge vs decisive-note gauge | 2026-12-11 | tool | Two-gauge split, flow conservation |
| S9 | `burst/supervisor.py:102-106` (read 2026-12-15): `notes_of` drops the event `at` | 2026-12-15 | tool | NIC proof |
| S10 | `git log --all --format` measured this run: 0 hits for `--grep=wave56`; HEAD `59f18ce` committer 2026-12-15T02:39:30Z; no `*wave56*` study file in `studies/` | 2026-12-15 | tool (git measurement) | Tier-M absence proof, freeze clock |
| S11 | Row-id decode of t_261215022758605fce computed this run: filed 2026-12-15T02:27:58Z (574 s after the window end); method `tests/test_fill23_claim_to_land_1210.py:147` (2026-12-10) | 2026-12-15 | tool (row-id decode) | My filing stamp, refill labelling |
| S12 | `burst/KIT_PREAMBLE.txt:19` (H01, read 2026-12-15) and `docs/MASTER_GOAL.md:3-5` (goal quote, read 2026-12-15); `tools/study_freshness_check.py` dating rules (60-day tool / 2-year method windows, read 2026-12-15) | 2026-12-15 | tool | The rule this study times; the board's own goal; freshness classes |

Dated tally: S1-S12 = 12 dated sources, 2026-12-10 to 2026-12-15, all inside the 60-day tool threshold at reference date 2026-12-15.

Foundational methods (not counted in the dated tally; proven math, any age): flow conservation (a stock changes only by entries minus exits); set arithmetic (blocked ∩ landed/zero-open/doubles sets); median of a stated n; elapsed-time arithmetic against stated bounds; 7/14 = 50.0%, 6/7 = 85.7%, 1/7 = 14.3%, 12/14 = 85.7%, 16/23 = 69.6%, 0/15 = 0%, 15/42 = 35.7%, 27/42 = 64.3%, 1/3 = 33.3%, 1/2 = 50.0%, intervals 57 / 2 / 574 / 972 / 2770 / 2827 / 3401 / 23761 / 62745 s, mean window gap 57/22 ≈ 2.59 s, age lower bounds 6h36m1s and 17h25m45s, carried median-age shift 61157 + 2827 = 63984 s.

## CHECK (this run, 2026-12-15)

`test -f studies/git19-blocked-seat-recovery-wave56c-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-blocked-seat-recovery-wave56c-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git19-blocked-seat-recovery-wave56c-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this study file added by this row. The pre-existing harness `opencode.json` modification (present on entry, 2026-12-15, measured before my first edit) is not row work, is reported here, is never staged, and is left for the supervisor — same precedent as the wave-49/wave-50/wave-53/wave-55 siblings.

## FILES

studies/git19-blocked-seat-recovery-wave56c-1214.md (new, this file only)

Base HEAD at write time: `59f18ce` (committer 2026-12-15T02:39:30Z). Branch: this row's burst branch.
