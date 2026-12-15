# SL-GOAL study: git19 blocked-seat recovery wave-51d — HELP escape outcomes on the wave-51 fourth cohort (fill25 cycle470)

Slug: `git19-blocked-seat-recovery-wave51d-1214` · Seat: git19 · Row: `t_261215011221c28558` (SL-GOAL fill25 cycle470; row-id decode filed 2026-12-15T01:12:21Z, tier D)

Study date: 2026-12-15. Censor clocks: wave-51 hub landing window 2026-12-15T01:02:25-01:03:16Z, 23 rows landed plus git11,28 routing-out, proofs PASS (tier B, brief); in-clone train commits 2026-12-15T00:58:43-01:00:15Z at main tip `a2009ec` (tier M, re-measured this run); my row filed 2026-12-15T01:12:21Z, 545 s after the hub window end (tier D); scoped landed >=1937 (23 new since 2026-12-15T01:02:24Z, tier B).

FILES: studies/git19-blocked-seat-recovery-wave51d-1214.md (new, only changed file)

## STUDY note (FIRST-GO, five parts, written before the first body line of this file)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this checkout (measured 2026-12-15: `ls tools/test_study_door.py` → no such file, only `tools/study_freshness_check.py`), so per the in-tree precedent (`studies/git21-blocked-seat-recovery-wave50-1214.md:11`, 2026-12-15) the note ships inside the deliverable and no door pass is claimed. DECIDED: no separate gates file — the brief allows only this one new study file, so the gates live in DONE-10/10 below and the CHECK section; an extra file would itself fail DONE WHEN 3.

- **ASKS**: one dated-source study answering the git19 fill25-cycle470 allocation: blocked-seat recovery outcomes wave-51 fourth cohort (HELP escape; study only) — for the 14 HELP-blocked seats (15 blocked rows) at the wave-51 probe, which escaped (landed a replacement row / unblocked / were routed) and which stayed blocked, how that splits by the probe's zero-open and doubles flags and by carried HELP-age band, the per-seat landing legs of the escape cohort, and the ranked rule with deciding numbers. Deliverable: this one new study file; no code, no engine/bot edits, no other study touched, no edit to any blocked row.
- **BEST**: reuse-after-audit, gap only. The mechanism is owned: H01 (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-15) frees a blocked seat; the two-gauge split by `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11); seat-free is not row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11); escape endpoints (land/unblock/route) and censoring by `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14); this seat's own prior rounds by `studies/git19-blocked-seat-recovery-wave49c-1214.md` (2026-12-15) and `studies/git21-blocked-seat-recovery-wave50-1214.md` (2026-12-15). The wave-51 facet neighbours are owned by `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (2026-12-15, claim-age distribution on the same probe, cited for the train pricing and probe-mix joins, not re-derived). Gap owned here: nobody has joined the wave-51 landing train to the wave-51 blocked15 list as the fourth-cohort seat-level read — the escape cohort this wave (8 seats), its flag split, its per-seat filed→commit legs, the wave-50→wave-51 doubles rotation, the follow-up reading of wave-50's routed pair {git21,git24}, and the cumulative distinct escape count through wave-51. Sibling fill25 rows on this same probe own their own files and angles (git9 wave51, git13 wave51b, git16 wave51c, git40 wave51e blocked-seat; git14,34,42 help-escape — allocation in this row's brief, 2026-12-15, in flight and absent from this clone at write time); this file duplicates none of them.
- **DATA**: Tier B = this row's brief (probe hub window 2026-12-15T01:02:25-01:03:16Z, 23 landed + git11,28 routing-out, proofs PASS; claimed19 todo8 blocked15; doubles git1,2,3,10,21,24,27; zero-open 25 seats git9,11,12,13,14,16,17,18,19,20,28,31,33,34,40,41,42,43,44,45,46,47,48,49,50; blocked15 rows / 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals — cite, do not edit; scoped landed >=1937, 23 new since 2026-12-15T01:02:24Z). Tier M = in-clone commits re-measured 2026-12-15 (the 8 blocked-seat escaper carrier commits plus `f6dfc33`/`a2009ec`/`58b0371` read directly this run; train pricing per `studies/git28-seat-claim-age-distribution-wave51b-1214.md:28,67` (2026-12-15)). Tier D = set intersections, rates, medians and elapsed arithmetic recomputed 2026-12-15 with stdlib `datetime`/`statistics`. Hub `claimed_at`, per-row HELP `at`/ground/round, per-row hub LANDED instants and the exact probe instant are not in this clone (`burst/supervisor.py:102-106` drops the event `at`, re-read 2026-12-15; `.superleader/` board DB gitignored/absent) — labelled unscanned (NIC), never interpolated.
- **PLAN**: (1) stand-down (slug free, verified 2026-12-15: no `*wave51*` blocked-seat file in `studies/`); (2) freeze the wave-51 sets from the brief (tier B) and re-measure the train commits in-clone (tier M); (3) join blocked ∩ zero-open and blocked ∩ doubles on both the train-n25 and landed-n23 bases, and price each escaper's filed→commit and filed→probe legs from the cited train table; (4) band escape rates by flag and by carried HELP-age cohort; (5) cross-wave table extended through wave-51 with recomputed median, land and route endpoints kept apart; (6) read wave-50's routed pair at this probe as the mandated follow-up; (7) ranked recipe with deciding numbers and a named winner; (8) limits/unscanned scope; (9) checker sub-agent runs the brief CHECK + freshness + full suite.
- **DONE-10/10**: file exists and is non-empty; question, method (row sets + time fields + bands), results table (n + medians/rates), ranked recipe with deciding numbers and a named winner, limits/unscanned scope all present; >=5 dated citations; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py` exits 0; `git status` shows only this file added; full suite green.

Stand-down: `studies/git19-blocked-seat-recovery-wave51d-1214.md` did not exist before this round (verified 2026-12-15; no blocked-seat-recovery-wave51 file in this worktree). No earlier study owns this slug. Suffix `d` denotes the fourth parallel cohort on the wave-51 event (git9 wave51 first, git13 wave51b second, git16 wave51c third, this file fourth), per the wave-45/45b/45c and wave-49/49b/49c precedent (`studies/git19-blocked-seat-recovery-wave49c-1214.md:19`, 2026-12-15) — not a later wave.

## The board's own goal (quoted, not rewritten by this file)

> "**Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure." — `docs/MASTER_GOAL.md:3-5`, read 2026-12-15.

This study serves that goal through the leader's blocked-seat rule: a seat whose row is HELP-blocked must not idle (H01), and a leader must never read a seat's refill routing as the blocked row's resolution.

## Question

At the wave-51 probe (tier B, hub window 2026-12-15T01:02:25-01:03:16Z), 15 rows sit HELP-blocked on 14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42 — the identical list to waves 45, 47, 49 and 50), claimed19/todo8/blocked15, and 25 seats read zero-open: 23 rows landed git in that window (proofs PASS) plus git11,28 routing-out. **For a seat that is HELP-blocked, what is its wave-51 recovery outcome — did it escape (land a replacement row, unblock, or get routed a refill) or stay blocked — and what rule should a leader run first?** Sub-questions: (a) of the 14 blocked seats, how many escape by land at this probe, and what are their landing legs? (b) does the escape cohort split by the probe's zero-open list and doubles list, and is that split evidence or built into the allocation? (c) what does the follow-up probe read for wave-50's routed pair {git21,git24}, whose route→land leg wave-50 could not measure? (d) is the blocked-row stock itself moved by this landing wave, or is routing-while-blocked still the two-gauge reading?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask (`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked row does not count as open and the seat reads zero-open while still holding the blocked row (two-gauge split, `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). An escape is defined three ways, kept separate because they are not the same event (`studies/git24-help-escape-resolution-rate-wave6-1214.md`, 2026-12-14): **land** (a LANDED event on a replacement row while the blocked row stays held), **unblock** (a READY flip on the blocked row itself), **route** (the seat is refilled with a replacement row while the blocked row still stands). "Doubles" is the brief's word and is undefined in-clone (precedent `studies/git13-blocked-seat-recovery-wave45-1214.md:31`, 2026-12-14), so the second row's kind on a doubled seat is unscanned; only set arithmetic on the flag is claimed here.

One-line answer: **wave-51 is a landing wave again — 8 of 14 blocked seats escape by land (git9,13,14,16,19,34,40,42; 8/14 = 57.1% seat escape-by-land, a series high against a prior maximum of 35.7%), exactly the blocked seats that are zero-open and exactly the blocked seats that are not doubled (8/8 vs 0/6 on both flags), while 0 of the 15 blocked rows resolve and the other 6 seats stay blocked (censored, not refuted); wave-50's routed pair {git21,git24} does not land at this probe — both read blocked and doubled — so routing still does not convert to a printed land within one wave. DECIDED: treat a HELP-blocked seat as seat-free, refill it whenever a claimable row exists (zero-open un-doubled blocked seats first, re-read at each probe), count an escape only when the replacement row LANDS and re-read it at the follow-up probe, print routing as ROUTE and never as RESOLVED — ranked rule 1 below.**

## Prior work read (named, read 2026-12-15 before writing)

1. `studies/git21-blocked-seat-recovery-wave50-1214.md` (git21, 2026-12-15, read in full this run) — the immediately preceding cohort on the identical blocked list: a refill probe with route 2/14 (git21,24), land 0/14 evidenced, cross-wave median 7.7%, and the follow-up-probe predictions this file reads at wave-51. The template and delta baseline this file extends; its doubles list (13 seats) is the wave-50→wave-51 rotation baseline.
2. `studies/git19-blocked-seat-recovery-wave49c-1214.md` (git19, 2026-12-15, read in full this run) — this seat's own prior cohort (third cohort, landing wave): escape-by-land 5/14 (git1,13,14,16,19), perfect flag coincidence 5/5 vs 0/9 twice over, 0/15 rows resolved, the HELP-age bands F/A/S/E/W and the wave-45 median-age shift reused in Method below; git19's own escape history (waves 23, 32, 47, 49).
3. `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (git28, 2026-12-15, read in full this run) — the same-probe second-cohort claim-age read: train pricing (25 commits 2026-12-15T00:58:43-01:00:15Z, tier M), per-seat filed→commit and age-at-probe legs for all 25 emptied seats (`:41-65`), probe-mix joins zero-open∩blocked = 8/25 and blocked∩doubles = 6/14 (`:108,110`), commit→hub bracket [130, 273] s. Reused for the escaper legs and joins; its facet (claim-age distribution over the claimed pool) is not re-derived here.
4. `studies/git13-blocked-seat-recovery-wave49-1214.md` (git13, 2026-12-15) and `studies/git16-blocked-seat-recovery-wave49b-1214.md` (git16, 2026-12-15) — first/second concurrent cohorts on the wave-49 event: same 5/14 escape cohort as wave49c.
5. `studies/git21-blocked-seat-recovery-wave43-1214.md` (git21, 2026-12-14) — escape-by-land 3/14 including git21 (S-only band); zero-open 3/3 vs 0/11 there. Cited for this seat's repeat-escaper history and the band carry.
6. `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11) — owns the status-gauge vs decisive-note split. Reused for the two-gauge reading.
7. `tests/test_help_blocked_release_1210.py` (2026-12-11) — Finding 5: seat-free is not row-released. Reused as the mechanism proof.
8. `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14) — owns the escape-endpoint definitions (land/unblock/route) and censoring discipline.

## Evidence availability (measured 2026-12-15, this run unless dated otherwise)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board fields (`claimed_at`, per-row HELP `at`/ground/round, per-row hub LANDED instants, per-row filed instants beyond the train rows, exact probe instant) are hub-side, not exported to this clone | `burst/supervisor.py:102-106` drops the event `at` (re-read 2026-12-15); `.superleader/` gitignored/absent (measured 2026-12-15) |
| E2 | Wave-51 hub facts (tier B): window 2026-12-15T01:02:25-01:03:16Z, 23 landed + git11,28 routing-out (proofs PASS); claimed19/todo8/blocked15; doubles git1,2,3,10,21,24,27; zero-open 25 seats (list in DATA); scoped landed >=1937 (23 new since 2026-12-15T01:02:24Z) | brief of row t_261215011221c28558 (2026-12-15) |
| E3 | Blocked set (tier B): 15 HELP rows on 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 at the wave-51 probe — the identical seat list to the wave-45 (2026-12-14), wave-47, wave-49 and wave-50 (2026-12-15) probes | brief of row t_261215011221c28558 (2026-12-15); `studies/git21-blocked-seat-recovery-wave50-1214.md:51,61` (2026-12-15) |
| E4 | Wave-51 train (tier M): 25 contiguous commits 2026-12-15T00:58:43-01:00:15Z (92 s span), one per zero-open seat; the 8 blocked-seat carrier commits re-read directly this run (`4156c46` git9, `48f8ac5` git13, `5ec2126` git14, `8f2214c` git16, `d6922bf` git19, `69fdced` git34, `615dfcf` git40, `750f24c` git42; ends `f6dfc33` git11 / `a2009ec` git33) | `git log --all --format`, measured this run; pricing per `studies/git28-seat-claim-age-distribution-wave51b-1214.md:28,67` (2026-12-15) |
| E5 | My own row t_261215011221c28558 filed 2026-12-15T01:12:21Z (545 s after the hub window end) — a wave-51 refill filing for the emptied, HELP-blocked git19 seat, in flight at the probe, not a landing | row-id decode (first 12 digits as YYMMDDHHMMSS UTC, `tests/test_fill23_claim_to_land_1210.py:145-151`, 2026-12-10), measured this run (tier D) |
| E6 | Wave-50 reading (tier B/M via sibling): refill probe, route 2/14 (git21,24), land 0/14 evidenced, doubles 13 seats, claimed34/todo8/blocked15, scoped >=1914 | `studies/git21-blocked-seat-recovery-wave50-1214.md:50-56,106` (2026-12-15) |
| E7 | HELP-age bands and stamped median carried from wave-45 via wave49c/wave50: bands F/A/S/E/W; median stamped HELP age 53113 s at the wave-45 window start 2026-12-14T23:17:13Z (n=11 stamped rows) | `studies/git19-blocked-seat-recovery-wave49c-1214.md:52,71,77` (2026-12-15); `studies/git13-blocked-seat-recovery-wave45-1214.md:111-122` (2026-12-14) |

## Method

Row sets (all dates 2026-12-15 unless stated):

- **Blocked cohort B51** (n=15 rows / 14 seats at the wave-51 probe, tier B): git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (E3). These are the seats whose recovery is measured; every seat rate is stated on the 14 seats with the row-gauge figure (0/15 resolved) beside it.
- **Zero-open set Z51** (n=25 seats, tier B): git9,11,12,13,14,16,17,18,19,20,28,31,33,34,40,41,42,43,44,45,46,47,48,49,50 — 23 landed flips in the hub window plus git11,28 routing-out (E2). At wave-51 zero-open is again the post-land emptied set (as at wave-49), not wave-50's pre-refill emptied set.
- **Doubles set D51** (n=7 seats, tier B): git1,2,3,10,21,24,27 (E2).
- **Landing set L51**: the in-clone train n=25 (E4, tier M), seats exactly Z51; the brief's landed subset n=23 (train minus git11,28) is carried as the sensitivity. DECIDED: primary = train n=25 (per `studies/git28-seat-claim-age-distribution-wave51b-1214.md:29`, 2026-12-15); on the blocked cohort the two bases coincide, because neither excluded seat (git11, git28) is blocked — every B51 number below is identical on n=25 and n=23.
- **Escaped-by-land cohort E51** (n=8 seats): B51 ∩ Z51 = {git9,git13,git14,git16,git19,git34,git40,git42} — each landed a replacement row in the train/window while its blocked row stayed held at the probe (E2/E3/E4 joins, tier D, recomputed 2026-12-15; same join as `studies/git28-seat-claim-age-distribution-wave51b-1214.md:108`, 2026-12-15).
- **Stayed-blocked cohort SB51** (n=6 seats): git1,2,10,21,24,27 — in B51, not zero-open, no landing in the train (censored at the probe), not refuted. SB51 is exactly B51 ∩ D51.
- **Prior cohorts** (mechanism/series data, never pooled into B51's denominator): wave-43 (escape seats {git1,10,21}), wave-45 (escape seats {git13,14,16,24,40}), wave-47 (escape seat {git19}), wave-49 (escape seats {git1,13,14,16,19}), all on the identical blocked list; wave-50 (routed seats {git21,24}, no lands evidenced).

Time fields:

- `land_at` — hub window 2026-12-15T01:02:25-01:03:16Z (tier B, E2) for the 23 flips; train commits 2026-12-15T00:58:43-01:00:15Z (tier M, E4) for all 25 seats; commit→hub bracket [130, 273] s per `studies/git28-seat-claim-age-distribution-wave51b-1214.md:67` (2026-12-15). Per-row hub order inside the window is NIC; commit order is a proxy, never hub order.
- `probe_at` — the wave-51 probe is the hub window itself (tier B); no separate probe instant is claimed. The only dated bracket after it is window-end → my filing = 545 s (E5), labelled a refill lag, never the probe instant.
- `filed_at` — tier-D row-id decodes of the landed replacement rows (E4 legs, per `studies/git28-seat-claim-age-distribution-wave51b-1214.md:41-65`, 2026-12-15): the escapers' replacement rows were filed 2026-12-14T22:11:50Z (git9) to 2026-12-15T00:37:31Z (git19).
- `HELP_at` — hub-side; only carried bands/bounds are available (E1/E7). Derived legs (recomputed 2026-12-15): every B51 seat was already in the wave-32 blocked set (E7 chain via wave49c E6, 2026-12-15), so HELP→window-start lower bounds are ≥19259 s (5h20m59s; wave-32 latest probe bound 2026-12-14T19:41:26Z → window start 2026-12-15T01:02:25Z). Carried median stamped HELP age: 53113 s at the wave-45 window start 2026-12-14T23:17:13Z (E7), shifted by the recomputed 6312 s to the wave-51 window start = ≥59425 s (n=11 stamped rows, tier-D shift, labelled bound). Stock sweep 2026-12-14T08:52:39Z → window start = 58186 s (16h9m46s).
- Escaper landing legs (tier M/D via E4; filed instants are the *replacement* rows', never HELP instants): Basis B = commit − filed; Basis A = window-end probe − filed. Both are bounds on the replacement row's age, quoted from the same-probe pricing (`studies/git28-seat-claim-age-distribution-wave51b-1214.md:32,41-65`, 2026-12-15) and re-verified against the carrier commits this run.

Bands (by the brief's per-seat flags, then by carried HELP-age cohort — same shape as the wave-45/47/49/50 siblings so cohorts are comparable):

- Band Z (zero-open at probe): B51 ∩ Z51 = {git9,git13,git14,git16,git19,git34,git40,git42}, n=8 — exactly E51. (Zero-open at wave-51 is the post-land reading, as at wave-49; the association caveat in Limits applies.)
- Band D (doubled at probe): B51 ∩ D51 = {git1,git2,git10,git21,git24,git27}, n=6 = exactly SB51; B51 \ D51 = the same 8 seats as Band Z. At wave-51 the two flags again coincide on the blocked seats (zero-open == un-doubled), as at waves 45/47/49/50 — but the escaped predicate here is an independently observed landing train (tier M), unlike wave-50's allocation-built route predicate.
- Band F/A/S/E/W (HELP-age cohorts carried from wave-45, E7): F n=6 (git13,14,16,19,27,42), A n=3 (git2,10,24), S-only n=2 (git21,40), E n=2 (git1,9), W n=1 (git34, age NIC). The 15th blocked row (duplicate seat unscanned, E3) cannot be banded and is excluded from seat-level bands.

Censoring: a seat with no landing observed by the probe is censored at the probe (its escape-by-land time is > probe, or never), never counted as zero-duration and never as a point, per `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14). Post-probe legs (wave-29's 23.1% → 38.5% growth, `studies/git13-blocked-seat-recovery-wave29-1214.md`, 2026-12-14) are unscanned here, so every wave-51 rate is a probe-instant lower bound on the cohort's eventual escape-by-land count.

## Results

### Table 1 — outcome by seat at the wave-51 probe (n=14 blocked seats / 15 rows; tier B flags, tier M train)

| Seat | Band | Zero-open? | Doubled? | In train? | Outcome at probe |
|---|---|---|---|---|---|
| git9 | E | yes | no | yes (`4156c46`) | **escape-by-land** (replacement row landed in train); blocked row still held |
| git13 | F | yes | no | yes (`48f8ac5`) | **escape-by-land**; blocked row still held |
| git14 | F | yes | no | yes (`5ec2126`) | **escape-by-land**; blocked row still held |
| git16 | F | yes | no | yes (`8f2214c`) | **escape-by-land**; blocked row still held |
| git19 | F | yes | no | yes (`d6922bf`) | **escape-by-land**; blocked row still held (this study is that seat's wave-51 refill, E5 — self-reading labelled) |
| git34 | W | yes | no | yes (`69fdced`) | **escape-by-land**; blocked row still held |
| git40 | S-only | yes | no | yes (`615dfcf`) | **escape-by-land**; blocked row still held |
| git42 | F | yes | no | yes (`750f24c`) | **escape-by-land**; blocked row still held |
| git1 | E | no | yes | no | still blocked (censored) |
| git2 | A | no | yes | no | still blocked (censored) |
| git10 | A | no | yes | no | still blocked (censored) |
| git21 | S-only | no | yes | no | still blocked (censored; wave-50 routed pair, see F5) |
| git24 | A | no | yes | no | still blocked (censored; wave-50 routed pair, see F5) |
| git27 | F | no | yes | no | still blocked (censored) |

Outcome counts at the probe: E-land 8/14 seats = 57.1% evidenced (row gauge: 0/15 blocked rows resolved = 0%); censored for land 6/14. E-unblock (own-row READY flip) 0 observed. E-route at this probe: the cycle470 refill filings (this row is git19's, E5) are post-window filings for the emptied seats, printed as ROUTE-in-flight, never as land. Self-reading labelled: git19 is in E51 and this study is that seat's wave-51 refill (filed 01:12:21Z, E5) — the seat's inclusion rests on the brief's tier-B lists and the tier-M carrier commit, not on this file.

### Table 2 — probe-endpoint rate by flag and HELP-age band (land kept apart from route)

| Band / measure | n | Landed (evidenced) | Rate |
|---|---:|---:|---|
| Zero-open blocked (Band Z) | 8 | 8 | 8/8 = 100.0% |
| Not zero-open blocked | 6 | 0 | 0/6 = 0% (censored) |
| Un-doubled blocked | 8 | 8 | 8/8 = 100.0% |
| Doubled blocked | 6 | 0 | 0/6 = 0% (censored) |
| F (fresh round-4) | 6 | 5 (git13,14,16,19,42) | 5/6 = 83.3% |
| E (wave-entry) | 2 | 1 (git9) | 1/2 = 50.0% |
| A (aged) | 3 | 0 | 0/3 = 0% (censored) |
| S-only (stock-era) | 2 | 1 (git40) | 1/2 = 50.0% |
| W (git34, age NIC) | 1 | 1 | 1/1 = 100.0% |
| **Total B51** | **14 seats / 15 rows** | **8 seats** | **land 8/14 = 57.1% seats; 0/15 = 0% rows resolved** |
| Blocked share at probe | 15 of 42 | — | 15/(claimed19+todo8+blocked15) = 35.7% |
| Escape share of wave output | 8 of 25 train / 8 of 23 flips | — | 32.0% (train basis) / 34.8% (landed-flip basis) |

Band sizes n<=6 are printed for completeness; the only stable readings are the flag splits (8/8 vs 0/6 on land, twice) and the totals. The duplicate 15th blocked row's seat is unscanned (E3), so the seat rate (land 8/14) is the headline and any row-level landed rate is a bound, not a point.

### Table 3 — escaper landing legs (n=8; filed = replacement-row filing, tier D; commit tier M, E4)

| Seat | Band | Replacement filed (D) | Commit (M) | Basis B filed→commit (min) | Basis A filed→probe-end (min) |
|---|---|---|---|---:|---:|
| git9 | E | 2026-12-14T22:11:50Z | `4156c46` 2026-12-15T01:00:08Z | 168.30 | 171.43 |
| git13 | F | 2026-12-15T00:37:21Z | `48f8ac5` 2026-12-15T00:58:50Z | 21.48 | 25.92 |
| git14 | F | 2026-12-15T00:37:23Z | `5ec2126` 2026-12-15T00:58:53Z | 21.50 | 25.88 |
| git16 | F | 2026-12-15T00:37:26Z | `8f2214c` 2026-12-15T00:59:06Z | 21.67 | 25.83 |
| git19 | F | 2026-12-15T00:37:31Z | `d6922bf` 2026-12-15T00:58:58Z | 21.45 | 25.75 |
| git34 | W | 2026-12-15T00:27:27Z | `69fdced` 2026-12-15T01:00:10Z | 32.72 | 35.82 |
| git40 | S-only | 2026-12-14T23:27:18Z | `615dfcf` 2026-12-15T01:00:13Z | 92.92 | 95.97 |
| git42 | F | 2026-12-14T23:12:46Z | `750f24c` 2026-12-15T00:59:18Z | 106.53 | 110.50 |

Leg medians (n=8, recomputed 2026-12-15): Basis B median = (21.67+32.72)/2 = 27.195 min (mean 60.82 min, range 21.45-168.30); Basis A median = (25.92+35.82)/2 = 30.87 min (mean 64.64 min, range 25.75-171.43). Five of the eight escaper legs are the fresh cycle467 cluster (21.45-21.67 min Basis B, filed within 10 s of each other 2026-12-15T00:37:21-31Z) — the median is set inside that cluster's edge and git34's leg; the mean is carried by git9/git42/git40. These legs bound the *replacement rows'* ages, never the blocked rows' HELP ages (≥19259 s, Method). Legs per `studies/git28-seat-claim-age-distribution-wave51b-1214.md:41-65` (2026-12-15), carrier commits re-read this run (E4).

### Table 4 — escape endpoints across the series (probe-instant readings; denominators as published per wave, never pooled)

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

Cross-wave median escape-by-land rate = 7.7% (n=15 waves incl. wave-51's 57.1% and wave-50's censored 0%, median of the stated rates, recomputed 2026-12-15, tier D; unchanged). Wave-51's 57.1% is the series-high probe-instant reading (prior maximum 35.7% at waves 45/49; 57.1/7.7 = 7.4× the median) and is a censored probe reading on a landing wave — a lower bound on the cohort's eventual count, never pooled with wave-50's refill-wave route reading as if the same endpoint had been observed.

### Table 5 — wave-50 -> wave-51 deltas on the identical blocked list

| Measure | n | Value |
|---|---|---|
| Blocked stock | 15 rows / 14 seats -> 15 / 14 | identical seat lists (E3/E6) at a **fifth** consecutive probe (waves 45, 47, 49, 50, 51); 0 entries, 0 exits; core stock age at window start 58186 s (16h9m46s) from the 2026-12-14T08:52:39Z sweep |
| Probe counts | claimed34/todo8/blocked15 -> claimed19/todo8/blocked15 | total 57 -> 42 (−15); blocked unchanged at 15 (share 26.3% -> 35.7%); claimed swing −15 with todo flat is probe-shape churn (no per-row read claimed) |
| Doubles list | 13 seats -> 7 seats | dropped exactly the eight wave-51 escapers {git9,13,14,16,19,34,40,42}; added exactly {git21,24} (wave-50's routed pair); git3 stays doubled and unblocked both waves; doubled blocked seats 12 -> 6, un-doubled blocked seats 2 -> 8 |
| Zero-open list | 10 emptied seats (no git landing since BASE) -> 25 landed-train seats | at wave-50 zero-open was the pre-refill emptied set; at wave-51 zero-open is the post-land reading (23 flips + 2 routing-out) — same word, opposite side of the land event, as at waves 49/50 |
| Endpoint at probe | route 2/14, land 0 -> land 8/14 | wave-51 prints lands (tier-M train); wave-50 could only print routings in flight — comparing 14.3% (route) with 57.1% (land) as one series would mix endpoints |
| Scoped landed | >=1914 -> >=1937 | floor +23, equal to the brief's 23 landed flips (tier B, E2/E6); floor arithmetic only, not a count proof (see Limits) |
| Wave-50 routed pair | {git21,git24} routed in flight -> both blocked + doubled, not in train | no wave-51 land evidenced for either; whether their wave-50 refills landed between probes is NIC in this clone (see F5) |

### Deciding numbers (all recomputed 2026-12-15)

- **Seat land 8/14 = 57.1%; row resolution 0/15 = 0%.** The same probe that empties eight blocked seats by landing replacement rows still lists all 15 blocked rows. Counting the seat land as row resolution would overstate the rate by 57.1 points against 0/15 rows — the exact two-gauge split the tree already owns (`tests/test_help_blocked_release_1210.py`, 2026-12-11).
- **Both probe flags coincide with landing on B51 — 8/8 vs 0/6, twice** (zero-open and un-doubled; the two predicates are the same 8-seat set, and zero-open ∩ doubles = 0/25 on the full list). Unlike wave-50, where the route predicate was the allocation itself, here the landed predicate is an independently observed tier-M train (E4) whose seats are exactly the brief's zero-open list — the wave-49-strength reading, on a larger cohort. Association only: flags are probe-instant tier-B readings, the mechanism is hub-side (E1), and the 15th row's seat is NIC.
- **The stock did not move — fifth consecutive identical probe.** Identical 15-row/14-seat lists at waves 45, 47, 49, 50 and 51; 0 exits across all five probes; core held 58186 s (16h9m46s) from the 2026-12-14T08:52:39Z sweep to the window start. Ten distinct seats have escaped by land cumulatively across waves 45+47+49+51 (10/14 = 71.4%); zero rows have left. Landing moves work, never the block.
- **What changed between wave-50 (route 2/14, land 0) and wave-51 (land 8/14) is again the flags, not the blocked list.** The blocked list is byte-identical; the doubles list shrank 13 -> 7, dropping exactly the eight wave-51 escapers and adding exactly wave-50's routed pair {git21,24} — and those two are exactly the seats that do not land at wave-51. A leader reading only the blocked list sees no change across five probes; the flag delta is the only place the cohort turns over.
- **Wave-50's routed pair did not convert within one wave (the mandated follow-up read).** At wave-51 git21 (S-only) and git24 (A) read still blocked, now doubled, not zero-open, and absent from the train — land 0/2 for the pair wave-50 routed. Wave-50's prediction (b) (next cohort drawn from the *next* probe's zero-open un-doubled seats, not from {git21,git24}) holds exactly: the wave-51 escapers are that probe's 8 zero-open un-doubled blocked seats. Whether git21/git24's wave-50 refills landed between probes (the wave-50 train is not in this clone's evidence) is NIC — see Limits.
- **Age band does not gate landing; the A band is the standing exception.** F 5/6 = 83.3%, W 1/1, E 1/2, S-only 1/2, A 0/3 — the aged band has now printed 0 land at waves 49 and 51 (and only its wave-50 route, git24, which did not land here), while git34 (W, age NIC) and git9 (E, the oldest escaper leg Basis B 168.30 min) break any fresh-only reading. With n<=6 per band, no band rate ranks bands; the flag, not the band, is the landing predicate at this probe.
- **The escape cohort rotates with a repeat core, now 10/14 cumulative.** Wave-45 {git13,14,16,24,40}, wave-47 {git19}, wave-49 {git1,13,14,16,19}, wave-51 {git9,13,14,16,19,34,40,42}: {git13,14,16,19} have now escaped at both waves 49 and 51; {git9,34,42} are first-time land-escapers in the 45-51 window; {git1} escaped at 49 and is censored here; {git24} escaped at 45, routed at 50, censored here. Never landed (waves 45-51, land endpoint): git2, git10, git21, git27 (4/14). git19 has now escaped by land at waves 23, 32, 47, 49 and 51 (cited series, 2026-12-14/15). The refill predicate is the current probe's flags, never last wave's escapers.
- **No post-probe land leg beyond the train is measurable from this clone's hub side.** The train legs (Table 3) are tier-M commits ending 2026-12-15T01:00:15Z, inside the [130, 273] s commit→hub bracket (`studies/git28-seat-claim-age-distribution-wave51b-1214.md:67`, 2026-12-15); the 8/14 is therefore a train-evidenced probe reading, and any post-probe growth (wave-29 shape: +15.4 points over ~2 h, 2026-12-14) stays a follow-up re-read, not an assumption.

## Findings

F1. **Wave-51 prints the series-high landing reading, still censored.** 8/14 blocked seats escaped by land (57.1%, prior series maximum 35.7%; cross-wave median 7.7%, n=15 waves), with 0/15 rows resolved. The reading is train-evidenced (tier M carrier commits) but remains a probe-instant lower bound on the cohort's eventual count.

F2. **Land is the only escape endpoint observed at wave-51.** No own-row READY flip (unblock) is evidenced for any B51 seat; the cycle470 refills (E5 and siblings) are post-window ROUTE filings, printed separately. Pooling route with land repeats the endpoint error the wave-12/wave-15 siblings pin — and at wave-51 the refill filings would inflate the gauge by the routed seats if pooled.

F3. **Landing while blocked is the two-gauge reading, fifth probe running.** The probe names all eight escapees blocked after their replacement rows landed in the train; the note gauge holds 0/15 exits; the stock is identical across waves 45, 47, 49, 50 and 51. Seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11); flow conservation — the stock changes only on release events on the blocked rows themselves, which this clone cannot read (E1).

F4. **Both probe flags perfectly match the landing cohort — 8/8 zero-open, 8/8 un-doubled, 0/6 on each complement — at wave-49 strength.** Wave-50's match was definitional (allocation-built); wave-51's landed predicate is an independent tier-M train (`4156c46`…`a2009ec`, E4) matching the brief's zero-open list seat-for-seat. The wave-50→wave-51 outcome change (route 2/14 → land 8/14) still tracks the doubles delta exactly (dropped the eight escapers, added the routed pair) on a byte-identical blocked list (F5).

F5. **Routing does not convert to a printed land within one wave — wave-50's follow-up read.** git21 and git24, routed at wave-50, read blocked + doubled + not in train at wave-51 (land 0/2 for the pair). The refill predicate must key on the current probe's flags, not on last wave's routed seats — last wave's routed pair is this wave's doubled pair with no land. Their between-probe landings, if any, are NIC here (Limits).

F6. **"Zero-open" is the post-land reading again at wave-51.** Zero-open == landed-train seats exactly (25/25, E2/E4; 23/23 on the landed-flip basis), as at wave-49 — after wave-50's pre-land (emptied-seat) usage. A leader quoting "zero-open blocked seats escaped 8/8" (wave-51) beside wave-50's "2/2 routed" mixes a post-land observation with a pre-land routing rule.

F7. **Wave-51 throughput is one-third recovery work, and the measurement ceiling is the hub window.** 8/25 train lands are HELP-escape lands (32.0%; 8/23 = 34.8% on the landed-flip basis). Per-row hub order inside the 51 s tier-B window is NIC (commit order is a proxy, E4); post-probe growth and the wave-50 pair's between-probe legs are unscanned. Any follow-up read needs hub stamps or a named later probe, re-read at that instant.

## Ranked recipe: HELP-blocked seat recovery on a landing wave (scored; winner named)

Weights (same as the wave-6/12/15/16/22/24/29/43/45/47/49/50 siblings on this slug): seat utilisation 0.35, gauge correctness 0.25, measurability 0.20, cost/safety 0.20. Scores 1-5.

| Rank | Rule | Util. | Gauge | Meas. | Cost | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Treat HELP-blocked as seat-free: refill it whenever a claimable row exists, zero-open un-doubled blocked seats first (the current probe's flags, not last wave's escapees or last wave's routed pair); count an escape only when the replacement row LANDS, re-read at the follow-up probe rather than the route instant; print routing as ROUTE, never as RESOLVED; keep the blocked row held on its own notes (two gauges side by side).** Deciding numbers: wave-51 lands 8/14 = 57.1% with 0/15 rows resolved (series land median 7.7%, n=15 waves; prior max 35.7%); landed cohort exactly the zero-open un-doubled blocked seats (8/8 vs 0/6, independent tier-M train this wave); wave-50→wave-51 rotation exact in the doubles delta (all eight escapers dropped from doubles, both wave-50 routed seats added — and neither routed seat lands at wave-51) on a blocked list identical across five probes (0 exits, core 58186 s); escaper legs priced in-clone (Basis B median 27.195 min, n=8); post-probe growth NIC here (wave-29 grew 23.1% → 38.5%), so the follow-up re-read is mandatory, not optional. | 5 | 5 | 4 | 4 | **4.60** |
| 2 | **Measure-only: per blocked seat print HELP origin band, probe `at`, replacement-row filed/land `at`, zero-open and double flags, and blocked status at each instant (probe, follow-up); file nothing extra.** Correct clocks and endpoint labels, but by itself it leaves the seat idle. Adopted as rule 1's instrumentation, never instead of it. | 3 | 5 | 5 | 3 | **3.90** |
| 3 (REJECTED) | **Count the seat's route filing or replacement land as the blocked row's resolution (or as an escape-by-row).** Deciding numbers against: would report 8/14 = 57.1% resolved against 0/15 rows landed — a 57.1-point overstatement; the probe still lists all 15 blocked rows after the window; wave-50's 2/14 route-as-resolution would overstate by 14.3 points against 0/14 landed. | 5 | 1 | 4 | 2 | **3.20** |
| 4 (REJECTED) | **Wait for the HELP answer before giving the seat other work.** Deciding numbers against: contradicts H01 (`burst/KIT_PREAMBLE.txt:19`); all eight wave-51 escapes landed replacement rows while blocked, HELP ages ≥19259 s (5h20m59s), none waited for an answer event; the 6 censored seats stayed censored at the probe. | 1 | 3 | 2 | 5 | **2.50** |
| 5 (REJECTED) | **Auto-release or reassign the blocked row when its seat is routed a refill or lands a replacement.** Deciding numbers against: seat-free ≠ row-released (2026-12-11); flow conservation — the stock was identical (15 rows/14 seats) across waves 45, 47, 49, 50 and 51 while dozens of rows landed or routed; the gate never reads a HELP block (`superleader/ready_note.py:84-104` recognises READY/LANDED/SEEN/FIX, no HELP kind), so a route or land cannot clear it. | 4 | 1 | 2 | 2 | **2.45** |

Arithmetic (weights 0.35/0.25/0.20/0.20): rule 1 = 1.75+1.25+0.80+0.80 = 4.60. Rule 2 = 1.05+1.25+1.00+0.60 = 3.90. Rule 3 = 1.75+0.25+0.80+0.40 = 3.20. Rule 4 = 0.35+0.75+0.40+1.00 = 2.50. Rule 5 = 1.40+0.25+0.40+0.40 = 2.45.

Winner: rule 1 — the only option that both uses the seat (utilisation 5: the eight zero-open un-doubled blocked seats are exactly the ones that landed, and the refill predicate must be re-read each probe because the doubles list rotated again between waves 50 and 51, with wave-50's routed pair reading doubled and unlanded here) and keeps the gauges separate (gauge 5: the land prints as LAND, the blocked row stays held until its own release event). Its measurability returns to 4 this wave (wave-50's rule 1 scored 3; wave-49's scored 4) because wave-51 evidences the land legs in-clone (tier-M carrier commits, Table 3): without the follow-up re-read, wave-51's 57.1% would still be misread as final — wave-29 proved the same cohort shape grows for ~2 h once replacement rows land. Rule 2's clocks are adopted as rule 1's instrumentation.

Measurable check for the winner (follow-up probe): for every HELP-blocked seat print HELP `at` (or band label), probe `at`, replacement-row filed `at` and land `at` (or worktree-created proxy, labelled), zero-open flag, double flag, and the blocked row's status at each instant; re-read the escape count at the follow-up probe, not at the route filing. Rule 1 predicts: (a) the land-escape count is non-decreasing between the wave-51 probe and the follow-up once the remaining seats' refills land (wave-29 shape); (b) the next wave's landed cohort is again drawn from that probe's zero-open un-doubled blocked seats, not necessarily from {git9,13,14,16,19,34,40,42} and not from wave-51's censored six unless their flags change; (c) the blocked-row stock changes only on release events on the blocked rows themselves. Falsifiers: (a) a blocked seat leaves the list with no release event on its own row — a phantom resolution (kit S01), not a rule win; (b) a doubled blocked seat lands a replacement while a zero-open un-doubled blocked seat with filed replacement work stays censored at two consecutive probes — rule 1's refill predicate is wrong for that seat, investigate as a dead seat (kit S06); (c) at the follow-up probe the cumulative distinct land-escaper count falls — impossible under monotonic censoring, so the probe reading or the flag semantics changed and must be re-stated.

## Limits / unscanned scope (stated honestly)

- Board fields (`claimed_at`, per-row HELP `at`/ground/round, per-row hub LANDED instants, refill filing stamps beyond my own row, the exact probe instant, and every blocked-row status after the probe) are hub-side and unscanned (E1): "landed" rests on the brief's hub window (tier B) joined to the in-clone train carrier commits (tier M, E4) plus set arithmetic, not on a board stamp read in this clone.
- Hub order inside the 51 s window 2026-12-15T01:02:25-01:03:16Z is unassigned (E2); the [130, 273] s commit→hub bracket is cohort-level (`studies/git28-seat-claim-age-distribution-wave51b-1214.md:67`, 2026-12-15). Commit order is a proxy, never quoted as hub order. The brief's landed-23 subset vs the in-clone train-25 discrepancy (git11, git28 routing-out per brief, train commits in-clone) does not touch any B51 number — neither excluded seat is blocked — but the hub classification mechanism itself is unscanned here.
- The wave-50 routed pair's between-probe legs are NIC: whether git21/git24's wave-50 refills landed between the wave-50 probe (2026-12-15, sibling reading) and the wave-51 window is not evidenced by any commit or stamp read in this clone (the wave-50 train is cited from a sibling branch file, `studies/git28-seat-claim-age-distribution-wave51b-1214.md:156`, 2026-12-15, not re-measured here). F5 claims only the wave-51 probe reading (blocked, doubled, not in train), never their between-probe history.
- 15 rows on 14 seats forces exactly one doubly-blocked seat by arithmetic, but no in-clone source names it (same bound as waves 43/45/47/49/50); if the brief's doubles list is exhaustive for two-row seats, the candidates are bounded to the 6 blocked ∩ doubled seats. Escape rates are therefore stated per seat; the row-gauge figure claimed is 0/15 resolved.
- "Doubles" semantics are unscanned (brief-tier word, undefined in-clone, 2026-12-14 precedent in Prior work): whether a doubled seat's second row is todo, claimed, landed or blocked is not read here; only set bounds on the flag are claimed. The perfect flag coincidence (F4) is post-land probe evidence (zero-open == landed list exactly this wave), so neither flag is credited causally; the mechanism (refill loop eligibility) is hub-side (E1).
- Cross-wave comparison (waves 6-50) is cited from sibling studies with their own denominators and probe shapes, not re-measured here; rates are never pooled across waves, landing-wave and refill-wave endpoints are never pooled (Tables 4/5), and wave-32's blocked set (includes git41) differs from B51's 14 seats. Only the median over the cited land rates is recomputed (tier D, 2026-12-15). The scoped-floor delta +23 (E2/E6) is tier-B floor arithmetic at two probe instants, not proof of exactly 23 intervening lands; no finding rests on it beyond "consistent with the brief's flip count".
- The 6 censored seats may escape by unblock, route or land after the probe; neither endpoint is evidenced here. Their status is "not landed at this probe", not "not escaped". The 8 landed seats' blocked rows may still be released later by their own events; their status is "landed a replacement, blocked row held", not "resolved".
- Sibling fill25 studies on this same wave-51 probe (git9,13,16,40 blocked-seat; git14,34,42 help-escape; allocation in this row's brief, 2026-12-15) are absent from this checkout at write time; nothing of theirs is duplicated or anticipated, and if their landed files read the same tier-B sets differently, the discrepancy belongs to the follow-up probe, not to silent edit of either file. The same-probe claim-age facet is owned by `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (2026-12-15) and cited, not duplicated: only the blocked-cohort subset of its legs is re-tabulated here (Table 3).
- Only the seats named in the brief are in scope; other seats' blocked→escape legs and non-study (engine/bot) rows are unscanned; the routing-out cadence that emptied git11/git28 without hub flips is engine/supervisor-side.
- This study is "study only" per the brief: it changes no other file, edits no blocked row, and owns no engine/bot behaviour. Its own seat's recovery (git19 in E51, this row as its wave-51 refill) is reported as a labelled tier-B/M/D reading (E4/E5, Table 1 note), never scored as proof of the rule.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row t_261215011221c28558 (fill25 cycle470, allocation git19 blocked-seat-recovery-wave51d): hub window 2026-12-15T01:02:25-01:03:16Z with 23 landed + git11,28 routing-out (proofs PASS); claimed19/todo8/blocked15; doubles git1,2,3,10,21,24,27; zero-open 25 seats (git9,11,12,13,14,16,17,18,19,20,28,31,33,34,40,41,42,43,44,45,46,47,48,49,50); blocked15/14 HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1937 (23 new since 2026-12-15T01:02:24Z) | 2026-12-15 | tool (row brief) | Probe readings, blocked set, both flags, scoped base |
| S2 | `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (git28, 2026-12-15): train 25 commits 2026-12-15T00:58:43-01:00:15Z, per-seat legs `:41-65`, joins `:108,110`, bracket [130, 273] s `:67`, landed-23 sensitivity `:29` | 2026-12-15 | tool | Train pricing, escaper legs, probe-mix joins |
| S3 | `git log --all --format` measured this run: escaper carriers `4156c46` (git9, 2026-12-15T01:00:08Z), `48f8ac5` (git13, 00:58:50Z), `5ec2126` (git14, 00:58:53Z), `8f2214c` (git16, 00:59:06Z), `d6922bf` (git19, 00:58:58Z), `69fdced` (git34, 01:00:10Z), `615dfcf` (git40, 01:00:13Z), `750f24c` (git42, 00:59:18Z); ends `f6dfc33`/`a2009ec`/`58b0371` | 2026-12-15 | tool (git measurement) | Tier-M carrier proof, commit instants |
| S4 | Row-id decodes (tier D) this run: escaper replacement filings 2026-12-14T22:11:50Z (git9) … 2026-12-15T00:37:31Z (git19, `t_261215003731adebea`); own row t_261215011221c28558 filed 2026-12-15T01:12:21Z (545 s after window end); method `tests/test_fill23_claim_to_land_1210.py:145-151` (2026-12-10) | 2026-12-15 | tool (row-id decode) | Filed instants, legs, refill lag |
| S5 | `studies/git21-blocked-seat-recovery-wave50-1214.md` (git21, 2026-12-15): route 2/14 (git21,24), land 0/14 evidenced, doubles 13, claimed34/todo8/blocked15, scoped >=1914, cross-wave median 7.7% | 2026-12-15 | tool | Preceding cohort, rotation baseline, follow-up predictions |
| S6 | `studies/git19-blocked-seat-recovery-wave49c-1214.md` (git19, 2026-12-15) and `studies/git13-blocked-seat-recovery-wave49-1214.md` (git13, 2026-12-15): escape-by-land 5/14 (git1,13,14,16,19), identical blocked15/14, HELP-age bands F/A/S/E/W, median stamped age 53113 s (n=11) shifted +4443 s to wave-49 | 2026-12-15 | tool | Template, band carry, median-age shift, git19 escape history |
| S7 | `studies/git21-blocked-seat-recovery-wave43-1214.md` (git21, 2026-12-14): escape-by-land 3/14 incl. git21 (S-only), zero-open 3/3 vs 0/11 | 2026-12-14 | tool | This seat's prior round, repeat-escaper history |
| S8 | `studies/git13-blocked-seat-recovery-wave45-1214.md` (git13, 2026-12-14): escape-by-land 5/14 (git13,14,16,24,40), 5/5 vs 0/9 both flags, 0/15 resolved, stock sweep 2026-12-14T08:52:39Z, median stamped age 53113 s | 2026-12-14 | tool | Prior round, stock-age and median-age baselines |
| S9 | `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14): escape endpoints land/unblock/route; censoring discipline | 2026-12-14 | tool | Endpoint definitions, censoring |
| S10 | `tests/test_help_blocked_release_1210.py` (2026-12-11) and `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11): seat-free ≠ row-released; status gauge vs decisive-note gauge | 2026-12-11 | tool | Two-gauge split, flow conservation |
| S11 | `tests/test_fill23_claim_to_land_1210.py:145-151` (2026-12-10): row-id filing decode method (first 12 digits as YYMMDDHHMMSS UTC) | 2026-12-10 | tool | Filing-stamp decodes |
| S12 | `burst/supervisor.py:102-106` (re-read 2026-12-15): `notes_of` drops the event `at`; `superleader/ready_note.py:84-104` (read 2026-12-15): `_kind_of` recognises READY/LANDED/SEEN/FIX — no HELP kind, the gate never reads a HELP block | 2026-12-15 | tool | NIC proof, gate mechanics |
| S13 | `burst/KIT_PREAMBLE.txt:19` (H01, read 2026-12-15) and `docs/MASTER_GOAL.md:3-5` (goal quote, read 2026-12-15); `tools/study_freshness_check.py` dating rules (60-day tool / 2-year method windows, read 2026-12-15) | 2026-12-15 | tool | The rule this study times; the board's own goal; freshness classes |

Dated tally: S1-S13 = 13 dated sources, 2026-12-10 to 2026-12-15, all inside the 60-day tool threshold at reference date 2026-12-15.

Foundational methods (not counted in the dated tally; proven math, any age): flow conservation (a stock changes only by entries minus exits); set arithmetic (blocked ∩ zero-open/doubles sets); median of a stated n; elapsed-time arithmetic against stated bounds; 8/14 = 57.1%, 8/25 = 32.0%, 8/23 = 34.8%, 0/15 = 0%, 15/42 = 35.7%, 15/57 = 26.3%, 5/6 = 83.3%, 1/2 = 50.0%, 10/14 = 71.4%, 7/14 = 50.0% (waves 45-49 cumulative), intervals 545 / 1842 / 6312 / 8085 / 19259 / 58186 s, age lower bounds 5h20m59s and 16h9m46s, carried median-age shift 53113 + 6312 = 59425 s, escaper-leg medians (21.67+32.72)/2 = 27.195 min (Basis B) and (25.92+35.82)/2 = 30.87 min (Basis A).

## CHECK (this run, 2026-12-15)

`test -f studies/git19-blocked-seat-recovery-wave51d-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-blocked-seat-recovery-wave51d-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git19-blocked-seat-recovery-wave51d-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this study file added by this row. The pre-existing harness `opencode.json` modification (present on entry, 2026-12-15, measured before my first edit) is not row work, is reported here, is restored before commit, never staged, and is left for the supervisor — same precedent as the wave-49/50 siblings.

## FILES

studies/git19-blocked-seat-recovery-wave51d-1214.md (new, this file only)

Branch: this row's burst branch (row t_261215011221c28558).
