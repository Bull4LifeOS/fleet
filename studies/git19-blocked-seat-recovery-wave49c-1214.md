# SL-GOAL study: git19 blocked-seat recovery wave-49c — HELP escape outcomes on the wave-49 third cohort (fill13 cycle467)

Slug: `git19-blocked-seat-recovery-wave49c-1214` · Seat: git19 · Row: t_261215003731adebea (SL-GOAL fill13, cycle467)

Study date: 2026-12-15. Censor clocks: wave-49 landing window 2026-12-15T00:31:16Z-00:31:43Z (13 rows, proofs PASS); wave-49 probe at cycle467 filing (brief tier-B counts; exact probe instant unscanned in this clone); my row filed 2026-12-15T00:37:31Z (tier-D row-id decode, 348 s after the window end); base floor scoped landed >=1914 (13 new since 2026-12-15T00:27:29Z).

FILES: studies/git19-blocked-seat-recovery-wave49c-1214.md (new, only changed file)

## STUDY note (FIRST-GO, written before the first code edit on this row)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this checkout (measured 2026-12-15: `ls tools/test_study_door.py` → no such file), so per the in-tree precedent (`studies/git19-blocked-seat-recovery-wave47-1214.md:11`, 2026-12-15) the note ships inside the deliverable and no door pass is claimed. DECIDED: no separate gates file — the brief allows only this one new study file, so the gates live in DONE-10/10 below and the CHECK output section; an extra file would itself fail DONE WHEN 3.

- **ASKS**: one dated-source study answering the git19 cycle467 allocation: blocked-seat recovery outcomes wave-49 third cohort (HELP escape; study only) — for the 14 HELP-blocked seats (15 blocked rows) at the wave-49 probe, which escaped (landed a replacement row / unblocked / routed) inside the wave-49 landing window 2026-12-15T00:31:16Z-00:31:43Z and which stayed blocked, how the escape cohort splits by the probe's zero-open/doubles flags and HELP-age bands, plus the ranked rule. Deliverable: this one new study file; no code, no engine/bot edits, no edit to any blocked row, no other study touched.
- **BEST**: reuse-after-audit, gap only. The mechanism is already owned: H01 (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-15) frees a blocked seat; the two-gauge split (status vs decisive note) is owned by `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11); the HELP-escape endpoints and censoring discipline by `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14); seat-free is not row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11); the wave-45 first-cohort and wave-47 cohorts by `studies/git13-blocked-seat-recovery-wave45-1214.md` (2026-12-14) and `studies/git19-blocked-seat-recovery-wave47-1214.md` (2026-12-15). Gap owned here: nobody has joined the wave-49 landing batch (13 lands, 2026-12-15T00:31:16Z-00:31:43Z) to the wave-49 blocked15 list as the third-cohort (wave49c) seat-level read — the wave-49 HELP-escape outcome table, its flag split (zero-open == landed list exactly this wave), its rotation against waves 45/47, and the extended cross-wave median. Sibling wave49 (git13) and wave49b (git16) allocations own their own files/angles and are cited by allocation only (absent from this checkout at write time, measured 2026-12-15: no `studies/*wave49*` file exists).
- **DATA**: Tier B = this row's brief (probe: claimed15 todo24 blocked15; doubles git2,3,9,10,21,24,27,34,40,42; zero-open git1,8,11,12,13,14,15,16,17,18,19,20,31; blocked15 rows / 14 seats: git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals; 13 rows landed git at 2026-12-15T00:31:16Z-00:31:43Z, seats git1,8,11,12,13,14,15,16,17,18,19,20,31, proofs PASS; scoped landed >=1914, 13 new since 2026-12-15T00:27:29Z). Tier M = in-clone commits measured 2026-12-15 (no per-seat wave-49 land commit in this clone; see E3). Tier D = set intersections, rates, elapsed arithmetic and my row-id filing decode, recomputed 2026-12-15. Hub `claimed_at`, per-row HELP `at`/ground/round, per-row land stamps, the probe instant and the duplicate 15th blocked row's seat are not in this clone (`burst/supervisor.py:102-106` drops the event `at`; no board export) — labelled unscanned.
- **PLAN**: (1) stand-down (slug free); (2) define escape endpoints and cohorts from the brief's blocked list and landing set; (3) build the wave-49 outcome table with n + rates/medians, flag and HELP-age band splits, and the 45→47→49 rotation; (4) ranked recipe with deciding numbers and a named winner; (5) limits/unscanned scope; (6) checker runs brief CHECK + freshness + full suite.
- **DONE-10/10**: file exists and is non-empty; question, method (row sets + time fields + bands), results table (n + medians/rates), ranked recipe with deciding numbers and a named winner, limits/unscanned scope all present; >=5 dated citations; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py` exits 0; `git status` shows only this file added (harness `opencode.json` edit restored, never staged); full suite green.

Stand-down: `studies/git19-blocked-seat-recovery-wave49c-1214.md` did not exist before this round (verified 2026-12-15; no `*wave49*` file in `studies/` in this worktree). No earlier study owns this slug. Suffix `c` denotes the third parallel cohort on the wave-49 event (git13 wave49 first, git16 wave49b second, this file third), per the wave-45/45b/45c precedent (`studies/git13-blocked-seat-recovery-wave45-1214.md:14`, 2026-12-14) — not a later wave.

## Question

At the wave-49 probe (cycle467 filing, 2026-12-15), the brief states blocked15 rows on 14 seats = git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (HELP originals) and zero-open = git1,8,11,12,13,14,15,16,17,18,19,20,31, exactly the 13 seats that landed at 2026-12-15T00:31:16Z-00:31:43Z. **For a seat that is HELP-blocked, what is its wave-49 recovery outcome — did it escape (land a replacement row, unblock, or get routed) or stay blocked — and what rule should a leader run first?** Sub-questions: (a) of the 14 blocked seats at probe, how many land a replacement row inside the wave-49 window (escape-by-land) vs stay censored? (b) what share of wave-49 landings are escape lands, and does the cohort split by the probe's zero-open/doubles flags? (c) how does the wave-49 escape cohort rotate against waves 45 and 47, and does landing while blocked refute recovery or is it the expected two-gauge reading?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask (`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked row does not count as open and the seat reads zero-open while still holding the blocked row (two-gauge split, `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). An escape is defined three ways, kept separate because they are not the same event (`studies/git24-help-escape-resolution-rate-wave6-1214.md`, 2026-12-14): **land** (a LANDED event on a replacement row while the blocked row stays held), **unblock** (a READY flip on the blocked row itself), **route** (the seat is refilled with a replacement row while the blocked row still stands). "Doubles" is the brief's word and is undefined in-clone (`studies/git13-blocked-seat-recovery-wave45-1214.md:31`, 2026-12-14), so only set arithmetic on the flag is claimed here.

One-line answer: **wave-49 shows 5 escapes by land out of 14 blocked seats — git1, git13, git14, git16, git19 (5/14 = 35.7% seat escape-by-land; 5/13 = 38.5% of wave-49 landings were HELP-escape lands) — exactly the blocked seats that are zero-open and exactly the blocked seats that are not doubled (5/5 vs 0/9 on both probe flags), while 0 of the 15 blocked rows resolved and the other 9 blocked seats stayed blocked at the probe (censored, not refuted). DECIDED: treat HELP-blocked as seat-free, refill zero-open un-doubled blocked seats first at the naming probe, count an escape only when the replacement row LANDS and re-read it at the follow-up probe — ranked recipe rule 1 below.**

## Prior work read (named, read 2026-12-15 before writing)

1. `burst/KIT_PREAMBLE.txt:19` (H01, read 2026-12-15) — "Fill idle agents and open rows now; a READY or blocked row frees its seat, not its assignee." The rule this study times and scores.
2. `studies/git19-blocked-seat-recovery-wave47-1214.md` (git19, 2026-12-15, read in full this run) — the direct predecessor on this slug: wave-47 escape-by-land 1/14 (git19, the sole un-doubled blocked seat), identical blocked14 list, cross-wave median 7.7% (n=10). Reused for structure, bands and the retention join; extended here with waves 45/49 readings.
3. `studies/git13-blocked-seat-recovery-wave45-1214.md` (git13, 2026-12-14, read in full this run) — wave-45 cohort on the identical blocked14 list: escape-by-land 5/14 (git13,14,16,24,40), exactly the zero-open un-doubled blocked seats (5/5 vs 0/9 both flags), 0/15 rows resolved, HELP-age bands F/A/S/E/W with stamped ages, median stamped age 53113 s (n=11). Reused for the flag discipline, the age-band carry and the rotation join.
4. `studies/git19-blocked-seat-recovery-wave32-1214.md` (git19, 2026-12-14) — wave-32 cohort: 3/15 escaped (git2,14,19), fresh 3/3 vs aged 0/12; supplies the latest wave-32 probe bound (2026-12-14T19:41:26Z) used for the HELP-age lower bound.
5. `studies/git16-blocked-seat-recovery-wave36-1214.md` (git16, 2026-12-14) — wave-36 cohort: 0/13 escaped; cross-wave table through wave-36.
6. `studies/git13-blocked-seat-recovery-wave29-1214.md` (git13, 2026-12-14) — wave-29 multi-instant reading (probe 23.1% → clone-newest 38.5% over ~2 h): the reason every wave-49 rate here is labelled a censored probe-instant lower bound, with post-probe growth unscanned in this clone.
7. `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11) — owns the status-gauge vs decisive-note split. Reused for the two-gauge reading.
8. `tests/test_help_blocked_release_1210.py` (2026-12-11) — Finding 5: seat-free is not row-released. Reused as the mechanism proof.
9. `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14) — owns the escape-endpoint definitions (land/unblock/route) and censoring discipline.
10. `tests/test_fill23_claim_to_land_1210.py:145-151` (2026-12-10) — row-id filing decode method (first 12 digits as YYMMDDHHMMSS UTC), used tier-D for my own filing stamp.

## Evidence availability (measured 2026-12-15)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board fields (`claimed_at`, per-row HELP `at`/ground/round, assignee, per-row land `at` instant, per-row filed instants, probe instant) are hub-side, not exported to this clone | `burst/supervisor.py:102-106` (fresh GET drops event `at`); measured 2026-12-15 |
| E2 | Wave-49 probe (tier B): claimed15 todo24 blocked15; blocked15 rows / 14 seats = git1,2,9,10,13,14,16,19,21,24,27,34,40,42; doubles git2,3,9,10,21,24,27,34,40,42; zero-open git1,8,11,12,13,14,15,16,17,18,19,20,31; scoped landed >=1914 (13 new since 2026-12-15T00:27:29Z) | brief of row t_261215003731adebea (2026-12-15), tier-B hub reading |
| E3 | Wave-49 landing window 2026-12-15T00:31:16Z-00:31:43Z: 13 rows landed (seats git1,8,11,12,13,14,15,16,17,18,19,20,31; proofs PASS). 0 commits in `git log --all` fall inside the window (measured 2026-12-15); nearest after is `62bd8ef` 2026-12-15T00:31:54Z (a wave-44 study commit, not identified here as a wave-49 carrier); HEAD `9f8ddf0` committer 2026-12-15T00:29:08Z predates the window — per-seat land stamps and carrier hashes are unscanned here | brief (tier B) + `git log --all --format='%h %cI %s'`, measured 2026-12-15, tier M for the absence |
| E4 | Blocked set ∩ landing set = {git1,git13,git14,git16,git19} (5 seats); free-seat landings = {git8,git11,git12,git15,git17,git18,git20,git31} (8 seats); zero-open list = landing list exactly (13/13) | derived (D) from E2, recomputed 2026-12-15 |
| E5 | My own row t_261215003731adebea filed 2026-12-15T00:37:31Z (348 s after the window end 00:31:43Z) — a post-wave-49 refill of the emptied git19 seat, not a wave-49 landing | row-id decode, measured this run (tier D; method `tests/test_fill23_claim_to_land_1210.py:145-151`, 2026-12-10) |
| E6 | The blocked14 list is identical at waves 45, 47 and 49 (retention 14/14 wave-47→wave-49, 0 new seats, 0 exits); all 14 were already in the wave-32 blocked15 at probe ∈ [2026-12-14T19:33:10Z, 19:41:26Z] | `studies/git13-blocked-seat-recovery-wave45-1214.md:52-53` (2026-12-14), `studies/git19-blocked-seat-recovery-wave47-1214.md:47,50` (2026-12-15) joined to E2, tier D, recomputed 2026-12-15 |
| E7 | HELP-age band stamps carried from wave-45 (F fresh round-4 HELP 08:31-08:33Z on 2026-12-14; A aged 08:14-08:15Z; S stock-era swept 08:52:39Z; E entries git1/git9; W git34 age NIC), median stamped age 53113 s at the wave-45 window start (n=11 stamped rows) | `studies/git13-blocked-seat-recovery-wave45-1214.md:111-122` (2026-12-14), shifted by the recomputed 4443 s wave-45→wave-49 interval (tier D) |

## Method

Row sets (all dates 2026-12-15 unless stated):

- **Blocked cohort B49** (n=14 seats / 15 rows, the open HELP rows at the wave-49 probe): git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (E2). The duplicate 15th blocked row sits on one of these 14 seats; which seat is unscanned (E1). These are the seats whose recovery is measured.
- **Landing set L49** (n=13 seats/rows): git1,8,11,12,13,14,15,16,17,18,19,20,31 landed 2026-12-15T00:31:16Z-00:31:43Z, proofs PASS (E2/E3).
- **Escaped-by-land cohort E49** (n=5 seats): B49 ∩ L49 = {git1,git13,git14,git16,git19} (E4) — each landed a replacement row inside the window while its blocked row stayed held at the probe.
- **Stayed-blocked cohort SB49** (n=9 seats): git2,9,10,21,24,27,34,40,42 — in B49, no landing in L49 (censored at the probe), not refuted.
- **Free-seat landings F49** (n=8 seats): git8,11,12,15,17,18,20,31 — wave-49 landings by zero-open seats holding no blocked row (E4).
- **Precedent cohorts (cited, not duplicated):** waves 6,12,16,22,23,24,30,32,36 (via the wave-47 file, 2026-12-15), wave-45 (git13 file, 2026-12-14), wave-47 (git19 file, 2026-12-15). Wave-29's multi-instant and waves 38/43's routed (not landed) readings are cited for shape only and kept out of the land-endpoint median.

Time fields:

- `HELP_at` — hub-side; only cohort windows/bands are available (E1/E7), so HELP→land legs are reported as guaranteed lower bounds and shifted band ranges, labelled. Per-row `at` is unscanned.
- `land_at` — the wave-49 landing window 2026-12-15T00:31:16Z-00:31:43Z (E2/E3, tier B). Per-row land stamps are not in this clone (E3); the window bounds are the tier-B reading.
- `probe_at` — the cycle467 filing probe of 2026-12-15 (E2); exact instant unscanned in this clone. The only dated bracket used is window-end → my filing = 348 s (E5), labelled as a filing lag, never as the probe instant.
- `base_at` — 2026-12-15T00:27:29Z, the scoped-landed floor start to which the brief adds 13 lands (E2); window start is 227 s after it (tier D).
- Derived legs (recomputed 2026-12-15): HELP→land lower bounds for every B49 seat >= 4h49m50s (wave-32 latest probe bound 2026-12-14T19:41:26Z → window start 2026-12-15T00:31:16Z; E6 places all 14 seats in B32). Wave-45→wave-49 window-start interval = 4443 s, shifting the wave-45 median stamped HELP age 53113 s to >= 57556 s (15.99 h, n=11 stamped rows, tier-D shift of E7). Wave-49 landing span = 27 s for 13 lands; mean inter-land gap = 27/12 = 2.25 s (tier D, from window bounds; per-seat median gap unscanned, E3). Window end → my filing = 348 s (E5).

Bands (by the brief's per-seat probe flags, then by carried HELP-age cohort — same shape as the wave-45/47 siblings so cohorts are comparable):

- Band Z (zero-open at probe): B49 ∩ zero-open = {git1,git13,git14,git16,git19}, n=5 — exactly E49 (the zero-open list equals L49 exactly this wave, E4).
- Band D (doubled at probe): B49 ∩ doubles = {git2,git9,git10,git21,git24,git27,git34,git40,git42}, n=9 = exactly SB49; B49 \ doubles = {git1,git13,git14,git16,git19}, n=5 — also exactly E49. At wave-49 the three predicates (landed in-window, zero-open, un-doubled) coincide on the blocked seats, as at wave-45; at wave-47 only the un-doubled predicate coincided (n=1). Association only, never promoted to cause (see Limits): the flags are probe-instant tier-B readings taken at a filing after the window, and the 15th row's seat is NIC.
- Band F/A/S/E/W (HELP-age cohorts carried from wave-45, E7): F n=6 seats (git13,14,16,19,27,42), A n=3 (git2,10,24), S-only n=2 (git21,40), E n=2 (git1,9), W n=1 (git34, age NIC); the 15th row (seat + stamp NIC) is excluded from seat-level age bands.

Censoring: a seat with no landing observed by the probe is censored at probe (leg >= probe − HELP), never counted as zero or as a point, per `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14). Post-probe legs are unscanned here (E3: 0 in-window carrier commits), so every wave-49 rate is a probe-instant lower bound on the cohort's eventual escape-by-land count — the wave-29 lesson (probe 23.1% → 38.5% over ~2 h, `studies/git13-blocked-seat-recovery-wave29-1214.md`, 2026-12-14).

## Results table

Wave-49 outcome by seat (n=14 blocked seats at the wave-49 probe; flags tier B, age bands carried tier D):

| Seat | HELP-age band | Zero-open? | Doubled? | In L49? | Outcome at probe |
|---|---|---|---|---|---|
| git1 | E | yes | no | yes | **escape-by-land** (replacement row landed in window); blocked row still held |
| git13 | F | yes | no | yes | **escape-by-land**; blocked row still held |
| git14 | F | yes | no | yes | **escape-by-land**; blocked row still held |
| git16 | F | yes | no | yes | **escape-by-land**; blocked row still held |
| git19 | F | yes | no | yes | **escape-by-land**; blocked row still held (this study is that seat's post-wave refill, E5 — self-reading labelled) |
| git2 | A | no | yes | no | still blocked (censored) |
| git9 | E | no | yes | no | still blocked (censored) |
| git10 | A | no | yes | no | still blocked (censored) |
| git21 | S-only | no | yes | no | still blocked (censored) |
| git24 | A | no | yes | no | still blocked (censored) |
| git27 | F | no | yes | no | still blocked (censored) |
| git34 | W | no | yes | no | still blocked (censored; age NIC) |
| git40 | S-only | no | yes | no | still blocked (censored) |
| git42 | F | no | yes | no | still blocked (censored) |

Counts (n=14 seats): E-land 5 (35.7%), censored 9 (64.3%). Row gauge: 0/15 blocked rows resolved at the probe (0.0%) — every blocked row is still listed after the window (E2). Row-level escape bound: 5/15 = 33.3% of blocked rows have a seat that landed a replacement; the duplicate row's seat is unscanned (E1), so the seat rate is the headline. E-unblock 0 observed; E-route-without-land 0 observed in-window.

Wave-49 landings composition (n=13 lands, 2026-12-15T00:31:16Z-00:31:43Z, span 27 s): HELP-escape lands 5 (git1,13,14,16,19) = 38.5%; free-seat lands 8 (git8,11,12,15,17,18,20,31) = 61.5%. Landed seats reading zero-open at probe: 13/13 (the zero-open list is the landed list exactly; no wave-45-style "still covered" exception this wave).

Wave-49 outcome by band:

| Band | Blocked seats at probe | In landing set | Escape-by-land | Escape rate |
|---|---|---|---|---|
| Zero-open blocked (Band Z) | git1,13,14,16,19 (n=5) | 5 | 5 | 5/5 = 100.0% |
| Not zero-open blocked | n=9 | 0 | 0 (censored) | 0/9 = 0% |
| Un-doubled blocked | n=5 | 5 | 5 | 5/5 = 100.0% |
| Doubled blocked | n=9 | 0 | 0 (censored) | 0/9 = 0% |
| F (fresh round-4, HELP 2026-12-14T08:31-08:33Z) | git13,14,16,19,27,42 (n=6) | git13,14,16,19 | 4 | 4/6 = 66.7% |
| E (wave-entry) | git1,9 (n=2) | git1 | 1 | 1/2 = 50.0% |
| A (aged, HELP 2026-12-14T08:14-08:15Z) | git2,10,24 (n=3) | 0 | 0 | 0/3 = 0% (censored) |
| S-only (stock-era, swept 2026-12-14T08:52:39Z) | git21,40 (n=2) | 0 | 0 | 0/2 = 0% (censored) |
| W (git34, age NIC) | n=1 | 0 | 0 | 0/1 = 0% (censored) |
| **Total B49** | **14 seats / 15 rows** | **5 seats** | **5** | **5/14 = 35.7% seats; 0/15 = 0% rows resolved** |

Band sizes n<=6 are printed for completeness; the only stable readings are the flag splits (5/5 vs 0/9, twice over) and the totals. Median stamped HELP age carried to wave-49 is a lower bound over stated band ranges (>= 57556 s, 15.99 h, n=11 stamped rows), not a measured per-row duration.

Cross-wave escape-by-land comparison (land endpoint only; rates cited from sibling studies 2026-12-14/2026-12-15; median recomputed 2026-12-15, tier D):

| Wave | Blocked seats | Escape-by-land | Rate | Source |
|---|---|---|---|---|
| wave-6 | 12 | 3 (git2,21,24) | 25.0% | `studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14) |
| wave-12 | 13 | 1 (git40) | 7.7% | `studies/git16-blocked-seat-recovery-wave36-1214.md` (2026-12-14) |
| wave-16 | 13 | 1 (git13) | 7.7% | `studies/git16-blocked-seat-recovery-wave36-1214.md` (2026-12-14) |
| wave-22 | 13 | 2 (git13, git14) | 15.4% | `studies/git19-blocked-seat-recovery-wave32-1214.md` (2026-12-14) |
| wave-23 | 13 | 1 (git19) | 7.7% | `studies/git19-blocked-seat-recovery-wave32-1214.md` (2026-12-14) |
| wave-24 | 13 | 1 (git16) | 7.7% | `studies/git16-blocked-seat-recovery-wave36-1214.md` (2026-12-14) |
| wave-30 | 13 | 0 | 0.0% | `studies/git16-blocked-seat-recovery-wave36-1214.md` (2026-12-14) |
| wave-32 | 15 | 3 (git2,14,19) | 20.0% | `studies/git19-blocked-seat-recovery-wave32-1214.md` (2026-12-14) |
| wave-36 | 13 | 0 | 0.0% | `studies/git16-blocked-seat-recovery-wave36-1214.md` (2026-12-14) |
| wave-45 | 14 | 5 (git13,14,16,24,40) | 35.7% | `studies/git13-blocked-seat-recovery-wave45-1214.md` (2026-12-14) |
| wave-47 | 14 seats / 15 rows | 1 (git19) | 7.1% seats (6.7% rows) | `studies/git19-blocked-seat-recovery-wave47-1214.md` (2026-12-15) |
| wave-49 (this file, third cohort) | 14 seats / 15 rows | 5 (git1,13,14,16,19) | **35.7% seats (33.3% rows)** | this file (2026-12-15) |

Cross-wave median escape-by-land rate = 7.7% (n=12 waves, median of the stated rates, recomputed 2026-12-15; unchanged from the wave-47 n=10 median). Wave-49's 35.7% ties wave-45 as the series-high probe-instant reading on an n=14 denominator and is 4.6× that median (35.7/7.7, tier D). Wave-29 (probe 23.1% → 38.5% post-probe, 2026-12-14) and waves 38/43 (routed, not landed) are excluded from this median: different instants/endpoints, never pooled.

Deciding numbers (all recomputed 2026-12-15):

- **Seat escape 5/14 = 35.7%; row resolution 0/15 = 0%.** The same probe that empties five blocked seats by landing replacement rows still lists all 15 blocked rows. Counting the seat route as row resolution would overstate the rate by 35.7 points against 0/15 rows — the exact two-gauge split the tree already owns (`tests/test_help_blocked_release_1210.py`, 2026-12-11).
- **Both probe flags coincide perfectly with escape on B49 — 5/5 vs 0/9, twice.** B49 ∩ zero-open = B49 \ doubles = B49 ∩ L49 = {git1,git13,git14,git16,git19}. The doubles list shrank wave-47→wave-49 from 14 seats to 10 (git2,3,9,10,21,24,27,34,40,42); the five seats that left the doubles list are exactly the five escapers. Association only (see Limits): flags are post-window probe readings, the mechanism is hub-side (E1), and zero-open == landed-list exactly this wave, so neither flag is credited causally.
- **The stock did not move.** Identical 15-row/14-seat blocked lists at waves 45, 47 and 49 (E6): retention 14/14 wave-47→wave-49 (100%, 0 new seats, 0 exits), and 14/15 from wave-32 (93.3%, sole exit git41). Every blocked seat's HELP age at the window is >= 4h49m50s (carried median stamped age >= 57556 s); five seats escaped, zero rows left.
- **The escape cohort rotates with a repeat core.** Wave-45 {git13,14,16,24,40}, wave-47 {git19}, wave-49 {git1,13,14,16,19}: wave-45 ∩ wave-49 = {git13,git14,git16} (3 repeats), wave-49-only vs wave-45 = {git1,git19}, and git19 has now escaped by land at waves 23, 32, 47 and 49. Across waves 45+47+49 (land endpoint only), 7/14 = 50.0% of blocked seats have escaped by land at least once while 0/15 rows resolved at any of the three probes. The refill predicate is the current probe's flags, not last wave's escapers — git24 and git40 escaped at wave-45 and are censored at wave-49.
- **Age band does not predict; flags do (association).** F band 4/6 escaped, E 1/2, A 0/3, S-only 0/2, W 0/1 — small-n bands spanning both outcomes, while both flag splits are perfect. git1 (E, entry-censored age) escaping and git27/git42 (F) staying censored break any fresh-only reading, as wave-47's aged-only escape did.
- **Wave throughput is majority recovery work this wave.** 5/13 = 38.5% of wave-49 lands are HELP-escape lands; 8/13 (61.5%) are free-seat work. Reading lands-per-wave as recovery overstates blocked-cohort recovery against the seat rate (38.5% vs 35.7% — close this wave because the denominators nearly coincide; the gauges still measure different things).
- **Blocked share at probe rose as the board drained.** 15/(claimed15+todo24+blocked15) = 15/54 = 27.8% blocked at wave-49 vs 24.2% at wave-47 (15/62) and 25.4% at wave-45 (15/59) — the blocked stock is constant while claimed/todo fall, so its share grows without any new blocked seat (E6).

## Findings

F1. **Series-high probe reading, still censored.** 5/14 blocked seats escaped by land in-wave (35.7%, tying wave-45; cross-wave median 7.7%, n=12 waves), with 0/15 rows resolved. Post-probe growth is unscanned in this clone (E3), so 35.7% is a probe-instant lower bound, not the cohort's final rate — wave-29 grew +15.4 points post-probe on tier-M legs (2026-12-14).

F2. **Escape-by-land is the only endpoint observed in wave-49.** No own-row READY flip (unblock) and no route-without-land is evidenced for any B49 seat at the probe. Endpoint labels stay separate or the rate is meaningless.

F3. **Landing while blocked is the two-gauge reading, not a contradiction.** The probe names all five escapees blocked after their replacement rows landed in-window; the note gauge holds 0/15 exits; the stock is identical across waves 45/47/49. Seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11).

F4. **Both probe flags perfectly coincide with the escape cohort — 5/5 zero-open, 5/5 un-doubled, 0/9 on each complement — the cleanest repeat of the wave-45 split.** Same axis as waves 15/22/29/38/43/45/47; observed association on n=14 at one post-window probe, mechanism unscanned (E1), flags coinciding with each other and with the landed list (13/13), so neither flag alone can be credited and no causal claim is made.

F5. **The escape cohort rotates around a repeat core.** {git13,git14,git16} repeat from wave-45; {git1} is new since wave-45; {git19} repeats from wave-47 (and waves 23/32); {git24,git40} escaped at wave-45 and are censored here. Cumulative distinct land-escapers across waves 45/47/49: 7/14 = 50.0% of seats, 0 rows resolved at any probe. A leader who only refills yesterday's escape seats misses this wave's cohort.

F6. **Wave-49 throughput is 38.5% recovery work, and zero-open is the landed list exactly.** 13/13 landed seats read zero-open at the probe (no "still covered" exception as at wave-45). A post-land zero-open reading is therefore the norm this wave, not a guarantee of it.

F7. **The wave-49 measurement ceiling is the hub window itself.** With 0 carrier commits in-clone inside the 27 s window (E3), per-row ordering, filed→land legs and post-probe growth are all NIC. Any follow-up read needs hub stamps or the pushed carrier commits, re-read at a named later instant.

## Ranked recipe: HELP-blocked seat recovery on a landing wave (scored; winner named)

Weights (same as the wave-6/12/15/16/22/24/29/45/47 siblings on this slug): seat utilisation 0.35, gauge correctness 0.25, measurability 0.20, cost/safety 0.20. Scores 1-5.

| Rank | Rule | Util. | Gauge | Meas. | Cost | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Treat HELP-blocked as seat-free: at the probe that names a seat, refill it whenever a claimable row exists, zero-open un-doubled blocked seats first (the current probe's flags, not last wave's escapees); count an escape only when the replacement row LANDS, re-read at the follow-up probe rather than the land instant; print it as ROUTE, never as RESOLVED; keep the blocked row held on its own notes (two gauges side by side).** Deciding numbers: wave-49 escapes 5/14 = 35.7% (series median 7.7%, n=12), cohort exactly the zero-open un-doubled blocked seats (5/5 vs 0/9 on both flags); 0/15 rows resolved and the stock identical across waves 45/47/49 (0 exits, HELP age >= 4h49m50s each); cohort rotated vs wave-45 ({git24,git40} out, {git1,git19} in); 5/13 = 38.5% of wave output was escape lands; post-probe growth NIC here (wave-29 grew 23.1% → 38.5%), so the follow-up re-read is mandatory, not optional. | 5 | 5 | 4 | 4 | **4.60** |
| 2 | **Measure-only: per blocked seat print HELP origin band, probe `at`, replacement-row filed/land `at`, zero-open and double flags, and blocked status at each instant; file nothing extra.** Correct clocks and endpoint labels, leaves seats idle. Adopted as rule 1's instrumentation, never instead of it. | 3 | 5 | 5 | 3 | **3.90** |
| 3 (REJECTED) | **Count the seat's route land as the blocked row's resolution.** Deciding numbers against: would report 5/14 = 35.7% resolved against 0/15 rows; the probe still lists all 15 blocked rows after the window. | 5 | 1 | 4 | 2 | **3.20** |
| 4 (REJECTED) | **Wait for the HELP answer before giving the seat other work.** Deciding numbers against: contradicts H01 (`burst/KIT_PREAMBLE.txt:19`, 2026-12-15); all five wave-49 escapes landed replacement rows while blocked, aged >= 4h49m50s, none waited for an answer event; the 9 censored seats stayed censored at the probe. | 1 | 3 | 2 | 5 | **2.50** |
| 5 (REJECTED) | **Auto-release or reassign the blocked row when its seat lands a replacement.** Deciding numbers against: seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11); flow conservation — the stock was identical (15 rows/14 seats) across waves 45, 47 and 49 while dozens of rows landed. | 4 | 1 | 2 | 2 | **2.45** |

Arithmetic (weights 0.35/0.25/0.20/0.20): rule 1 = 1.75+1.25+0.80+0.80 = 4.60. Rule 2 = 1.05+1.25+1.00+0.60 = 3.90. Rule 3 = 1.75+0.25+0.80+0.40 = 3.20. Rule 4 = 0.35+0.75+0.40+1.00 = 2.50. Rule 5 = 1.40+0.25+0.40+0.40 = 2.45.

Winner: rule 1 — the only option that both uses the seat (utilisation 5: the five zero-open un-doubled blocked seats are exactly the ones that escaped, and the refill predicate must be re-read each probe because the cohort rotates) and keeps the gauges separate (gauge 5: the land prints as ROUTE, the blocked row stays held until its own release event).

Measurable check for the winner (follow-up probe): for every HELP-blocked seat print HELP `at` (or band label), probe `at`, replacement-row filed `at` and land `at` (or worktree-created proxy, labelled), zero-open flag, double flag, and the blocked row's status at each instant; re-read the escape count at the follow-up probe, not at the land instant. Rule 1 predicts: (a) the escape count is non-decreasing between the wave-49 probe and the follow-up (wave-29 shape); (b) the next wave's escape cohort is again drawn from that probe's zero-open un-doubled blocked seats, not necessarily from {git1,13,14,16,19}; (c) the blocked-row stock changes only on release events on the blocked rows themselves. Falsifiers: (a) a blocked seat leaves the list with no release event on its own row — a phantom resolution (kit S01), not a rule win; (b) the flag split inverts (doubled/closed blocked seats escape while zero-open un-doubled seats stay censored with filed replacement work at two consecutive probes) — rule 1's refill predicate is wrong for that seat, investigate as a dead seat (kit S06); (c) a blocked-row count that falls without a resolution event on the blocked row itself refutes the two-gauge split (F3).

## Limits / unscanned scope (stated honestly)

- Board fields (`claimed_at`, per-row HELP `at`/ground/round, per-row LANDED seconds, per-row filed instants of the 13 wave-49 rows, the probe instant, and every blocked-row status after the probe) are hub-side and unscanned (E1): "landed" rests on the brief's 27 s hub window (tier B) plus set arithmetic, not on a board stamp or carrier commit read in this clone.
- The wave-49 carrier commits are absent inside the window in this clone (`git log --all`: 0 commits in 2026-12-15T00:31:16Z-00:31:43Z, measured 2026-12-15; nearest after `62bd8ef` 2026-12-15T00:31:54Z is a wave-44 study commit, HEAD `9f8ddf0` 2026-12-15T00:29:08Z predates the window, E3). No per-row ordering, no filed→land leg, and no post-probe growth (the wave-29 second/third instants) is measurable here; 35.7% is a censored probe-instant lower bound on the cohort's eventual escape-by-land count.
- The probe instant is unstamped in the brief: the 348 s window-end → my-filing interval (E5) is a filing lag, not the probe time, and no hub→probe lag is claimed for wave-49. Flag readings are therefore post-window probe readings (filing at 2026-12-15T00:37:31Z, tier D); whether zero-open/doubles status preceded the lands or resulted from them is unscanned — the perfect flag coincidence (F4) is an association on n=14, with the two flags and the landed list coinciding, so neither flag is credited causally.
- 15 rows on 14 seats forces exactly one doubly-blocked seat by arithmetic, but no in-clone source names it; band rates are stated per seat for flags and per seat for carried age bands, whose W row carries no age. The row-level escape bound (5/15 = 33.3%) assumes the escapers' landed rows are replacement rows distinct from their held blocked rows, per the two-gauge reading.
- "Doubles" semantics are unscanned (brief-tier word, undefined in-clone, 2026-12-14 precedent): whether a doubled seat's second row is todo, claimed, landed or blocked is not read here; the doubles list's shrinkage wave-47→wave-49 (14 → 10 seats, the five escapers leaving it) is reported as set arithmetic only, not interpreted as a mechanism. The brief's doubles list includes git3 (not blocked); no finding rests on git3.
- The 9 censored seats may escape by unblock, route or land after the probe; neither endpoint is evidenced here. Their status is "not escaped by land in-window", not "not escaped".
- Cross-wave comparison (waves 6,12,16,22,23,24,30,32,36,45,47) is cited from sibling studies (2026-12-14/2026-12-15) with their own denominators and probe shapes, not re-measured here; rates are never pooled across waves, wave-32's blocked set (includes git41) differs from B49's 14 seats, and wave-29/waves 38/43 (multi-instant / routed endpoints) are excluded from the median.
- Sibling wave-49 studies on this same event (git13 wave49 first cohort, git16 wave49b second cohort; allocation in this row's brief, 2026-12-15) were absent from this checkout at write time (no `studies/*wave49*` file, measured 2026-12-15); nothing of theirs is duplicated or anticipated, and if their landed files read the same tier-B sets differently, the discrepancy belongs to the follow-up probe, not to silent edit of either file.
- Only the seats named in the brief are in scope; other seats' blocked→escape legs on 2026-12-15 and non-study (engine/bot) rows are unscanned, as is the "Engine refills sometimes" refill cadence (engine-side).
- Self-reading labelled: git19 is in E49 and this study is that seat's post-wave refill (filed 2026-12-15T00:37:31Z, E5); the seat's inclusion rests on the brief's tier-B lists (E2/E4), not on this file, and is never scored as proof of the rule. This study is "study only" per the brief: it edits no blocked row and owns no engine/bot behaviour.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py:73-77` (read 2026-12-15): tool sources within 60 days of 2026-12-15; method sources within 2 years; proven math flagged and excluded.

- tool: brief of row t_261215003731adebea — probe claimed15 todo24 blocked15, blocked15 rows / 14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42), doubles git2,3,9,10,21,24,27,34,40,42, zero-open git1,8,11,12,13,14,15,16,17,18,19,20,31, 13 lands 2026-12-15T00:31:16Z-00:31:43Z (git1,8,11,12,13,14,15,16,17,18,19,20,31, proofs PASS), scoped landed >=1914 (13 new since 2026-12-15T00:27:29Z) — 2026-12-15 — row t_261215003731adebea brief (hub, quoted in E2/E3)
- tool: measured in-clone commits this run — 0 commits in `git log --all` inside 2026-12-15T00:31:16Z-00:31:43Z; nearest after `62bd8ef` 2026-12-15T00:31:54Z; HEAD `9f8ddf0` 2026-12-15T00:29:08Z — 2026-12-15 — `git log --all --format='%h %cI %s'` (this repo)
- tool: wave-47 blocked-seat recovery study (1/14 escaped git19; identical blocked14; median 7.7% n=10) — 2026-12-15 — `studies/git19-blocked-seat-recovery-wave47-1214.md` (this repo)
- tool: wave-45 blocked-seat recovery study (5/14 escaped git13,14,16,24,40; 5/5 vs 0/9 both flags; 0/15 resolved; band stamps, median age 53113 s n=11) — 2026-12-14 — `studies/git13-blocked-seat-recovery-wave45-1214.md` (this repo)
- tool: wave-29 blocked-seat recovery study (probe 3/13=23.1% → clone-newest 5/13=38.5%; multi-instant shape) — 2026-12-14 — `studies/git13-blocked-seat-recovery-wave29-1214.md` (this repo)
- tool: wave-32 blocked-seat recovery study (3/15 escaped git2,14,19; fresh 3/3, aged 0/12; probe bound 2026-12-14T19:41:26Z) — 2026-12-14 — `studies/git19-blocked-seat-recovery-wave32-1214.md` (this repo)
- tool: wave-36 blocked-seat recovery study (0/13 escaped; cross-wave table waves 12,16,24) — 2026-12-14 — `studies/git16-blocked-seat-recovery-wave36-1214.md` (this repo)
- tool: HELP-escape resolution-rate wave-6 study (escape endpoints land/unblock/route; censoring discipline) — 2026-12-14 — `studies/git24-help-escape-resolution-rate-wave6-1214.md` (this repo)
- tool: blocked-to-todo migration study (status gauge vs decisive-note gauge) — 2026-12-11 — `studies/blocked-to-todo-migration-1210.md:59-73` (this repo)
- tool: zero-open seat detector study (open = todo+claimed+running) — 2026-12-10 — `studies/git22-zero-open-seat-detector-1210.md:25` (this repo)
- tool: HELP escalation threshold study (HELP-blocked = open ask) — 2026-12-10 — `studies/git16-help-escalation-threshold-1210.md:16-24` (this repo)
- tool: row-id filing decode method (first 12 digits as YYMMDDHHMMSS UTC; own row filed 2026-12-15T00:37:31Z) — 2026-12-10 — `tests/test_fill23_claim_to_land_1210.py:145-151` (this repo)
- tool: kit fill rule H01 and FIRST-GO — 2026-12-15 — `burst/KIT_PREAMBLE.txt:17,19` (this repo, read 2026-12-15)
- tool: HELP-blocked release embedded study (seat-free is not row-released; flow conservation) — 2026-12-11 — `tests/test_help_blocked_release_1210.py` (this repo)
- tool: board event-time drop (per-row hub instants NIC in clone) — 2026-12-15 — `burst/supervisor.py:102-106` (this repo, read 2026-12-15)
- proven-math (flagged, not counted): 5/14 = 35.7%, 9/14 = 64.3%, 5/15 = 33.3%, 5/13 = 38.5%, 8/13 = 61.5%, 4/6 = 66.7%, 1/2 = 50.0%, 7/14 = 50.0%, 14/15 = 93.3%, 15/54 = 27.8%, 15/62 = 24.2%, 15/59 = 25.4%, cross-wave median 7.7% over n=12 stated rates, ratio 4.6x; flow conservation (a stock changes only by entries minus exits); set arithmetic on quoted lists; elapsed-interval arithmetic on quoted stamps (>= 4h49m50s; shift 4443 s; span 27 s; mean gap 2.25 s; filing lag 348 s).

Dated tally: 15 dated tool sources, 2026-12-10 to 2026-12-15, all inside the 60-day tool threshold at reference date 2026-12-15.

## CHECK output (measured 2026-12-15, this run)

- `test -f studies/git19-blocked-seat-recovery-wave49c-1214.md` → present (this file).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-blocked-seat-recovery-wave49c-1214.md` → >= 5 (dated citations listed above; reference date 2026-12-15).
- `python3 tools/study_freshness_check.py studies/git19-blocked-seat-recovery-wave49c-1214.md --today 2026-12-15` → exit 0 (dated lines within 60 days of 2026-12-15 for tool sources; method sources within 2 years).
- `git status --short` → only `?? studies/git19-blocked-seat-recovery-wave49c-1214.md` after restoring the harness `opencode.json` edit (never staged).
- Full suite: `python3 -m pytest -q` → see final commit message / RESULT line.
