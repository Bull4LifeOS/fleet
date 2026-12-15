# SL-GOAL study: git21 blocked-seat recovery wave-50 — HELP escape outcomes on the wave-50 refill probe (fill10 cycle469)

Slug: `git21-blocked-seat-recovery-wave50-1214` · Seat: git21 · Row: t_261215010213d1f1dc (SL-GOAL fill10, cycle469)

Study date: 2026-12-15. Censor clocks: wave-50 probe counts (tier B, brief; exact probe instant unscanned in this clone); my row filed 2026-12-15T01:02:13Z (tier D, row-id decode; 1830 s after the wave-49 window end 2026-12-15T00:31:43Z); branch HEAD `a2009ec` committer 2026-12-15T01:00:15Z (tier M, measured this run); scoped landed >=1914 (tier B, brief — the same floor as wave-49, 2026-12-15).

FILES: studies/git21-blocked-seat-recovery-wave50-1214.md (new, only changed file)

## STUDY note (FIRST-GO, written before the first body line of this file)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this checkout (measured 2026-12-15: `ls tools/test_study_door.py` → no such file, only `tools/study_freshness_check.py`), so per the in-tree precedent (`studies/git13-blocked-seat-recovery-wave49-1214.md:11`, 2026-12-15) the note ships inside the deliverable and no door pass is claimed. DECIDED: no separate gates file — the brief allows only this one new study file, so the gates live in DONE-10/10 below and the CHECK section; an extra file would itself fail DONE WHEN 3.

- **ASKS**: one dated-source study answering the git21 fill10-cycle469 allocation: blocked-seat recovery outcomes wave-50 (HELP escape; study only) — for the 14 HELP-blocked seats (15 blocked rows) at the wave-50 probe, which escaped (landed a replacement row / unblocked / were routed as a refill) and which stayed blocked, how that splits by the probe's zero-open and doubles flags, and the ranked rule with deciding numbers. Deliverable: this one new study file; no code, no engine/bot edits, no other study touched, no edit to any blocked row.
- **BEST**: reuse-after-audit, gap only. The mechanism is owned: H01 (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-15) frees a blocked seat; the two-gauge split by `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11); seat-free is not row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11); escape endpoints (land/unblock/route) and censoring by `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14); this seat's own prior rounds by `studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14) and `studies/git21-blocked-seat-recovery-wave43-1214.md` (2026-12-14); the immediately preceding cohort on the identical blocked list by `studies/git13-blocked-seat-recovery-wave49-1214.md` (2026-12-15) with its wave49b/wave49c siblings (2026-12-15). Gap owned here: nobody has read the wave-50 probe as a *refill* (not landing) wave — wave-50 names no landing window and no landed set, only claimed34/todo8/blocked15, a doubles list and the 10 zero-open seats emptied by routing-out/lease-expiry (brief, 2026-12-15); the blocked∩zero-open and blocked∩doubles joins, the wave-49→wave-50 doubles rotation, and the route-vs-land endpoint split at this probe are unmeasured. Sibling fill10 rows on this same probe (git4,6,22,23,24,25,26,29,30; allocation in this row's brief, 2026-12-15) own their own files and angles; this file is git21's seat-level read and duplicates none of them.
- **DATA**: Tier B = this row's brief (probe: claimed34 todo8 blocked15; doubles git1,2,3,9,10,13,14,16,19,27,34,40,42; zero-open git4,6,21,22,23,24,25,26,29,30; blocked15 rows / 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals — cite, do not edit; the 10 zero-open seats emptied by routing-out/lease-expiry with no git landing since BASE, limit100-verified; scoped landed >=1914; no landing window or landed seat list is named for wave-50). Tier M = in-clone commits measured 2026-12-15 (`git log --all --grep=wave50` → 0 hits; HEAD `a2009ec` committer 2026-12-15T01:00:15Z). Tier D = set intersections and `datetime` interval arithmetic recomputed 2026-12-15. Hub `claimed_at`, per-row HELP `at`/ground/round, per-row land stamps and the probe instant are not in this clone (`burst/supervisor.py:102-106` drops the event `at`; `.superleader/` board DB gitignored/absent) — labelled unscanned (NIC), never interpolated.
- **PLAN**: (1) stand-down (slug free, verified 2026-12-15: no `*wave50*` file in `studies/`); (2) freeze the wave-50 sets from the brief (tier B) and audit the git clock (tier M); (3) join blocked ∩ zero-open and blocked ∩ doubles, and record the absent landing set as stated, not assumed; (4) band route/land rates by flag and by carried HELP-age cohort; (5) cross-wave table extended through wave-50 with recomputed median, land and route endpoints kept apart; (6) ranked recipe with deciding numbers and a named winner; (7) limits/unscanned scope; (8) checker sub-agent runs the brief CHECK + freshness + full suite.
- **DONE-10/10**: file exists and is non-empty; question, method (row sets + time fields + bands), results table (n + medians/rates), ranked recipe with deciding numbers and a named winner, limits/unscanned scope all present; >=5 dated citations; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py` exits 0; `git status` shows only this file added; full suite green.

Stand-down: `studies/git21-blocked-seat-recovery-wave50-1214.md` did not exist before this round (verified 2026-12-15; no `blocked-seat-recovery-wave50` file in this worktree). No earlier study owns this slug.

## The board's own goal (quoted, not rewritten by this file)

> "**Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure." — `docs/MASTER_GOAL.md:3-5`, read 2026-12-15.

This study serves that goal through the leader's blocked-seat rule: a seat whose row is HELP-blocked must not idle (H01), and a leader must never read a seat's refill routing as the blocked row's resolution.

## Question

At the wave-50 probe (tier B, 2026-12-15), 15 rows sit HELP-blocked on 14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42 — the identical list to waves 45, 47 and 49), claimed34/todo8/blocked15, and 10 seats read zero-open (git4,6,21,22,23,24,25,26,29,30), emptied by routing-out/lease-expiry with no git landing since BASE. Unlike wave-49, the brief names **no landing window and no landed seat list** for wave-50, and the scoped-landed floor is unchanged at >=1914. **For a seat that is HELP-blocked, what is its wave-50 recovery outcome — did it escape (land a replacement row, unblock, or get routed a refill) or stay blocked — and what rule should a leader run first?** Sub-questions: (a) of the 14 blocked seats, how many land a replacement row at this probe (escape-by-land) vs are merely routed a refill in flight vs stay censored? (b) does the routed cohort split by the probe's zero-open list and doubles list, and is that split evidence or built into the allocation? (c) is the blocked-row stock itself moved by this refill wave, or is routing-while-blocked still the two-gauge reading?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask (`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked row does not count as open and the seat reads zero-open while still holding the blocked row (two-gauge split, `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). An escape is defined three ways, kept separate because they are not the same event (`studies/git24-help-escape-resolution-rate-wave6-1214.md`, 2026-12-14): **land** (a LANDED event on a replacement row while the blocked row stays held), **unblock** (a READY flip on the blocked row itself), **route** (the seat is refilled with a replacement row while the blocked row still stands). "Doubles" is the brief's word and is undefined in-clone (precedent `studies/git13-blocked-seat-recovery-wave45-1214.md:31`, 2026-12-14), so the second row's kind on a doubled seat is unscanned; only set arithmetic on the flag is claimed here.

One-line answer: **wave-50 is a refill probe, not a landing wave — 0 of 14 blocked seats escape by land at this probe (no lands evidenced; scoped floor unchanged at >=1914) and 0 of 15 blocked rows resolve, while exactly 2 blocked seats are routed refills in flight: git21 and git24, which are precisely the blocked seats that are zero-open and precisely the blocked seats that are not doubled (2/2 vs 0/12 on both flags) — but that coincidence is partly built into this wave's allocation, which was constructed from the zero-open list, unlike wave-49's independent landing coincidence; the informative delta is the rotation: all five wave-49 escapers (git1,13,14,16,19) re-appear as doubled at wave-50 and got no refill, against 12 doubled blocked seats staying censored. DECIDED: treat a HELP-blocked seat as seat-free, refill it whenever a claimable row exists (zero-open un-doubled blocked seats first, re-read at each probe), count an escape only when the replacement row LANDS and re-read it at the follow-up probe, print routing as ROUTE and never as RESOLVED — ranked rule 1 below.**

## Prior work read (named, read 2026-12-15 before writing)

1. `studies/git13-blocked-seat-recovery-wave49-1214.md` (git13, 2026-12-15, read in full this run) — the immediately preceding cohort on the identical 14-seat blocked list: escape-by-land 5/14 = 35.7% (git1,13,14,16,19), perfect flag coincidence 5/5 vs 0/9 twice over, 0/15 rows resolved, cross-wave median 7.7%. The template and delta baseline this file extends; its doubles list (10 seats) is the wave-49→wave-50 rotation baseline.
2. `studies/git16-blocked-seat-recovery-wave49b-1214.md` (git16, 2026-12-15) and `studies/git19-blocked-seat-recovery-wave49c-1214.md` (git19, 2026-12-15) — second/third concurrent cohorts on the same wave-49 event: same 5/14 escape cohort; the wave49c file carries the HELP-age bands (F/A/S/E/W) and the wave-45 median-age shift reused in Method below (2026-12-15).
3. `studies/git21-blocked-seat-recovery-wave43-1214.md` (git21, 2026-12-14, read in full this run) — this seat's prior round: 3/14 escaped by land including git21 itself (S-only band, `:86,109`); zero-open 3/3 vs 0/11 there. Reused for this seat's repeat-escaper history and the band carry.
4. `studies/git21-blocked-seat-recovery-wave6-1214.md` (git21, 2026-12-14) — wave-6 cohort: 3/12 escaped (git2,21,24). Cited via the wave-49 file (2026-12-15).
5. `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11) — owns the status-gauge vs decisive-note split. Reused for the two-gauge reading.
6. `tests/test_help_blocked_release_1210.py` (2026-12-11) — Finding 5: seat-free is not row-released. Reused as the mechanism proof.
7. `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14) — owns the escape-endpoint definitions (land/unblock/route) and censoring discipline.

## Evidence availability (measured 2026-12-15, this run unless dated otherwise)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board fields (`claimed_at`, per-row HELP `at`/ground/round, per-row LANDED seconds, per-row filed instants of any wave-50 refill rows, probe instant) are hub-side, not exported to this clone | `burst/supervisor.py:102-106` drops the event `at`; `.superleader/` gitignored/absent (measured 2026-12-15) |
| E2 | Wave-50 hub facts (tier B): probe claimed34/todo8/blocked15; doubles git1,2,3,9,10,13,14,16,19,27,34,40,42; zero-open git4,6,21,22,23,24,25,26,29,30 (emptied by routing-out/lease-expiry, no git landing since BASE, limit100-verified); scoped landed >=1914; **no landing window or landed seat list named** | brief of row t_261215010213d1f1dc (2026-12-15) |
| E3 | Blocked set (tier B): 15 HELP rows on 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 at the wave-50 probe — the identical seat list to the wave-45 (2026-12-14), wave-47 and wave-49 (2026-12-15) probes | brief of row t_261215010213d1f1dc (2026-12-15); `studies/git13-blocked-seat-recovery-wave49-1214.md:15,52` (2026-12-15) |
| E4 | Git clock (tier M): `git log --all --grep=wave50` → 0 commits; HEAD `a2009ec` committer 2026-12-15T01:00:15Z (2026-12-14T20:00:15-05:00); no carrier commit for any wave-50 refill row is reachable on this branch — there is no wave-50 landing window to test in-window, and none is invented | `git log --all --format`, measured this run |
| E5 | My own row t_261215010213d1f1dc filed 2026-12-15T01:02:13Z (1830 s after the wave-49 window end) — a wave-50 refill filing for the emptied, HELP-blocked git21 seat, in flight at the probe, not a landing | row-id decode (first 12 digits as YYMMDDHHMMSS UTC, `tests/test_fill23_claim_to_land_1210.py:145-151`, 2026-12-10), measured this run (tier D) |
| E6 | Wave-49 reading (tier B via sibling): escape-by-land 5/14 (git1,13,14,16,19), blocked15/14 identical list, doubles 10 seats, zero-open = landed list (13), scoped >=1914 (13 new since 2026-12-15T00:27:29Z) | `studies/git13-blocked-seat-recovery-wave49-1214.md:15,51-52` (2026-12-15) |
| E7 | HELP-age bands and stamped median carried from wave-45 via wave49c: bands F/A/S/E/W; median stamped HELP age 53113 s at the wave-45 window start (n=11 stamped rows), shifted +4443 s to the wave-49 window by the wave49c file | `studies/git19-blocked-seat-recovery-wave49c-1214.md:52,71,77` (2026-12-15); `studies/git13-blocked-seat-recovery-wave45-1214.md:111-122` (2026-12-14) |

## Method

Row sets (all dates 2026-12-15 unless stated):

- **Blocked cohort B50** (n=15 rows / 14 seats at the wave-50 probe, tier B): git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (E3). These are the seats whose recovery is measured; every seat rate is stated on the 14 seats with the row-gauge figure (0/15 resolved) beside it.
- **Zero-open set Z50** (n=10 seats, tier B): git4,6,21,22,23,24,25,26,29,30 — the seats emptied by routing-out/lease-expiry with no git landing since BASE (E2); this fill10 allocated one study row per such seat. Note Z50 is *not* a landed list this wave, unlike wave-49 where zero-open == landed exactly.
- **Doubles set D50** (n=13 seats, tier B): git1,2,3,9,10,13,14,16,19,27,34,40,42 (E2).
- **Landing set L50**: none named in the brief (E2) and no carrier commit reachable (E4). Escape-by-land at the wave-50 probe is therefore 0 observed — stated as "none evidenced", a censored reading, never as proof that no hub-side land exists after the probe.
- **Routed cohort R50** (n=2 seats): B50 ∩ Z50 = {git21, git24} — blocked seats that are also zero-open and are receiving this wave's refill filings (this row is git21's; git24's allocation is in the same brief). Route = filed/in flight, not landed (E2/E5).
- **Stayed-blocked cohort SB50** (n=12 seats): git1,2,9,10,13,14,16,19,27,34,40,42 — in B50, not zero-open, no refill routed at this probe (censored), not refuted.
- **Prior cohorts** (mechanism/series data, never pooled into B50's denominator): wave-43 (escape seats {git1,10,21}), wave-45 (escape seats {git13,14,16,24,40}), wave-47 (escape seat {git19}), wave-49 (escape seats {git1,13,14,16,19}), all on the identical or near-identical blocked list.

Time fields:

- `land_at` (wave level only) — **absent for wave-50** (E2/E4); no per-row ordering, gap or filed→land leg is claimed, and no median land lag exists here.
- `probe_at` — unstamped in the brief (NIC); the brief's counts are the tier-B reading around it. The only dated bracket used is wave-49 window end → my filing = 1830 s (E5), labelled a filing lag, never the probe instant.
- `route_at` — my filing 2026-12-15T01:02:13Z is decodable for git21 only (E5, tier D); git24's refill filing stamp is NIC in this clone.
- `filed_at` — decodable only for my own row (E5), tier D.
- Derived legs (recomputed this run with stdlib `datetime`; each stated with its clocks): wave-32 latest probe bound 2026-12-14T19:41:26Z → my filing 19247 s (5h20m47s; every B50 seat was already in the wave-32 blocked set, E3/E6 chain, so HELP→route legs are guaranteed lower bounds ≥19247 s); stock sweep 2026-12-14T08:52:39Z → my filing 58174 s (16h9m34s); wave-49 window start 2026-12-15T00:31:16Z → my filing 1857 s; wave-47 floor base 2026-12-14T23:48:41Z → my filing 4412 s. Carried median stamped HELP age (E7): 53113 s at the wave-45 window start 2026-12-14T23:17:13Z (wave-49 start minus the 4443 s shift in E7), shifted by the recomputed 6300 s to my filing = ≥59413 s (n=11 stamped rows, tier-D shift, labelled bound).

Bands (by the brief's per-seat flags, then by carried HELP-age cohort — same shape as the wave-45/47/49 siblings so cohorts are comparable):

- Band Z (zero-open at probe): B50 ∩ Z50 = {git21,git24}, n=2 — exactly R50. (Zero-open at wave-50 is the emptied-seat refill allocation itself, so Z membership channels routing by construction; see Limits.)
- Band D (doubled at probe): B50 ∩ D50 = {git1,2,9,10,13,14,16,19,27,34,40,42}, n=12; B50 \ D50 = {git21,git24}, n=2 — also exactly R50. At wave-50 the two flags coincide on the blocked seats, as at waves 45/47/49, but here the routed predicate is the allocation, not an independent landing set.
- Band F/A/S/E/W (HELP-age cohorts carried from wave-45, E7): F n=6 (git13,14,16,19,27,42), A n=3 (git2,10,24), S-only n=2 (git21,40), E n=2 (git1,9), W n=1 (git34, age NIC). The 15th blocked row (duplicate seat unscanned, E2) cannot be banded and is excluded from seat-level bands.

Censoring: a seat with no landing observed by the probe is censored at the probe (its escape-by-land time is > probe, or never), never counted as zero-duration and never as a point, per `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14). A routed seat is likewise censored for the land endpoint until its replacement row lands. Post-probe legs (wave-29's 23.1% → 38.5% growth, `studies/git13-blocked-seat-recovery-wave45-1214.md:37`, 2026-12-14) are unscanned here (E4), so every wave-50 rate is a probe-instant lower bound on the cohort's eventual escape-by-land count.

## Results

### Table 1 — outcome by seat at the wave-50 probe (n=14 blocked seats / 15 rows; tier B flags)

| Seat | Zero-open? | Doubled? | Routed? | Outcome at probe |
|---|---|---|---|---|
| git21 | yes | no | yes (this row, E5) | **routed refill in flight**; blocked row still held; no land evidenced |
| git24 | yes | no | yes (sibling allocation) | **routed refill in flight**; blocked row still held; no land evidenced |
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

Outcome counts at the probe: E-land 0/14 seats = 0% evidenced (row gauge: 0/15 blocked rows resolved = 0%); censored for land 14/14. E-route (refill filed, blocked row held) 2/14 = 14.3%. E-unblock (own-row READY flip) 0 observed. Self-reading labelled: git21 is in R50 and this study is that seat's wave-50 refill (filed 01:02:13Z, E5) — the seat's inclusion rests on the brief's tier-B lists (E2/E3), not on this file.

### Table 2 — probe-endpoint rate by flag and HELP-age band (route and land kept apart)

| Band / measure | n | Routed (in flight) | Landed (evidenced) | Rate |
|---|---:|---:|---:|---|
| Zero-open blocked (Band Z) | 2 | 2 | 0 | route 2/2 = 100.0%; land 0/2 = 0% |
| Not zero-open blocked | 12 | 0 | 0 | route 0/12 = 0%; land 0/12 = 0% (censored) |
| Un-doubled blocked | 2 | 2 | 0 | route 2/2 = 100.0%; land 0/2 = 0% |
| Doubled blocked | 12 | 0 | 0 | route 0/12 = 0%; land 0/12 = 0% (censored) |
| F (fresh round-4) | 6 | 0 | 0 | 0/6 = 0% |
| E (wave-entry) | 2 | 0 | 0 | 0/2 = 0% |
| A (aged) | 3 | 1 (git24) | 0 | route 1/3 = 33.3%; land 0% |
| S-only (stock-era) | 2 | 1 (git21) | 0 | route 1/2 = 50.0%; land 0% |
| W (git34, age NIC) | 1 | 0 | 0 | 0/1 = 0% |
| **Total B50** | **14 seats / 15 rows** | **2 seats** | **0 seats** | **route 2/14 = 14.3% seats; land 0/14 = 0%; 0/15 = 0% rows resolved** |
| Blocked share at probe | 15 of 57 | — | — | 15/(claimed34+todo8+blocked15) = 26.3% |

Band sizes n<=6 are printed for completeness; the only stable readings are the flag splits (2/2 vs 0/12 on route, 0/14 on land) and the totals. The duplicate 15th blocked row's seat is unscanned (E2), so the seat rate (route 2/14, land 0/14) is the headline and any row-level routed rate is a bound, not a point. HELP→route median lower bound (n=2 routed seats, both ≥19247 s, tier D) = ≥19247 s; carried median stamped HELP age ≥59413 s (n=11, tier-D shift, E7). No filed→land median exists here (no lands, E4).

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
| **wave-50** | **14 seats / 15 rows** | **0 evidenced (route 2: git21,24)** | **0.0% seats (0/15 rows)** | **this file (2026-12-15)** |

Cross-wave median escape-by-land rate = 7.7% (n=13 waves incl. wave-50's 0%, median of the stated rates, recomputed 2026-12-15, tier D; the median is unchanged). Wave-50's 0% land rate is the joint-lowest reading (with waves 30/36) but is a censored probe reading on a refill wave with no landing set named — it is not pooled with the landing-wave readings as if the same endpoint had been observed.

### Table 4 — wave-49 -> wave-50 deltas on the identical blocked list

| Measure | n | Value |
|---|---|---|
| Blocked stock | 15 rows / 14 seats -> 15 / 14 | identical seat lists (E3/E6) at a **fourth** consecutive probe (waves 45, 47, 49, 50); 0 entries, 0 exits; core stock age at my filing 58174 s (16h9m34s) from the 2026-12-14T08:52:39Z sweep |
| Probe counts | claimed15/todo24/blocked15 -> claimed34/todo8/blocked15 | total 54 -> 57 (+3); blocked unchanged at 15 (share 27.8% -> 26.3%); the claimed/todo shift is a probe-shape change (no per-row read claimed) |
| Doubles list | 10 seats -> 13 seats | added exactly the five wave-49 escapers {git1,13,14,16,19}; dropped exactly {git21,24} (wave-50's routed pair); doubled blocked seats 9 -> 12, un-doubled blocked seats 5 -> 2 |
| Zero-open list | 13 seats == landed list -> 10 emptied seats | at wave-49 zero-open was the post-land reading; at wave-50 zero-open is the pre-refill emptied set ("no git landing since BASE", E2) — the same word, opposite side of the land event |
| Endpoint at probe | land 5/14 -> route 2/14, land 0/14 | wave-49 could print escapes; wave-50 can only print routings in flight — comparing 35.7% (land) with 14.3% (route) as one series would mix endpoints |
| Scoped landed | >=1914 -> >=1914 | floor unchanged (tier B, E2/E6); no new wave-50 lands are asserted by this probe (floor, not a count — see Limits) |

### Deciding numbers (all recomputed 2026-12-15)

- **Seat route 2/14 = 14.3%; seat land 0/14 = 0%; row resolution 0/15 = 0%.** The same probe that routes two blocked seats still lists all 15 blocked rows. Counting routing as landing would overstate escapes by 2 seats (14.3 points against 0/14 landed); counting routing as row resolution overstates by 14.3 points against 0/15 rows — the exact two-gauge split the tree already owns (`tests/test_help_blocked_release_1210.py`, 2026-12-11).
- **Both probe flags coincide with routing on B50 — 2/2 vs 0/12, twice** (zero-open and un-doubled; routed/zero-open/un-doubled are the same 2-seat set). Unlike waves 45/47/49, where the flags coincided with an independently observed landing set, here the fill10 allocation was built from the zero-open list (E2), so the zero-open half of the coincidence is definitional. Association only, and weaker evidence than the wave-49 split: the mechanism is hub-side (E1), the flags are probe-instant tier-B readings (E2), and the 15th row's seat is NIC.
- **The stock did not move — fourth consecutive identical probe.** Identical 15-row/14-seat lists at waves 45, 47, 49 and 50; 0 exits across all four probes; core held 58174 s (16h9m34s) from the 2026-12-14T08:52:39Z sweep to my filing. Seven seats have escaped-by-land cumulatively across waves 45+47+49 (7/14 = 50.0% distinct seats, wave-49 file 2026-12-15); zero rows have left. Routing moves work, never the block.
- **What changed between wave-49 (land 5/14) and wave-50 (route 2/14, land 0) is the doubles list again, not the blocked list.** The blocked list is byte-identical; the doubles list grew 10 -> 13, adding exactly the five wave-49 escapers {git1,13,14,16,19} and dropping exactly {git21,24} — and those two are exactly wave-50's routed pair. A leader reading only the blocked list sees no change across four probes; the flag delta is the only place the cohort turns over. (Association on n=14 at four probes; mechanism unscanned, E1.)
- **Routing rotates to seats that stayed blocked last wave; it does not mint new escapers here.** git21 and git24 were both censored (no land) at wave-49; git24 escaped at waves 6 and 45, git21 at waves 6 and 43 (cited series, 2026-12-14/15), so neither is a first-ever escaper. Cumulative distinct escape-by-land seats across waves 45+47+49 stays 7/14 = 50.0% at wave-50 (route adds 0 lands), with 0/15 rows resolved in every wave.
- **Age does not gate routing this wave.** Routed seats span the A (git24) and S-only (git21) bands, while the fresh F band — 4/6 of which landed at wave-49 — routes 0/6 here; all bands carry HELP→route lower bounds ≥19247 s (5h20m47s). With n=2 routed seats, no band rate (A 1/3, S 1/2) ranks bands; the flag, not the band, is the routing predicate at this probe.
- **No post-probe land leg is measurable this wave.** Wave-29's reading grew 23.1% → 38.5% over ~2 h on tier-M legs. Wave-50 has no landing window (E2) and no carrier commit on this branch (E4: 0 wave50 hits, HEAD `a2009ec` 2026-12-15T01:00:15Z), so even the route filings' landings cannot be read in-clone. 0/14 land and 2/14 route are therefore labelled censored probe-instant bounds, and the follow-up re-read is mandatory.

## Findings

F1. **Wave-50 prints routing, not recovery.** 2/14 blocked seats routed (14.3%), 0/14 escaped by land, 0/15 rows resolved at the probe. The reading is censored on both endpoints: route is in flight (E5), land is unobserved in-clone (E4).

F2. **Route is the only endpoint observed in wave-50.** No own-row READY flip (unblock) and no land is evidenced for any B50 seat. Pooling route with land repeats the endpoint error the wave-12/wave-15 siblings pin — and at wave-50 the pool would be the whole headline (2 route, 0 land).

F3. **Routing while blocked is the two-gauge reading, fourth probe running.** The probe names both routed seats blocked after their refill filings; the note gauge holds 0/15 exits; stock identical across waves 45, 47, 49 and 50. Seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11); flow conservation — the stock changes only on release events on the blocked rows themselves, which this clone cannot read (E1).

F4. **Both probe flags perfectly match the routing cohort — for the weakest reason yet.** Wave-49: 5/5 vs 0/9 against an independent landing set; wave-50: 2/2 vs 0/12 against an allocation built from the zero-open list. The wave-49→wave-50 outcome change (land 5/14 → route 2/14) still tracks the doubles delta (added the five escapers, dropped the routed pair) on a byte-identical blocked list (F5), but the zero-open coincidence must not be cited as predictive evidence this wave.

F5. **The doubles rotation is exact and complete.** D50 = (D49 \ {git21,git24}) ∪ {git1,13,14,16,19}: every wave-49 escaper is doubled at wave-50, every wave-50 routed seat was un-doubled by the same delta, and the routed pair is disjoint from the wave-49 escape cohort. The refill predicate must key on the current probe's flags, not on last wave's escapees — last wave's escapers are this wave's doubled seats with no refill.

F6. **"Zero-open" flips side of the land event between waves 49 and 50.** At wave-49 zero-open == the landed list (post-land reading, 13/13); at wave-50 zero-open == the emptied refill allocation with no git landing since BASE (pre-land reading, E2). A leader quoting "zero-open blocked seats escaped 5/5" (wave-49) and "2/2" (wave-50) in one breath mixes a post-land observation with a pre-land routing rule.

F7. **The wave-50 measurement ceiling is the absent landing set.** With no window named (E2) and 0 wave50 commits on this branch (E4), per-row ordering, filed→land legs and post-probe growth are all NIC; even git24's route filing stamp is NIC (only git21's is decodable, E5). Any follow-up read of this cohort needs hub stamps or the pushed carrier commits, re-read at a named later instant.

## Ranked recipe: HELP-blocked seat recovery on a refill probe (scored; winner named)

Weights (same as the wave-6/12/15/16/22/24/29/43/45/47/49 siblings on this slug): seat utilisation 0.35, gauge correctness 0.25, measurability 0.20, cost/safety 0.20. Scores 1-5.

| Rank | Rule | Util. | Gauge | Meas. | Cost | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Treat HELP-blocked as seat-free: refill it whenever a claimable row exists, zero-open un-doubled blocked seats first (the current probe's flags, not last wave's escapees); count an escape only when the replacement row LANDS, re-read at the follow-up probe rather than the route instant; print routing as ROUTE, never as RESOLVED; keep the blocked row held on its own notes (two gauges side by side).** Deciding numbers: wave-50 routes 2/14 = 14.3% with land 0/14 and 0/15 rows resolved (series land median 7.7%, n=13 waves); routed cohort exactly the zero-open un-doubled blocked seats (2/2 vs 0/12, definitional this wave — F4); wave-49→wave-50 rotation is exact in the doubles delta (all five escapers re-doubled, both routed seats dropped) on a blocked list identical across four probes (0 exits, core 58174 s); no land leg measurable in-clone (wave-29 grew 23.1% → 38.5%), so the follow-up re-read is mandatory, not optional. | 5 | 5 | 3 | 4 | **4.40** |
| 2 | **Measure-only: per blocked seat print HELP origin band, probe at, replacement-row filed/land at, zero-open and double flags, and blocked status at each instant (probe, follow-up); file nothing extra.** Correct clocks and endpoint labels, but by itself it leaves the seat idle. Adopted as rule 1's instrumentation, never instead of it. | 3 | 5 | 5 | 3 | **3.90** |
| 3 (REJECTED) | **Count the seat's route filing as the blocked row's resolution (or as an escape-by-land).** Deciding numbers against: would report 2/14 = 14.3% resolved/escaped against 0/14 landed and 0/15 rows landed — a 14.3-point overstatement on both gauges; the probe still lists all 15 blocked rows after the filings; wave-49's 5/14 route-as-resolution would overstate by 35.7 points. | 5 | 1 | 4 | 2 | **3.20** |
| 4 (REJECTED) | **Wait for the HELP answer before giving the seat other work.** Deciding numbers against: contradicts H01 (`burst/KIT_PREAMBLE.txt:19`); both wave-50 routings filed replacement rows while blocked, none waited for an answer event; the 12 un-routed seats stayed censored at the probe. | 1 | 3 | 2 | 5 | **2.50** |
| 5 (REJECTED) | **Auto-release or reassign the blocked row when its seat is routed a refill.** Deciding numbers against: seat-free ≠ row-released (2026-12-11); flow conservation — the stock was identical (15 rows/14 seats) across waves 45, 47, 49 and 50 while 30+ rows landed or routed; the gate never reads a HELP block (`superleader/ready_note.py:84-104` recognises READY/LANDED/SEEN/FIX, no HELP kind), so a route cannot clear it. | 4 | 1 | 2 | 2 | **2.45** |

Arithmetic (weights 0.35/0.25/0.20/0.20): rule 1 = 1.75+1.25+0.60+0.80 = 4.40. Rule 2 = 1.05+1.25+1.00+0.60 = 3.90. Rule 3 = 1.75+0.25+0.80+0.40 = 3.20. Rule 4 = 0.35+0.75+0.40+1.00 = 2.50. Rule 5 = 1.40+0.25+0.40+0.40 = 2.45.

Winner: rule 1 — the only option that both uses the seat (utilisation 5: the two zero-open un-doubled blocked seats are exactly the routed ones, and the refill predicate must be re-read each probe because the doubles list itself rotated between waves 49 and 50) and keeps the gauges separate (gauge 5: the filing prints as ROUTE, the blocked row stays held until its own release event). Its measurability drops to 3 this wave (wave-49's rule 1 scored 4) because wave-50 evidences no land leg at all (E2/E4): without the follow-up re-read, wave-50's 0% land would be misread as final — wave-29 proved the same cohort shape grows for ~2 h once replacement rows land. Rule 2's clocks are adopted as rule 1's instrumentation.

Measurable check for the winner (follow-up probe): for every HELP-blocked seat print HELP `at` (or band label), probe `at`, replacement-row filed `at` and land `at` (or worktree-created proxy, labelled), zero-open flag, double flag, and the blocked row's status at each instant; re-read the escape count at the follow-up probe, not at the route filing. Rule 1 predicts: (a) the land-escape count is non-decreasing between the wave-50 probe and the follow-up once git21/git24's refill rows land (wave-29 shape: +2 seats by ~2 h); (b) the next wave's routed/escaped cohort is again drawn from that probe's zero-open un-doubled blocked seats, not necessarily from {git21,git24} — wave-50's routed pair were wave-49's censored seats; (c) the blocked-row stock changes only on release events on the blocked rows themselves. Falsifiers: (a) a blocked seat leaves the list with no release event on its own row — a phantom resolution (kit S01), not a rule win; (b) a blocked row lands with no DECIDED or repair note between HELP and LANDED — the mechanism claim is wrong; (c) at the follow-up probe the land reading is still 0 while git21/git24's refill rows have landed — the route→land endpoint split failed.

## Limits / unscanned scope (stated honestly)

- Board fields (`claimed_at`, per-row HELP `at`/ground/round, per-row LANDED seconds, refill filing stamps beyond my own row, the probe instant, and every blocked-row status after the probe) are hub-side and unscanned (E1): "routed" rests on the brief's allocation lists (tier B) plus set arithmetic, not on a board stamp or carrier commit read in this clone.
- **No wave-50 landing set exists in the brief** (E2) and no carrier commit is reachable on this branch (E4: 0 wave50 hits at HEAD `a2009ec`, 2026-12-15T01:00:15Z). Escape-by-land 0/14 is therefore "none evidenced at the probe", a censored lower bound — hub-side lands after the probe, if any, would revise it upward. The unchanged scoped floor >=1914 (E2/E6) is a tier-B floor at two probe instants, not proof of zero intervening lands; no finding rests on it beyond "no new lands asserted".
- The probe instant is unstamped in the brief: the 1830 s wave-49-end → my-filing interval (E5) is a filing lag, not the probe time, and no hub→probe lag is claimed for wave-50. git24's route filing stamp is NIC (only git21's row id is decodable here, E5).
- 15 rows on 14 seats forces exactly one doubly-blocked seat by arithmetic, but no in-clone source names it (same bound as waves 43/45/47/49); if the brief's doubles list is exhaustive for two-row seats, the candidates are bounded to the 12 blocked ∩ doubled seats. Escape rates are therefore stated per seat; the row-gauge figure claimed is 0/15 resolved.
- "Doubles" semantics are unscanned (brief-tier word, undefined in-clone, 2026-12-14 precedent in Prior work): whether a doubled seat's second row is todo, claimed, landed or blocked is not read here; only set bounds on the flag are claimed. The perfect flag coincidence (F4) is weaker evidence than waves 45/47/49 because the wave-50 allocation was built from the zero-open list — the zero-open↔route match is partly definitional, and neither flag is credited causally; the mechanism (refill loop eligibility) is hub-side (E1).
- Cross-wave comparison (waves 6-49) is cited from sibling studies with their own denominators and probe shapes, not re-measured here; rates are never pooled across waves, landing-wave and refill-wave endpoints are never pooled (Table 3/4), and wave-32's blocked set (includes git41) differs from B50's 14 seats. Only the median over the cited land rates is recomputed (tier D, 2026-12-15).
- The 12 un-routed seats may escape by unblock, route or land after the probe; neither endpoint is evidenced here. Their status is "not routed at this probe", not "not escaped". The 2 routed seats may yet land their refills; their status is "routed, land censored", not "escaped".
- Sibling fill10 studies on this same wave-50 probe (git4,6,22,23,24,25,26,29,30, allocation in this row's brief) are absent from this checkout at write time; nothing of theirs is duplicated or anticipated, and if their landed files read the same tier-B sets differently, the discrepancy belongs to the follow-up probe, not to silent edit of either file.
- Only the seats named in the brief are in scope; other seats' blocked→escape legs and non-study (engine/bot) rows are unscanned; the routing-out/lease-expiry cadence that emptied the zero-open seats is engine/supervisor-side.
- This study is "study only" per the brief: it changes no other file, edits no blocked row, and owns no engine/bot behaviour. Its own seat's recovery (git21 in R50, this row as its refill) is reported as a labelled tier-B/D reading (E5, Table 1 note), never scored as proof of the rule.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row t_261215010213d1f1dc (fill10 cycle469, allocation git21 blocked-seat-recovery-wave50): probe claimed34/todo8/blocked15; doubles git1,2,3,9,10,13,14,16,19,27,34,40,42; zero-open git4,6,21,22,23,24,25,26,29,30 (emptied by routing-out/lease-expiry, no git landing since BASE, limit100-verified); blocked15/14 HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1914; no landing window named | 2026-12-15 | tool (row brief) | Probe readings, blocked set, both flags, routed set, scoped base |
| S2 | `studies/git13-blocked-seat-recovery-wave49-1214.md` (git13, 2026-12-15): escape-by-land 5/14 (git1,13,14,16,19), identical blocked15/14 list, doubles 10 seats, zero-open == landed list, cross-wave median 7.7% | 2026-12-15 | tool | Preceding cohort, retention baseline, doubles delta baseline, template |
| S3 | `studies/git16-blocked-seat-recovery-wave49b-1214.md` (git16, 2026-12-15) and `studies/git19-blocked-seat-recovery-wave49c-1214.md` (git19, 2026-12-15): same 5/14 cohort; wave49c carries HELP-age bands F/A/S/E/W and the wave-45 median-age shift | 2026-12-15 | tool | Sibling cohorts, band carry, median-age shift |
| S4 | `studies/git21-blocked-seat-recovery-wave43-1214.md` (git21, 2026-12-14): escape-by-land 3/14 incl. git21 (S-only), zero-open 3/3 vs 0/11 | 2026-12-14 | tool | This seat's prior round, repeat-escaper history |
| S5 | `studies/git13-blocked-seat-recovery-wave45-1214.md` (git13, 2026-12-14): escape-by-land 5/14 (git13,14,16,24,40), perfect flag coincidence 5/5 vs 0/9, 0/15 resolved, stock sweep 2026-12-14T08:52:39Z, median stamped age 53113 s (n=11) | 2026-12-14 | tool | Prior round, flag-split precedent, stock-age and median-age baselines |
| S6 | `studies/git21-blocked-seat-recovery-wave6-1214.md` (git21, 2026-12-14): wave-6 3/12 escaped (git2,21,24) | 2026-12-14 | tool | Cross-wave rates, git21/git24 early escapes |
| S7 | `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14): escape endpoints land/unblock/route; censoring discipline | 2026-12-14 | tool | Endpoint definitions, censoring |
| S8 | `tests/test_help_blocked_release_1210.py` (2026-12-11) and `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11): seat-free ≠ row-released; status gauge vs decisive-note gauge | 2026-12-11 | tool | Two-gauge split, flow conservation |
| S9 | `burst/supervisor.py:102-106` (read 2026-12-15): `notes_of` drops the event `at`; `superleader/ready_note.py:84-104` (read 2026-12-15): `_kind_of` recognises READY/LANDED/SEEN/FIX — no HELP kind, the gate never reads a HELP block | 2026-12-15 | tool | NIC proof, gate mechanics |
| S10 | `git log --all --format` measured this run: 0 hits for `--grep=wave50`; HEAD `a2009ec` committer 2026-12-15T01:00:15Z | 2026-12-15 | tool (git measurement) | Tier-M absence proof, freeze clock |
| S11 | Row-id decode of t_261215010213d1f1dc computed this run: filed 2026-12-15T01:02:13Z (1830 s after the wave-49 window end); method `tests/test_fill23_claim_to_land_1210.py:145-151` (2026-12-10) | 2026-12-15 | tool (row-id decode) | My filing stamp, refill labelling |
| S12 | `burst/KIT_PREAMBLE.txt:19` (H01, read 2026-12-15) and `docs/MASTER_GOAL.md:3-5` (goal quote, read 2026-12-15); `tools/study_freshness_check.py` dating rules (60-day tool / 2-year method windows, read 2026-12-15) | 2026-12-15 | tool | The rule this study times; the board's own goal; freshness classes |

Dated tally: S1-S12 = 12 dated sources, 2026-12-10 to 2026-12-15, all inside the 60-day tool threshold at reference date 2026-12-15.

Foundational methods (not counted in the dated tally; proven math, any age): flow conservation (a stock changes only by entries minus exits); set arithmetic (blocked ∩ zero-open/doubles sets); median of a stated n; elapsed-time arithmetic against stated bounds; 2/14 = 14.3%, 12/14 = 85.7%, 0/14 = 0%, 0/15 = 0%, 15/57 = 26.3%, 15/54 = 27.8%, 1/3 = 33.3%, 1/2 = 50.0%, intervals 1830 / 1857 / 4412 / 6300 / 19247 / 58174 s, age lower bounds 5h20m47s and 16h9m34s, carried median-age shift 53113 + 6300 = 59413 s.

## CHECK (this run, 2026-12-15)

`test -f studies/git21-blocked-seat-recovery-wave50-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-blocked-seat-recovery-wave50-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git21-blocked-seat-recovery-wave50-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this study file added by this row. The pre-existing harness `opencode.json` modification (present on entry, 2026-12-15, measured before my first edit) is not row work, is reported here, is never staged, and is left for the supervisor — same precedent as the wave-49 siblings.

## FILES

studies/git21-blocked-seat-recovery-wave50-1214.md (new, this file only)

Base HEAD at write time: `a2009ec` (committer 2026-12-15T01:00:15Z). Branch: this row's burst branch.
