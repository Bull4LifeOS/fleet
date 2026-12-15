# SL-GOAL study: git13 blocked-seat recovery wave-51b — HELP escape outcomes on the wave-51 second cohort (fill25 cycle470)

Slug: `git13-blocked-seat-recovery-wave51b-1214` · Seat: git13 · Row: t_2612150112124574de (SL-GOAL fill25, cycle470)

Study date: 2026-12-15. Censor clocks: wave-51 hub window 2026-12-15T01:02:25Z-01:03:16Z (tier B, brief; 51 s, 23 rows landed + git11,28 routing-out, proofs PASS); wave-51 git train 2026-12-15T00:58:43Z-01:00:15Z (92 s, n=25 tiers M, `studies/git28-seat-claim-age-distribution-wave51b-1214.md:15`, 2026-12-15); my row filed 2026-12-15T01:12:12Z (tier D, row-id decode, 536 s after the hub window end); branch HEAD `0497e03` committer 2026-12-15T01:43:42Z (tier M, measured this run).

FILES: studies/git13-blocked-seat-recovery-wave51b-1214.md (new, only changed file)

## STUDY note (FIRST-GO, written before the first body line of this file)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this checkout (measured 2026-12-15: only `tools/study_freshness_check.py`), so per the in-tree precedent (`studies/git13-blocked-seat-recovery-wave49-1214.md:11`, 2026-12-15) the note ships inside the deliverable and no door pass is claimed. DECIDED: no separate gates file — the brief allows only this one new study file, so the gates live in DONE-10/10 below and the CHECK section; an extra file would itself fail DONE WHEN 3.

- **ASKS**: one dated-source study answering the git13 fill25-cycle470 allocation, second cohort: blocked-seat recovery outcomes wave-51 second cohort (HELP escape; study only) — for the 14 HELP-blocked seats (15 blocked rows) at the wave-51 probe, which escaped by landing a replacement row inside the wave-51 hub window 2026-12-15T01:02:25Z-01:03:16Z and which stayed blocked, how the escape cohort splits by the probe's zero-open and doubles flags, whether the brief's landed-23 subset (git11, git28 routing-out) changes the cohort against the in-clone n=25 train, and the ranked rule with deciding numbers. Deliverable: this one new study file; no code, no engine/bot edits, no other study touched, no edit to any blocked row.
- **BEST**: reuse-after-audit, gap only. The mechanism is owned: H01 (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-15) frees a blocked seat; the two-gauge split by `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11); seat-free is not row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11); escape endpoints (land/unblock/route) and censoring by `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14); this seat's own prior round by `studies/git13-blocked-seat-recovery-wave49-1214.md` (2026-12-15); the refill-wave predecessor on the identical blocked list by `studies/git21-blocked-seat-recovery-wave50-1214.md` (2026-12-15); the wave-51 train pricing (n=25 vs landed-23, commit->hub bracket [130, 273] s) by `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (2026-12-15). Gap owned here: nobody has read wave-51 as a *second-cohort* blocked-seat wave — the landed-23/train-25 subset sensitivity on the blocked cohort, the wave-50 -> wave-51 doubles rotation (exact dropped set), the series extension through a route-only wave-50 into a landing wave-51, and the cumulative-distinct escape count are unmeasured. Sibling fill25 rows on this same event (git9 wave51 first cohort, git11/git12 claimed-to-land, git14/git34/git42 HELP escape, git17/git31 verdict timing, git20 pulse-release, git41/git44/git45 pace, git33/git46/git48/git50 FIX paths; allocation in this row's brief, 2026-12-15) own their own files and facets; this file is git13's second-cohort seat-level read and duplicates none of them. The git9 first-cohort file is absent from this clone at write time (measured 2026-12-15), so it is cited gap-only.
- **DATA**: Tier B = this row's brief (23 rows landed git at 2026-12-15T01:02:25Z-01:03:16Z plus git11,28 routing-out; zero-open git9,11,12,13,14,16,17,18,19,20,28,31,33,34,40,41,42,43,44,45,46,47,48,49,50, proofs PASS; probe claimed19 todo8 blocked15; doubles git1,2,3,10,21,24,27; blocked15 rows / 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals — cite, do not edit; scoped landed >=1937, 23 new since 2026-12-15T01:02:24Z). Tier M = in-clone commits measured 2026-12-15 (wave-51 train n=25, 2026-12-15T00:58:43Z-01:00:15Z, seats exactly the zero-open list, per `studies/git28-seat-claim-age-distribution-wave51b-1214.md:28,169`; all 8 escape seats carry train commits on this branch; 0 commits inside the 51 s hub window, nearest train commit `a2009ec` 01:00:15Z). Tier D = set intersections and `datetime` interval arithmetic recomputed 2026-12-15. Hub `claimed_at`, per-row HELP `at`/ground/round, per-row hub LANDED seconds and the probe instant are not in this clone (`burst/supervisor.py:102-106` drops the event `at`; `.superleader/` board DB gitignored/absent) — labelled unscanned (NIC), never interpolated.
- **PLAN**: (1) stand-down (slug free); (2) freeze the wave-51 sets from the brief (tier B) and audit the git clock (tier M); (3) join blocked ∩ landed-23, blocked ∩ train-25-seats, blocked ∩ zero-open, blocked ∩ doubles; (4) band rates by flag and by carried HELP-age cohort (F/A/S/E/W from the wave-50 file); (5) wave-50 -> wave-51 delta table (doubles rotation exact); (6) cross-wave table extended through wave-51 with recomputed median, route-only wave-50 kept apart from landing waves; (7) ranked recipe with deciding numbers and a named winner; (8) limits/unscanned scope; (9) checker sub-agent runs the brief CHECK + freshness + full suite.
- **DONE-10/10**: file exists and is non-empty; question, method (row sets + time fields + bands), results tables (n + medians/rates), ranked recipe with deciding numbers and a named winner, limits/unscanned scope all present; >=5 dated citations; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py studies/git13-blocked-seat-recovery-wave51b-1214.md --today 2026-12-15` exits 0; `git status` shows only this file added (pre-existing harness `opencode.json` edit restored, never staged); full suite green with its pass count.

Stand-down: `studies/git13-blocked-seat-recovery-wave51b-1214.md` did not exist before this round (verified 2026-12-15; no `blocked-seat-recovery-wave51b` file in this worktree). No earlier study owns this slug.

## The board's own goal (quoted, not rewritten by this file)

> "**Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure." — `docs/MASTER_GOAL.md:3-5`, read 2026-12-15.

This study serves that goal through the leader's blocked-seat rule: a seat whose row is HELP-blocked must not idle (H01), and a leader must never read a seat's refill land as the blocked row's resolution.

## Question

At the wave-51 probe (tier B, 2026-12-15), 15 rows sit HELP-blocked on 14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42 — the identical list to waves 45, 47, 49 and 50), claimed19/todo8/blocked15, and 25 seats read zero-open: 23 rows landed git in the 51 s window 2026-12-15T01:02:25Z-01:03:16Z (proofs PASS) plus git11 and git28 routing-out. **For a seat that is HELP-blocked, what is its wave-51 recovery outcome — did it escape (land a replacement row, unblock, or get routed) or stay blocked — does the answer change between the brief's landed-23 subset and the in-clone n=25 train, and what rule should a leader run first?** Sub-questions: (a) of the 14 blocked seats, how many land a replacement row in-window (escape-by-land) vs stay censored at the probe? (b) does the escape cohort split by the zero-open list and the doubles list, and is that split invariant to the landed-23 vs train-25 choice? (c) what rotated between wave-50 (route-only, land 0/14) and wave-51? (d) is the blocked-row stock itself moved, or is landing-while-blocked still the two-gauge reading?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask (`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked row does not count as open and the seat reads zero-open while still holding the blocked row (two-gauge split, `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). An escape is defined three ways, kept separate because they are not the same event (`studies/git24-help-escape-resolution-rate-wave6-1214.md`, 2026-12-14): **land** (a LANDED event on a replacement row while the blocked row stays held), **unblock** (a READY flip on the blocked row itself), **route** (the seat is refilled with a replacement row while the blocked row still stands). "Doubles" is the brief's word and is undefined in-clone (precedent `studies/git13-blocked-seat-recovery-wave45-1214.md`, 2026-12-14), so the second row's kind on a doubled seat is unscanned; only set arithmetic on the flag is claimed here.

One-line answer: **escape-by-land sets a series high on this second-cohort read — 8 of 14 blocked seats (git9, git13, git14, git16, git19, git34, git40, git42; 57.1%) landed a replacement row inside the 2026-12-15T01:02:25Z-01:03:16Z window while the probe still named all of them blocked (15 blocked rows / 14 seats, identical list at a fifth consecutive probe), the escape cohort is again exactly the zero-open blocked seats and exactly the un-doubled blocked seats (8/8 vs 0/6 on both flags), the cohort is invariant to the landed-23 vs train-25 subset because neither routing-out seat (git11, git28) is blocked, and all 8 escapers carry in-clone train commits — but 0 of 15 blocked rows resolved and no post-probe leg is measurable here, so 57.1% is a censored probe reading, not a final rate. DECIDED: treat a HELP-blocked seat as seat-free, refill it whenever a claimable row exists (zero-open un-doubled seats first, re-read at each probe), count an escape only when the replacement row LANDS and re-read it at the follow-up probe, print it as ROUTE never as RESOLVED — ranked rule 1 below.**

## Prior work read (named, read 2026-12-15 before writing)

1. `studies/git21-blocked-seat-recovery-wave50-1214.md` (git21, 2026-12-15, read in full this run) — the immediately preceding wave on the identical 14-seat blocked list: a refill probe with route 2/14 (git21, git24), land 0/14 evidenced, 0/15 rows resolved, doubles 13 seats, cross-wave land median 7.7% (n=13). The delta baseline for Table 4; its HELP-age bands F/A/S/E/W (`:81`) are carried into Table 2 here.
2. `studies/git13-blocked-seat-recovery-wave49-1214.md` (git13, 2026-12-15, read in full this run) — this seat's prior round: escape-by-land 5/14 = 35.7% (git1,13,14,16,19), perfect flag coincidence 5/5 vs 0/9 twice over, 0/15 rows resolved, stock sweep 2026-12-14T08:52:39Z. Template and flag-split precedent.
3. `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (git28, 2026-12-15, read in full this run) — the wave-51 train priced in-clone: n=25 commits 2026-12-15T00:58:43Z-01:00:15Z, seats exactly the zero-open list, author==committer 25/25, commit->hub bracket [130, 273] s, landed-23 subset sensitivity (medians flip, ` :67`), and the probe-mix overlaps zero-open ∩ blocked = 8/25 (`:108-110`). Source for the subset-invariance computation in Table 2 and the train carrier commits in E4.
4. `studies/git13-blocked-seat-recovery-wave45-1214.md` (git13, 2026-12-14) — first full round on this slug: escape-by-land 5/14, median stamped HELP age 53113 s (n=11) at the wave-45 window start 2026-12-14T23:17:13Z. Reused for the carried-age bound in Method.
5. `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14) — owns escape endpoints (land/unblock/route) and censoring discipline.
6. `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11) — owns the status-gauge vs decisive-note split.
7. `tests/test_help_blocked_release_1210.py` (2026-12-11) — seat-free is not row-released. Mechanism proof.

## Evidence availability (measured 2026-12-15, this run unless dated otherwise)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board fields (`claimed_at`, per-row HELP `at`/ground/round, per-row hub LANDED seconds, per-row filed instants of the 23 wave-51 rows, probe instant) are hub-side, not exported to this clone | `burst/supervisor.py:102-106` drops the event `at`; `.superleader/` gitignored/absent (measured 2026-12-15) |
| E2 | Wave-51 hub facts (tier B): 23 rows landed 2026-12-15T01:02:25Z-01:03:16Z (zero-open list minus git11,28; proofs PASS); probe claimed19/todo8/blocked15; doubles git1,2,3,10,21,24,27; zero-open git9,11,12,13,14,16,17,18,19,20,28,31,33,34,40,41,42,43,44,45,46,47,48,49,50; scoped landed >=1937 (23 new since 2026-12-15T01:02:24Z) | brief of row t_2612150112124574de (2026-12-15) |
| E3 | Blocked set (tier B): 15 HELP rows on 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 at the wave-51 probe — the identical seat list to waves 45 (2026-12-14), 47, 49 and 50 (2026-12-15) | brief of row t_2612150112124574de (2026-12-15); `studies/git21-blocked-seat-recovery-wave50-1214.md:51` (2026-12-15) |
| E4 | Git clock (tier M): wave-51 train n=25 commits 2026-12-15T00:58:43Z-01:00:15Z (`f6dfc33^..a2009ec`), seats exactly the zero-open list; all 8 escape seats carry train commits (git9 `4156c46`, git13 `48f8ac5`, git14 `5ec2126`, git16 `8f2214c`, git19 `d6922bf`, git34 `69fdced`, git40 `615dfcf`, git42 `750f24c`); 0 commits inside the hub window 01:02:25-01:03:16Z; commit->hub bracket [130, 273] s | `studies/git28-seat-claim-age-distribution-wave51b-1214.md:28,67,169` (2026-12-15) + `git log` measured this run; branch HEAD `0497e03` 2026-12-15T01:43:42Z |
| E5 | My own row t_2612150112124574de filed 2026-12-15T01:12:12Z (536 s after the hub window end) — a post-wave-51 refill of the emptied git13 seat, not a wave-51 landing | row-id decode (first 12 digits as YYMMDDHHMMSS UTC, `tests/test_fill23_claim_to_land_1210.py:145-151`, validated 2026-12-10), measured this run (tier D) |
| E6 | Wave-50 reading (tier B via sibling): route 2/14 (git21,24), land 0/14 evidenced, blocked15/14 identical list, doubles 13 seats, zero-open 10 emptied seats, scoped >=1914 unchanged | `studies/git21-blocked-seat-recovery-wave50-1214.md:15,50-51` (2026-12-15) |
| E7 | Scoped-landed progression (tier B floors): >=1914 at waves 49/50 (2026-12-15), >=1937 at wave-51 (23 new since 2026-12-15T01:02:24Z) — the +23 delta exactly equals the wave-51 landed count | brief of this row (2026-12-15); `studies/git21-blocked-seat-recovery-wave50-1214.md:156` (2026-12-15) |

## Method

Row sets (all dates 2026-12-15 unless stated):

- **Blocked cohort B51** (n=15 rows / 14 seats at the wave-51 probe, tier B): git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (E3). Every seat rate is stated on the 14 seats with the row-gauge figure (0/15 resolved) beside it.
- **Landing set L51** (n=23 rows, tier B): the zero-open list minus routing-out git11, git28 — git9,12,13,14,16,17,18,19,20,31,33,34,40,41,42,43,44,45,46,47,48,49,50 landed 2026-12-15T01:02:25Z-01:03:16Z, proofs PASS (E2). Per-row hub seconds unscanned (E1).
- **Train set T51** (n=25 seats, tier M): the in-clone commits 2026-12-15T00:58:43Z-01:00:15Z, seats exactly the zero-open list including git11 (`f6dfc33`) and git28 (`58b0371`) (E4). Priced as the sensitivity base: the brief's hub flip count is 23, the clone's train is 25 (`studies/git28-seat-claim-age-distribution-wave51b-1214.md:153`, 2026-12-15).
- **Escaped-by-land cohort E51** (n=8 seats): B51 ∩ L51 = B51 ∩ T51 = {git9, git13, git14, git16, git19, git34, git40, git42} — each landed (hub) a replacement row in-window and carries a train commit (E4) while its blocked row stayed held at the probe.
- **Stayed-blocked cohort SB51** (n=6 seats): git1,2,10,21,24,27 — in B51, in neither L51 nor T51 beyond their blocked row (censored at the probe), not refuted.
- **Free-seat landings F51** (n=15 seats on L51; 17 on T51 with git11,28): wave-51 lands by seats holding no blocked row. Baseline for the wave's non-recovery throughput.
- **Prior cohorts** (never pooled into B51's denominator): wave-45 escape seats {git13,14,16,24,40}, wave-47 {git19}, wave-49 {git1,13,14,16,19}, wave-50 routed {git21,24} with 0 lands — all on the identical 14-seat list (E3/E6).

Time fields:

- `land_at` (wave level only) — hub window 2026-12-15T01:02:25Z-01:03:16Z (51 s, E2), tier B; git-clock commits 01:02 earlier than the window by the [130, 273] s bracket (E4). Per-row hub seconds unscanned (E1), so no per-row ordering or filed->land leg is claimed from hub time; train commit order is a labelled proxy, never quoted as hub order (per `studies/git28-seat-claim-age-distribution-wave51b-1214.md:152`, 2026-12-15).
- `probe_at` — unstamped in the brief (NIC); the brief's counts are the tier-B reading around it. The only dated bracket used is window-end -> my filing = 536 s (E5), labelled a filing lag, never the probe instant.
- `filed_at` — decodable only for my own row (E5), tier D.
- Derived legs (recomputed this run with stdlib `datetime`; each stated with its clocks): hub window width 51 s; mean inter-land gap 51/22 = 2.32 s (window bounds only); scoped base 2026-12-15T01:02:24Z is 1 s before the window start; wave-49 window start 2026-12-15T00:31:16Z -> wave-51 window start 1869 s; wave-32 latest probe bound 2026-12-14T19:41:26Z -> wave-51 window start 19259 s (5h20m59s; every B51 seat was already in the wave-32 blocked set, E3 chain, so HELP->land legs are guaranteed lower bounds); stock sweep 2026-12-14T08:52:39Z -> wave-51 window start 58186 s (16h09m46s). Carried median stamped HELP age: 53113 s at the wave-45 window start 2026-12-14T23:17:13Z (`studies/git13-blocked-seat-recovery-wave45-1214.md`, 2026-12-14), shifted by the recomputed 6312 s to the wave-51 window start = >= 59425 s (n=11 stamped rows, tier-D shift, labelled bound). Per-row HELP `at` is unscanned (E1).

Bands (by the brief's per-seat flags, then by carried HELP-age cohort — same shape as the wave-45/47/49/50 siblings):

- Band Z (zero-open at probe): B51 ∩ zero-open = {git9,13,14,16,19,34,40,42}, n=8 — exactly E51. (Zero-open at wave-51 = L51 ∪ {git11, git28}; neither routing-out seat is blocked, so B51 ∩ zero-open = B51 ∩ L51 = B51 ∩ T51.)
- Band D (doubled at probe): B51 ∩ doubles = {git1,2,10,21,24,27}, n=6; B51 \ doubles = {git9,13,14,16,19,34,40,42}, n=8 — also exactly E51. At wave-51 the three predicates (landed in-window, zero-open, un-doubled) coincide on the blocked seats, as at waves 45/47/49; at wave-50 they coincided on routing.
- Band F/A/S/E/W (HELP-age cohorts carried from wave-45 via the wave-50 file, `studies/git21-blocked-seat-recovery-wave50-1214.md:81`, 2026-12-15): F n=6 (git13,14,16,19,27,42), A n=3 (git2,10,24), S-only n=2 (git21,40), E n=2 (git1,9), W n=1 (git34, age NIC). The 15th blocked row (duplicate seat unscanned, E2) cannot be banded and is excluded from seat-level bands.

Subset sensitivity (this file's second-cohort gap): the claim-age medians flip ~50 min between n=25 and n=23 (`studies/git28-seat-claim-age-distribution-wave51b-1214.md:67`, 2026-12-15) because both excluded rows are young; the blocked-seat cohort does not flip, because neither excluded seat is in B51. Every wave-51 rate below is therefore quoted on both subsets and is identical on seats.

Censoring: a seat with no landing observed in L51 is censored at the probe (its escape-by-land time is > probe, or never), never counted as zero-duration and never as a point, per `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14). Post-probe legs (wave-29's 23.1% -> 38.5% growth over ~2 h on tier-M legs, cited in the wave-49/50 files, 2026-12-15) are unscanned here (E1), so every wave-51 rate is a probe-instant lower bound on the eventual escape-by-land count.

## Results

### Table 1 — outcome by seat at the wave-51 probe (n=14 blocked seats / 15 rows; tier B flags, tier M commits)

| Seat | Zero-open? | Doubled? | In L51 / T51? | Outcome at probe |
|---|---|---|---|---|
| git9 | yes | no | yes / yes (`4156c46`) | **escape-by-land** (replacement row landed in window); blocked row still held |
| git13 | yes | no | yes / yes (`48f8ac5`) | **escape-by-land**; blocked row still held |
| git14 | yes | no | yes / yes (`5ec2126`) | **escape-by-land**; blocked row still held |
| git16 | yes | no | yes / yes (`8f2214c`) | **escape-by-land**; blocked row still held |
| git19 | yes | no | yes / yes (`d6922bf`) | **escape-by-land**; blocked row still held |
| git34 | yes | no | yes / yes (`69fdced`) | **escape-by-land**; blocked row still held |
| git40 | yes | no | yes / yes (`615dfcf`) | **escape-by-land**; blocked row still held |
| git42 | yes | no | yes / yes (`750f24c`) | **escape-by-land**; blocked row still held |
| git1 | no | yes | no / no | still blocked (censored) |
| git2 | no | yes | no / no | still blocked (censored) |
| git10 | no | yes | no / no | still blocked (censored) |
| git21 | no | yes | no / no | still blocked (censored; routed at wave-50, no land evidenced here) |
| git24 | no | yes | no / no | still blocked (censored; routed at wave-50, no land evidenced here) |
| git27 | no | yes | no / no | still blocked (censored) |

Outcome counts at the probe: E-land 8/14 seats = 57.1% on both subsets (row gauge: 0/15 blocked rows resolved = 0%); censored 6/14 = 42.9%. E-unblock (own-row READY flip) 0 observed; route-without-land 0 observed in-window (routing-out seats git11, git28 are not blocked). Self-reading labelled: git13 is in E51 and this study is that seat's post-wave refill (filed 01:12:12Z, E5) — its inclusion rests on the brief's tier-B lists (E2/E3) and its train commit (E4), not on this file.

### Table 2 — escape-by-land rate by probe flag, age band and subset

| Band / measure | n | Escaped by land | Rate |
|---|---:|---|---:|
| Zero-open blocked (Band Z) | 8 | 8 | 8/8 = 100.0% |
| Not zero-open blocked | 6 | 0 | 0/6 = 0% (censored) |
| Un-doubled blocked | 8 | 8 | 8/8 = 100.0% |
| Doubled blocked | 6 | 0 | 0/6 = 0% (censored) |
| F (fresh round-4) | 6 | 5 (git13,14,16,19,42) | 5/6 = 83.3% |
| E (wave-entry) | 2 | 1 (git9) | 1/2 = 50.0% |
| A (aged) | 3 | 0 | 0/3 = 0% |
| S-only (stock-era) | 2 | 1 (git40) | 1/2 = 50.0% |
| W (git34, age NIC) | 1 | 1 | 1/1 = 100.0% |
| **Total B51 (landed-23 hub subset)** | **14 seats / 15 rows** | **8 seats** | **8/14 = 57.1% seats; 0/15 = 0% rows resolved** |
| **Total B51 (train-25 subset)** | **14 seats / 15 rows** | **8 seats** | **8/14 = 57.1% seats; 0/15 = 0% rows resolved** |
| Wave-51 lands that are HELP-escape lands | 8 of 23 (8 of 25 train) | — | 34.8% hub / 32.0% train (free-seat lands 15/23 = 65.2%) |
| Blocked share at probe | 15 of 42 | — | 15/(claimed19+todo8+blocked15) = 35.7% |

Band sizes n<=6 are printed for completeness; the only stable readings are the flag splits (8/8 vs 0/6, twice over), the subset invariance and the totals. The duplicate 15th blocked row's seat is unscanned (E2), so the seat rate (8/14) is the headline and any row-level escape rate is a bound, not a point. Median HELP->land lower bound: all 14 B51 seats >= 19259 s (5h20m59s, wave-32 chain); carried median stamped HELP age >= 59425 s (n=11, tier-D shift). No per-row filed->hub-land median exists here (per-row hub seconds NIC, E1/E4).

### Table 3 — escape-by-land across the series (probe-instant readings; route-only wave-50 kept apart, denominators as published, never pooled)

| Wave | Blocked seats | Escape-by-land (probe) | Rate | Source |
|---|---:|---|---:|---|
| wave-6 | 12 | 3 (git2,21,24) | 25.0% | `studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14) |
| wave-12 | 13 | 1 (git40) | 7.7% | `studies/git16-blocked-seat-recovery-wave36-1214.md` (2026-12-14) |
| wave-16 | 13 | 1 (git13) | 7.7% | `studies/git16-blocked-seat-recovery-wave36-1214.md` (2026-12-14) |
| wave-22 | 13 | 2 (git13, git14) | 15.4% | `studies/git19-blocked-seat-recovery-wave32-1214.md` (2026-12-14) |
| wave-23 | 13 | 1 (git19) | 7.7% | `studies/git19-blocked-seat-recovery-wave32-1214.md` (2026-12-14) |
| wave-24 | 13 | 1 (git16) | 7.7% | `studies/git16-blocked-seat-recovery-wave36-1214.md` (2026-12-14) |
| wave-30 | 13 | 0 | 0.0% | `studies/git16-blocked-seat-recovery-wave36-1214.md` (2026-12-14) |
| wave-32 | 15 | 3 (git2,14,19) | 20.0% | `studies/git19-blocked-seat-recovery-wave32-1214.md` (2026-12-14) |
| wave-36 | 13 | 0 | 0.0% | `studies/git16-blocked-seat-recovery-wave36-1214.md` (2026-12-14) |
| wave-43 | 14 | 3 (git1,10,21) | 21.4% | `studies/git21-blocked-seat-recovery-wave43-1214.md` (2026-12-14) |
| wave-45 | 14 | 5 (git13,14,16,24,40) | 35.7% | `studies/git13-blocked-seat-recovery-wave45-1214.md` (2026-12-14) |
| wave-47 | 14 | 1 (git19) | 7.1% | `studies/git19-blocked-seat-recovery-wave47-1214.md` (2026-12-15) |
| wave-49 | 14 seats / 15 rows | 5 (git1,13,14,16,19) | 35.7% seats (0/15 rows) | `studies/git13-blocked-seat-recovery-wave49-1214.md` (2026-12-15) |
| wave-50 | 14 seats / 15 rows | 0 evidenced (route 2: git21,24) | 0.0% seats (0/15 rows) | `studies/git21-blocked-seat-recovery-wave50-1214.md` (2026-12-15) |
| **wave-51** | **14 seats / 15 rows** | **8 (git9,13,14,16,19,34,40,42)** | **57.1% seats (0/15 rows)** | **this file (2026-12-15)** |

Cross-wave median escape-by-land rate = 7.7% (n=15 waves incl. wave-50's 0% route-only reading and wave-51's 57.1%, median of the stated rates, recomputed 2026-12-15, tier D; the median is unchanged for a third consecutive wave). Wave-51's 57.1% is the series high (prior high 35.7% at waves 45/49) and sits 7.4x the median. Wave-50 is retained in the table at its published 0% land reading but is a censored refill probe: pooling it with landing waves as if the same endpoint had been observed would misstate both.

### Table 4 — wave-50 -> wave-51 deltas on the identical blocked list

| Measure | n | Value |
|---|---|---|
| Blocked stock | 15 rows / 14 seats -> 15 / 14 | identical seat lists (E3/E6) at a **fifth** consecutive probe (waves 45, 47, 49, 50, 51); 0 entries, 0 exits; core stock age at wave-51 window start 58186 s (16h09m46s) from the 2026-12-14T08:52:39Z sweep |
| Probe counts | claimed34/todo8/blocked15 -> claimed19/todo8/blocked15 | total 57 -> 42; blocked unchanged at 15 (share 26.3% -> 35.7%); claimed swing carries no age information by itself |
| Doubles list | 13 seats -> 7 seats | dropped exactly the 8 wave-51 escapers {git9,13,14,16,19,34,40,42}; added exactly {git21,24} (wave-50's routed pair); doubled blocked seats 12 -> 6, un-doubled blocked seats 2 -> 8 |
| Zero-open list | 10 emptied seats -> 25 seats (23 landed + git11,28 routing-out) | at wave-50 zero-open was the pre-refill allocation; at wave-51 zero-open is the post-land reading on the landed subset — the word flips side of the land event again (wave-50 file F6, 2026-12-15) |
| Endpoint at probe | route 2/14, land 0/14 -> land 8/14 | wave-51 evidences lands (hub window + train commits, E4); wave-50's routed pair {git21,24} are both censored here — route-at-wave-50 did not price a wave-51 land in-clone |
| Subset sensitivity | landed-23 hub vs train-25 clone | escape cohort identical (8/14 both): routing-out git11,28 are not blocked seats; the ~50-min claim-age median flip (`studies/git28-seat-claim-age-distribution-wave51b-1214.md:67`, 2026-12-15) does not touch the blocked cohort |
| Scoped landed | >=1914 -> >=1937 | +23 (tier B, E7) exactly the wave-51 landed count; base stamp 2026-12-15T01:02:24Z, 1 s before the window |

### Deciding numbers (all recomputed 2026-12-15)

- **Seat escape 8/14 = 57.1%; row resolution 0/15 = 0%.** The same probe that empties eight blocked seats by landing replacement rows still lists all 15 blocked rows. Counting the seat route as row resolution would overstate the rate by 57.1 points against 0/15 rows — the exact two-gauge split the tree already owns (`tests/test_help_blocked_release_1210.py`, 2026-12-11).
- **Both probe flags coincide perfectly with escape on B51 — 8/8 vs 0/6, twice** (zero-open and un-doubled; landed/zero-open/un-doubled are the same 8-seat set). Fifth consecutive wave on the identical blocked list with a perfect flag split (wave-45 5/5 vs 0/9, wave-47 1/1 vs 0/13, wave-49 5/5 vs 0/9, wave-50 route 2/2 vs 0/12, wave-51 8/8 vs 0/6). Association only, never promoted to cause: the mechanism is hub-side (E1), the flags are probe-instant tier-B readings (E2), and the 15th row's seat is NIC. Wave-50 remains the caveat: there the zero-open half was definitional; at wave-51 zero-open is the post-land reading, so the coincidence is again partly post-hoc — the doubles half (un-doubled 8/8) is the independent flag.
- **The cohort is subset-invariant — this file's deciding sensitivity.** Landed-23 (hub) and train-25 (clone) give the identical 8/14 escape cohort because the two seats that differ (git11, git28 routing-out) hold no blocked row. All 8 escapers carry train commits (E4) inside the [130, 273] s bracket before the hub window, so the land reading rests on two independent clocks here, unlike wave-49 (0 carrier commits in-window).
- **The stock did not move — fifth identical probe.** Identical 15-row/14-seat lists at waves 45, 47, 49, 50 and 51; 0 exits across all five probes; core held 58186 s (16h09m46s) from the 2026-12-14T08:52:39Z sweep to the wave-51 window. Eight seats escaped; zero rows left. Escape-by-land moves work, never the block.
- **What changed wave-50 -> wave-51 is the doubles list, exactly.** The blocked list is byte-identical; doubles shrank 13 -> 7, dropping precisely the 8 escapers and adding precisely wave-50's routed pair {git21,24} — and both of those stayed censored at wave-51. A leader reading only the blocked list sees no change across five probes; the flag delta is where each wave's cohort appears.
- **Recovery concentrates in repeat escapers but keeps rotating.** git13, git14, git16 escaped at waves 45, 49 and 51; git19 at 47, 49 and 51; git40 at 45 and 51; git9, git34, git42 are new to the escape set since wave-45. Cumulative distinct escape-by-land seats across waves 45+47+49+51 = 10/14 = 71.4% (adds git9,34,42; git1 from wave-49 retained in the cumulative set), with 0/15 rows resolved in every wave. The controllable step is filing replacement work for the current probe's zero-open un-doubled seats, not seat identity.
- **Age does not gate escape this wave.** Escapers span F (5/6), E (1/2), S-only (1/2) and W (1/1); the aged A band escapes 0/3, but with n<=6 per band and the flags coinciding, no band rate ranks bands. All seats carry HELP->land lower bounds >= 19259 s.
- **No post-probe growth is measurable here.** Wave-29's reading grew 23.1% -> 38.5% over ~2 h on tier-M legs. Wave-51's train commits are all before the hub window (E4) and per-row hub seconds are NIC (E1), so a second instant cannot be read in-clone. 57.1% is therefore labelled a censored probe-instant lower bound, even though it is the series high.

## Findings

F1. **Strongest probe-instant escape reading on the series, still censored.** 8/14 blocked seats escaped by land in-window (57.1%; series median 7.7%, ratio 7.4x; prior high 35.7% at waves 45/49), with 0/15 rows resolved. Lower bound: post-probe legs are NIC in this clone (E1).

F2. **Escape-by-land is the only endpoint observed in wave-51, on two clocks.** No own-row READY flip (unblock) and no route-without-land is evidenced for any B51 seat at the probe (routing-out seats are not blocked). Unlike wave-49, every escaper's land is corroborated by an in-clone train commit (E4) as well as the tier-B hub window.

F3. **Landing while blocked is the two-gauge reading, fifth probe running.** The probe names all eight escapees blocked after their replacement rows landed in-window; the note gauge holds 0/15 exits; stock identical across waves 45, 47, 49, 50 and 51. Seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11); flow conservation — the stock changes only on release events on the blocked rows themselves, which this clone cannot read (E1).

F4. **Both probe flags perfectly match the escape cohort — fifth consecutive wave, with the wave-50 caveat.** Wave-51: 8/8 vs 0/6 on both flags. But the zero-open flag at a landing wave is a post-land reading (wave-50 file F6, 2026-12-15): landed => zero-open by construction on the landed subset. The un-doubled flag is the independent half of the coincidence (doubles list measured at the probe, dropped set exactly the escapers, Table 4). Neither flag is credited causally; mechanism unscanned (E1).

F5. **The wave-50 -> wave-51 doubles rotation is exact and complete.** D51 = (D50 \ {git9,13,14,16,19,34,40,42}) ∪ {git21,24}: every wave-51 escaper was dropped from doubles, both wave-50 routed seats were added to doubles and stayed censored. The refill predicate must key on the current probe's flags, not on last wave's routed or escaped seats — wave-50's routed pair are wave-51's doubled censored seats.

F6. **The blocked cohort does not care which wave-51 subset you price (the second-cohort gap).** Landed-23 and train-25 disagree on claim-age medians by ~50 min (`studies/git28-seat-claim-age-distribution-wave51b-1214.md:67`, 2026-12-15) but agree exactly on B51's escape cohort (8/14), because the differing seats (git11, git28) are not blocked. A second-cohort reader who imports the first cohort's subset anxiety into the blocked-seat rate would be pricing a discrepancy that does not reach this cohort.

F7. **Cumulative recovery is broad; row recovery is zero.** Distinct escape-by-land seats across waves 45+47+49+51 = 10/14 = 71.4% of the blocked seats have landed a replacement row at least once, while 0/15 blocked rows have resolved at any of the five probes. The seat pool recycles; the HELP stock does not — on this clone's evidence, only a release event on a blocked row itself can move it (E1).

F8. **The wave-51 measurement ceiling moved up one rung vs wave-49 but not two.** Train commits corroborate all 8 lands (E4, bracket [130, 273] s), which wave-49 lacked; per-row hub seconds, HELP `at` stamps and post-probe status remain NIC (E1), so ordering, HELP->land legs per row and any second-instant growth are still unreadable in-clone. Any follow-up read needs hub stamps or a named later probe.

## Ranked recipe: HELP-blocked seat recovery on a landing wave (scored; winner named)

Weights (same as the wave-6/12/15/16/22/24/29/43/45/47/49/50 siblings on this slug): seat utilisation 0.35, gauge correctness 0.25, measurability 0.20, cost/safety 0.20. Scores 1-5.

| Rank | Rule | Util. | Gauge | Meas. | Cost | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Treat HELP-blocked as seat-free: refill it whenever a claimable row exists, zero-open un-doubled blocked seats first (the current probe's flags, not last wave's escapees or routed seats); count an escape only when the replacement row LANDS, re-read at the follow-up probe rather than the land instant; print it as ROUTE, never as RESOLVED; keep the blocked row held on its own notes (two gauges side by side).** Deciding numbers: wave-51 escapes 8/14 = 57.1% (series median 7.7% n=15, series high), cohort exactly the un-doubled blocked seats (8/8 vs 0/6) and invariant across landed-23/train-25, all 8 corroborated by train commits (E4); wave-50 -> wave-51 rotation exact in the doubles delta on a blocked list identical across five probes (0 exits, core 58186 s); 0/15 rows resolved in every wave; 8/23 = 34.8% of wave output was escape lands; post-probe growth NIC here (wave-29 grew 23.1% -> 38.5% on tier-M legs), so the follow-up re-read is mandatory, not optional. | 5 | 5 | 4 | 4 | **4.60** |
| 2 | **Measure-only: per blocked seat print HELP origin band, probe at, replacement-row filed/land at (hub or labelled train-commit proxy), zero-open and double flags, subset priced (landed vs train), and blocked status at each instant (probe, follow-up); file nothing extra.** Correct clocks and endpoint labels, but by itself it leaves the seat idle. Adopted as rule 1's instrumentation, never instead of it. | 3 | 5 | 5 | 3 | **3.90** |
| 3 (REJECTED) | **Count the seat's route/land as the blocked row's resolution.** Deciding numbers against: would report 8/14 = 57.1% resolved against 0/15 rows — a 57.1-point overstatement; the probe still lists all 15 blocked rows after the window; the same error at wave-49 prices at 35.7 points. | 5 | 1 | 4 | 2 | **3.20** |
| 4 (REJECTED) | **Wait for the HELP answer before giving the seat other work.** Deciding numbers against: contradicts H01 (`burst/KIT_PREAMBLE.txt:19`); all eight wave-51 escapes landed replacement rows while blocked, none waited for an answer event; the 6 censored seats stayed censored at the probe. | 1 | 3 | 2 | 5 | **2.50** |
| 5 (REJECTED) | **Auto-release or reassign the blocked row when its seat lands a replacement.** Deciding numbers against: seat-free ≠ row-released (2026-12-11); flow conservation — the stock was identical (15 rows/14 seats) across waves 45, 47, 49, 50 and 51 while 50+ rows landed or routed; the gate never reads a HELP block (`superleader/ready_note.py` recognises READY/LANDED/SEEN/FIX, no HELP kind — per wave-50 file S9, 2026-12-15), so a land cannot clear it. | 4 | 1 | 2 | 2 | **2.45** |

Arithmetic (weights 0.35/0.25/0.20/0.20): rule 1 = 1.75+1.25+0.80+0.80 = 4.60. Rule 2 = 1.05+1.25+1.00+0.60 = 3.90. Rule 3 = 1.75+0.25+0.80+0.40 = 3.20. Rule 4 = 0.35+0.75+0.40+1.00 = 2.50. Rule 5 = 1.40+0.25+0.40+0.40 = 2.45.

Winner: rule 1 — the only option that both uses the seat (utilisation 5: the eight un-doubled blocked seats are exactly the ones that escaped, and the predicate must be re-read each probe because the doubles list rotated exactly between waves 50 and 51) and keeps the gauges separate (gauge 5: the land prints as ROUTE, the blocked row stays held until its own release event). Measurability returns to 4 (wave-50's rule 1 scored 3 there for evidencing no land leg): wave-51's lands are corroborated on two clocks (hub window tier B + train commits tier M, E4), and the cohort is subset-invariant (F6) — but per-row hub seconds remain NIC, so rule 2's clocks stay adopted as rule 1's instrumentation and the follow-up re-read stays mandatory.

Measurable check for the winner (follow-up probe): for every HELP-blocked seat print HELP `at` (or band label), probe `at`, replacement-row filed `at` and land `at` (hub stamp, or labelled train-commit proxy with the bracket), zero-open flag, double flag, subset priced, and the blocked row's status at each instant; re-read the escape count at the follow-up probe, not at the land. Rule 1 predicts: (a) the escape count is non-decreasing between the wave-51 probe and the follow-up (wave-29 shape: +2 seats by ~2 h); (b) the next wave's escape cohort is again drawn from that probe's un-doubled blocked seats, not necessarily from {git9,13,14,16,19,34,40,42} — wave-51's escapers were wave-50's doubled seats; (c) the blocked-row stock changes only on release events on the blocked rows themselves. Falsifiers: (a) a blocked seat leaves the list with no release event on its own row — a phantom resolution (kit S01), not a rule win; (b) a blocked row lands with no DECIDED or repair note between HELP and LANDED — the mechanism claim is wrong; (c) at the follow-up probe the escape reading shrinks or the cohort came from doubled seats — the current-probe-flag predicate failed.

## Limits / unscanned scope (stated honestly)

- Board fields (`claimed_at`, per-row HELP `at`/ground/round, per-row hub LANDED seconds, per-row filed instants of the 23 wave-51 rows, the probe instant, and every blocked-row status after the probe) are hub-side and unscanned (E1): "landed" rests on the brief's 51 s hub window (tier B) plus the train-commit corroboration (tier M, E4) plus set arithmetic, not on a per-row board stamp read in this clone.
- Git train commits precede the hub window by the [130, 273] s bracket (E4): commit order is a proxy, never quoted as hub order, and no filed->land leg is computed from hub time. The two routing-out seats (git11, git28) carry train commits while the hub counts 23 flips — the hub classification mechanism is unscanned (`studies/git28-seat-claim-age-distribution-wave51b-1214.md:153`, 2026-12-15); no blocked-cohort number depends on it (F6), but the discrepancy itself is stated, not resolved.
- The probe instant is unstamped in the brief: the 536 s window-end -> my-filing interval (E5) is a filing lag, not the probe time, and no hub->probe lag is claimed for wave-51.
- 15 rows on 14 seats forces exactly one doubly-blocked seat by arithmetic, but no in-clone source names it (same bound as waves 43/45/47/49/50); if the brief's doubles list is exhaustive for two-row seats, the candidates are bounded to the 6 blocked ∩ doubled seats. Escape rates are therefore stated per seat; the row-gauge figure claimed is 0/15 resolved.
- "Doubles" semantics are unscanned (brief-tier word, undefined in-clone, 2026-12-14 precedent): whether a doubled seat's second row is todo, claimed, landed or blocked is not read here; only set bounds on the flag are claimed. The zero-open half of the flag coincidence is post-land by construction at a landing wave (F4); neither flag is credited causally, and the mechanism (refill loop eligibility) is hub-side (E1).
- Cross-wave comparison (waves 6-50) is cited from sibling studies with their own denominators and probe shapes, not re-measured here; rates are never pooled across waves, the route-only wave-50 is never pooled with landing waves, and wave-32's blocked set (includes git41) differs from B51's 14 seats. Only the median over the cited rates is recomputed (tier D, 2026-12-15).
- The 6 censored seats (git1,2,10,21,24,27) may escape by unblock, route or land after the probe; neither endpoint is evidenced here. Their status is "not escaped by land in-window", not "not escaped". In particular git21/git24 were routed at wave-50 (E6): whether their refill rows landed after the wave-51 probe is NIC.
- HELP-age bands F/A/S/E/W are carried from the wave-45/50 siblings (2026-12-14/15), not re-measured from HELP stamps; band rates on n<=6 are completeness prints, and no finding rests on them beyond "age does not gate" at this probe's resolution.
- Scoped-landed floors are tier-B readings at different probe instants (E7): the +23 delta equalling the landed count is a consistency check, not proof that no other lands intervened between the wave-50 floor base and 2026-12-15T01:02:24Z.
- Sibling fill25 studies on this same wave-51 event (git9,11,12,14,16,17,18,19,20,28,31,33,34,40,41,42,43,44,45,46,47,48,49,50, allocation in this row's brief) own their facets; the git9 first-cohort blocked-seat file is absent from this clone at write time (measured 2026-12-15) and is cited gap-only. If sibling landed files read the same tier-B sets differently, the discrepancy belongs to the follow-up probe, not to silent edit of either file. The git28 wave51b file (2026-12-15) is in-clone and is cited for train facts only; its claim-age facet is not duplicated here.
- Only the seats named in the brief are in scope; other seats' blocked->escape legs and non-study (engine/bot) rows are unscanned; the routing-out cadence behind git11/git28 is engine/supervisor-side.
- This study is "study only" per the brief: it changes no other file, edits no blocked row, and owns no engine/bot behaviour. Its own seat's recovery (git13 in E51, this row as its refill) is reported as a labelled tier-B/D/M reading (E4/E5, Table 1 note), never scored as proof of the rule.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row t_2612150112124574de (fill25 cycle470, allocation git13 blocked-seat-recovery-wave51b): 23 rows landed git 2026-12-15T01:02:25Z-01:03:16Z plus git11,28 routing-out (zero-open git9,11,12,13,14,16,17,18,19,20,28,31,33,34,40,41,42,43,44,45,46,47,48,49,50; proofs PASS); probe claimed19/todo8/blocked15; doubles git1,2,3,10,21,24,27; blocked15/14 HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1937 (23 new since 2026-12-15T01:02:24Z) | 2026-12-15 | tool (row brief) | Hub window, probe readings, blocked set, both flags, scoped base |
| S2 | `studies/git21-blocked-seat-recovery-wave50-1214.md` (git21, 2026-12-15): route 2/14 (git21,24), land 0/14 evidenced, identical blocked15/14 list, doubles 13 seats, HELP-age bands F/A/S/E/W, cross-wave median 7.7% n=13 | 2026-12-15 | tool | Preceding wave, delta baseline, band carry, tenth-wave template |
| S3 | `studies/git13-blocked-seat-recovery-wave49-1214.md` (git13, 2026-12-15): escape-by-land 5/14 (git1,13,14,16,19), perfect flag coincidence 5/5 vs 0/9, 0/15 resolved, stock sweep 2026-12-14T08:52:39Z | 2026-12-15 | tool | Prior round, flag-split precedent, stock-age baseline |
| S4 | `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (git28, 2026-12-15): train n=25 commits 2026-12-15T00:58:43Z-01:00:15Z seats exactly the zero-open list, landed-23 subset sensitivity, commit->hub bracket [130, 273] s, zero-open ∩ blocked = 8/25 | 2026-12-15 | tool | Train carrier commits, subset sensitivity, bracket |
| S5 | `studies/git13-blocked-seat-recovery-wave45-1214.md` (git13, 2026-12-14): escape-by-land 5/14, median stamped HELP age 53113 s (n=11) at 2026-12-14T23:17:13Z, stock sweep 2026-12-14T08:52:39Z | 2026-12-14 | tool | Prior round, carried-age bound |
| S6 | `studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14); `studies/git16-blocked-seat-recovery-wave36-1214.md` (2026-12-14); `studies/git19-blocked-seat-recovery-wave32-1214.md` (2026-12-14); `studies/git21-blocked-seat-recovery-wave43-1214.md` (2026-12-14); `studies/git19-blocked-seat-recovery-wave47-1214.md` (2026-12-15) | 2026-12-14 to 2026-12-15 | tool | Cross-wave rates waves 6-47 |
| S7 | `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14): escape endpoints land/unblock/route; censoring discipline | 2026-12-14 | tool | Endpoint definitions, censoring |
| S8 | `tests/test_help_blocked_release_1210.py` (2026-12-11) and `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11): seat-free ≠ row-released; status gauge vs decisive-note gauge | 2026-12-11 | tool | Two-gauge split, flow conservation |
| S9 | `burst/supervisor.py:102-106` (read 2026-12-15): `notes_of` drops the event `at` | 2026-12-15 | tool | NIC proof |
| S10 | `git log` measured this run: train commits incl. all 8 escaper carriers (`4156c46`, `48f8ac5`, `5ec2126`, `8f2214c`, `d6922bf`, `69fdced`, `615dfcf`, `750f24c`) 2026-12-15T00:58:43Z-01:00:15Z; 0 commits inside 2026-12-15T01:02:25Z-01:03:16Z; HEAD `0497e03` 2026-12-15T01:43:42Z | 2026-12-15 | tool (git measurement) | Tier-M corroboration, bracket, freeze clock |
| S11 | Row-id decode of t_2612150112124574de computed this run: filed 2026-12-15T01:12:12Z (536 s after window end); method `tests/test_fill23_claim_to_land_1210.py:145-151` (validated 2026-12-10) | 2026-12-15 | tool (row-id decode) | My filing stamp, refill labelling |
| S12 | `burst/KIT_PREAMBLE.txt:19` (H01, read 2026-12-15) and `docs/MASTER_GOAL.md:3-5` (goal quote, read 2026-12-15); `tools/study_freshness_check.py` dating rules (60-day tool / 2-year method windows, read 2026-12-15) | 2026-12-15 | tool | The rule this study times; the board's own goal; freshness classes |

Dated tally: S1-S12 = 12 dated sources, 2026-12-10 to 2026-12-15, all inside the 60-day tool threshold at reference date 2026-12-15.

Foundational methods (not counted in the dated tally; proven math, any age): flow conservation (a stock changes only by entries minus exits); set arithmetic (blocked ∩ landing/zero-open/doubles/train sets); median of a stated n; elapsed-time arithmetic against stated bounds; 8/14 = 57.1%, 8/23 = 34.8%, 8/25 = 32.0%, 15/23 = 65.2%, 6/14 = 42.9%, 15/42 = 35.7%, 10/14 = 71.4%, 0/15 = 0%, hub window 51 s, mean gap 2.32 s, intervals 1 / 536 / 1869 / 6312 / 19259 / 58186 s, age bounds 5h20m59s and 16h09m46s, carried median-age shift 53113 + 6312 = 59425 s, ratio 57.1/7.7 = 7.4x.

## CHECK (this run, 2026-12-15)

`test -f studies/git13-blocked-seat-recovery-wave51b-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git13-blocked-seat-recovery-wave51b-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git13-blocked-seat-recovery-wave51b-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this study file added by this row; the pre-existing harness `opencode.json` edit (present on entry, 2026-12-15) is restored before commit and never staged.

## FILES

studies/git13-blocked-seat-recovery-wave51b-1214.md (new, this file only)
