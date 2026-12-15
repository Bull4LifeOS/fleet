# SL-GOAL study: git16 blocked-seat recovery wave-51c — HELP escape outcomes, third cohort (fill25 cycle470)

Slug: `git16-blocked-seat-recovery-wave51c-1214` · Seat: git16 · Row: t_261215011216d2af3d (SL-GOAL fill25, cycle470; row-id decode filed 2026-12-15T01:12:16Z, tier D)

Study date: 2026-12-15. Censor clocks: wave-51 hub landing window 2026-12-15T01:02:25-01:03:16Z (tier B, brief; 23 rows landed git plus git11,28 routing-out, proofs PASS); git-clock carrier train 2026-12-15T00:58:43-01:00:15Z (tier M, measured this run at main tip `a2009ec`); branch HEAD `0497e03` (2026-12-15, tier M) includes the landed git28 wave51b sibling on top of that train. Scoped landed >=1937 (tier B, brief; 23 new since 2026-12-15T01:02:24Z).

FILES: studies/git16-blocked-seat-recovery-wave51c-1214.md (new, only changed file)

## STUDY note (FIRST-GO, written before the first body line of this file)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this checkout (measured 2026-12-15: `ls tools/` shows only `study_freshness_check.py`), so per the in-tree precedent (`studies/git21-blocked-seat-recovery-wave50-1214.md:11`, 2026-12-15) the note ships inside the deliverable and no door pass is claimed. DECIDED: no separate gates file — the brief allows only this one new study file, so the gates live in DONE-10/10 below and the CHECK section; an extra file would itself fail DONE WHEN 3.

Suffix `c` denotes the third parallel cohort on the wave-51 event (git9 wave51 first, git13 wave51b second, this file third; git19 wave51d and git40 wave51e follow in the same brief allocation, 2026-12-15) — not a later wave. A/b/c labels are concurrent re-reads of one batch by different seats over the whole blocked set, not seat subsets (`studies/git16-blocked-seat-recovery-wave49b-1214.md:66-74`, 2026-12-15); stated here so the denominator is never halved.

- **ASKS**: one dated-source study answering the git16 fill25-cycle470 allocation: blocked-seat recovery outcomes wave-51, third cohort (HELP escape; study only) — for the 14 HELP-blocked seats (15 blocked rows) at the wave-51 probe, which escaped (landed a replacement row / unblocked / were routed as a refill) and which stayed blocked, how that splits by the probe's zero-open and doubles flags, and the ranked rule with deciding numbers. Deliverable: this one new study file; no code, no engine/bot edits, no other study touched, no edit to any blocked row.
- **BEST**: reuse-after-audit, gap only. The mechanism is owned: H01 (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-15) frees a blocked seat; the two-gauge split by `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11); seat-free is not row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11); escape endpoints (land/unblock/route) and censoring by `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14); this seat's wave-49b second-cohort read by `studies/git16-blocked-seat-recovery-wave49b-1214.md` (2026-12-15); the wave-50 refill-probe read by `studies/git21-blocked-seat-recovery-wave50-1214.md` (2026-12-15); the in-clone wave-51 train and its zero-open/blocked overlap by `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (2026-12-15, landed sibling, second cohort on a different facet). Gap owned here: nobody has joined the wave-51 landed-23 set to the blocked14 list as a blocked-seat recovery read — the blocked∩zero-open and blocked∩doubles joins at this probe, the HELP→land legs of the eight escapers, the cumulative distinct-escaper union, and the wave-50→wave-51 doubles rotation are unmeasured. Sibling wave-51 rows (git9,13,19,40 blocked recovery; git14,34,42 HELP escape; the rest per this row's brief, 2026-12-15) own their own files and angles; this file is git16's third-cohort seat-level read and duplicates none of them.
- **DATA**: Tier B = this row's brief (probe hub window 2026-12-15T01:02:25-01:03:16Z, 23 rows landed git plus git11,28 routing-out, proofs PASS; claimed19/todo8/blocked15; doubles git1,2,3,10,21,24,27; zero-open 25 seats git9,11,12,13,14,16,17,18,19,20,28,31,33,34,40,41,42,43,44,45,46,47,48,49,50; blocked15 rows / 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals — cite, do not edit; scoped landed >=1937, 23 new since 2026-12-15T01:02:24Z). Tier M = in-clone git carriers measured 2026-12-15 (`f6dfc33^..a2009ec`, 25 commits, 2026-12-15T00:58:43-01:00:15Z, one per zero-open seat). Tier D = set intersections and `datetime` interval arithmetic recomputed 2026-12-15. Hub `claimed_at`, per-row HELP `at`/ground/round, per-row land stamps and the probe instant beyond the window are not in this clone (`burst/supervisor.py:102-106` drops the event `at`; `.superleader/` board DB gitignored/absent) — labelled unscanned (NIC), never interpolated.
- **PLAN**: (1) stand-down (slug free, verified 2026-12-15: no `*wave51c*` file in `studies/`); (2) freeze the wave-51 sets from the brief (tier B) and audit the git clock (tier M); (3) join blocked ∩ landed/zero-open and blocked ∩ doubles on both the brief subset (n=23) and the in-clone train (n=25); (4) compute HELP→land legs for the escapers on the tier-M clock (F-band points, E/S bounds, W NIC) and band rates by flag and carried HELP-age cohort; (5) cross-wave table extended through wave-51 with recomputed median, cumulative escaper union, land and route endpoints kept apart; (6) ranked recipe with deciding numbers and a named winner; (7) limits/unscanned scope; (8) checker sub-agent runs the brief CHECK + freshness + full suite.
- **DONE-10/10**: file exists and is non-empty; question, method (row sets + time fields + bands), results table (n + medians/rates), ranked recipe with deciding numbers and a named winner, limits/unscanned scope all present; >=5 dated citations; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py` exits 0; `git status` shows only this file added; full suite green.

Stand-down: `studies/git16-blocked-seat-recovery-wave51c-1214.md` did not exist before this round (verified 2026-12-15; no `blocked-seat-recovery-wave51c` file in this worktree). No earlier study owns this slug.

## The board's own goal (quoted, not rewritten by this file)

> "**Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure." — `docs/MASTER_GOAL.md:3-5`, read 2026-12-15.

This study serves that goal through the leader's blocked-seat rule: a seat whose row is HELP-blocked must not idle (H01), and a leader must never read a seat's refill routing as the blocked row's resolution.

## Question

At the wave-51 probe (tier B, hub window 2026-12-15T01:02:25-01:03:16Z), 15 rows sit HELP-blocked on 14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42 — the identical list to waves 45, 47, 49 and 50), claimed19/todo8/blocked15, and 25 seats read zero-open (23 landed git plus git11,28 routing-out). **For a seat that is HELP-blocked, what is its wave-51 recovery outcome — did it escape (land a replacement row, unblock, or get routed a refill) or stay blocked — and what rule should a leader run first?** Sub-questions: (a) of the 14 blocked seats, how many land a replacement row at this probe (escape-by-land) vs merely get routed a further refill vs stay censored? (b) does the escaped cohort split by the probe's zero-open list and doubles list, and is that split evidence or built into the allocation? (c) is the blocked-row stock itself moved by this landing wave, or is routing-while-blocked still the two-gauge reading?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask (`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked row does not count as open and the seat reads zero-open while still holding the blocked row (two-gauge split, `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). An escape is defined three ways, kept separate because they are not the same event (`studies/git24-help-escape-resolution-rate-wave6-1214.md`, 2026-12-14): **land** (a LANDED event on a replacement row while the blocked row stays held), **unblock** (a READY flip on the blocked row itself), **route** (the seat is refilled with a replacement row while the blocked row still stands). "Doubles" is the brief's word and is undefined in-clone (precedent `studies/git13-blocked-seat-recovery-wave45-1214.md:31`, 2026-12-14), so the second row's kind on a doubled seat is unscanned; only set arithmetic on the flag is claimed here.

One-line answer: **wave-51 is a landing wave and the largest escape reading in the series — 8 of 14 blocked seats escape by land (git9,13,14,16,19,34,40,42; 8/14 = 57.1% seats, 8/23 = 34.8% of brief landings) against 0/15 blocked rows resolved, while all 6 stayed seats are exactly the doubled blocked seats (escaped cohort = zero-open ∩ blocked = un-doubled blocked, 8/8 vs 0/6 on both flags, a partition of the 14 with no overlap); cumulative distinct escapers across waves 43/45/47/49/50/51 reach 12/14 = 85.7% (new at wave-51 vs that union: git9,34,42), yet the blocked list is byte-identical at a fifth consecutive probe — routing/landing moves work, never the block. DECIDED: treat a HELP-blocked seat as seat-free, refill it whenever a claimable row exists (zero-open un-doubled blocked seats first, re-read at each probe), count an escape only when the replacement row LANDS and re-read it at the follow-up probe, print routing as ROUTE and never as RESOLVED — ranked rule 1 below.**

## Prior work read (named, read 2026-12-15 before writing)

1. `studies/git21-blocked-seat-recovery-wave50-1214.md` (git21, 2026-12-15, read in full this run) — immediately preceding cohort on the identical 14-seat blocked list: a *refill* probe with route 2/14 (git21,24), land 0/14 evidenced, 0/15 rows resolved, doubles 13 seats, cross-wave land median 7.7% (n=13 waves). Template and delta baseline this file extends; its series table (waves 6-50) is reused and extended, never pooled.
2. `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (git28, 2026-12-15, read in full this run) — landed sibling on this same wave-51 event (different facet): in-clone train 25 commits `f6dfc33^..a2009ec` 2026-12-15T00:58:43-01:00:15Z (92 s), hub window 01:02:25-01:03:16Z, commit→hub bracket [130, 273] s, zero-open ∩ blocked14 = 8 seats {git9,13,14,16,19,34,40,42}, zero-open ∩ doubles = 0/25, blocked ∩ doubles = 6/14. Cited gap-only for the train clock; the recovery join, legs and union here are this file's own recomputation.
3. `studies/git16-blocked-seat-recovery-wave49b-1214.md` (git16, 2026-12-15, read in full this run) — this seat's wave-49b second-cohort read: escape-by-land 5/14 = 35.7% {git1,13,14,16,19}, HELP→land median 57414 s (n=5, tier M), F/A/S/E/W/U bands and HELP windows carried into Method below (`:146,184-195`, 2026-12-15), and the a/b/c concurrent-cohort definition (`:66-74`).
4. `studies/git19-blocked-seat-recovery-wave49c-1214.md` (git19, 2026-12-15) and `studies/git13-blocked-seat-recovery-wave49-1214.md` (git13, 2026-12-15) — first/third wave-49 cohorts: same 5/14 escape set as (3).
5. `studies/git21-blocked-seat-recovery-wave43-1214.md` (git21, 2026-12-14) — wave-43: 3/14 escaped {git1,10,21}; and `studies/git13-blocked-seat-recovery-wave45-1214.md` (2026-12-14) — wave-45: 5/14 {git13,14,16,24,40}, median stamped HELP age 53113 s (n=11), stock sweep 2026-12-14T08:52:39Z. Union inputs for the cumulative reading.
6. `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11) — owns the status-gauge vs decisive-note split. Reused for the two-gauge reading.
7. `tests/test_help_blocked_release_1210.py` (2026-12-11) — Finding 5: seat-free is not row-released. Reused as the mechanism proof.
8. `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14) — owns the escape-endpoint definitions (land/unblock/route) and censoring discipline.

## Evidence availability (measured 2026-12-15, this run unless dated otherwise)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board fields (`claimed_at`, per-row HELP `at`/ground/round, per-row LANDED seconds, probe instant beyond the window) are hub-side, not exported to this clone | `burst/supervisor.py:102-106` drops the event `at`; `.superleader/` gitignored/absent (measured 2026-12-15) |
| E2 | Wave-51 hub facts (tier B): window 2026-12-15T01:02:25-01:03:16Z, 23 rows landed git plus git11,28 routing-out (proofs PASS); claimed19/todo8/blocked15; doubles git1,2,3,10,21,24,27; zero-open 25 seats (list in DATA); scoped landed >=1937 (23 new since 2026-12-15T01:02:24Z) | brief of row t_261215011216d2af3d (2026-12-15) |
| E3 | Blocked set (tier B): 15 HELP rows on 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 at the wave-51 probe — the identical seat list to the wave-45 (2026-12-14), wave-47, wave-49 (2026-12-15) and wave-50 (2026-12-15) probes | brief of row t_261215011216d2af3d (2026-12-15); `studies/git21-blocked-seat-recovery-wave50-1214.md:51` (2026-12-15) |
| E4 | Git clock (tier M): train `f6dfc33^..a2009ec` = 25 commits 2026-12-15T00:58:43-01:00:15Z (92 s), one per zero-open seat, author==committer; escaper carriers git13 `48f8ac5` 00:58:50Z, git14 `5ec2126` 00:58:53Z, git16 `8f2214c` 00:59:06Z, git19 `d6922bf` 00:58:58Z, git42 `750f24c` 00:59:18Z, git9 `4156c46` 01:00:08Z, git34 `69fdced` 01:00:10Z, git40 `615dfcf` 01:00:13Z. Commit→hub bracket [130, 273] s (window start minus last commit; window end minus first commit), recomputed this run | `git log f6dfc33^..a2009ec`, measured this run; corroborated by `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (2026-12-15) |
| E5 | My own row t_261215011216d2af3d filed 2026-12-15T01:12:16Z (540 s after the hub window end, 591 s after its start) — a cycle470 refill for the git16 seat, which is itself in both the blocked14 and the escaped-8 sets; a further routing, not the wave-51 land counted here | row-id decode (first 12 digits after `t_` as YYMMDDHHMMSS UTC, `tests/test_fill23_claim_to_land_1210.py:145-151`, 2026-12-10), measured this run (tier D) |
| E6 | Wave-50 reading (tier B via sibling): route 2/14 {git21,24}, land 0/14 evidenced, doubles 13 seats, blocked15/14 identical list, scoped >=1914 | `studies/git21-blocked-seat-recovery-wave50-1214.md:33,106` (2026-12-15) |
| E7 | HELP cohort windows carried from wave-45b/49b: F git13,14,16,19,27,42 HELP 2026-12-14T08:31:07Z-08:32:53Z; A git2,10,24 HELP 2026-12-14T08:14Z-08:15Z; S stock swept 2026-12-14T08:52:39Z; E git1 HELP 2026-12-14T13:06Z-13:15Z, git9 HELP bounded by the 2026-12-14T16:58:01Z probe; W git34 age NIC | `studies/git16-blocked-seat-recovery-wave49b-1214.md:146,184-195` (2026-12-15) |

## Method

Row sets (all dates 2026-12-15 unless stated):

- **Blocked cohort B51** (n=15 rows / 14 seats at the wave-51 probe, tier B): git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (E3). Every seat rate is stated on the 14 seats with the row-gauge figure (0/15 resolved) beside it; denominators are never mixed.
- **Zero-open set Z51** (n=25 seats, tier B): git9,11,12,13,14,16,17,18,19,20,28,31,33,34,40,41,42,43,44,45,46,47,48,49,50 — 23 landed git plus git11,28 routing-out (E2). At wave-51 zero-open is again the *post-land* reading (as at wave-49), unlike wave-50's pre-refill emptied set.
- **Landed set L51** (brief subset, n=23): Z51 minus {git11,git28}. The in-clone train (tier M, E4) carries commits for all 25 seats including git11 (`f6dfc33`) and git28 (`58b0371`); DECIDED: primary land-share basis is the brief's landed-23, train-25 quoted as sensitivity. No blocked-seat number depends on the choice: neither excluded seat is blocked, so B51 ∩ L51 = B51 ∩ Z51 = the same 8 seats on either basis.
- **Doubles set D51** (n=7 seats, tier B): git1,2,3,10,21,24,27 (E2).
- **Escaped-by-land cohort E51** (n=8 seats): B51 ∩ L51 = {git9,13,14,16,19,34,40,42}. Each landed a replacement row in the wave (tier-M carrier, E4) while its blocked row stayed held (two-gauge reading).
- **Stayed-blocked cohort SB51** (n=6 seats): git1,2,10,21,24,27 — in B51, not landed, no landing observed by probe (censored). SB51 is exactly B51 ∩ D51.
- **Free-seat landings** (baseline): 15/23 brief lands (17/25 train commits) by seats holding no blocked row.
- **Prior cohorts** (mechanism/series data, never pooled into B51's denominator): wave-43 (escape seats {git1,10,21}), wave-45 ({git13,14,16,24,40}), wave-47 ({git19}), wave-49 ({git1,13,14,16,19}), wave-50 (route {git21,24}, land none evidenced), all on the identical blocked14 list.

Time fields:

- `land_at (M)` — tier-M git carrier stamps (E4), per seat. `land_at (B)` — the hub window 01:02:25-01:03:16Z (E2). The two clocks differ by the cohort bracket [130, 273] s (E4); legs are computed on the M clock and the B clock is quoted only as that lag bound.
- `HELP_at` — hub-side; only cohort windows are available (E7), so HELP→land legs are ranges over the window bounds (F band), lower bounds (E git9, S-only git40), or NIC (W git34). Per-row `at` is unscanned (E1).
- `probe_at` — hub window end 2026-12-15T01:03:16Z for age bands (tier D); ages at window start differ by 51 s and move no band.
- `filed_at` — decodable for my own row only (E5, tier D): 2026-12-15T01:12:16Z.
- Derived legs (recomputed this run with stdlib `datetime`; each stated with its clocks): F HELP age at probe end 59423-59529 s; A HELP age 60496-60556 s; stock sweep 2026-12-14T08:52:39Z → probe end 58237 s, → my filing 58777 s; wave-49 window end 2026-12-15T00:31:43Z → wave-51 probe [1842, 1893] s (spans wave-50; a two-wave bracket, never a single cadence); my filing lag after probe end 540 s, after probe start 591 s.

Bands (by the brief's per-seat flags, then by carried HELP-age cohort — same shape as the wave-45/47/49/50 siblings so cohorts are comparable):

- Band Z (zero-open at probe): B51 ∩ Z51 = the escaped 8, n=8.
- Band D (doubled at probe): B51 ∩ D51 = {git1,2,10,21,24,27}, n=6 — exactly SB51. B51 \ D51 = the escaped 8. The two flags partition B51 with no overlap and no remainder (8 + 6 = 14, intersection empty), as at waves 49/50 on their flag sets.
- Band F/A/S/E/W (HELP-age cohorts carried from wave-45, E7): F n=6 (git13,14,16,19,27,42), A n=3 (git2,10,24), S-only n=2 (git21,40), E n=2 (git1,9), W n=1 (git34, age NIC). The 15th blocked row (duplicate seat unscanned, E2/E3) cannot be banded and is excluded from seat-level bands.

Censoring: a seat with no landing observed by the probe is censored at the probe (its escape-by-land time is > probe, or never), never counted as zero-duration and never as a point, per `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14). Post-probe legs are unscanned here (E1), so every wave-51 rate is a probe-instant lower bound on the cohort's eventual escape-by-land count.

## Results

### Table 1 — outcome by seat at the wave-51 probe (n=14 blocked seats / 15 rows; tier B flags, tier M land stamps)

| Seat | Band | Zero-open? | Doubled? | Tier-M land (git clock) | Outcome at probe |
|---|---|---|---|---|---|
| git9 | E | yes | no | 01:00:08Z | **landed replacement**; blocked row held |
| git13 | F | yes | no | 00:58:50Z | **landed replacement**; blocked row held |
| git14 | F | yes | no | 00:58:53Z | **landed replacement**; blocked row held |
| git16 | F | yes | no | 00:59:06Z | **landed replacement**; blocked row held |
| git19 | F | yes | no | 00:58:58Z | **landed replacement**; blocked row held |
| git34 | W | yes | no | 01:00:10Z | **landed replacement**; blocked row held |
| git40 | S-only | yes | no | 01:00:13Z | **landed replacement**; blocked row held |
| git42 | F | yes | no | 00:59:18Z | **landed replacement**; blocked row held |
| git1 | E | no | yes | — | still blocked (censored) |
| git2 | A | no | yes | — | still blocked (censored) |
| git10 | A | no | yes | — | still blocked (censored) |
| git21 | S-only | no | yes | — | still blocked (censored) |
| git24 | A | no | yes | — | still blocked (censored) |
| git27 | F | no | yes | — | still blocked (censored) |

Outcome counts at the probe: E-land 8/14 seats = 57.1% (row gauge: 0/15 blocked rows resolved = 0%); censored for land 6/14 = 42.9%. E-unblock (own-row READY flip) 0 observed. Land share: 8/23 = 34.8% of brief landings (train basis 8/25 = 32.0%). Self-reading labelled: git16 is in E51 and this study is that seat's cycle470 refill (filed 01:12:16Z, E5) — a *further* routing after its wave-51 land, not the land counted here; the seat's inclusion rests on the brief's tier-B lists (E2/E3) and tier-M carrier (E4), not on this file.

### Table 2 — probe-endpoint rate by flag and HELP-age band (land and route kept apart)

| Band / measure | n | Landed (evidenced) | Rate |
|---|---:|---:|---|
| Zero-open blocked (Band Z) | 8 | 8 | 8/8 = 100.0% |
| Not zero-open blocked | 6 | 0 | 0/6 = 0% (censored) |
| Un-doubled blocked | 8 | 8 | 8/8 = 100.0% |
| Doubled blocked | 6 | 0 | 0/6 = 0% (censored) |
| F (fresh round-4) | 6 | 5 (git13,14,16,19,42) | 5/6 = 83.3% |
| E (wave-entry) | 2 | 1 (git9) | 1/2 = 50.0% |
| A (aged) | 3 | 0 | 0/3 = 0% |
| S-only (stock-era) | 2 | 1 (git40) | 1/2 = 50.0% |
| W (git34, age NIC) | 1 | 1 | 1/1 = 100.0% |
| **Total B51** | **14 seats / 15 rows** | **8 seats** | **land 8/14 = 57.1% seats; 0/15 = 0% rows resolved** |
| Blocked share at probe | 15 of 42 | — | 15/(claimed19+todo8+blocked15) = 35.7% |

Band sizes n<=6 are printed for completeness; the only stable readings are the flag splits (8/8 vs 0/6 twice), the totals, and the F-band leg median below. The duplicate 15th blocked row's seat is unscanned (E2), so headline rates are per seat and the row-gauge figure claimed is 0/15 resolved.

HELP→replacement-land legs, escaped seats (tier-M git clock, 2026-12-15; HELP windows E7):

| Seat | HELP window (B) | Land (M) | Leg range / bound (s) | Leg midpoint (s) |
|---|---|---|---|---|
| git13 | 2026-12-14T08:31:07Z-08:32:53Z | 00:58:50Z | 59157-59263 | 59210 |
| git14 | 2026-12-14T08:31:07Z-08:32:53Z | 00:58:53Z | 59160-59266 | 59213 |
| git19 | 2026-12-14T08:31:07Z-08:32:53Z | 00:58:58Z | 59165-59271 | 59218 |
| git16 | 2026-12-14T08:31:07Z-08:32:53Z | 00:59:06Z | 59173-59279 | 59226 |
| git42 | 2026-12-14T08:31:07Z-08:32:53Z | 00:59:18Z | 59185-59291 | 59238 |
| git9 | HELP before 2026-12-14T16:58:01Z probe (E) | 01:00:08Z | >= 28927 (weak bound) | — |
| git40 | stock swept 2026-12-14T08:52:39Z (S-only) | 01:00:13Z | >= 58054 (since sweep) | — |
| git34 | W, age NIC | 01:00:10Z | NIC | — |

Median F-band leg (n=5 midpoints, sorted 59210, 59213, **59218**, 59226, 59238): **59218 s** (16h26m58s), midpoint range 59210-59238 s. The five F legs sit within 28 s of each other (same HELP window, lands 28 s apart). Hub-clock legs are each within the cohort bracket +130…273 s higher (E4) — quoted only as a lag bound (hub-clock median bound 59348-59491 s), never relabelled onto the median. No median over all 8 escapers is claimed: git9 and git40 carry bounds only and git34 is NIC. Wave-49b's F-dominated median was 57414 s (n=5, 2026-12-15); the wave-51 F median is +1804 s later on the same windows, tier D.

### Table 3 — escape-by-land across the series (probe-instant readings; denominators as published per wave, never pooled)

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
| **wave-51** | **14 seats / 15 rows** | **8 (git9,13,14,16,19,34,40,42)** | **57.1% seats (0/15 rows)** | **this file (2026-12-15)** |

Cross-wave median escape-by-land rate = 7.7% (n=15 waves incl. wave-51's 57.1%, median of the stated rates, recomputed 2026-12-15, tier D; the median is unchanged for the fifth consecutive extension). Wave-51's 57.1% is the highest single-wave reading in the series (previous high 35.7% at waves 45/49) but is one landing wave on n=14 censored at the probe — it is not pooled with any other wave as if endpoints were jointly observed.

Cumulative distinct escapers (set arithmetic over cited readings, tier D, never a pooled rate): waves 43 {git1,10,21} ∪ 45 {git13,14,16,24,40} ∪ 47 {git19} ∪ 49 {git1,13,14,16,19} = 9/14 seats (64.3%, wave-50 adds 0 lands); wave-51 adds {git9,34,42} as new vs that union (git40 already escaped at wave-45; git13,14,16,19 repeat from wave-49) → **12/14 = 85.7%** distinct seats have now escaped by land in a cited reading; never-escaped = {git2, git27} (2/14). Zero blocked rows have left the list in any cited wave.

### Table 4 — wave-50 -> wave-51 deltas on the identical blocked list

| Measure | n | Value |
|---|---|---|
| Blocked stock | 15 rows / 14 seats -> 15 / 14 | identical seat lists (E3/E6) at a **fifth** consecutive probe (waves 45, 47, 49, 50, 51); 0 entries, 0 exits; stock age at probe end >= 58237 s from the 2026-12-14T08:52:39Z sweep |
| Probe counts | claimed34/todo8/blocked15 -> claimed19/todo8/blocked15 | total 57 -> 42 (−15); blocked unchanged at 15 (share 26.3% -> 35.7%); the claimed drop is the landing train leaving the pool (per-row read unscanned) |
| Doubles list | 13 seats -> 7 seats | dropped exactly the eight wave-51 escapers {git9,13,14,16,19,34,40,42}; added exactly {git21,24} (wave-50's routed pair); retained {git1,2,3,10,27}; doubled blocked seats 12 -> 6 |
| Zero-open list | 10 emptied seats (pre-refill) -> 25 seats (23 landed + 2 routing-out) | at wave-50 zero-open was the pre-land allocation; at wave-51 zero-open is the post-land reading again — the same word, opposite side of the land event, as at waves 49 vs 50 |
| Endpoint at probe | route 2/14, land 0/14 -> land 8/14 | wave-51 prints lands; wave-50 printed only routings in flight — comparing 14.3% (route) with 57.1% (land) as one series would mix endpoints |
| Scoped landed | >=1914 -> >=1937 | floor +23, exactly the brief's 23 new lands (tier B; floor, not a count — see Limits) |

### Deciding numbers (all recomputed 2026-12-15)

- **Seat land 8/14 = 57.1%; row resolution 0/15 = 0% — the widest two-gauge gap in the series.** The same probe that lands eight replacement rows for blocked seats still lists all 15 blocked rows. Counting landing-for-a-blocked-seat as row resolution would overstate escapes by 57.1 points against 0/15 rows — the exact two-gauge split the tree already owns (`tests/test_help_blocked_release_1210.py`, 2026-12-11).
- **Both probe flags partition the blocked set exactly, twice over — 8/8 vs 0/6.** Zero-open ∩ B51 = un-doubled B51 = the escaped 8; doubled ∩ B51 = not-zero-open B51 = the censored 6; intersection of the two flags on B51 is empty and no blocked seat is in neither set. Unlike wave-50, wave-51's zero-open set is defined by the lands themselves (23 landed + 2 routing-out, E2), so the zero-open coincidence is partly definitional downstream of landing; the doubles half is the same association as waves 45/47/49/50. Association only: the mechanism is hub-side (E1), the flags are probe-instant tier-B readings (E2), and the 15th row's seat is NIC.
- **Breadth, not just repeats, for the first time: cumulative distinct escapers 9/14 → 12/14.** Wave-51's 8 escapers include 3 seats never previously recorded escaping by land in a cited reading (git9, git34, git42) and 1 returning after wave-45 (git40); 4 repeat wave-49's set {git13,14,16,19}. Waves 43-49 added breadth slowly (union 9/14 after four readings); wave-51 adds +3 seats in one wave. Only git2 (A band) and git27 (F band) have never escaped — and both are doubled at this probe.
- **The doubles rotation is again exact.** D51 = (D50 \ {git9,13,14,16,19,34,40,42}) ∪ {git21,24}: every wave-51 escaper left the doubles list, and the only seats added are wave-50's routed pair — who are exactly two of the six seats that stay blocked at wave-51. A leader reading only the blocked list sees no change across five probes; the flag delta is the only place the cohort turns over, and it inverts each wave. (Association on n=14 at five probes; mechanism unscanned, E1; `doubles` semantics NIC.)
- **Age does not gate escape; the flag does.** The oldest band A (age 60496-60556 s at probe end) escapes 0/3; the fresh F band escapes 5/6 at 59423-59529 s; the NIC-age W seat git34 escapes 1/1; the E seat git9 escapes on a weak bound (>= 28927 s). F-band HELP→land median is 59218 s (n=5, tier M) — the F escapers needed ~16.4 h of HELP age before landing, so no young-HELP seat is evidenced escaping. With n=14, no band rate ranks bands; the flag, not the band, is the escape predicate at this probe.
- **The subset discrepancy does not move this read.** The brief counts 23 lands (git11,28 routing-out); the in-clone train carries 25 commits including both (E2/E4). Both excluded seats are un-blocked and un-doubled, so B51 ∩ L51 = 8 and the escape rate is 8/14 on either basis (only the land-share denominator moves: 8/23 = 34.8% brief, 8/25 = 32.0% train). This is the robust counterpart to git28's wave51b median flip (35.88 -> 86.23 min on the same subset choice, `studies/git28-seat-claim-age-distribution-wave51b-1214.md`, 2026-12-15): there the excluded rows were the median; here they are outside the cohort entirely.
- **No post-probe leg is measurable here, and none is needed for the headline.** Wave-51's lands are evidenced in-clone by tier-M carriers 130-273 s before the hub window (E4), so escape-by-land 8/14 is a probe reading, not a censored guess — unlike wave-50's 0/14. The six censored seats may still escape after the probe; their status is "not landed at this probe", not "never escapes".

## Findings

F1. **Wave-51 prints the series-high land escape: 8/14 blocked seats (57.1%), 0/15 rows resolved.** Previous high was 5/14 (35.7% at waves 45 and 49). The reading is evidenced on the land endpoint by tier-M carriers (E4) inside the [130, 273] s hub bracket — the first wave in this series where the escape count needs no follow-up re-read to be believed, only to be extended.

F2. **Row-level resolution is still 0/15 = 0% at a fifth consecutive identical probe.** No blocked row carries its own LANDED flip at probe (blocked15 still listed, E2/E3); the eight lands are on replacement rows. Pooling seat lands into row resolutions repeats the endpoint error the wave-12/wave-15 siblings pin — and at wave-51 the pool would overstate by 57.1 points, the largest overstatement yet available.

F3. **Routing/landing while blocked is the two-gauge reading, fifth probe running.** The probe names all eight escaped seats blocked after their replacement rows landed; the note gauge holds 0/15 exits; stock identical across waves 45, 47, 49, 50 and 51. Seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11); flow conservation — the stock changes only on release events on the blocked rows themselves, which this clone cannot read (E1).

F4. **Both probe flags perfectly partition the cohort — with the definitional caveat now on both halves.** Escaped = zero-open ∩ blocked = un-doubled blocked (8/8); censored = doubled blocked = not-zero-open blocked (0/6). At wave-51 zero-open is *defined* by the landing set, so its half of the coincidence is definitional; the doubles half repeats waves 45/47/49/50. The recipe uses the flags as a per-probe filing order with a falsifier, never as a causal claim (mechanism hub-side, E1; `doubles` semantics NIC).

F5. **Wave-51 adds breadth: 3 new distinct escapers, cumulative union 12/14 = 85.7%.** Against the waves-43/45/47/49 union (9/14), wave-51 adds git9, git34, git42 (git40 repeats from wave-45). The never-escaped remainder is exactly {git2, git27}, both doubled at this probe. Per-wave counts must never be summed (21.4 + 35.7 + 7.1 + 35.7 + 0 (route) + 57.1 mixes routes, lands and repeats); the union (85.7%) and the row gauge (0%) are the only cumulative readings, on their own gauges.

F6. **"Zero-open" flips side of the land event between waves 50 and 51, as between 49 and 50.** Wave-50: zero-open = emptied refill allocation, no git landing since BASE (pre-land). Wave-51: zero-open = 23 landed + 2 routing-out (post-land). A leader quoting "zero-open blocked seats escaped 8/8" (wave-51) and "routed 2/2" (wave-50) in one breath mixes a post-land observation with a pre-land routing rule.

F7. **The F-band clock is the only measurable HELP→land leg this wave, and it is tight.** Five F escapers: median 59218 s, range 59210-59238 s (28 s spread — one HELP window, one 92 s train). The other three escapers carry bounds (git9 >= 28927 s, git40 >= 58054 s since the stock sweep) or NIC (git34), so no all-8 median exists; quoting one would invent two points and a third. Tier discipline (M clock named, hub bracket [130, 273] s) is what keeps the 59218 s honest — wave-49b's 57414 s on the same windows is the +1804 s comparator.

## Ranked recipe: HELP-blocked seat recovery on a landing wave (scored; winner named)

Weights (same as the wave-6/12/15/16/22/24/29/43/45/47/49/50 siblings on this slug): seat utilisation 0.35, gauge correctness 0.25, measurability 0.20, cost/safety 0.20. Scores 1-5.

| Rank | Rule | Util. | Gauge | Meas. | Cost | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Treat HELP-blocked as seat-free: refill it whenever a claimable row exists, zero-open un-doubled blocked seats first (the current probe's flags, not last wave's escapees); count an escape only when the replacement row LANDS, re-read at the follow-up probe rather than the route instant; print routing as ROUTE and landing-for-a-blocked-seat as seat-escape, never as row RESOLVED; keep the blocked row held on its own notes (two gauges side by side).** Deciding numbers: wave-51 lands 8/14 = 57.1% seats with 0/15 rows resolved (series land median 7.7%, n=15 waves); escaped cohort exactly the zero-open un-doubled blocked seats (8/8 vs 0/6, partition with no remainder — F4 caveat); cumulative union reaches 12/14 = 85.7% with wave-51 adding git9,34,42 while the blocked list is identical across five probes (0 exits, stock age >= 58237 s); F-band HELP→land median 59218 s (n=5, tier M) prices the leg. | 5 | 5 | 4 | 4 | **4.60** |
| 2 | **Measure-only: per blocked seat print HELP origin band, probe at, replacement-row filed/land at, zero-open and double flags, and blocked status at each instant (probe, follow-up); file nothing extra.** Correct clocks and endpoint labels, but by itself it leaves the seat idle. Adopted as rule 1's instrumentation, never instead of it. | 3 | 5 | 5 | 3 | **3.90** |
| 3 (REJECTED) | **Count the seat's replacement land (or its route filing) as the blocked row's resolution (or as a row escape).** Deciding numbers against: would report 8/14 = 57.1% resolved against 0/15 rows landed — a 57.1-point overstatement; the probe still lists all 15 blocked rows after the lands; at wave-50 the same error on route filings would overstate by 14.3 points against 0 landed. | 5 | 1 | 4 | 2 | **3.20** |
| 4 (REJECTED) | **Wait for the HELP answer before giving the seat other work.** Deciding numbers against: contradicts H01 (`burst/KIT_PREAMBLE.txt:19`); all eight wave-51 escapes landed replacement rows while their blocked rows stood, none waited for an answer event; the 6 un-landed seats stayed censored at the probe. | 1 | 3 | 2 | 5 | **2.50** |
| 5 (REJECTED) | **Auto-release or reassign the blocked row when its seat lands a replacement (or is routed a refill).** Deciding numbers against: seat-free ≠ row-released (2026-12-11); flow conservation — the stock was identical (15 rows/14 seats) across waves 45, 47, 49, 50 and 51 while 8+ rows landed for blocked seats; the gate never reads a HELP block (`superleader/ready_note.py:84-104` recognises READY/LANDED/SEEN/FIX, no HELP kind), so a land cannot clear it. | 4 | 1 | 2 | 2 | **2.45** |

Arithmetic (weights 0.35/0.25/0.20/0.20): rule 1 = 1.75+1.25+0.80+0.80 = 4.60. Rule 2 = 1.05+1.25+1.00+0.60 = 3.90. Rule 3 = 1.75+0.25+0.80+0.40 = 3.20. Rule 4 = 0.35+0.75+0.40+1.00 = 2.50. Rule 5 = 1.40+0.25+0.40+0.40 = 2.45.

Winner: rule 1 — the only option that both uses the seat (utilisation 5: the eight zero-open un-doubled blocked seats are exactly the landed ones, and the refill predicate must be re-read each probe because the doubles list itself rotated between waves 50 and 51) and keeps the gauges separate (gauge 5: the land prints as seat-escape, the blocked row stays held until its own release event). Its measurability scores 4 (wave-50's rule 1 scored 3): wave-51 evidences the land legs in-clone (tier-M carriers, F median 59218 s n=5), though 3 of 8 escapers carry bounds/NIC only (F7). Rule 2's clocks are adopted as rule 1's instrumentation.

Measurable check for the winner (follow-up probe): for every HELP-blocked seat print HELP `at` (or band label), probe `at`, replacement-row filed `at` and land `at` (clock named: hub or git), zero-open flag, double flag, and the blocked row's status at each instant; re-read the escape count at the follow-up probe, not at the route filing. Rule 1 predicts: (a) the land-escape count is non-decreasing between the wave-51 probe and the follow-up if any of the six censored seats lands; (b) the next wave's escaped/routed cohort is again drawn from that probe's zero-open un-doubled blocked seats, not necessarily from wave-51's eight — wave-51's new escapers git9,34,42 were censored through wave-49; (c) the blocked-row stock changes only on release events on the blocked rows themselves. Falsifiers: (a) a blocked seat leaves the list with no release event on its own row — a phantom resolution (kit S01), not a rule win; (b) a blocked row lands with no DECIDED or repair note between HELP and LANDED — the mechanism claim is wrong; (c) at the follow-up probe a doubled blocked seat has escaped by land while an un-doubled zero-open blocked seat with claimable rows and filed replacement work has not, at two consecutive probes — the flag-split filing order is falsified.

## Limits / unscanned scope (stated honestly)

- Board fields (`claimed_at`, per-row HELP `at`/ground/round, per-row LANDED seconds, refill filing stamps beyond my own row, and every blocked-row status after the probe) are hub-side and unscanned (E1): "landed" rests on the brief's tier-B landing set (E2) corroborated by tier-M carriers (E4), and HELP→land legs are window ranges/bounds (E7), not per-row hub points.
- **Two clocks, never relabeled.** Hub window 01:02:25-01:03:16Z vs git carriers 00:58:43-01:00:15Z, cohort bracket [130, 273] s (E4). The 59218 s median is git-clock; the hub-clock equivalent is a +130…273 s bound (59348-59491 s), not measured. Per-seat hub pairing inside the 51 s window is unscanned.
- **Brief subset (n=23) vs in-clone train (n=25).** The brief counts git11,28 routing-out with no hub-landed flip; both carry train commits in-clone (E2/E4, corroborated by the git28 sibling). No blocked-seat number depends on the choice (neither seat is blocked — see Deciding numbers), but the land-share denominator does (34.8% vs 32.0%) and the hub classification mechanism itself is unscanned here.
- The probe instant beyond the window is unstamped: ages at window start vs end differ by 51 s and move no band; my 540 s filing lag (E5) is a refill lag for git16 alone, never the probe time. Filling stamps for the other 24 cycle470 refills are unscanned in this clone.
- 15 rows on 14 seats forces exactly one doubly-blocked seat by arithmetic, but no in-clone source names it (same bound as waves 43/45/47/49/50); if the brief's doubles list is exhaustive for two-row seats, the candidates are bounded to the 6 blocked ∩ doubled seats. Escape rates are therefore stated per seat; the row-gauge figure claimed is 0/15 resolved.
- "Doubles" semantics are unscanned (brief-tier word, undefined in-clone, 2026-12-14 precedent in Prior work): whether a doubled seat's second row is todo, claimed, landed or blocked is not read here; only set bounds on the flag are claimed. The perfect flag partition (F4) is association at n=14, and its zero-open half is partly definitional at a landing wave; neither flag is credited causally; the mechanism (refill loop eligibility) is hub-side (E1).
- Cross-wave comparison (waves 6-50) is cited from sibling studies with their own denominators and probe shapes, not re-measured here; rates are never pooled across waves, landing-wave and refill-wave endpoints are never pooled (Tables 3/4), and wave-32's blocked set (includes git41) differs from B51's 14 seats. Only the median over the cited land rates and the cumulative-union set arithmetic are recomputed (tier D, 2026-12-15). The scoped floor >=1937 (E2) is a tier-B floor at the probe instant, not a count of intervening lands; no finding rests on it beyond "23 new since 2026-12-15T01:02:24Z as briefed".
- The 6 censored seats may escape by unblock, route or land after the probe; neither endpoint is evidenced here. Their status is "not landed at this probe", not "not escaped". The 8 landed seats' blocked rows may yet resolve; their status is "seat escaped by land, row held", not "resolved".
- Sibling wave-51 studies on this same probe (git9,13,19,40 blocked recovery; git14,34,42 HELP escape; git11,12 claimed-to-land; git17,31,43,47,49 verdict timing; git18,28 claim age; git20 pulse; git33,46,48,50 FIX paths; git41,44,45 pace — allocation in this row's brief, 2026-12-15) are mostly absent from this checkout at write time; the git28 wave51b file (landed, different facet) is cited gap-only for the train clock (E4). Nothing of the absent siblings' is duplicated or anticipated; if their landed files read the same tier-B sets differently, the discrepancy belongs to the follow-up probe, not to silent edit of either file.
- Only the seats named in the brief are in scope; other seats' blocked→escape legs and non-study (engine/bot) rows are unscanned; the routing-out cadence that emptied git11,28 is engine/supervisor-side.
- This study is "study only" per the brief: it changes no other file, edits no blocked row, and owns no engine/bot behaviour. Its own seat's recovery (git16 in E51, this row as its cycle470 refill) is reported as a labelled tier-B/M/D reading (E2/E4/E5, Table 1 note), never scored as proof of the rule.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row t_261215011216d2af3d (fill25 cycle470, allocation git16 blocked-seat-recovery-wave51c): hub window 2026-12-15T01:02:25-01:03:16Z, 23 landed git plus git11,28 routing-out (proofs PASS); claimed19/todo8/blocked15; doubles git1,2,3,10,21,24,27; zero-open 25 seats; blocked15/14 HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1937 (23 new since 2026-12-15T01:02:24Z) | 2026-12-15 | tool (row brief) | Probe readings, blocked set, both flags, landed set, scoped base |
| S2 | `git log f6dfc33^..a2009ec` measured this run: 25 commits 2026-12-15T00:58:43-01:00:15Z (92 s), one per zero-open seat; escaper carriers listed in E4; HEAD `0497e03` | 2026-12-15 | tool (git measurement) | Tier-M land stamps, bracket [130, 273] s, freeze clock |
| S3 | `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (git28, 2026-12-15): same train priced on both bases; zero-open ∩ blocked14 = 8 {git9,13,14,16,19,34,40,42}; zero-open ∩ doubles 0/25; blocked ∩ doubles 6/14; bracket [130, 273] s | 2026-12-15 | tool (landed sibling, other facet) | Train corroboration, overlap cross-check |
| S4 | `studies/git21-blocked-seat-recovery-wave50-1214.md` (git21, 2026-12-15): wave-50 route 2/14 {git21,24}, land 0/14 evidenced, doubles 13, identical blocked15/14 list, series table waves 6-50, median 7.7% (n=13) | 2026-12-15 | tool | Preceding cohort, delta baseline, series, template |
| S5 | `studies/git16-blocked-seat-recovery-wave49b-1214.md` (git16, 2026-12-15): wave-49b 5/14 {git1,13,14,16,19}, median HELP→land 57414 s (n=5), F/A/S/E/W/U bands and HELP windows (E7), a/b/c cohort definition | 2026-12-15 | tool | This seat's prior round, bands/windows, cohort definition |
| S6 | `studies/git13-blocked-seat-recovery-wave49-1214.md` (git13, 2026-12-15) and `studies/git19-blocked-seat-recovery-wave49c-1214.md` (git19, 2026-12-15): same wave-49 5/14 cohort | 2026-12-15 | tool | Wave-49 sibling cohorts |
| S7 | `studies/git21-blocked-seat-recovery-wave43-1214.md` (git21, 2026-12-14): 3/14 {git1,10,21}; `studies/git13-blocked-seat-recovery-wave45-1214.md` (2026-12-14): 5/14 {git13,14,16,24,40}, stock sweep 2026-12-14T08:52:39Z, median stamped age 53113 s (n=11) | 2026-12-14 | tool | Cumulative-union inputs, stock-age baseline |
| S8 | `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14): escape endpoints land/unblock/route; censoring discipline | 2026-12-14 | tool | Endpoint definitions, censoring |
| S9 | `tests/test_help_blocked_release_1210.py` (2026-12-11) and `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11): seat-free ≠ row-released; status gauge vs decisive-note gauge | 2026-12-11 | tool | Two-gauge split, flow conservation |
| S10 | `burst/supervisor.py:102-106` (read 2026-12-15): `notes_of` drops the event `at`; `superleader/ready_note.py:84-104` (read 2026-12-15): `_kind_of` recognises READY/LANDED/SEEN/FIX — no HELP kind, the gate never reads a HELP block | 2026-12-15 | tool | NIC proof, gate mechanics |
| S11 | Row-id decode of t_261215011216d2af3d computed this run: filed 2026-12-15T01:12:16Z (540 s after hub window end); method `tests/test_fill23_claim_to_land_1210.py:145-151` (2026-12-10) | 2026-12-15 | tool (row-id decode) | My filing stamp, refill labelling |
| S12 | `burst/KIT_PREAMBLE.txt:19` (H01, read 2026-12-15) and `docs/MASTER_GOAL.md:3-5` (goal quote, read 2026-12-15); `tools/study_freshness_check.py` dating rules (60-day tool / 2-year method windows, read 2026-12-15) | 2026-12-15 | tool | The rule this study times; the board's own goal; freshness classes |

Dated tally: S1-S12 = 12 dated sources, 2026-12-10 to 2026-12-15, all inside the 60-day tool threshold at reference date 2026-12-15.

Foundational methods (not counted in the dated tally; proven math, any age): flow conservation (a stock changes only by entries minus exits); set arithmetic (blocked ∩ landed/zero-open/doubles sets, cumulative union 12/14); median of a stated n (F legs n=5 → 59218 s; series rates n=15 → 7.7%); elapsed-time arithmetic against stated bounds; 8/14 = 57.1%, 8/23 = 34.8%, 8/25 = 32.0%, 6/14 = 42.9%, 5/6 = 83.3%, 1/2 = 50.0%, 12/14 = 85.7%, 9/14 = 64.3%, 15/42 = 35.7%, 15/57 = 26.3%, 15/54 = 27.8%, intervals 51 / 92 / 130 / 273 / 540 / 591 / 1842 / 1893 / 58237 / 58777 / 59218 s.

## CHECK (this run, 2026-12-15)

`test -f studies/git16-blocked-seat-recovery-wave51c-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-blocked-seat-recovery-wave51c-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git16-blocked-seat-recovery-wave51c-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this study file added by this row. The pre-existing harness `opencode.json` modification (present on entry, 2026-12-15, measured before my first edit) is not row work, is reported here, is never staged, and is restored before commit — same precedent as the wave-49/50 siblings.

## FILES

studies/git16-blocked-seat-recovery-wave51c-1214.md (new, this file only)

Base HEAD at write time: `0497e03` (git28 wave51b landed on train tip `a2009ec`). Branch: this row's burst branch.
