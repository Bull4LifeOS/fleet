# SL-GOAL study: git9 blocked-seat recovery wave-51 — HELP escape outcomes on a landing wave (fill25 cycle470)

Slug: `git9-blocked-seat-recovery-wave51-1214` · Seat: git9 · Row: t_26121501120705b2d7 (SL-GOAL fill25, cycle470)

Study date: 2026-12-15. Censor clocks: wave-51 hub landing window 2026-12-15T01:02:25-01:03:16Z (tier B, brief; 23 rows landed git, proofs PASS); my row filed 2026-12-15T01:12:07Z (tier D, row-id decode; 531 s after the window end); branch HEAD `0497e03` committer 2026-12-15T01:43:42Z (tier M, measured this run); scoped landed >=1937 (tier B, brief — 23 new since 2026-12-15T01:02:24Z).

FILES: studies/git9-blocked-seat-recovery-wave51-1214.md (new, only changed file)

## STUDY note (FIRST-GO, written before the first body line of this file)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this checkout (measured 2026-12-15: `ls tools/` shows only `tools/study_freshness_check.py`), so per the in-tree precedent (`studies/git21-blocked-seat-recovery-wave50-1214.md:11`, 2026-12-15; `studies/git28-seat-claim-age-distribution-wave51b-1214.md:11`, 2026-12-15) the note ships inside the deliverable and no door pass is claimed. DECIDED: no separate gates file — the brief allows only this one new study file, so the gates live in DONE-10/10 below and the CHECK section; an extra file would itself fail DONE WHEN 3.

- **ASKS**: one dated-source study answering the git9 fill25-cycle470 allocation: blocked-seat recovery outcomes wave-51 (HELP escape; study only) — for the 14 HELP-blocked seats (15 blocked rows) at the wave-51 probe, which escaped by landing a replacement row and which stayed blocked, how that splits by the probe's zero-open (landed) list and doubles list, what the HELP→land legs are where dated, and the ranked rule with deciding numbers. Deliverable: this one new study file; no code, no engine/bot edits, no other study touched, no edit to any blocked row.
- **BEST**: reuse-after-audit, gap only. The mechanism is owned: H01 (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-15) frees a blocked seat; the two-gauge split by `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11); seat-free is not row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11); escape endpoints (land/unblock/route) and censoring by `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14). The immediately preceding cohort is the wave-50 refill probe on the identical blocked list (`studies/git21-blocked-seat-recovery-wave50-1214.md`, 2026-12-15: route 2/14, land 0/14 evidenced, no landing set). Gap owned here: nobody has read wave-51 — a *landing* wave again (hub window named, 23 lands) — as blocked-seat recovery: the blocked∩landed join at 8/14, the exact doubles rotation wave-50→wave-51, the F-band HELP→land median on the wave-51 train, and the cumulative distinct-escaper union extended through wave-51. The landed wave-51 sibling `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (2026-12-15) owns claim-age distribution on both bases; this file joins its dated train to the blocked set only and duplicates none of its medians.
- **DATA**: Tier B = this row's brief (hub window 2026-12-15T01:02:25-01:03:16Z, 23 landed + git11,28 routing-out = 25 zero-open seats; claimed19/todo8/blocked15; doubles git1,2,3,10,21,24,27; blocked15 rows / 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals — cite, do not edit; scoped landed >=1937). Tier M = in-clone commits measured 2026-12-15 (`git log`: escaper carriers `4156c46`, `48f8ac5`, `5ec2126`, `8f2214c`, `d6922bf`, `69fdced`, `615dfcf`, `750f24c`, all committer 2026-12-15T00:58:50-01:00:13Z; HEAD `0497e03` 2026-12-15T01:43:42Z). Tier D = set intersections and `datetime` arithmetic recomputed 2026-12-15. Hub `claimed_at`, per-row HELP `at`/ground, per-row hub LANDED seconds inside the window are not in this clone (`burst/supervisor.py:102-106` drops the event `at`; `.superleader/` board DB gitignored/absent) — labelled unscanned (NIC), never interpolated.
- **PLAN**: (1) stand-down (slug free, verified 2026-12-15: no `git9-blocked-seat-recovery-wave51` file); (2) freeze the wave-51 sets from the brief (tier B) and audit the git clock (tier M); (3) join blocked ∩ landed, blocked ∩ zero-open, blocked ∩ doubles; (4) band escape by flag and by carried HELP-age cohort; (5) HELP→land legs only where a HELP window is dated (F band), bounds elsewhere, never a point over n=8; (6) cross-wave table extended through wave-51 with recomputed median, cumulative union kept to its stated series; (7) ranked recipe with deciding numbers and a named winner; (8) limits/unscanned scope; (9) checker sub-agent runs the brief CHECK + freshness + full suite.
- **DONE-10/10**: file exists and is non-empty; question, method (row sets + time fields + bands), results table (n + medians/rates), ranked recipe with deciding numbers and a named winner, limits/unscanned scope all present; >=5 dated citations; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py` exits 0; `git status` shows only this file added; full suite green.

Stand-down: `studies/git9-blocked-seat-recovery-wave51-1214.md` did not exist before this round (verified 2026-12-15). No earlier study owns this slug; git9's own prior blocked rounds are waves 12, 18, 31, 40 only.

## The board's own goal (quoted, not rewritten by this file)

> "**Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure." — `docs/MASTER_GOAL.md:3-5`, read 2026-12-15.

This study serves that goal through the leader's blocked-seat rule: a seat whose row is HELP-blocked must not idle (H01), and a leader must never read a seat's refill routing as the blocked row's resolution.

## Question

At the wave-51 probe (tier B, hub window 2026-12-15T01:02:25-01:03:16Z), 15 rows sit HELP-blocked on 14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42 — the identical list to waves 45, 47, 49 and 50), claimed19/todo8/blocked15, and 25 seats read zero-open: 23 rows landed git in the window (proofs PASS) plus git11 and git28 routing-out. Unlike wave-50, which named no landing window and no landed set, wave-51 is a landing wave again and the scoped-landed floor rose >=1914 → >=1937 (+23, tier B). **For a seat that is HELP-blocked, what is its wave-51 recovery outcome — did it escape by landing a replacement row, or stay blocked — and what rule should a leader run first?** Sub-questions: (a) of the 14 blocked seats, how many escape by land at this probe vs stay censored, and does the escape cohort split by the probe's landed/zero-open list and doubles list? (b) what are the HELP→land legs of the escapers where HELP is dated, and what must stay a bound? (c) is the blocked-row stock itself moved, or is routing/landing-while-blocked still the two-gauge reading?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask (`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked row does not count as open and the seat reads zero-open while still holding the blocked row (two-gauge split, `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). An escape is defined three ways, kept separate because they are not the same event (`studies/git24-help-escape-resolution-rate-wave6-1214.md`, 2026-12-14): **land** (a LANDED event on a replacement row while the blocked row stays held), **unblock** (a READY flip on the blocked row itself), **route** (the seat is refilled with a replacement row while the blocked row still stands). "Doubles" is the brief's word and is undefined in-clone (precedent `studies/git13-blocked-seat-recovery-wave45-1214.md:31`, 2026-12-14), so the second row's kind on a doubled seat is unscanned; only set arithmetic on the flag is claimed here.

One-line answer: **wave-51 escapes 8 of 14 blocked seats by land — 8/14 = 57.1% of seats, 8/23 = 34.8% of the wave's lands, the series high — while 0 of 15 blocked rows resolve; the escapers {git9,13,14,16,19,34,40,42} are exactly the zero-open (landed) blocked seats and exactly the un-doubled blocked seats (8/8 vs 0/6 on both flags, association only), the six censored seats {git1,2,10,21,24,27} are exactly the doubled ones, and the doubles list rotated exactly: wave-50's routed pair {git21,git24} are now doubled and censored, wave-51's eight escapers are exactly the seats dropped from the doubles list. DECIDED: treat a HELP-blocked seat as seat-free, refill it whenever a claimable row exists (zero-open un-doubled blocked seats first, re-read the flags at each probe), count an escape only when the replacement row LANDS, and print routing as ROUTE and row resolution separately — ranked rule 1 below.**

## Prior work read (named, read 2026-12-15 before writing)

1. `studies/git21-blocked-seat-recovery-wave50-1214.md` (git21, 2026-12-15, read in full this run) — the immediately preceding cohort on the identical 14-seat blocked list: a refill probe with no landing set, route 2/14 {git21,git24}, land 0/14 evidenced, 0/15 rows, doubles 13, exact wave-49→wave-50 rotation. The template and delta baseline this file extends.
2. `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (git28, 2026-12-15, read in full this run) — the landed wave-51 sibling: train n=25 commits 2026-12-15T00:58:43-01:00:15Z (tier M), brief landed subset n=23, commit→hub bracket [130,273] s, zero-open∩blocked = 8 {git9,13,14,16,19,34,40,42}. Cited for the train and the overlap join; its claim-age medians are hers, not re-derived here.
3. `studies/git16-blocked-seat-recovery-wave49b-1214.md` (git16, 2026-12-15) — wave-49 second cohort: escape-by-land 5/14, HELP→land median 57414 s (n=5 windowed seats, tier M), F-band HELP window 2026-12-14T08:31:07-08:32:53Z reused below for wave-51's F escapers.
4. `studies/git13-blocked-seat-recovery-wave49-1214.md` (git13, 2026-12-15) and `studies/git19-blocked-seat-recovery-wave49c-1214.md` (git19, 2026-12-15) — wave-49 first/third cohorts on the identical list: 5/14 escaped {git1,13,14,16,19}, 0/15 rows; wave49c carries the HELP-age bands (F/A/S/E/W) and the median-age shift reused in Method.
5. `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11) and `tests/test_help_blocked_release_1210.py` (2026-12-11) — status-gauge vs decisive-note split; seat-free is not row-released. Reused for the two-gauge reading.
6. `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14) — owns the escape-endpoint definitions (land/unblock/route) and censoring discipline.

## Evidence availability (measured 2026-12-15, this run unless dated otherwise)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board fields (`claimed_at`, per-row HELP `at`/ground/round, per-row hub LANDED seconds, probe instant beyond the window) are hub-side, not exported to this clone | `burst/supervisor.py:102-106` drops the event `at` (re-read this run); `.superleader/` gitignored/absent (measured 2026-12-15) |
| E2 | Wave-51 hub facts (tier B): window 2026-12-15T01:02:25-01:03:16Z, 23 landed + git11,28 routing-out; claimed19/todo8/blocked15; doubles git1,2,3,10,21,24,27; scoped landed >=1937 (23 new since 2026-12-15T01:02:24Z) | brief of row t_26121501120705b2d7 (2026-12-15) |
| E3 | Blocked set (tier B): 15 HELP rows on 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 at the wave-51 probe — the identical seat list to waves 45, 47, 49 and 50 | brief of row t_26121501120705b2d7 (2026-12-15); `studies/git21-blocked-seat-recovery-wave50-1214.md:51` (2026-12-15) |
| E4 | Git clock (tier M): escaper carrier commits in the 2026-12-15T00:58:50-01:00:13Z train segment (git28 file names the full 25-commit train 00:58:43-01:00:15Z); `git log --all --grep=wave51` reaches only the landed git28 sibling `0497e03` on this branch — no wave-51 blocked-recovery carrier other than the escapers' own replacement-study commits, which are the train commits themselves | `git log --all --format`, measured this run; `studies/git28-seat-claim-age-distribution-wave51b-1214.md:28,41-65` (2026-12-15) |
| E5 | My own row t_26121501120705b2d7 filed 2026-12-15T01:12:07Z (531 s after the window end) — a wave-51 refill filing for the emptied, HELP-blocked git9 seat | row-id decode (first 12 digits as YYMMDDHHMMSS UTC, `tests/test_fill23_claim_to_land_1210.py:145-151`, 2026-12-10), measured this run (tier D) |
| E6 | Wave-50 reading (tier B via sibling): no landing set named, route 2/14 {git21,git24}, land 0/14 evidenced, doubles 13 seats, zero-open = pre-land emptied set, scoped >=1914 | `studies/git21-blocked-seat-recovery-wave50-1214.md:15,50-55,62-66` (2026-12-15) |
| E7 | HELP-age bands and F-band HELP window carried from waves 45/49: F (git13,14,16,19,27,42, HELP 2026-12-14T08:31:07-08:32:53Z), A (git2,10,24), S-only (git21,40, swept 2026-12-14T08:52:39Z), E (git1,9; git9 age >=27222 s at 2026-12-15T00:31:43Z), W (git34, age NIC); median stamped HELP age 53113 s at 2026-12-14T23:17:13Z (n=11) | `studies/git16-blocked-seat-recovery-wave49b-1214.md:188-195` (2026-12-15); `studies/git19-blocked-seat-recovery-wave49c-1214.md:52,71,77` (2026-12-15) |

## Method

Row sets (all dates 2026-12-15 unless stated):

- **Blocked cohort B51** (n=15 rows / 14 seats at the wave-51 probe, tier B): git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (E3). Every seat rate is stated on the 14 seats with the row-gauge figure (0/15 resolved) beside it.
- **Zero-open set Z51** (n=25 seats, tier B): git9,11,12,13,14,16,17,18,19,20,28,31,33,34,40,41,42,43,44,45,46,47,48,49,50 — the seats emptied in the hub window, 23 by landing plus git11,28 routing-out (E2). At wave-51 "zero-open" is again the post-land reading (as at wave-49), unlike wave-50's pre-land emptied set.
- **Landed set L51** (n=23 seats, tier B): Z51 minus the routing-out pair {git11,git28}. Escape-by-land is measured on L51, not on Z51; the two routing-out seats are not blocked, so B51∩L51 = B51∩Z51 this wave (joined below, tier D).
- **Doubles set D51** (n=7 seats, tier B): git1,2,3,10,21,24,27 (E2).
- **Escaped cohort E51L** (n=8 seats): B51 ∩ L51 = {git9,13,14,16,19,34,40,42} (tier D join of E2/E3 lists). Their replacement rows landed in the hub window; their blocked rows stay held (two gauges).
- **Stayed-blocked cohort SB51** (n=6 seats): git1,2,10,21,24,27 — in B51, not landed (censored at the probe), not refuted. SB51 is exactly B51∩D51 and exactly B51\Z51 (see Results).
- **Prior cohorts** (mechanism/series data, never pooled into B51's denominator): wave-45 (escape {git13,14,16,24,40}), wave-47 (escape {git19}), wave-49 (escape {git1,13,14,16,19}), wave-50 (route {git21,git24}, land none evidenced), all on the identical blocked list.

Time fields:

- `land_at (B)` — hub window 2026-12-15T01:02:25-01:03:16Z (E2); per-row hub order inside the 51 s window is unassigned (NIC, E1).
- `land_at (M)` — tier-M carrier commits on the git clock (E4); the cohort commit→hub bracket is [130,273] s (git28 sibling, 2026-12-15). Legs are computed on the M clock and the bracket is quoted only as a lag bound, per the wave49b convention (`studies/git16-blocked-seat-recovery-wave49b-1214.md:177-179`, 2026-12-15) — never relabelled onto a median.
- `HELP_at` — hub-side; only cohort windows are in-clone (E7). A point HELP→land median over all 8 escapers is therefore **not** claimed: the dated median is computed over the F-band escapers only (n=5 windowed seats), and the other three escapers carry bounds (below).
- `probe_at` — hub window end 2026-12-15T01:03:16Z for age shifts (tier B endpoints both quoted where a shift is printed).
- `filed_at` — decodable for my own row (E5, tier D) and, via the git28 sibling's tier-D table, for the escapers' replacement rows (E4).
- Derived legs (recomputed this run with stdlib `datetime`; each stated with its clocks): F-band HELP→land ranges over the E7 window (see Results Table 3); git40 (S-only) leg >= 58054 s (land commit 2026-12-15T01:00:13Z minus the 2026-12-14T08:52:39Z sweep, E7); git9 (E) leg >= 28927 s (HELP no later than 2026-12-15T00:31:43Z minus 27222 s = 2026-12-14T16:58:01Z, E7); git34 (W) leg NIC. Every B51 seat was already in the wave-32 blocked set (wave-50 chain, E6), so HELP→land legs for all 8 escapers are guaranteed >= 19259 s at the window start (19310 s at the window end) from 2026-12-14T19:41:26Z. Carried median stamped HELP age (E7): 53113 s at 2026-12-14T23:17:13Z, shifted +6312 s to the window start / +6363 s to the window end = >=59425 s / >=59476 s (n=11 stamped rows, tier-D shift, labelled bound).

Bands (by the brief's per-seat flags, then by carried HELP-age cohort — same shape as the wave-45/47/49/50 siblings so cohorts are comparable):

- Band Z/L (zero-open / landed at probe): B51 ∩ Z51 = B51 ∩ L51 = the 8 escapers, n=8. (Zero-open at wave-51 is the post-land emptied list, so the Z half of any flag coincidence is definitional on the label; the informative independent reads are L51∩B51 itself and the doubles flag — see Findings.)
- Band D (doubled at probe): B51 ∩ D51 = {git1,2,10,21,24,27}, n=6 — exactly SB51; B51 \ D51 = the 8 escapers. On B51 the two flags are complements (Z51∩D51 = 0/25 overall, tier-D join).
- Band F/A/S/E/W (HELP-age cohorts carried from wave-45, E7): F n=6 (git13,14,16,19,27,42), A n=3 (git2,10,24), S-only n=2 (git21,40), E n=2 (git1,9), W n=1 (git34, age NIC). The 15th blocked row (duplicate seat unscanned, E2) cannot be banded and is excluded from seat-level bands.

Censoring: a seat with no landing observed by the probe is censored at the probe (its escape-by-land time is > probe, or never), never counted as zero-duration and never as a point, per `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14). Post-probe legs are unscanned here (E4), so every wave-51 rate is a probe-instant lower bound on the cohort's eventual escape-by-land count.

## Results

### Table 1 — outcome by seat at the wave-51 probe (n=14 blocked seats / 15 rows; tier B flags)

| Seat | Band | Landed? | Zero-open? | Doubled? | Outcome at probe |
|---|---|---|---|---|---|
| git9 | E | yes | yes | no | **escaped by land** (this seat; see self-reading note) |
| git13 | F | yes | yes | no | **escaped by land** |
| git14 | F | yes | yes | no | **escaped by land** |
| git16 | F | yes | yes | no | **escaped by land** |
| git19 | F | yes | yes | no | **escaped by land** |
| git34 | W | yes | yes | no | **escaped by land** |
| git40 | S-only | yes | yes | no | **escaped by land** |
| git42 | F | yes | yes | no | **escaped by land** |
| git1 | E | no | no | yes | still blocked (censored) |
| git2 | A | no | no | yes | still blocked (censored) |
| git10 | A | no | no | yes | still blocked (censored) |
| git21 | S-only | no | no | yes | still blocked (censored) |
| git24 | A | no | no | yes | still blocked (censored) |
| git27 | F | no | no | yes | still blocked (censored) |

Outcome counts at the probe: escape-by-land 8/14 seats = 57.1% (land share 8/23 = 34.8% of the wave's lands); censored 6/14 = 42.9%; row gauge 0/15 blocked rows resolved = 0% (the brief still lists blocked15 at the probe, E2). Self-reading labelled: git9 is in the escaper set and this study is that seat's wave-51 refill (filed 2026-12-15T01:12:07Z, E5; its replacement row `t_261214221150cf6670` carried commit `4156c46` 2026-12-15T01:00:08Z, E4) — the seat's inclusion rests on the brief's tier-B lists (E2/E3), not on this file.

### Table 2 — probe-endpoint rate by flag and HELP-age band (land kept apart from route)

| Band / measure | n | Landed | Rate |
|---|---:|---:|---|
| Landed / zero-open blocked (Band Z/L) | 8 | 8 | 8/8 = 100.0% by construction of the landed list; land-share 8/23 = 34.8% |
| Not landed blocked | 6 | 0 | 0/6 = 0% (censored) |
| Un-doubled blocked | 8 | 8 | 8/8 = 100.0% |
| Doubled blocked | 6 | 0 | 0/6 = 0% (censored) |
| F (fresh round-4) | 6 | 5 (git13,14,16,19,42) | 5/6 = 83.3% |
| E (wave-entry) | 2 | 1 (git9) | 1/2 = 50.0% |
| A (aged) | 3 | 0 | 0/3 = 0% |
| S-only (stock-era) | 2 | 1 (git40) | 1/2 = 50.0% |
| W (git34, age NIC) | 1 | 1 | 1/1 = 100.0% |
| **Total B51** | **14 seats / 15 rows** | **8 seats** | **land 8/14 = 57.1% seats; 0/15 = 0% rows resolved** |
| Blocked share at probe | 15 of 42 | — | 15/(claimed19+todo8+blocked15) = 35.7% |

Band sizes n<=6 are printed for completeness; the only stable readings are the flag splits (8/8 vs 0/6 twice over) and the totals. The duplicate 15th blocked row's seat is unscanned (E2), so the seat rate (8/14) is the headline and any row-level landed rate is a bound, not a point. Route endpoint: B51∩Z51 is the same 8 seats (neither routing-out seat git11/git28 is blocked), so route-by-zero-open also reads 8/14 this wave — land and route coincide on B51 at wave-51, unlike wave-50 (route 2/14, land 0/14). The endpoints are still labelled separately because the coincidence is a property of this probe's lists, not of the events.

### Table 3 — HELP→land legs of the escapers (M clock; dated subset only carries a median)

F-band escapers have a dated HELP window (E7: 2026-12-14T08:31:07-08:32:53Z); legs are ranges over that window against the tier-M carrier stamps (E4), midpoints recomputed 2026-12-15:

| Seat | Land commit (M) | Leg range (s) | Midpoint (s) |
|---|---|---:|---:|
| git13 | `48f8ac5` 2026-12-15T00:58:50Z | 59157-59263 | 59210 |
| git14 | `5ec2126` 2026-12-15T00:58:53Z | 59160-59266 | 59213 |
| git19 | `d6922bf` 2026-12-15T00:58:58Z | 59165-59271 | 59218 |
| git16 | `8f2214c` 2026-12-15T00:59:06Z | 59173-59279 | 59226 |
| git42 | `750f24c` 2026-12-15T00:59:18Z | 59185-59291 | 59238 |

**F-band median leg (n=5 midpoints, sorted 59210, 59213, 59218, 59226, 59238): 59218 s (16h26m58s).** Hub-clock legs are each +[130,273] s higher at cohort level (E4 bracket, not per-row) — quoted as a lag bound, never relabelled onto the median. The three non-F escapers carry bounds only: git40 >= 58054 s (S sweep), git9 >= 28927 s (E age bound), git34 NIC (W); all eight escapers >= 19259 s (wave-32 chain). Carried median stamped HELP age at the probe: >=59476 s (n=11, window-end shift). For scale only, the escapers' replacement-row filed→commit legs (tier D/M via E4) sort 1287, 1289, 1290, 1300, 1963, 5575, 6392, 10098 s, median 1631.5 s (n=8) — that is a filing leg of the replacement rows, **not** a HELP leg, and the n=25 distribution of that quantity is the git28 sibling's facet, not re-derived here.

### Table 4 — escape-by-land across the series (probe-instant readings; denominators as published per wave, never pooled)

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

Cross-wave median escape-by-land rate = 7.7% (n=15 waves incl. wave-51's 57.1%, median of the stated rates, recomputed 2026-12-15, tier D; the median is unchanged — sorted rates 0,0,0,7.1,7.7,7.7,7.7,7.7,15.4,20.0,21.4,25.0,35.7,35.7,57.1). Wave-51's 57.1% is the series high (previous high 35.7% at waves 45 and 49), 7.4× the median rate; it is a probe-instant reading on B51, not pooled with any other wave.

### Table 5 — wave-49 / wave-50 -> wave-51 deltas on the identical blocked list

| Measure | n | Value |
|---|---|---|
| Blocked stock | 15 rows / 14 seats at waves 45, 47, 49, 50 -> 15 / 14 at wave-51 | identical seat lists at a **fifth** consecutive probe; 0 entries, 0 exits in the stock list; every seat already blocked by the wave-32 probe bound 2026-12-14T19:41:26Z (HELP→land >= 19259 s for all escapers) |
| Probe counts | claimed34/todo8/blocked15 (wave-50) -> claimed19/todo8/blocked15 (wave-51) | total 57 -> 42; blocked unchanged at 15 (share 26.3% -> 35.7%) |
| Doubles list | 13 seats (wave-50) -> 7 seats (wave-51) | dropped exactly the eight wave-51 escapers {git9,13,14,16,19,34,40,42}; added exactly {git21,24} (wave-50's routed pair); retained {git1,2,3,10,27}; doubled blocked seats 12 -> 6, un-doubled blocked seats 2 -> 8 |
| Zero-open list | 10 emptied seats, pre-land (wave-50) -> 25 seats = 23 landed + 2 routing-out, post-land (wave-51) | the same word flips side of the land event again (wave-49 post-land → wave-50 pre-land → wave-51 post-land) |
| Endpoint at probe | route 2/14, land 0/14 (wave-50) -> land 8/14, route-by-zero-open 8/14 (wave-51) | wave-51 evidences lands; the wave-50 routed pair {git21,git24} are both censored at wave-51 |
| Scoped landed | >=1914 (wave-50) -> >=1937 (wave-51) | +23 (tier B floor movement, matching the brief's 23 new lands since 2026-12-15T01:02:24Z; a floor, not a count — see Limits) |
| Cumulative distinct land-escapers (waves 45+47+49 series) | 7/14 = 50.0% through wave-49 (wave-50 adds 0 lands) -> **10/14 = 71.4%** through wave-51 | wave-51 adds git9, git34, git42; never in this series: git2,10,21,27 (all doubled at wave-51). Wider series incl. wave-43 (union 9/14 through wave-49, `studies/git16-blocked-seat-recovery-wave49b-1214.md:275-279`, 2026-12-15) reads 12/14 = 85.7% through wave-51, never git2,27 — labelled separately, never mixed with the 45+47+49 series |

### Deciding numbers (all recomputed 2026-12-15)

- **Seat land 8/14 = 57.1%; row resolution 0/15 = 0%.** The same probe that lands replacement rows for eight blocked seats still lists all 15 blocked rows. Counting seat landings as row resolutions would overstate escapes by 57.1 points against 0/15 rows — the exact two-gauge split the tree already owns (`tests/test_help_blocked_release_1210.py`, 2026-12-11). The 57.1-point seat/row gap is the widest in the series (wave-49: 35.7 points).
- **Both probe flags coincide with landing on B51 — 8/8 vs 0/6, twice** (landed/zero-open and un-doubled are the same 8-seat set; doubled and not-landed are the same 6-seat set). Evidence strength differs by flag: the landed list is an independent tier-B observation (hub window + proofs PASS, E2), so L51∩B51 = 8 is a real join; the zero-open half is definitional (Z51 is the post-land emptied list, and neither routing-out seat is blocked); the doubles half is a second, separately listed flag that coincides exactly. Association only in all cases: the mechanism is hub-side (E1) and the 15th row's seat is NIC.
- **The stock did not move — fifth consecutive identical probe.** Identical 15-row/14-seat lists at waves 45, 47, 49, 50 and 51; 0 exits across all five probes; cumulative distinct land-escapers in the waves-45+47+49+51 series reach 10/14 = 71.4% (Table 5) with 0/15 rows resolved in every wave. Landing moves work, never the block.
- **What changed wave-50 → wave-51 is the doubles list again, exactly.** D51 = (D50 \ {git9,13,14,16,19,34,40,42}) ∪ {git21,24}: every wave-51 escaper was dropped from the doubles list, and wave-50's two routed seats {git21,git24} were added to it and both stay censored at wave-51. Against wave-49's escapers {git1,13,14,16,19}, wave-51 keeps four (git13,14,16,19), drops git1 (now doubled, censored), and adds git9, git34, git40, git42. A leader reading only the blocked list sees no change across five probes; the flag delta is the only place the cohort turns over.
- **Age still does not gate escape by itself.** The F band escapes 5/6 = 83.3% (all but git27 — the longest-stayed F seat is the one F seat that never escapes in the 45+47+49+51 series), while A escapes 0/3 and the S-only band splits 1/2 (git40 yes, git21 no). The F escapers needed a median 59218 s (n=5 windowed, Table 3) — 1804 s longer than wave-49's mixed F+E median 57414 s (n=5, different composition) — because the same F HELP window (2026-12-14T08:31:07-08:32:53Z) landed ~30 min later, not because HELP moved. With band n<=6, no band rate ranks bands; the flags, not the band, are the stable predicate.
- **No point HELP→land median over n=8 exists in-clone.** Only the five F escapers have dated HELP windows; git40 carries >=58054 s, git9 >=28927 s, git34 NIC (Table 3). Printing a single n=8 median would interpolate two bounds and one missing value — refused here and replaced by the dated-subset median plus labelled bounds.

## Findings

F1. **Wave-51 is a landing wave and escapes a series-high 8/14 seats.** 57.1% of blocked seats land a replacement row in the 51 s hub window (34.8% of the wave's 23 lands), 0/15 rows resolve. Unlike wave-50 (route-only, 0 lands evidenced), wave-51's primary endpoint is observed land — and land and route-by-zero-open coincide on B51 only because neither routing-out seat is blocked.

F2. **The two-gauge reading holds at its widest yet.** Seat gauge 57.1% escaped, row gauge 0.0% resolved — a 57.1-point divergence (wave-49: 35.7 points). The stock list is byte-identical for the fifth consecutive probe while ten distinct seats have now escaped by land in the 45+47+49+51 series. Seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11).

F3. **Both flags perfectly match the escape cohort — graded evidence.** Landed (independent tier-B list): 8/8 vs 0/6 is a genuine join. Zero-open: same split, definitional this wave (post-land list; routing-out pair unblocked). Doubles: same split from a separately listed flag. The wave-50→wave-51 outcome change (land 0/14 → 8/14, route pair censored) still tracks the doubles delta exactly (F4), but no flag is credited causally — the mechanism is hub-side (E1).

F4. **The doubles rotation is exact in both directions.** D51 dropped exactly wave-51's eight escapers and added exactly wave-50's routed pair {git21,git24}, who are both doubled-and-censored at wave-51. The refill predicate must key on the current probe's flags, not on last wave's routed or escaped seats — last wave's routed pair are this wave's doubled seats with no refill, and last probe's doubled seats are this wave's escapers.

F5. **"Zero-open" flips side of the land event a second time.** Wave-49 post-land (zero-open == landed), wave-50 pre-land (emptied, no landing since BASE), wave-51 post-land again (23 landed + 2 routing-out). Quoting "zero-open blocked seats escaped 8/8" (wave-51) beside wave-50's "2/2 routed" mixes a post-land observation with a pre-land routing rule; the word must carry its side every time.

F6. **HELP age is necessary background, not the gate.** F escapes 5/6 at a dated median leg of 59218 s; A (the oldest band) escapes 0/3; S-only splits. The same F window landing ~30 min later than wave-49 moves the dated median by +1804 s with no HELP change — leg growth here measures land delay, not HELP age. Band n<=6: flags rank, bands do not.

F7. **The measurement ceiling is per-row hub stamps, not the cohort join.** The cohort join is exact (tier-B lists + tier-M train, 8/14 with carrier commits for all eight escapers, E4), but per-row HELP `at` for three escapers, per-row hub order inside the 51 s window, and the duplicates' seat are NIC (E1). Any follow-up read needs hub stamps or the pushed carriers re-read at a named later instant.

## Ranked recipe: HELP-blocked seat recovery on a landing probe (scored; winner named)

Weights (same as the wave-6/12/15/16/22/24/29/43/45/47/49/50 siblings on this slug): seat utilisation 0.35, gauge correctness 0.25, measurability 0.20, cost/safety 0.20. Scores 1-5.

| Rank | Rule | Util. | Gauge | Meas. | Cost | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Treat HELP-blocked as seat-free: refill it whenever a claimable row exists, zero-open un-doubled blocked seats first (the current probe's flags, not last wave's routed/escaped seats); count an escape only when the replacement row LANDS, re-read at the follow-up probe rather than the route instant; print routing as ROUTE, resolution on the blocked row's own gauge, never route as RESOLVED; keep the blocked row held on its own notes (two gauges side by side).** Deciding numbers: wave-51 lands 8/14 = 57.1% of blocked seats (34.8% of lands) with 0/15 rows resolved — the widest seat/row gap in the series; escapers are exactly the landed un-doubled blocked seats (8/8 vs 0/6 twice, graded in F3); the doubles rotation wave-50→wave-51 is exact both ways on a blocked list identical across five probes (wave-50's routed pair now doubled+censored, wave-51's escapers dropped from doubles); dated F HELP→land median 59218 s (n=5) with the other escapers bounded only, so the follow-up re-read with hub stamps stays mandatory. | 5 | 5 | 4 | 4 | **4.60** |
| 2 | **Measure-only: per blocked seat print HELP origin band, probe at, replacement-row filed/land at, zero-open and double flags, and blocked status at each instant (probe, follow-up); file nothing extra.** Correct clocks and endpoint labels, but by itself it leaves the seat idle. Adopted as rule 1's instrumentation, never instead of it. | 3 | 5 | 5 | 3 | **3.90** |
| 3 (REJECTED) | **Count the seat's route filing (or its replacement landing) as the blocked row's resolution.** Deciding numbers against: would report 8/14 = 57.1% resolved against 0/15 rows landed — a 57.1-point overstatement; the probe still lists all 15 blocked rows after the lands; wave-50's route-as-resolution would overstate by 14.3 points against 0/14 landed. | 5 | 1 | 4 | 2 | **3.20** |
| 4 (REJECTED) | **Wait for the HELP answer before giving the seat other work.** Deciding numbers against: contradicts H01 (`burst/KIT_PREAMBLE.txt:19`); all eight wave-51 escapes filed and landed replacement rows while blocked, none waited for an answer event; the 6 un-landed seats stayed censored at the probe. | 1 | 3 | 2 | 5 | **2.50** |
| 5 (REJECTED) | **Auto-release or reassign the blocked row when its seat is routed/landed a refill.** Deciding numbers against: seat-free ≠ row-released (2026-12-11); flow conservation — the stock was identical (15 rows/14 seats) across waves 45, 47, 49, 50 and 51 while 10 distinct seats escaped by land in that series; the gate never reads a HELP block (`superleader/ready_note.py:84-104` recognises READY/LANDED/SEEN/FIX, no HELP kind), so a route or landing cannot clear it. | 4 | 1 | 2 | 2 | **2.45** |

Arithmetic (weights 0.35/0.25/0.20/0.20): rule 1 = 1.75+1.25+0.80+0.80 = 4.60. Rule 2 = 1.05+1.25+1.00+0.60 = 3.90. Rule 3 = 1.75+0.25+0.80+0.40 = 3.20. Rule 4 = 0.35+0.75+0.40+1.00 = 2.50. Rule 5 = 1.40+0.25+0.40+0.40 = 2.45.

Winner: rule 1 — the only option that both uses the seat (utilisation 5: the eight landed un-doubled blocked seats are exactly the escapers, and the refill predicate must be re-read each probe because the doubles list rotated exactly between waves 50 and 51) and keeps the gauges separate (gauge 5: the landing prints as LAND on the seat gauge, the blocked row stays held at 0/15 until its own release event). Its measurability is 4 this wave (wave-50's rule 1 scored 3): wave-51 evidences a landing window and tier-M carrier commits for all eight escapers, but per-row HELP stamps for three escapers and hub order inside the window remain NIC, so no n=8 point median is claimed. Rule 2's clocks are adopted as rule 1's instrumentation.

Measurable check for the winner (follow-up probe): for every HELP-blocked seat print HELP `at` (or band label), probe `at`, replacement-row filed `at` and land `at` (or worktree-created proxy, labelled), zero-open flag, double flag, and the blocked row's status at each instant; re-read the escape count at the follow-up probe, not at the route filing. Rule 1 predicts: (a) the land-escape count is non-decreasing between the wave-51 probe and the follow-up for the six censored seats once refill rows land; (b) the next wave's escaped/routed cohort is again drawn from that probe's un-doubled blocked seats, not necessarily from wave-51's escapers — wave-51's escapers were wave-50's doubled seats, and wave-50's routed pair are wave-51's doubled seats; (c) the blocked-row stock changes only on release events on the blocked rows themselves. Falsifiers: (a) a blocked seat leaves the list with no release event on its own row — a phantom resolution (kit S01), not a rule win; (b) a blocked row lands with no DECIDED or repair note between HELP and LANDED — the mechanism claim is wrong; (c) at the follow-up probe a currently doubled seat escapes with no flag change at that probe — the flag predicate failed.

## Limits / unscanned scope (stated honestly)

- Board fields (`claimed_at`, per-row HELP `at`/ground/round beyond the carried cohort windows, per-row hub LANDED seconds inside the 51 s window, the probe instant beyond the window, and every blocked-row status after the probe) are hub-side and unscanned (E1): "landed" rests on the brief's tier-B landed list (proofs PASS) joined to tier-M carrier commits (E4), not on per-row hub stamps read in this clone.
- **Per-row hub order inside the window is unassigned.** The [130,273] s commit→hub bracket is cohort-level (git28 sibling, 2026-12-15); carrier-commit order is a proxy, never quoted as hub order. HELP→land legs are computed on the M clock with the bracket quoted as a lag bound only.
- **No HELP→land point median over the eight escapers is claimed.** Only the five F escapers have dated HELP windows (E7); git40 and git9 carry lower bounds and git34 is NIC. The carried median stamped age >=59476 s (n=11) is a tier-D shift of the wave-45 reading, labelled a bound throughout.
- 15 rows on 14 seats forces exactly one doubly-blocked seat by arithmetic, but no in-clone source names it (same bound as waves 43/45/47/49/50); if the brief's doubles list is exhaustive for two-row seats, the candidates are bounded to the 6 blocked ∩ doubled seats at wave-51. Escape rates are therefore stated per seat; the row-gauge figure claimed is 0/15 resolved.
- "Doubles" semantics are unscanned (brief-tier word, undefined in-clone, 2026-12-14 precedent in Prior work): whether a doubled seat's second row is todo, claimed, landed or blocked is not read here; only set arithmetic on the flag is claimed. The perfect flag coincidence (F3) is graded: landed is an independent list, zero-open is definitional on a post-land probe, and neither flag is credited causally; the mechanism (refill-loop eligibility) is hub-side (E1).
- **Git11/git28 routing-out discrepancy, priced and inert here.** The brief counts 23 hub-landed flips plus git11,28 routing-out (tier B); in-clone both seats carry train commits (git28 sibling, 2026-12-15). Neither seat is blocked, so B51∩L51 = B51∩Z51 = 8 under either subset — no wave-51 blocked-recovery number depends on resolving the discrepancy, and it is not resolved here.
- Cross-wave comparison (waves 6-50) is cited from sibling studies with their own denominators and probe shapes, not re-measured here; rates are never pooled across waves, and landing-wave and refill-wave endpoints are never pooled (Tables 4-5). Only the median over the cited land rates and the tier-D set joins are recomputed (2026-12-15). The cumulative-union series (waves 45+47+49+51) is stated with its definition wherever printed; the wider wave-43-inclusive union is labelled separately.
- The 6 censored seats may escape by unblock, route or land after the probe; none is evidenced here. Their status is "not landed at this probe", not "not escaped". The 8 escapers' blocked rows may resolve later on their own events; their status is "landed a replacement, blocked row held", not "row resolved".
- Sibling fill25 studies on this same wave-51 probe (git11,12,13,14,16,17,18,19,20,31,33,34,40,41,42,43,44,45,46,47,48,49,50, allocation in this row's brief) are absent from this checkout at write time except the landed git28 sibling cited above; nothing of theirs is duplicated or anticipated, and if their landed files read the same tier-B sets differently, the discrepancy belongs to the follow-up probe, not to silent edit of either file.
- Only the seats named in the brief are in scope; other seats' blocked→escape legs and non-study (engine/bot) rows are unscanned; the routing-out cadence that emptied git11/git28 is engine/supervisor-side.
- This study is "study only" per the brief: it changes no other file, edits no blocked row, and owns no engine/bot behaviour. Its own seat's recovery (git9 in the escaper set, this row as its refill) is reported as a labelled tier-B/D/M reading (E4/E5, Tables 1-3), never scored as proof of the rule.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row t_26121501120705b2d7 (fill25 cycle470, allocation git9 blocked-seat-recovery-wave51): hub window 2026-12-15T01:02:25-01:03:16Z, 23 landed + git11,28 routing-out, 25 zero-open seats; claimed19/todo8/blocked15; doubles git1,2,3,10,21,24,27; blocked15/14 HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1937 (23 new since 01:02:24Z) | 2026-12-15 | tool (row brief) | Probe readings, blocked set, both flags, landed set, scoped base |
| S2 | `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (git28, 2026-12-15): train n=25 commits 2026-12-15T00:58:43-01:00:15Z at `a2009ec`, commit→hub bracket [130,273] s, zero-open∩blocked 8 seats, per-seat filed/commit table | 2026-12-15 | tool (landed sibling) | Tier-M train, bracket, overlap join, escaper carrier stamps |
| S3 | `studies/git21-blocked-seat-recovery-wave50-1214.md` (git21, 2026-12-15): refill probe, route 2/14 {git21,git24}, land 0/14 evidenced, doubles 13, scoped >=1914, cross-wave table through wave-50 | 2026-12-15 | tool | Preceding cohort, rotation baseline, series table, template |
| S4 | `studies/git16-blocked-seat-recovery-wave49b-1214.md` (2026-12-15): wave-49 escape 5/14, HELP→land median 57414 s (n=5), F HELP window 2026-12-14T08:31:07-08:32:53Z, E/S bounds, wider union 9/14 | 2026-12-15 | tool | HELP windows and bounds, median precedent, union definition |
| S5 | `studies/git13-blocked-seat-recovery-wave49-1214.md` (2026-12-15) and `studies/git19-blocked-seat-recovery-wave49c-1214.md` (2026-12-15): same 5/14 cohort; wave49c carries bands F/A/S/E/W and the wave-45 median-age shift (53113 s, n=11) | 2026-12-15 | tool | Sibling cohorts, band carry, median-age shift |
| S6 | `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11) and `tests/test_help_blocked_release_1210.py` (2026-12-11): seat-free ≠ row-released; status gauge vs decisive-note gauge | 2026-12-11 | tool | Two-gauge split, flow conservation |
| S7 | `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14): escape endpoints land/unblock/route; censoring discipline | 2026-12-14 | tool | Endpoint definitions, censoring |
| S8 | `burst/supervisor.py:102-106` (read 2026-12-15): `notes_of` drops the event `at`; `superleader/ready_note.py:84-104` (read 2026-12-15): gate recognises READY/LANDED/SEEN/FIX — no HELP kind, the gate never reads a HELP block | 2026-12-15 | tool | NIC proof, gate mechanics |
| S9 | `git log --all --format` measured this run: escaper carriers `48f8ac5` 2026-12-15T00:58:50Z … `615dfcf` 2026-12-15T01:00:13Z; HEAD `0497e03` committer 2026-12-15T01:43:42Z; `--grep=wave51` reaches only `0497e03` | 2026-12-15 | tool (git measurement) | Tier-M land stamps, freeze clock, absence check |
| S10 | Row-id decode of t_26121501120705b2d7 computed this run: filed 2026-12-15T01:12:07Z (531 s after window end); method `tests/test_fill23_claim_to_land_1210.py:145-151` (2026-12-10) | 2026-12-15 | tool (row-id decode) | My filing stamp, refill labelling |
| S11 | `burst/KIT_PREAMBLE.txt:19` (H01, read 2026-12-15) and `docs/MASTER_GOAL.md:3-5` (goal quote, read 2026-12-15); `tools/study_freshness_check.py` dating rules (60-day tool / 2-year method windows, read 2026-12-15) | 2026-12-15 | tool | The rule this study times; the board's own goal; freshness classes |

Dated tally: S1-S11 = 11 dated sources, 2026-12-10 to 2026-12-15, all inside the 60-day tool threshold at reference date 2026-12-15.

Foundational methods (not counted in the dated tally; proven math, any age): flow conservation (a stock changes only by entries minus exits); set arithmetic (blocked ∩ landed/zero-open/doubles sets); median of a stated n; elapsed-time arithmetic against stated bounds; 8/14 = 57.1%, 8/23 = 34.8%, 6/14 = 42.9%, 0/15 = 0%, 5/6 = 83.3%, 1/2 = 50.0%, 15/42 = 35.7%, 15/57 = 26.3%, 10/14 = 71.4%, 12/14 = 85.7%, intervals 531 / 1287-10098 / 1804 / 19259 / 28927 / 58054 / 59157-59291 s, carried median-age shift 53113 + 6363 = 59476 s.

## CHECK (this run, 2026-12-15)

`test -f studies/git9-blocked-seat-recovery-wave51-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git9-blocked-seat-recovery-wave51-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git9-blocked-seat-recovery-wave51-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this study file added by this row. The pre-existing harness `opencode.json` modification (present on entry, 2026-12-15, measured before my first edit) is not row work, is reported here, is never staged, and is restored before commit — same precedent as the wave-50/wave-51 siblings.

## FILES

studies/git9-blocked-seat-recovery-wave51-1214.md (new, this file only)

Base HEAD at write time: `0497e03` (committer 2026-12-15T01:43:42Z). Branch: this row's burst branch.
