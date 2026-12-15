# SL-GOAL study: git40 blocked-seat recovery wave-51e — HELP escape outcomes on the wave-51 landing wave, fifth cohort (fill25 cycle470)

Slug: `git40-blocked-seat-recovery-wave51e-1214` · Seat: git40 · Row: t_261215011231f6c1c9 (SL-GOAL fill25, cycle470)

Study date: 2026-12-15. Censor clocks: wave-51 landing window 2026-12-15T01:02:25Z-01:03:16Z (23 rows landed, hub tier B, proofs PASS; plus git11, git28 routing-out); my row filed 2026-12-15T01:12:31Z (tier-D row-id decode; 555 s after the window end, 606 s after its start); in-clone train at `a2009ec` 2026-12-15T00:58:43Z-01:00:15Z (tier M via `studies/git28-seat-claim-age-distribution-wave51b-1214.md`); scoped landed >=1937 (23 new since 2026-12-15T01:02:24Z, tier B).

FILES: studies/git40-blocked-seat-recovery-wave51e-1214.md (new, only changed file)

## STUDY note (FIRST-GO, written before the first body line of this file)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this checkout (measured 2026-12-15: `ls tools/test_study_door.py` → no such file, only `tools/study_freshness_check.py`), so per the in-tree precedent (`studies/git21-blocked-seat-recovery-wave50-1214.md:11`, 2026-12-15) the note ships inside the deliverable and no door pass is claimed. DECIDED: no separate gates file — the brief allows only this one new study file, so the gates live in DONE-10/10 below and the CHECK section; an extra file would itself fail DONE WHEN 3.

- **ASKS**: one dated-source study answering the git40 fill25-cycle470 allocation: blocked-seat recovery outcomes wave-51 fifth cohort (HELP escape; study only) — for the 14 HELP-blocked seats (15 blocked rows) at the wave-51 probe, which escaped (landed a replacement row / unblocked / routed) inside the 2026-12-15T01:02:25Z-01:03:16Z window and which stayed blocked, how that splits by zero-open/doubles flags and HELP-age bands, what git40's own-seat ledger reads at its fifth escape reading, and the ranked rule with deciding numbers. Deliverable: this one new study file; no code, no engine/bot edits, no other study touched, no edit to any blocked row.
- **BEST**: reuse-after-audit, gap only. The mechanism is owned: H01 (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-15) frees a blocked seat; the two-gauge split by `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11); seat-free is not row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11); escape endpoints (land/unblock/route) and censoring by `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14); the landing-wave template and flag discipline by `studies/git19-blocked-seat-recovery-wave49c-1214.md` (2026-12-15); the immediately preceding refill probe by `studies/git21-blocked-seat-recovery-wave50-1214.md` (2026-12-15); git40's own chain (#1 wave-12, #2 wave-15, #3 wave-28, #4 wave-45, retained waves 46/47) by `studies/git40-blocked-seat-recovery-wave45c-1214.md` (2026-12-14); the wave-51 train priced in-clone by `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (2026-12-15, sibling in this same cycle470 fill, landed at HEAD `0497e03`). Gap owned here: nobody has joined the wave-51 landed set (23 hub lands, 2026-12-15) to the wave-51 blocked15 list as the fifth-cohort (wave51e) seat-level read — the wave-51 escape-by-land table, its exact doubles rotation against wave-50, git40's escape #5 and updated recurrence median, and the extended cross-wave median. Sibling wave-51 rows (git9/git13/git16/git19 blocked-seat cohorts a-d, git14/git34/git42 HELP escape) own their own files and are cited gap-only; measured 2026-12-15, the only `*wave51*` study in this checkout at write time is the git28 file above.
- **DATA**: Tier B = this row's brief (2026-12-15: 23 rows landed 2026-12-15T01:02:25Z-01:03:16Z, proofs PASS, plus git11, git28 routing-out; probe claimed19/todo8/blocked15; zero-open 25 seats git9,11,12,13,14,16,17,18,19,20,28,31,33,34,40,41,42,43,44,45,46,47,48,49,50; doubles git1,2,3,10,21,24,27; blocked15 rows / 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals — cite, do not edit; scoped landed >=1937, 23 new since 2026-12-15T01:02:24Z). Tier M = in-clone commits measured 2026-12-15 (`git show`: git40 train commit `615dfcf` 2026-12-15T01:00:13Z; HEAD `0497e03` committer 2026-12-15T01:43:42Z) and the git28 sibling's train pricing (25 commits 2026-12-15T00:58:43Z-01:00:15Z at `a2009ec`, bracket [130, 273] s). Tier D = set intersections and `datetime` interval arithmetic recomputed 2026-12-15. Hub `claimed_at`, per-row HELP `at`/ground/round, per-row LANDED seconds inside the 51 s window and the exact probe instant are not in this clone (`burst/supervisor.py:102-106` drops the event `at`; `.superleader/` board DB gitignored/absent) — labelled unscanned (NIC), never interpolated.
- **PLAN**: (1) stand-down (slug free, brief CHECK red on the absent file, verified 2026-12-15); (2) freeze B51 and the landed set from the brief (tier B) and audit the git clock (tier M); (3) join blocked ∩ landed, blocked ∩ zero-open, blocked ∩ doubles on both hub subsets (landed-23 and train-25); (4) outcome and band tables (n + medians/rates), fifteenth-row caveat; (5) extend git40's own ledger to escape #5 with gap/age recomputation and the wave-50→51 doubles rotation; (6) cross-wave table with the landing-endpoint median recomputed and sensitivities stated; (7) ranked recipe with deciding numbers and a named winner; (8) limits/unscanned scope; (9) checker sub-agent runs the brief CHECK + freshness + full suite.
- **DONE-10/10**: file exists non-empty; question, method (row sets + time fields + bands), results table (n + medians/rates), ranked recipe with deciding numbers and a named winner, limits/unscanned scope all present; >= 5 dated citations; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py` exits 0; `git status` shows only this file added (harness `opencode.json` edit restored, never staged); full suite green.

Stand-down: `studies/git40-blocked-seat-recovery-wave51e-1214.md` did not exist before this round (verified 2026-12-15; no `*wave51*` blocked-seat file in this worktree). Suffix `e` denotes the fifth parallel cohort on the wave-51 event (git9 wave51 first, git13 wave51b second, git16 wave51c third, git19 wave51d fourth, this file fifth, per the brief allocation 2026-12-15) — not a later wave.

## The board's own goal (quoted, not rewritten by this file)

> "**Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure." — `docs/MASTER_GOAL.md:3-5`, read 2026-12-15.

This study serves that goal through the leader's blocked-seat rule: a seat whose row is HELP-blocked must not idle (H01), and a leader must never read a seat's replacement landing as the blocked row's resolution.

## Question

At the wave-51 probe (tier B, 2026-12-15), 15 rows sit HELP-blocked on 14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42 — the identical list to waves 45, 47, 49 and 50), claimed19/todo8/blocked15, 25 seats read zero-open, and 23 rows landed at 2026-12-15T01:02:25Z-01:03:16Z (proofs PASS) plus git11, git28 routing-out. **For a seat that is HELP-blocked, what is its wave-51 recovery outcome — did it escape (land a replacement row, unblock, or get routed) inside the window or stay blocked — and what rule should a leader run first?** Sub-questions: (a) of the 14 blocked seats, how many land a replacement row in-window (escape-by-land) vs stay censored, on the hub landed-23 subset and on the in-clone train-25 subset? (b) how does the escape cohort split by the probe's zero-open list, doubles list and carried HELP-age bands? (c) how does wave-51 rotate against waves 49 (land 5/14) and 50 (route 2/14, land 0/14), and what does git40's own ledger read at its fifth escape reading?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask (`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked row does not count as open and the seat reads zero-open while still holding the blocked row (two-gauge split, `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). An escape is defined three ways, kept separate because they are not the same event (`studies/git24-help-escape-resolution-rate-wave6-1214.md`, 2026-12-14): **land** (a LANDED event on a replacement row while the blocked row stays held), **unblock** (a READY flip on the blocked row itself), **route** (the seat is refilled with a replacement row while the blocked row still stands). "Doubles" is the brief's word and is undefined in-clone (precedent `studies/git13-blocked-seat-recovery-wave45-1214.md:31`, 2026-12-14), so the second row's kind on a doubled seat is unscanned; only set arithmetic on the flag is claimed here.

One-line answer: **wave-51 shows 8 escapes by land out of 14 blocked seats — git9, git13, git14, git16, git19, git34, git40, git42 (8/14 = 57.1% seat escape-by-land, a series high on this denominator; 8/23 = 34.8% of hub lands were HELP-escape lands; the cohort is identical on the train-25 basis, 8/25 = 32.0%) — exactly the blocked seats that are zero-open and exactly the blocked seats that are not doubled (8/8 vs 0/6 on both probe flags), while 0 of the 15 blocked rows resolved and the other 6 blocked seats stayed blocked at the probe (censored, not refuted); git40's own escape is #5 on its ledger with a shortened recurrence gap (6280-6363 s hub-window basis, median gap now 11215 s). DECIDED: treat a HELP-blocked seat as seat-free, refill zero-open un-doubled blocked seats first at the naming probe, count an escape only when the replacement row LANDS and re-read it at the follow-up probe, print routing/landing as ROUTE never as RESOLVED, and log escapes as a per-seat counter — ranked rule 1 below.**

## Prior work read (named, read 2026-12-15 before writing)

1. `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (git28, 2026-12-15, read in full this run) — the same cycle470 wave-51 event priced in-clone: train n=25 commits 2026-12-15T00:58:43Z-01:00:15Z at `a2009ec`, hub landed-23 subset, bracket [130, 273] s, and the tier-B joins (zero-open ∩ blocked14 = 8 seats {git9,13,14,16,19,34,40,42}; blocked ∩ doubles = 6 seats; zero-open ∩ doubles = 0). Reused for the train clock and subset framing; this file's escape join is recomputed from the same tier-B lists (tier D).
2. `studies/git21-blocked-seat-recovery-wave50-1214.md` (git21, 2026-12-15, read in full this run) — the immediately preceding probe on the identical blocked list: a refill wave, route 2/14 ({git21,git24}), land 0/14, blocked ∩ doubles = 12 seats. The wave-50→51 doubles rotation baseline.
3. `studies/git19-blocked-seat-recovery-wave49c-1214.md` (git19, 2026-12-15, read in full this run) — the preceding landing wave: escape-by-land 5/14 (git1,13,14,16,19), flag splits 5/5 vs 0/9 twice, 0/15 rows, HELP-age bands F/A/S/E/W, landing-panel median 7.7% (n=12). The landing-wave template this file extends.
4. `studies/git40-blocked-seat-recovery-wave45c-1214.md` (git40, 2026-12-14, read in full this run) — this seat's own ledger: escapes #1 wave-12, #2 wave-15, #3 wave-28, #4 wave-45; gaps 2672-2689 s (cited), 16107-16111 s (cited), 17300-17332 s (recomputed), median gap 16109 s; retained at waves 46/47. Extended here to #5.
5. `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11) — owns the status-gauge vs decisive-note split. Reused for the two-gauge reading.
6. `tests/test_help_blocked_release_1210.py` (2026-12-11) — Finding 5: seat-free is not row-released. Reused as the mechanism proof.
7. `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14) — owns the escape-endpoint definitions (land/unblock/route) and censoring discipline.

## Evidence availability (measured 2026-12-15, this run unless dated otherwise)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board fields (`claimed_at`, per-row HELP `at`/ground/round, per-row LANDED seconds inside the 51 s window, the exact probe instant) are hub-side, not exported to this clone | `burst/supervisor.py:102-106` drops the event `at` (re-read this run); `.superleader/` gitignored/absent (measured 2026-12-15) |
| E2 | Wave-51 hub facts (tier B): window 2026-12-15T01:02:25Z-01:03:16Z, 23 landed (proofs PASS) + git11, git28 routing-out; probe claimed19/todo8/blocked15; zero-open 25 seats (brief list); doubles git1,2,3,10,21,24,27; blocked15 rows / 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals; scoped landed >=1937 | brief of row t_261215011231f6c1c9 (2026-12-15); corroborated `studies/git28-seat-claim-age-distribution-wave51b-1214.md:3,15` (2026-12-15) |
| E3 | In-clone train (tier M): 25 commits 2026-12-15T00:58:43Z-01:00:15Z at `a2009ec`, seats = brief zero-open list exactly; git40 commit `615dfcf` 2026-12-15T01:00:13Z (row t_261214232718df9c3b, the wave45c study row); commit→hub bracket [130, 273] s | `git show` this run + `studies/git28-seat-claim-age-distribution-wave51b-1214.md:15,49,67` (2026-12-15) |
| E4 | Blocked ∩ landed (hub-23) = blocked ∩ train-25 = {git9,13,14,16,19,34,40,42} (8 seats); neither routing-out seat (git11, git28) is blocked, so the escape cohort is subset-invariant | derived (tier D) from E2/E3, recomputed 2026-12-15 |
| E5 | My own row t_261215011231f6c1c9 filed 2026-12-15T01:12:31Z (555 s after the window end) — a post-wave-51 refill of the emptied git40 seat, not a wave-51 landing | row-id decode (first 12 digits as YYMMDDHHMMSS UTC, `tests/test_fill23_claim_to_land_1210.py:145-151`, 2026-12-10), measured this run (tier D) |
| E6 | The blocked14 list is identical at waves 45, 47, 49, 50 and 51 (fifth consecutive identical probe); all 14 were already in the wave-32 blocked15 at probe ≤ 2026-12-14T19:41:26Z | `studies/git21-blocked-seat-recovery-wave50-1214.md:29,151` (2026-12-15) joined to E2, tier D, recomputed 2026-12-15 |
| E7 | HELP-age bands and stamped median carried from wave-45 via wave49c/wave50: bands F/A/S/E/W; median stamped HELP age 53113 s at the wave-45 window start (n=11 stamped rows) | `studies/git19-blocked-seat-recovery-wave49c-1214.md:52,71,77` (2026-12-15) |

## Method

Row sets (all dates 2026-12-15 unless stated; tiers B/M/D as in Evidence):

- **Blocked cohort B51** (n=15 rows / 14 seats at the wave-51 probe, tier B): git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (E2). The duplicate 15th blocked row sits on one of these 14 seats; which seat is unscanned (E1). Every seat rate is stated on the 14 seats with the row-gauge figure (0/15 resolved) beside it.
- **Landed set L51 (hub basis, n=23 seats/rows):** zero-open25 minus routing-out {git11, git28} — the 23 seats whose rows landed in the window (E2/E4). **Train basis (n=25):** the in-clone 25-commit train whose seats are exactly the zero-open25 list (E3). Both bases are quoted wherever they differ; DECIDED: primary for the escape cohort is either basis (they agree on B51, E4); the hub-23 basis is primary for the landing-composition shares.
- **Escaped-by-land cohort E51** (n=8 seats): B51 ∩ L51 = {git9,git13,git14,git16,git19,git34,git40,git42} (E4) — each landed a replacement row in-window while its blocked row stayed held at the probe.
- **Stayed-blocked cohort SB51** (n=6 seats): git1,2,10,21,24,27 — in B51, in neither landed subset (censored at the probe), not refuted.
- **Free-seat landings** (n=15 hub-23 seats): git12,17,18,20,31,33,41,43,44,45,46,47,48,49,50 — wave-51 landings by zero-open seats holding no blocked row (tier D join, E2).
- **Zero-open set Z51** (n=25, tier B) and **doubles set D51** (n=7, tier B): brief lists (E2).
- **git40 ledger cohort:** this seat's readings at waves 12/15/28/45 (escapes #1-#4, `studies/git40-blocked-seat-recovery-wave45c-1214.md`, 2026-12-14), retained waves 46/47 (same file), retained wave-49 (`studies/git19-blocked-seat-recovery-wave49c-1214.md:99`, 2026-12-15) and wave-50 (`studies/git21-blocked-seat-recovery-wave50-1214.md:103`, 2026-12-15), escape #5 wave-51 (this file).
- **Prior cohorts** (mechanism/series data, never pooled into B51's denominator): the landing panel of `studies/git19-blocked-seat-recovery-wave49c-1214.md:125-140` (2026-12-15) plus wave-50's refill reading (2026-12-15). Wave-43 is listed but excluded from the primary median (its endpoint is cited as routed by the wave49c file and printed as landed 21.4% by the wave50 table — see Limits); wave-50 had no landing set and is likewise excluded from the land-endpoint median.

Time fields:

- `HELP_at` — hub-side; only cohort windows/bands are available (E1/E7), so HELP→land legs are reported as guaranteed lower bounds and shifted band ranges, labelled. Per-row `at` is unscanned.
- `land_at` — the wave-51 hub window 2026-12-15T01:02:25Z-01:03:16Z (51 s span, E2, tier B); per-row land stamps are NIC. The train commits (E3) precede the window by the [130, 273] s bracket; commit order is a proxy, never quoted as hub order.
- `probe_at` — unstamped in the brief (NIC); the brief's counts are the tier-B reading around it. The only dated bracket used is window-end → my filing = 555 s (E5), labelled a filing lag, never the probe instant.
- `base_at` — 2026-12-15T01:02:24Z, the scoped-landed floor start to which the brief adds 23 lands (E2); window start is 1 s after it (tier D).
- Derived legs (recomputed 2026-12-15 with stdlib `datetime`): HELP→land lower bounds for every B51 seat >= 19259 s (5h20m59s; wave-32 latest probe bound 2026-12-14T19:41:26Z → wave-51 window start, E6 places all 14 seats in B32). Wave-45→wave-51 window-start interval = 6312 s, shifting the wave-45 median stamped HELP age 53113 s to >= 59425 s (n=11 stamped rows, tier-D shift of E7). Wave-49 window-end → wave-51 window-start = 1842 s. Landing span = 51 s for 23 lands; mean inter-land gap = 51/22 = 2.32 s (window bounds only; per-seat median gap unscanned, E1).

Bands (by the brief's per-seat flags, then by carried HELP-age cohort — same shape as the wave-45/47/49/50 siblings so cohorts are comparable):

- Band Z (zero-open at probe): B51 ∩ Z51 = {git9,13,14,16,19,34,40,42}, n=8 — exactly E51. (Z51 is built from the landed-23 plus the two routing-out seats, neither blocked, so on B51 the zero-open predicate and the landed predicate coincide by construction; see Limits.)
- Band D (doubled at probe): B51 ∩ D51 = {git1,git2,git10,git21,git24,git27}, n=6 = exactly SB51; B51 \ D51 = E51's 8 seats — also exactly E51. At wave-51 the three predicates (landed in-window, zero-open, un-doubled) coincide on the blocked seats, as at waves 45 and 49. Association only, never promoted to cause.
- Band F/A/S/E/W (HELP-age cohorts carried from wave-45, E7): F n=6 (git13,14,16,19,27,42), A n=3 (git2,10,24), S-only n=2 (git21,40), E n=2 (git1,9), W n=1 (git34, age NIC). The 15th blocked row (seat NIC) is excluded from seat-level bands.

Censoring: a seat with no landing observed by the probe is censored at the probe (its escape-by-land time is > probe, or never), never counted as zero-duration and never as a point, per `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14). Post-probe legs (wave-29's 23.1% → 38.5% growth, `studies/git13-blocked-seat-recovery-wave29-1214.md`, 2026-12-14) are unscanned here, so every wave-51 rate is a probe-instant lower bound on the cohort's eventual escape-by-land count.

## Results

### Table 1 — outcome by seat at the wave-51 probe (n=14 blocked seats / 15 rows; tier B flags, tier D joins)

| Seat | HELP-age band | Zero-open? | Doubled? | In L51? | Outcome at probe |
|---|---|---|---|---|---|
| git9 | E | yes | no | yes | **escape-by-land** (replacement row landed in window); blocked row still held |
| git13 | F | yes | no | yes | **escape-by-land**; blocked row still held |
| git14 | F | yes | no | yes | **escape-by-land**; blocked row still held |
| git16 | F | yes | no | yes | **escape-by-land**; blocked row still held |
| git19 | F | yes | no | yes | **escape-by-land**; blocked row still held |
| git34 | W | yes | no | yes | **escape-by-land**; blocked row still held (age NIC) |
| git40 | S-only | yes | no | yes | **escape-by-land #5 on its own ledger**; blocked row still held (this study is that seat's post-wave refill, E5 — self-reading labelled) |
| git42 | F | yes | no | yes | **escape-by-land**; blocked row still held |
| git1 | E | no | yes | no | still blocked (censored) |
| git2 | A | no | yes | no | still blocked (censored) |
| git10 | A | no | yes | no | still blocked (censored) |
| git21 | S-only | no | yes | no | still blocked (censored) |
| git24 | A | no | yes | no | still blocked (censored) |
| git27 | F | no | yes | no | still blocked (censored) |

Outcome counts at the probe: E-land 8/14 seats = 57.1% (row gauge: 0/15 blocked rows resolved = 0%; row-level bound 8/15 = 53.3% of blocked rows sit on a seat that landed a replacement — the duplicate row's seat is unscanned, E1, so the seat rate is the headline); censored 6/14 = 42.9%. E-unblock (own-row READY flip) 0 observed; E-route-without-land 0 observed in-window (the wave-51 refill routings, this row included, are post-window filings, E5).

Wave-51 landing composition: hub-23 basis — HELP-escape lands 8 (34.8%), free-seat lands 15 (65.2%); train-25 basis — HELP-escape lands 8 (32.0%), other train commits 17 (68.0%). The composition differs by basis (git11/git28 are unblocked, so only the denominator moves), the escape cohort does not (E4).

### Table 2 — wave-51 outcome by flag and HELP-age band

| Band | Blocked seats at probe | In landing set | Escape-by-land | Escape rate |
|---|---|---|---|---|
| Zero-open blocked (Band Z) | git9,13,14,16,19,34,40,42 (n=8) | 8 | 8 | 8/8 = 100.0% |
| Not zero-open blocked | n=6 | 0 | 0 (censored) | 0/6 = 0% |
| Un-doubled blocked | n=8 | 8 | 8 | 8/8 = 100.0% |
| Doubled blocked | n=6 | 0 | 0 (censored) | 0/6 = 0% |
| F (fresh round-4) | git13,14,16,19,27,42 (n=6) | git13,14,16,19,42 | 5 | 5/6 = 83.3% |
| E (wave-entry) | git1,9 (n=2) | git9 | 1 | 1/2 = 50.0% |
| A (aged) | git2,10,24 (n=3) | — | 0 | 0/3 = 0% (censored) |
| S-only (stock-era) | git21,40 (n=2) | git40 | 1 | 1/2 = 50.0% |
| W (git34, age NIC) | n=1 | git34 | 1 | 1/1 = 100.0% |
| **Total B51** | **14 seats / 15 rows** | **8 seats** | **8** | **8/14 = 57.1% seats; 0/15 = 0% rows resolved** |
| Blocked share at probe | 15 of 42 | — | — | 15/(claimed19+todo8+blocked15) = 35.7% |

Band sizes n<=6 are printed for completeness; the only stable readings are the flag splits (8/8 vs 0/6, twice over) and the totals. Median stamped HELP age carried to wave-51 is a lower bound over stated band ranges (>= 59425 s, n=11 stamped rows), not a measured per-row duration. HELP→land median lower bound: every B51 seat >= 19259 s (wave-32 bound), so the cohort median HELP→land lower bound is likewise >= 19259 s (5h20m59s, n=14, tier D).

### Table 3 — escape-by-land across the series (land endpoint only; wave-50 refill and wave-43 routed-cited rows listed, excluded from the primary median)

| Wave | Blocked seats | Escape-by-land (probe) | Land rate | Source |
|---|---:|---|---|---|
| wave-6 | 12 | 3 (git2,21,24) | 25.0% | `studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14) |
| wave-12 | 13 | 1 (git40) | 7.7% | `studies/git16-blocked-seat-recovery-wave36-1214.md:173` (2026-12-14) |
| wave-16 | 13 | 1 (git13) | 7.7% | `studies/git16-blocked-seat-recovery-wave36-1214.md:172` (2026-12-14) |
| wave-22 | 13 | 2 (git13, git14) | 15.4% | `studies/git19-blocked-seat-recovery-wave32-1214.md:35` (2026-12-14) |
| wave-23 | 13 | 1 (git19) | 7.7% | `studies/git19-blocked-seat-recovery-wave32-1214.md:32` (2026-12-14) |
| wave-24 | 13 | 1 (git16) | 7.7% | `studies/git16-blocked-seat-recovery-wave36-1214.md:93` (2026-12-14) |
| wave-30 | 13 | 0 | 0.0% | `studies/git16-blocked-seat-recovery-wave36-1214.md:171` (2026-12-14) |
| wave-32 | 15 | 3 (git2,14,19) | 20.0% | `studies/git19-blocked-seat-recovery-wave32-1214.md:101` (2026-12-14) |
| wave-36 | 13 | 0 | 0.0% | `studies/git16-blocked-seat-recovery-wave36-1214.md:162` (2026-12-14) |
| wave-45 | 14 | 5 (git13,14,16,24,40) | 35.7% | `studies/git13-blocked-seat-recovery-wave45-1214.md:137` (2026-12-14) |
| wave-47 | 14 seats / 15 rows | 1 (git19) | 7.1% seats (6.7% rows) | `studies/git19-blocked-seat-recovery-wave47-1214.md:126` (2026-12-15) |
| wave-49 | 14 seats / 15 rows | 5 (git1,13,14,16,19) | 35.7% seats (0/15 rows) | `studies/git13-blocked-seat-recovery-wave49-1214.md:139` (2026-12-15) |
| wave-50 (refill, no landing set) | 14 seats / 15 rows | 0 evidenced (route 2: git21,24) | 0.0% seats | `studies/git21-blocked-seat-recovery-wave50-1214.md:143` (2026-12-15) |
| wave-43 (routed-cited) | 14 | 3 (git1,10,21) | 21.4% | `studies/git21-blocked-seat-recovery-wave50-1214.md:139` (2026-12-15), endpoint disputed — see Limits |
| **wave-51 (this file, fifth cohort)** | **14 seats / 15 rows** | **8 (git9,13,14,16,19,34,40,42)** | **57.1% seats (0/15 rows)** | **this file (2026-12-15)** |

Primary cross-wave median escape-by-land rate = 7.7% (n=13 landing waves: waves 6,12,16,22,23,24,30,32,36,45,47,49,51 — the wave49c panel plus wave-51; median of the stated rounded rates, recomputed 2026-12-15, tier D; unchanged from the wave-49 n=12 median). Wave-51's 57.1% is the series high on an n=14 denominator (previous high 35.7% at waves 45/49), about 7.4x that median (57.1/7.7). Sensitivity, stated so the set choice is never hidden: adding wave-43 as a landing wave (n=14) moves the median to 11.6% [(7.7+15.4)/2]; adding both wave-43 and the wave-50 refill reading (n=15) returns it to 7.7%. Waves 29/38 (multi-instant/routed shapes) remain outside the median, as in the wave49c panel.

### Table 4 — wave-50 -> wave-51 deltas on the identical blocked list, and git40's own ledger extension

| Measure | n | Value |
|---|---|---|
| Blocked stock | 15 rows / 14 seats -> 15 / 14 | identical seat lists (E6) at a **fifth** consecutive probe (waves 45, 47, 49, 50, 51); 0 entries, 0 exits; core stock age from the 2026-12-14T08:52:39Z sweep to the wave-51 window start = 58186 s (16h9m46s) |
| Probe counts | claimed34/todo8/blocked15 (57) -> claimed19/todo8/blocked15 (42) | total −15; blocked unchanged at 15, so blocked share rises 26.3% -> 35.7% with no new blocked seat |
| Doubles list | 13 seats -> 7 seats | blocked∩doubles 12 -> 6; dropped exactly the eight wave-51 escapers {git9,13,14,16,19,34,40,42}; added exactly {git21,24} — wave-50's routed pair, both censored at wave-51 |
| Zero-open list | 10 emptied refill seats -> 25 seats (23 landed + 2 routing-out) | at wave-50 zero-open was the pre-refill emptied set; at wave-51 it is the post-land emptied set — the same word on opposite sides of the land event, as at waves 49/50 |
| Endpoint at probe | route 2/14, land 0/14 -> land 8/14 | wave-50 could only print routings in flight; wave-51 prints lands. Comparing 14.3% (route) with 57.1% (land) as one series would mix endpoints |
| Scoped landed | >=1914 -> >=1937 (+23) | floor rises by exactly the 23 hub lands (tier B, E2); no cohort number depends on the floor beyond that consistency |

| git40 reading | Window / probe (UTC) | Endpoint | Age bracket (sweep 08:52:39Z / round-4 08:44:34Z stamps) | Gap from prior escape |
|---|---|---|---|---|
| wave-12 #1 | 2026-12-14T13:15:50Z-13:16:37Z (cited) | escape-by-land | >=15791 s / >=16276 s | — |
| wave-15 #2 | 2026-12-14T14:00:22Z-14:00:26Z (cited) | escape-by-land | 18463-18467 s / 18948-18952 s | #1→#2 2672-2689 s (cited) |
| wave-28 #3 | 2026-12-14T18:28:53Z (cited) | escape-by-land | 34574 s / 35059 s at land | #2→#3 16107-16111 s (cited) |
| wave-45 #4 | 2026-12-14T23:17:13Z-23:17:45Z (tier B) | escape-by-land | 51874-51906 s / 52359-52391 s | #3→#4 17300-17332 s (cited) |
| waves 46/47/49/50 | 2026-12-14 to 2026-12-15 (cited) | retained (censored; doubled at wave-50, no refill routed) | >=52756 s onward | — |
| **wave-51 #5** | **window 2026-12-15T01:02:25Z-01:03:16Z (tier B); train commit `615dfcf` 2026-12-15T01:00:13Z (tier M)** | **escape-by-land (this file's seat)** | **58186-58237 s / 58671-58722 s** | **#4→#5 6280-6363 s hub-window basis (midpoint 6321.5 s); 6148-6180 s commit basis (midpoint 6164 s)** |

Ledger statistics updated (tier D over stated legs): escapes on the git40 chain = 5 by wave-51, 0 own-row resolutions across all readings; gaps n=4, midpoints 2680.5 / 16109 / 17316 / 6321.5 s → **median gap 11215 s, mean 10607 s** (hub-window basis; commit basis median 11137 s — the basis moves the median by 79 s and no finding depends on it). The wave45c reading "recurrence settles near 4.5-4.8 h" does **not** survive #5: the #4→#5 gap (6280-6363 s, about 1.75 h) is the second-shortest on the chain. Blocked row: 0 own-LANDED flips; age at escape #5 bracket [58186, 58722] s sits 703-1239 s below the carried cohort median lower bound 59425 s — again, the escaper is not the oldest row, age does not gate the escape. git40 = 5 is a lower bound on its own chain, not a fleet rank claim (other seats' ledgers are their own studies').

Rotation on the identical list (land endpoint, tiers as cited): wave-45 {git13,14,16,24,40}, wave-47 {git19}, wave-49 {git1,13,14,16,19}, wave-51 {git9,13,14,16,19,34,40,42}. Union waves 45-51 = {git1,9,13,14,16,19,24,34,40,42} = 10/14 = 71.4% of blocked seats have landed a replacement at least once in that span; never in that span: {git2,git10,git21,git27} = 4/14. Repeat core at all three n>=5 landing waves (45, 49, 51) = {git13,git14,git16}. Over the wider Table 3 panel (incl. wave-43's cited set), the only blocked seat never in any escape set is git27 (union 13/14) — stated over that panel only, never as a fleet constant.

### Deciding numbers (all recomputed 2026-12-15)

- **Seat escape 8/14 = 57.1%; row resolution 0/15 = 0%.** The same probe that empties eight blocked seats by landing replacement rows still lists all 15 blocked rows. Counting the seat land as row resolution would overstate the rate by 57.1 points against 0/15 rows — the exact two-gauge split the tree already owns (`tests/test_help_blocked_release_1210.py`, 2026-12-11).
- **Both probe flags coincide perfectly with escape on B51 — 8/8 vs 0/6, twice.** B51 ∩ zero-open = B51 \ doubles = B51 ∩ L51 = {git9,13,14,16,19,34,40,42}. Association only (see Limits): flags are post-window probe readings, the mechanism is hub-side (E1), and zero-open is constructed from the landed list plus two unblocked routing-out seats, so neither flag is credited causally.
- **The subset discrepancy that flips the sibling's median does not move this cohort at all.** The git28 wave51b file's basis-A median flips 35.88 → 86.23 min between train-25 and landed-23; the escape cohort is 8 seats on both bases because git11 and git28 (the two excluded seats) hold no blocked row (E4). Quoting the subset is still mandatory — composition shares move (8/23 = 34.8% vs 8/25 = 32.0%) — but no escape count depends on the choice.
- **The stock did not move — fifth consecutive identical probe.** Identical 15-row/14-seat lists at waves 45, 47, 49, 50 and 51; 0 exits across all five; core held 58186 s (16h9m46s) from the 2026-12-14T08:52:39Z sweep to the wave-51 window start. Routing/landing moves seats, never the block.
- **The doubles rotation is exact again, in the opposite direction.** Wave-50→51 blocked∩doubles falls 12 → 6: the eight seats that leave the doubles list are exactly the wave-51 escapers, and the two seats that join it are exactly wave-50's routed pair {git21,git24}, both censored at wave-51. A leader reading only the blocked list sees no change across five probes; the flag delta is the only place the cohort turns over — and it turns over completely each wave.
- **Age band does not predict; flags do (association).** F 5/6 escaped, W 1/1, E 1/2, S-only 1/2, A 0/3 — small-n bands spanning both outcomes (git27 F censored, git34 W escaped with age NIC, git40 S-only escaped while git21 S-only censored), while both flag splits are perfect. git40 escaped at age [58186, 58722] s, below the carried median bound 59425 s. No fresh-only or aged-only reading survives.
- **Wave-51 throughput is over one-third recovery work.** 8/23 = 34.8% of hub lands are HELP-escape lands (8/25 = 32.0% on the train basis); 15/23 (65.2%) are free-seat work. Reading lands-per-wave as recovery overstates blocked-cohort recovery against the seat rate's own meaning — the gauges measure different things.
- **git40's recurrence shortened; a boolean "escaped" gauge would hide it.** Counter = 5 escapes, 0 resolutions; gaps 2680.5 / 16109 / 17316 / 6321.5 s (midpoints), median 11215 s. A flag gauge reads git40 identically at waves 12, 15, 28, 45 and 51 while its blocked row aged to >= 58186 s with zero own flips.

## Findings

F1. **Wave-51 is the series-high landing probe on this denominator, still censored at the probe instant.** 8/14 blocked seats escaped by land in-window (57.1%; primary-panel median 7.7%, n=13), with 0/15 rows resolved. Post-probe growth is unscanned in this clone, so 57.1% is a probe-instant lower bound, not the cohort's final rate — wave-29 grew +15.4 points post-probe on tier-M legs (2026-12-14).

F2. **Escape-by-land is the only endpoint observed in wave-51.** No own-row READY flip (unblock) and no route-without-land in-window is evidenced for any B51 seat. The wave-51 refills (this row included) are post-window filings (E5). Endpoint labels stay separate or the rate is meaningless.

F3. **Landing while blocked is the two-gauge reading, fifth probe running.** The probe names all eight escapees blocked after their replacement rows landed in-window; the note gauge holds 0/15 exits; the stock is identical across waves 45/47/49/50/51. Seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11).

F4. **Both probe flags perfectly coincide with the escape cohort — 8/8 zero-open, 8/8 un-doubled, 0/6 on each complement.** Same axis as waves 45/49; observed association on n=14 at one post-window probe, mechanism unscanned (E1). The zero-open half is partly definitional this wave (Z51 = landed-23 + two unblocked routing-out seats), weaker evidence than an independent flag would be — stated, not hidden.

F5. **The escape cohort rotates completely; the repeat core is three seats.** Wave-45 {13,14,16,24,40} → wave-49 {1,13,14,16,19} → wave-51 {9,13,14,16,19,34,40,42}: core {git13,git14,git16} at all three, {git9,git34,git42} new in this span at wave-51, {git1} out again, {git24} censored since wave-45. Cumulative distinct land-escapers waves 45-51: 10/14 = 71.4% of seats, 0 rows resolved at any probe. Last wave's escape set does not predict this wave's — the current probe's flags do (association).

F6. **git40's fifth escape refutes the "settling recurrence" reading.** Gaps lengthened 2680.5 → 16109 → 17316 s (midpoints, cited) then shortened to 6321.5 s (#4→#5, hub-window basis); median gap over n=4 is now 11215 s. Recurrence intervals on this chain are volatile (range 2672-17332 s across all legs), so refill capacity must be planned per-probe from flags, never from a settled cadence. The seat's blocked row aged past 58186 s with zero own flips throughout.

F7. **The wave-51 measurement ceiling is the hub window itself, softened by the train.** Per-row hub land seconds inside the 51 s window are NIC (E1); the in-clone train (E3) brackets commits [130, 273] s before the hub flips and prices every seat's resolution leg, but commit order is not hub order. Any follow-up read needs hub stamps or pushed carrier commits, re-read at a named later instant.

## Ranked recipe: HELP-blocked seat recovery on a landing wave (scored; winner named)

Weights (same as the wave-49/wave-50 siblings on this slug): seat utilisation 0.35, gauge correctness 0.25, measurability 0.20, cost/safety 0.20. Scores 1-5.

| Rank | Rule | Util. | Gauge | Meas. | Cost | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Treat HELP-blocked as seat-free: at the probe that names a seat, refill it whenever a claimable row exists, zero-open un-doubled blocked seats first (the current probe's flags, not last wave's escapees); count an escape only when the replacement row LANDS, re-read at the follow-up probe rather than the land instant; print it as ROUTE, never as RESOLVED; log a per-seat escape counter; keep the blocked row held on its own notes (two gauges side by side).** Deciding numbers: wave-51 escapes 8/14 = 57.1% (primary-panel median 7.7%, n=13), cohort exactly the zero-open un-doubled blocked seats (8/8 vs 0/6 on both flags), identical on hub-23 and train-25 bases; 0/15 rows resolved and the stock identical across five probes (0 exits, core age 58186 s); doubles rotation exact wave-50→51 (8 escapers dropped, wave-50's routed pair added and censored); git40 counter = 5 with median recurrence gap 11215 s; post-probe growth NIC here (wave-29 grew 23.1% → 38.5%), so the follow-up re-read is mandatory, not optional. | 5 | 5 | 4 | 4 | **4.60** |
| 2 | **Measure-only: per blocked seat print HELP origin band, probe `at`, replacement-row filed/land `at`, zero-open and double flags, per-seat escape counter, and blocked status at each instant; file nothing extra.** Correct clocks and endpoint labels, but by itself it leaves the seat idle. Adopted as rule 1's instrumentation, never instead of it. | 3 | 5 | 5 | 3 | **3.90** |
| 3 (REJECTED) | **Count the seat's replacement land as the blocked row's resolution (or as an escape-by-land without the follow-up re-read).** Deciding numbers against: would report 8/14 = 57.1% resolved against 0/15 rows; the probe still lists all 15 blocked rows after the window. | 5 | 1 | 4 | 2 | **3.20** |
| 4 (REJECTED) | **Wait for the HELP answer before giving the seat other work.** Deciding numbers against: contradicts H01 (`burst/KIT_PREAMBLE.txt:19`, 2026-12-15); all eight wave-51 escapes landed replacement rows while blocked, aged >= 19259 s each, none waited for an answer event; the 6 censored seats stayed censored at the probe. | 1 | 3 | 2 | 5 | **2.50** |
| 5 (REJECTED) | **Auto-release or reassign the blocked row when its seat lands a replacement.** Deciding numbers against: seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11); flow conservation — the stock was identical (15 rows/14 seats) across waves 45, 47, 49, 50 and 51 while dozens of rows landed; the gate never reads a HELP block (`superleader/ready_note.py:84-104` recognises READY/LANDED/SEEN/FIX, no HELP kind), so a land cannot clear it. | 4 | 1 | 2 | 2 | **2.45** |

Arithmetic (weights 0.35/0.25/0.20/0.20): rule 1 = 1.75+1.25+0.80+0.80 = 4.60. Rule 2 = 1.05+1.25+1.00+0.60 = 3.90. Rule 3 = 1.75+0.25+0.80+0.40 = 3.20. Rule 4 = 0.35+0.75+0.40+1.00 = 2.50. Rule 5 = 1.40+0.25+0.40+0.40 = 2.45.

Winner: rule 1 — the only option that both uses the seat (utilisation 5: the eight zero-open un-doubled blocked seats are exactly the ones that escaped, and the refill predicate must be re-read each probe because the cohort and the doubles list both rotated completely between waves 50 and 51) and keeps the gauges separate (gauge 5: the land prints as ROUTE, the blocked row stays held until its own release event, and the per-seat counter — git40 = 5 — records recurrences a flag would collapse). Measurability returns to 4 (wave-49's score; wave-50's refill probe scored 3) because wave-51 evidences lands in-window on two agreeing bases (hub-23 and train-25), though per-row hub seconds remain NIC.

Measurable check for the winner (follow-up probe): for every HELP-blocked seat print HELP `at` (or band label), probe `at`, replacement-row filed `at` and land `at` (or worktree-created proxy, labelled), zero-open flag, double flag, cumulative escape counter, and the blocked row's status at each instant; re-read the escape count at the follow-up probe, not at the land instant. Rule 1 predicts: (a) the escape count is non-decreasing between the wave-51 probe and the follow-up (wave-29 shape); (b) the next wave's escape cohort is again drawn from that probe's zero-open un-doubled blocked seats, not necessarily from {git9,13,14,16,19,34,40,42} — wave-51's cohort rotated fully against wave-50's routed pair; (c) the blocked-row stock changes only on release events on the blocked rows themselves. Falsifiers: (a) a blocked seat leaves the list with no release event on its own row — a phantom resolution (kit S01), not a rule win; (b) the flag split inverts (doubled/non-zero-open blocked seats escape while zero-open un-doubled seats stay censored with filed replacement work at two consecutive probes) — rule 1's refill predicate is wrong for that seat, investigate as a dead seat (kit S06); (c) a blocked-row count that falls without a resolution event on the blocked row itself refutes the two-gauge split (F3); (d) git40's counter logged as a boolean — waves 12-51 collapse into one reading (see Table 4).

## Limits / unscanned scope (stated honestly)

- Board fields (`claimed_at`, per-row HELP `at`/ground/round, per-row LANDED seconds inside the 51 s window, per-row filed instants of the 23 wave-51 rows, the exact probe instant, and every blocked-row status after the probe) are hub-side and unscanned (E1): "landed" rests on the brief's 51 s hub window (tier B) plus set arithmetic, cross-checked against the in-clone train commits (tier M, E3) — not on a board stamp read in this clone.
- **Flag coincidence is partly definitional at wave-51.** Zero-open25 is constructed as landed-23 + routing-out {git11, git28}; neither routing-out seat is blocked, so B51 ∩ zero-open = B51 ∩ landed by construction (E4). The un-doubled half of the split (8/8 vs 0/6) is the independent flag; the zero-open half must not be cited as predictive evidence this wave. Whether zero-open/doubles status preceded the lands or resulted from them is unscanned — flags are post-window probe readings (this row filed 2026-12-15T01:12:31Z, E5).
- The probe instant is unstamped: the 555 s window-end → my-filing interval (E5) is a filing lag, not the probe time, and no hub→probe lag is claimed.
- 15 rows on 14 seats forces exactly one doubly-blocked seat by arithmetic, but no in-clone source names it; band rates are stated per seat, and the row-level bound (8/15 = 53.3%) assumes the escapers' landed rows are replacement rows distinct from their held blocked rows, per the two-gauge reading.
- "Doubles" semantics are unscanned (brief-tier word, undefined in-clone, 2026-12-14 precedent): whether a doubled seat's second row is todo, claimed, landed or blocked is not read here; the doubles list's shrinkage wave-50→51 (13 → 7 seats overall; blocked∩doubles 12 → 6) is reported as set arithmetic only, not interpreted as a mechanism. The brief's doubles list includes git3 (not blocked); no finding rests on git3.
- **Cross-wave median set-definition sensitivity, stated not hidden.** The primary median (7.7%, n=13) follows the wave49c landing panel; wave-43's endpoint is classified as routed there and printed as landed (21.4%) in the wave50 table, and wave-50 is a refill probe — including either moves the median (11.6% at n=14 with wave-43; 7.7% at n=15 with both). Rates are never pooled across waves; denominators differ per wave (12/13/14/15 seats); wave-32's blocked set (includes git41) differs from B51's 14 seats. Only the medians over the stated rate lists are recomputed (tier D, 2026-12-15).
- The 6 censored seats may escape by unblock, route or land after the probe; neither endpoint is evidenced here. Their status is "not escaped by land in-window", not "not escaped".
- git40's #5 gap is stated on two bases that disagree by up to 183 s (hub-window 6280-6363 s vs commit 6148-6180 s); the median-gap finding (11215 s hub / 11137 s commit) is insensitive at that scale, and the discrepancy is stated, not hidden. The first three gaps are cited, not recomputed, from the wave45c ledger (2026-12-14).
- Sibling wave-51 studies (git9 wave51, git13 wave51b, git16 wave51c, git19 wave51d blocked-seat cohorts; git14/git34/git42 HELP escape; allocation in this row's brief, 2026-12-15) were absent from this checkout at write time (only `studies/git28-seat-claim-age-distribution-wave51b-1214.md` present, measured 2026-12-15); nothing of theirs is duplicated or anticipated, and if their landed files read the same tier-B sets differently, the discrepancy belongs to the follow-up probe, not to silent edit of either file.
- Only the seats named in the brief are in scope; other seats' blocked→escape legs on 2026-12-15 and non-study (engine/bot) rows are unscanned, as is the "Engine refills sometimes" refill cadence (engine-side) and the git11/git28 routing-out classification mechanism (hub-side; the count discrepancy itself is priced in E3/E4).
- Self-reading labelled: git40 is in E51 and this study is that seat's post-wave refill (filed 2026-12-15T01:12:31Z, E5); the seat's inclusion rests on the brief's tier-B lists (E2/E4), not on this file, and is never scored as proof of the rule. This study is "study only" per the brief: it edits no blocked row and owns no engine/bot behaviour.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row t_261215011231f6c1c9 (fill25 cycle470, allocation git40 blocked-seat-recovery-wave51e): 23 landed 2026-12-15T01:02:25Z-01:03:16Z (proofs PASS) + git11, git28 routing-out; probe claimed19/todo8/blocked15; zero-open 25 seats git9,11,12,13,14,16,17,18,19,20,28,31,33,34,40,41,42,43,44,45,46,47,48,49,50; doubles git1,2,3,10,21,24,27; blocked15/14 HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1937 (23 new since 2026-12-15T01:02:24Z) | 2026-12-15 | tool (row brief, tier B) | Probe readings, blocked set, both flags, landed set, scoped base |
| S2 | `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (git28, 2026-12-15): train 25 commits 2026-12-15T00:58:43Z-01:00:15Z at `a2009ec`; zero-open ∩ blocked14 = 8 seats {git9,13,14,16,19,34,40,42}; blocked ∩ doubles = 6; commit→hub bracket [130, 273] s; git40 train row filed 2026-12-14T23:27:18Z, commit `615dfcf` 2026-12-15T01:00:13Z | 2026-12-15 | tool (sibling study, tier M/D) | Train clock, subset framing, joins corroboration |
| S3 | `studies/git21-blocked-seat-recovery-wave50-1214.md` (git21, 2026-12-15): refill probe route 2/14 ({git21,24}), land 0/14, blocked ∩ doubles = 12 seats, identical blocked15/14 list, cross-wave Table 3 | 2026-12-15 | tool | Preceding probe, doubles-rotation baseline, series panel |
| S4 | `studies/git19-blocked-seat-recovery-wave49c-1214.md` (git19, 2026-12-15): preceding landing wave 5/14 (git1,13,14,16,19), flag splits 5/5 vs 0/9, 0/15 rows, HELP-age bands F/A/S/E/W, median stamped age 53113 s shifted +4443 s (n=11), landing-panel median 7.7% (n=12) | 2026-12-15 | tool | Landing-wave template, band carry, median panel |
| S5 | `studies/git40-blocked-seat-recovery-wave45c-1214.md` (git40, 2026-12-14): own-seat ledger escapes #1 wave-12, #2 wave-15, #3 wave-28, #4 wave-45 (window 2026-12-14T23:17:13Z-23:17:45Z); gaps 2672-2689 s, 16107-16111 s, 17300-17332 s, median 16109 s; round-4 HELP stamp 2026-12-14T08:44:34Z, sweep stamp 2026-12-14T08:52:39Z; retained waves 46/47 | 2026-12-14 | tool | git40 ledger predecessor, age stamps, gap legs |
| S6 | `studies/git13-blocked-seat-recovery-wave45-1214.md` (git13, 2026-12-14): wave-45 5/14 escaped {git13,14,16,24,40}, 0/15 resolved, doubles definition precedent at :31 | 2026-12-14 | tool | Series leg, doubles-term precedent |
| S7 | `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14): escape endpoints land/unblock/route; censoring discipline | 2026-12-14 | tool | Endpoint definitions, censoring |
| S8 | `tests/test_help_blocked_release_1210.py` (2026-12-11) and `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11): seat-free ≠ row-released; status gauge vs decisive-note gauge | 2026-12-11 | tool | Two-gauge split, flow conservation |
| S9 | `burst/supervisor.py:102-106` (re-read 2026-12-15): `notes_of` drops the event `at`; `superleader/ready_note.py:84-104` (via wave50 sibling, 2026-12-15): gate recognises READY/LANDED/SEEN/FIX — no HELP kind | 2026-12-15 | tool | NIC proof, gate mechanics |
| S10 | `git show`/`git log` measured this run (2026-12-15): `615dfcf` git40 train commit 2026-12-15T01:00:13Z; `a2009ec` train tip 2026-12-15T01:00:15Z; HEAD `0497e03` committer 2026-12-15T01:43:42Z; `ls studies/*wave51*` → git28 wave51b only; `ls tools/test_study_door.py` → absent | 2026-12-15 | tool (git measurement, tier M) | Train clocks, freeze, sibling-absence proof |
| S11 | Row-id decode of t_261215011231f6c1c9 computed this run: filed 2026-12-15T01:12:31Z (555 s after window end); method `tests/test_fill23_claim_to_land_1210.py:145-151` (2026-12-10) | 2026-12-15 | tool (row-id decode, tier D) | My filing stamp, refill labelling |
| S12 | `burst/KIT_PREAMBLE.txt:19` (H01, read 2026-12-15) and `docs/MASTER_GOAL.md:3-5` (goal quote, read 2026-12-15); `tools/study_freshness_check.py` dating rules (60-day tool / 2-year method windows, read 2026-12-15) | 2026-12-15 | tool | The rule this study times; the board's own goal; freshness classes |

Dated tally: S1-S12 = 12 dated sources, 2026-12-10 to 2026-12-15, all inside the 60-day tool threshold at reference date 2026-12-15.

Foundational methods (not counted in the dated tally; proven math, any age): flow conservation (a stock changes only by entries minus exits); set arithmetic (blocked ∩ landed/zero-open/doubles sets); median of a stated rate list; elapsed-time arithmetic against stated bounds; 8/14 = 57.1%, 6/14 = 42.9%, 8/15 = 53.3%, 8/23 = 34.8%, 15/23 = 65.2%, 8/25 = 32.0%, 5/6 = 83.3%, 1/2 = 50.0%, 10/14 = 71.4%, 15/42 = 35.7%, 15/57 = 26.3%, intervals 51 / 555 / 606 / 1842 / 19259 / 58186 / 6312 / 59425 s, git40 age bracket [58186, 58722] s, gap legs 6280-6363 s and 6148-6180 s, median gap 11215 s.

## CHECK

`test -f studies/git40-blocked-seat-recovery-wave51e-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git40-blocked-seat-recovery-wave51e-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git40-blocked-seat-recovery-wave51e-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this study file added by this row. The pre-existing harness `opencode.json` modification (present on entry, 2026-12-15, measured before my first edit) is not row work, is restored before commit, and is never staged — same precedent as the wave-49/wave-50 siblings.

## FILES

studies/git40-blocked-seat-recovery-wave51e-1214.md (new, this file only)
