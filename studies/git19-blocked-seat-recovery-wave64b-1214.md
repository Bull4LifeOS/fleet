# SL-GOAL study: git19 blocked-seat recovery wave-64b — second-cohort re-price and wave-63 prediction scoring (fill25 cycle490)

Slug: `git19-blocked-seat-recovery-wave64b-1214` · Seat: git19 · Row: t_2612150439523ec1ec (SL-GOAL fill25, cycle490)

Study date: 2026-12-15. Censor clocks: wave-64 landing window 2026-12-15T04:32:45Z–04:33:46Z (tier B, brief; 25 rows landed git, proofs PASS); scoped landed >=2089 (tier B, brief; 25 new since 2026-12-15T04:27:46Z, 299 s before the window start, tier D); my row filed 2026-12-15T04:39:52Z (tier D, row-id decode; 366 s after the window end); branch HEAD `f513fbc` committer 2026-12-15T00:08:57-05:00 = 2026-12-15T05:08:57Z (tier M, measured this run). "Wave64b" here is the **second parallel seat in the same fill25-cycle490 wave-64 event** (git9 wave64 first cohort, this file second, per the wave-60/60b/60c and wave-62/62b precedent, 2026-12-15), not a later wave.

FILES: studies/git19-blocked-seat-recovery-wave64b-1214.md (new, only changed file)

## STUDY note (FIRST-GO, written before the first body line of this file)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this checkout (measured 2026-12-15: `tools/` holds `study_freshness_check.py` but no `test_study_door.py`), so per the in-tree precedent (`studies/git19-blocked-seat-recovery-wave63-1214.md:11`, 2026-12-15; `studies/git9-blocked-seat-recovery-wave64-1214.md` STUDY note, 2026-12-15) the note ships inside the deliverable and no door pass is claimed. DECIDED: no separate gates file — the brief allows only this one new study file, so the gates live in DONE-10/10 below and the CHECK section; an extra file would itself fail DONE WHEN 3. DECIDED: wave-61 and wave-63 land rates stay NIC in the median (no landed set supplied for either, 2026-12-15) and are excluded, never entered as 0/14.

- **ASKS**: one dated-source study answering the git19 fill25-cycle490 allocation: blocked-seat recovery outcomes wave-64 second cohort (HELP escape; study only) — for the 14 HELP-blocked seats (15 blocked rows) at the wave-64 probe, re-price escape-by-land independently of the first cohort, score the wave-63 follow-up predictions (a/b/c) seat-level now that a landed list exists, quantify cohort turnover vs waves 60/62/51, and name the ranked rule with deciding numbers. Deliverable: this one new study file; no code, no engine/bot edits, no other study touched, no edit to any blocked row.
- **BEST**: reuse-after-audit, gap only. The mechanism is owned: H01 (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-15) frees a blocked seat; two-gauge split by `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11); seat-free is not row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11); escape endpoints by `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14). First cohort owned by `studies/git9-blocked-seat-recovery-wave64-1214.md` (git9, 2026-12-15, commit `12c69b8` on a sibling branch, read this run): seat-level read land 8/14, Z64 == L64, un-doubled 7/7 vs doubled 1/7 (git10), median 17.7% (n=22), predictions tested in prose. This seat's predecessor is `studies/git19-blocked-seat-recovery-wave63-1214.md` (2026-12-15: land NIC, doubles 13, B∩Z = {git19} = this seat, predictions at :208) — the predictions scored here. Gap owned here (none of it in the first-cohort file as numbers): (i) carry-forward precision/recall of the wave-63 singleton {git19} against the wave-64 landed cohort (precision 1/1, recall 1/8); (ii) cohort-turnover Jaccards vs waves 51/60/62 on the identical blocked stock; (iii) the git19 three-probe self-leg (wave-63 sole un-doubled singleton → wave-64 land → this row's ROUTE filing 366 s after the window), labelled self-reading; (iv) median NIC-counterfactual priced from this seat's own recompute. Third/fourth cohorts (git21 wave64c `612b6e5`, git40 wave64d `d937736`, 2026-12-15, sibling branches) own their own files and are cited, not duplicated.
- **DATA**: Tier B = this row's brief (2026-12-15: 25 rows landed git at 2026-12-15T04:32:45Z–04:33:46Z on git1,4,7,8,9,10,19,21,22,25,28,29,31,32,33,34,35,36,37,38,39,40,42,43,48, proofs PASS; probe git claimed25 todo0 blocked15; doubles git2,10,13,14,16,24,27; zero-open git1,4,7,8,9,10,19,21,22,25,28,29,31,32,33,34,35,36,37,38,39,40,42,43,48; blocked15 rows / 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals — cite, do not edit; scoped landed >=2089, 25 new since 2026-12-15T04:27:46Z). Tier M = in-clone commits/files measured 2026-12-15 (`git log --all --grep=wave64` shows sibling cycle490 commits incl. git9 `12c69b8` 2026-12-15T04:59:41Z; no `*wave64*` file in this worktree's `studies/` before this one; 0 commits with committer clock inside 2026-12-15T04:32:45Z–04:33:46Z in `--all`; HEAD `f513fbc` committer 2026-12-15T05:08:57Z). Tier D = set intersections and `datetime`/`statistics` arithmetic recomputed 2026-12-15. Hub `claimed_at`, per-row HELP `at`/ground/round, per-row LANDED seconds within the window, row identity of the 25 lands, refill filing stamps beyond my own row, any wave-61/63 landed set, and the probe instant are not in this clone (`burst/supervisor.py:102-106` drops the event `at`; `.superleader/` board DB gitignored/absent) — labelled unscanned (NIC), never interpolated.
- **PLAN**: (1) stand-down (slug free, verified 2026-12-15: no `*wave64*` file in this worktree); (2) freeze wave-64 sets from the brief (tier B), audit the git clock (tier M); (3) independent re-price: blocked ∩ landed, ∩ zero-open, ∩ doubles, subset sensitivity (landed-25 vs zero-open-25); (4) score wave-63 predictions (a)(b)(c) with carry-forward precision/recall; (5) band rates by flag and HELP-age cohort aged to my filing; (6) turnover vs waves 51/60/62, cumulative distinct escapers + git27 check, median n=22 recompute with NIC counterfactual; (7) ranked recipe with deciding numbers and named winner; (8) limits/unscanned scope; (9) checker sub-agent runs the brief CHECK + freshness + full suite.
- **DONE-10/10**: file exists and is non-empty; question, method (row sets + time fields + bands), results table (n + medians/rates), ranked recipe with deciding numbers and a named winner, limits/unscanned scope all present; >=5 dated citations; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py` exits 0; `git status` shows only this file added by this row (pre-existing harness `opencode.json` modification excepted, never staged — see CHECK); full suite green.

Stand-down: `studies/git19-blocked-seat-recovery-wave64b-1214.md` did not exist before this round (verified 2026-12-15; no `*wave64*` file in this worktree). No earlier study owns this slug.

## The board's own goal (quoted, not rewritten by this file)

> "**Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure." — `docs/MASTER_GOAL.md:3-5`, read 2026-12-15 (via `studies/git19-blocked-seat-recovery-wave63-1214.md:23`, 2026-12-15).

This study serves that goal through the leader's blocked-seat rule: a seat whose row is HELP-blocked must not idle (H01), and a leader must never read a seat's refill landing as the blocked row's resolution.

## Question

At the wave-64 probe (tier B, 2026-12-15), 15 rows sit HELP-blocked on 14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42 — the identical list read at waves 45, 47, 49, 50, 51, 53, 55, 56, 57, 60, 61, 62 and 63), claimed25/todo0/blocked15, and 25 seats landed git in 2026-12-15T04:32:45Z–04:33:46Z (proofs PASS), the same 25 seats reading zero-open, with scoped landed >=2089. **Second-cohort question: independently re-priced from the brief's lists, does the wave-64 landed cohort still read 8/14 with 0/15 rows resolved — and, scored seat-level, did the three wave-63 predictions (a) seat-land non-decreasing vs wave-60's 7/14 once a landed list is supplied, (b) next cohort follows the then-current zero-open un-doubled set, (c) blocked stock changes only on release events, actually hold — including under the falsifier of carrying wave-63's singleton set {git19} forward unrevised?**

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask (`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked row does not count as open and the seat reads zero-open while still holding the blocked row (two-gauge split, `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). An escape is defined three ways, kept separate (`studies/git24-help-escape-resolution-rate-wave6-1214.md`, 2026-12-14): **land** (LANDED event on a replacement row while the blocked row stays held), **unblock** (READY flip on the blocked row itself), **route** (seat refilled with a replacement row while the blocked row still stands). "Doubles" is the brief's word and is undefined in-clone (precedent `studies/git13-blocked-seat-recovery-wave45-1214.md:31`, 2026-12-14); only set arithmetic on the flag is claimed here.

One-line answer: **the independent re-price agrees with the first cohort — land 8/14 = 57.1% {git1,9,10,19,21,34,40,42} (tying wave-51's series high), land-or-route 8/14 (zero-open adds no blocked seat: Z64 == L64), 0/15 blocked rows resolved; wave-63 prediction (a) holds only as written (8/14 ≥ wave-60's 7/14 at the first probe supplying a landed list after wave-63) and is falsified as a probe-to-probe monotone by the intervening wave-62 dip to 6/14; (b) holds in direction only under per-probe re-derivation — the wave-64 current un-doubled set lands 7/7 plus doubled git10 — while the carried-forward wave-63 singleton {git19} scores precision 1/1 = 100% but recall 1/8 = 12.5%, missing 7 of 8 landers; (c) holds (identical 15 rows / 14 seats, fourteenth named read in the wave-45+ chain on the first cohort's basis); cumulative distinct escapers stay 13/14 with git27 the sole never-landed seat (not in the wave-64 landed list), and the cross-wave median moves to 17.7% (n=22) with waves 61/63 excluded as NIC. DECIDED: treat a HELP-blocked seat as seat-free, refill zero-open un-doubled blocked seats first with both flags re-derived at each probe — never carry a prior probe's set forward (recall 1/8) — never zero doubled seats off (git10 landed doubled at waves 60, 62 and 64), count an escape only when the replacement row LANDS re-read at the follow-up probe, print ROUTE/SEAT-LAND never RESOLVED — ranked rule 1 below.**

## Prior work read (named, read 2026-12-15 before writing)

1. `studies/git9-blocked-seat-recovery-wave64-1214.md` (git9, 2026-12-15, commit `12c69b8`, read this run) — first cohort on this same wave-64 event: land 8/14 {git1,9,10,19,21,34,40,42}, 0/15 rows, Z64 == L64 byte-identical, un-doubled 7/7 vs doubled 1/7 (git10, third running), doubles 13 → 7 dropping exactly the six seats that land, median 17.7% (n=22), cumulative 13/14, git27 sole never. Owns the seat-level read; this file re-prices it independently and adds prediction scoring/turnover/self-leg only.
2. `studies/git19-blocked-seat-recovery-wave63-1214.md` (git19, 2026-12-15, read in full this run) — this seat's predecessor: land NIC, 0/15 rows, doubles 13 (superset of wave-60's 8), B∩Z = {git19}, median carried 14.8% (n=20), three predictions at :208 scored here.
3. `studies/git13-blocked-seat-recovery-wave62-1214.md` (git13, 2026-12-15, via first-cohort file) — land 6/14 {git2,10,13,14,16,19}, Z62 ⊂ L62 strict (git19 landed-not-zero-open), un-doubled 4/4 vs doubled 2/10, median 15.4% (n=21).
4. `studies/git19-blocked-seat-recovery-wave60c-1214.md` (git19, 2026-12-15) — land 7/14 {git2,10,13,14,16,19,42}, Z60 == L60, un-doubled 6/6 vs doubled 1/8 (git10), cumulative distinct escapers 13/14 (git27 sole never) at :164 (via wave-63 file :37, 2026-12-15).
5. `studies/git19-blocked-seat-recovery-wave51d-1214.md` (git19, 2026-12-15) — escape-by-land 8/14 = 57.1% series high {git9,13,14,16,19,34,40,42} (via wave-63 file :40, 2026-12-15); wave-64 ties it.
6. `studies/git16-blocked-seat-recovery-wave62b-1214.md` (git16, 2026-12-15, via reader this run) — second-cohort precedent: subset sensitivity as the second seat's gap (landed-list vs zero-open-list pricing), never pooled with the first cohort.
7. `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11) and `tests/test_help_blocked_release_1210.py` (2026-12-11) — two-gauge split; seat-free ≠ row-released. `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14) — endpoint definitions and censoring.

## Evidence availability (measured 2026-12-15, this run unless dated otherwise)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board fields (`claimed_at`, per-row HELP `at`/ground/round, per-row LANDED seconds, row identity of the 25 lands, refill filing stamps beyond my own row, any wave-61/63 landed set, probe instant) are hub-side, not exported to this clone | `burst/supervisor.py:102-106` drops the event `at`; `.superleader/` gitignored/absent (measured 2026-12-15) |
| E2 | Wave-64 hub facts (tier B): 25 rows landed git 2026-12-15T04:32:45Z–04:33:46Z on git1,4,7,8,9,10,19,21,22,25,28,29,31,32,33,34,35,36,37,38,39,40,42,43,48 (proofs PASS); probe git claimed25 todo0 blocked15; doubles git2,10,13,14,16,24,27; zero-open = the same 25 seats; scoped landed >=2089 (25 new since 2026-12-15T04:27:46Z) | brief of row t_2612150439523ec1ec (2026-12-15) |
| E3 | Blocked set (tier B): 15 HELP rows on 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 at the wave-64 probe — identical to waves 45–63 named reads | brief of row t_2612150439523ec1ec (2026-12-15); `studies/git19-blocked-seat-recovery-wave63-1214.md:52` (2026-12-15) |
| E4 | Git clock (tier M): sibling cycle490 wave64 commits exist in `--all` (git9 first cohort `12c69b8` committer 2026-12-15T04:59:41Z; git21c `612b6e5`, git40d `d937736`, 2026-12-15) on other branches; no `*wave64*` file in this worktree before this one; 0 commits in `--all` carry a committer clock inside the 04:32:45–04:33:46Z land window; HEAD `f513fbc` committer 2026-12-15T05:08:57Z | `git log --all --format`, measured this run (2026-12-15) |
| E5 | My own row t_2612150439523ec1ec filed 2026-12-15T04:39:52Z (427 s after the window start, 366 s after its end) — a wave-64 refill filing for the emptied git19 seat, filed after that seat's land, in flight at filing | row-id decode (first 12 digits as YYMMDDHHMMSS UTC, `tests/test_fill23_claim_to_land_1210.py:147`, 2026-12-10), measured this run (tier D) |
| E6 | Wave-63 reading (tier B via sibling): land NIC, 0/15 rows, doubles 13, B∩Z = {git19} (sole un-doubled blocked seat), probe claimed18/todo26/blocked15, scoped >=2064, predictions at :208 | `studies/git19-blocked-seat-recovery-wave63-1214.md:33,51,66,208` (2026-12-15) |
| E7 | Wave-62 reading (tier B via sibling): land 6/14 {git2,10,13,14,16,19}, Z62 ⊂ L62 strict (git19 the differing blocked seat), un-doubled 4/4 vs doubled 2/10, median 15.4% (n=21), 0/15 rows | first-cohort file Prior work 2 / E7 (2026-12-15) |
| E8 | Wave-64 first-cohort reading (tier B via sibling): land 8/14, Z64 == L64, un-doubled 7/7 vs doubled 1/7, median 17.7% (n=22), cumulative 13/14, git27 sole never | `studies/git9-blocked-seat-recovery-wave64-1214.md` (2026-12-15, commit `12c69b8`) |

## Method

Row sets (all dates 2026-12-15 unless stated; tier B lists from E2/E3, joins tier D recomputed this run):

- **Blocked cohort B64** (n=15 rows / 14 seats): git1,2,9,10,13,14,16,19,21,24,27,34,40,42. Seat rates on the 14, row gauge (0/15) beside.
- **Landing set L64** (n=25 seats): git1,4,7,8,9,10,19,21,22,25,28,29,31,32,33,34,35,36,37,38,39,40,42,43,48 (window 2026-12-15T04:32:45Z–04:33:46Z). **Zero-open set Z64** (n=25): the identical list — Z64 == L64 byte-identical (tier D). Subset sensitivity (the second-cohort pricing test, cf. wave-62b): pricing land off L64 gives 8/14, off Z64 gives 8/14; landed-not-zero-open and zero-open-not-landed cells are both empty on all 25 seats this wave.
- **Doubles set D64** (n=7): git2,10,13,14,16,24,27 — D64 ⊂ B64 (every doubled seat blocked). Vs wave-63's D63 (n=13, E6): D64 = D63 \ {git1,9,21,34,40,42}, a strict subset; the six dropped seats all land.
- **Escaped-by-land E64** (n=8): B64 ∩ L64 = {git1,9,10,19,21,34,40,42}. **Stayed-blocked SB64** (n=6, censored for land): {git2,13,14,16,24,27}, all doubled.
- **Prior cohorts** (never pooled): wave-51 {git9,13,14,16,19,34,40,42}, wave-60 {git2,10,13,14,16,19,42}, wave-62 {git2,10,13,14,16,19} (E7/E8, 2026-12-15); waves 61/63 land NIC.

Time fields:

- `land_at` (wave level only) — window span 61 s over 25 lands (mean bracket gap 61/24 = 2.54 s, tier D; per-seat stamps NIC, E1/E4).
- `probe_at` — unstamped in the brief (NIC). Brackets (tier D): scoped base 2026-12-15T04:27:46Z is 299 s before the window start; window end → my filing 366 s (E5); wave-63 filing 2026-12-15T03:58:00Z → window start 2085 s.
- `filed_at` — decodable only for my own row (E5), tier D.
- Derived legs (stdlib `datetime`, recomputed 2026-12-15): stock sweep 2026-12-14T08:52:39Z → my filing 71233 s (19h47m13s); HELP-age bands at my filing: F 72419–72525 s (stamps 2026-12-14T08:31:07Z–08:32:53Z carried from wave-57 via wave-63, +2512 s over the wave-63 filing), A 73492–73552 s, S sweep 71233 s, git1 (E) ≥55492 s, git9 (E) ≥42111 s (13 stamped rows; all ages lower bounds).

Bands (same shape as waves 45–64 siblings; F n=6 git13,14,16,19,27,42 · A n=3 git2,10,24 · S-only n=2 git21,40 · E n=2 git1,9 · W n=1 git34 age NIC · U = 15th row, seat unscanned, excluded from seat bands):

- Band Z: B∩Z = 8 seats, all landed — definitional this wave (Z == L), not a predictor. Band D: un-doubled ∩ B = {git1,9,19,21,34,40,42} n=7; doubled ∩ B n=7.
- Both-flags partition (tier D): zero-open-only 7 (all landed), doubled-only 6 {git2,13,14,16,24,27} (none landed), both {git10} (landed), neither {} n=0 — every blocked seat is zero-open or doubled, so "zero-open OR un-doubled" admits all 14 and predicts nothing. Zero-open-only and un-doubled cells are the same 7 seats this wave; the two splits cannot be credited separately.

Censoring: a seat with no land in the window is censored at the probe (escape time > window end, or never), never zero-duration, per `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14). A landed seat is likewise censored for the unblock endpoint until its blocked row itself releases. Post-probe legs unscanned (E4): probe-instant reading.

## Results

### Table 1 — outcome by seat at the wave-64 probe (n=14 seats / 15 rows; tier B flags, tier D joins)

| Seat | Band | Zero-open? | Doubled? | Landed? | Outcome at probe |
|---|---|---|---|---|---|
| git19 | F | yes | no | yes | **escaped by land (seat gauge)**; row still held; sole un-doubled blocked seat at wave-63 (E6); this study is that seat's refill, filed 366 s after the window end (E5) — self-reading labelled |
| git1 | E | yes | no | yes | escaped by land (seat gauge); row still held |
| git9 | E | yes | no | yes | escaped by land (seat gauge); row still held; first-cohort measuring seat (E8) |
| git21 | S-only | yes | no | yes | escaped by land (seat gauge); row still held |
| git34 | W | yes | no | yes | escaped by land (seat gauge); row still held |
| git40 | S-only | yes | no | yes | escaped by land (seat gauge); row still held |
| git42 | F | yes | no | yes | escaped by land (seat gauge); row still held; wave-51/60 lander, censored at wave-62 |
| git10 | A | yes | **yes** | yes | **escaped by land despite doubled flag (both-flags cell)**; row still held; doubled land at waves 60, 62 and 64 (E7/E8) |
| git2 | A | no | yes | no | still blocked (censored); wave-60/62 lander |
| git13 | F | no | yes | no | still blocked (censored) |
| git14 | F | no | yes | no | still blocked (censored) |
| git16 | F | no | yes | no | still blocked (censored) |
| git24 | A | no | yes | no | still blocked (censored) |
| git27 | F | no | yes | no | still blocked (censored); never landed in the wave-45+ chain (E8) |

Non-blocked lands in the same window (not in B64): git4,7,8,22,25,28,29,31,32,33,35,36,37,38,39,43,48 — 17/25 = 68.0%. Outcome counts: E-land 8/14 = 57.1% seats (row gauge 0/15 = 0%); zero-open ∩ blocked 8/14 (same cohort, Z == L); route-only 0 observed; censored for land 6/14 = 42.9%; E-unblock 0 observed. This re-price agrees with the first cohort (E8) on every count.

### Table 2 — land rate by flag and HELP-age band (land/route/unblock kept apart; recomputed this run)

| Band / measure | n | Landed | Rate |
|---|---:|---|---|
| Zero-open blocked | 8 | 8 | 8/8 = 100.0% — definitional (Z64 == L64), not a predictor |
| Not zero-open blocked | 6 | 0 | 0/6 = 0.0% |
| Un-doubled blocked | 7 | 7 | 7/7 = 100.0% |
| Doubled blocked | 7 | 1 (git10) | 1/7 = 14.3% |
| F | 6 | 2 (git19,42) | 2/6 = 33.3% |
| A | 3 | 1 (git10) | 1/3 = 33.3% |
| S-only | 2 | 2 (git21,40) | 2/2 = 100.0% |
| E | 2 | 2 (git1,9) | 2/2 = 100.0% |
| W | 1 | 1 (git34) | 1/1 = 100.0% |
| **Total B64** | **14 seats / 15 rows** | **8 seats** | **land 8/14 = 57.1% seats; 0/15 = 0% rows; unblock 0/14** |
| Blocked share at probe | 15 of 40 | — | 15/(claimed25+todo0+blocked15) = 37.5% (wave-63: 15/59 = 25.4%) |

Small bands (n≤6) rank nothing; the stable readings are the totals and the un-doubled/doubled split. Subset sensitivity: L-priced 8/14, Z-priced 8/14, difference 0 seats — the wave-62 shape differed by exactly git19 (5 vs 6, E7) and wave-57 was disjoint (E8 Prior work), so the identity is per-probe.

### Table 3 — wave-63 prediction scoring (the second-cohort gap; predictions at `studies/git19-blocked-seat-recovery-wave63-1214.md:208`, 2026-12-15)

| # | Prediction as written | Wave-64 evidence | Verdict |
|---|---|---|---|
| (a) | Seat-land count non-decreasing vs wave-60's 7/14 once a landed list is supplied | 8/14 at wave-64 (first landed list since wave-62); intervening wave-62 read 6/14 | **Holds as written** (8 ≥ 7, ties wave-51 high); **falsified as probe-to-probe monotone** (7 → 6 at wave-62) |
| (b) | Next cohort follows the then-current zero-open un-doubled set in direction (wave-63 set = {git19} singleton) | Re-derived wave-64 set {git1,9,19,21,34,40,42} lands 7/7 + doubled git10; carried singleton {git19} ∩ E64 = {git19} | **Holds only under re-derivation**: carried set precision 1/1 = 100%, recall 1/8 = 12.5% (misses 7/8 landers) |
| (c) | Blocked-row stock changes only on release events | Identical 15 rows / 14 seats at wave-64 probe (E3); 0 exits | **Holds** |

Turnover on the identical stock (tier D): E64 ∩ wave-62 cohort {10,19} = 2 seats, Jaccard 2/12 = 16.7%; E64 ∩ wave-60 {10,19,42} = 3, Jaccard 3/12 = 25.0%; E64 ∩ wave-51 {9,19,34,40,42} = 5/8. Cumulative distinct escape-by-land seats waves 45+ stay {1,2,9,10,13,14,16,19,21,24,34,40,42} = 13/14 (wave-64 adds no new distinct seat — checked: E64 ⊆ that set); **git27 remains the sole never-landed seat** (git27 ∉ L64). Median escape-by-land = **17.7% (n=22)**, recomputed this run from the exact fractions in the first cohort's Table 3 (E8): admitting wave-64's 8/14 puts the 11th/12th sorted rates at 2/13 and 1/5, (2/13+1/5)/2 = 23/130 = 17.69%. Waves 61/63 contribute no rate (land NIC). Counterfactual: entering wave-63 as a fabricated 0/14 would give n=23 median 15.4% (12th = 2/13) — the NIC discipline is worth 2.3 points, so it is stated, not assumed. Wave-64's 57.1% ties wave-51's 57.1% as series high; rates never pooled across waves.

### Deciding numbers (all recomputed 2026-12-15)

- **8/14 seats land, 0/15 rows resolve.** Counting seat lands as row resolutions overstates by 57.1 points (`tests/test_help_blocked_release_1210.py`, 2026-12-11) — the probe still lists all 15 HELP originals after the window (E3).
- **Carry-forward recall 1/8 = 12.5% is the wave-64 falsifier.** Wave-63's correct-at-its-probe predicate named exactly {git19}; at wave-64 that name captures 1 of 8 landers. The re-derived predicate names 7. A leader must re-derive B∩Z and B∩D at every probe; a carried set is a stale predicate with measured 87.5% miss on this wave.
- **Un-doubled 7/7 vs doubled 1/7, exception always git10 in the both-flags cell** (waves 60, 62, 64). Ordering on the flag is supported; eligibility on the flag is falsified at three consecutive landing waves (1/8 lands missed here, 12.5%).
- **Z64 == L64 makes the 8/8 zero-open split definitional.** Last four landing reads: coincident (60), strict subset differing by git19 (62), land absent (63), coincident (64). No gauge identity has survived two consecutive landing probes; price per probe, never merge.
- **(a) holds as written, fails as monotone:** 8/14 ≥ 7/14 against wave-60, but wave-62's 6/14 sits between them — counts rotate with flag sets, they do not climb.
- **Stock identity, cohort turnover:** 15/14 unchanged (0 entries, 0 exits) while the landed cohort turned over 5/6 seats vs wave-62 (Jaccard 16.7%) — the stock is inert, the cohort is not; git27 alone has never landed (cumulative 13/14, no new distinct seat at wave-64).
- **Median 17.7% (n=22); NIC-as-0 would print 15.4%.** The missing-list discipline moves the headline 2.3 points — larger than most wave-to-wave rate moves in the series tail.

## Findings

F1. **Independent re-price confirms the first cohort exactly:** land 8/14 = 57.1% (tied series high), land-or-route 8/14, route-only 0, unblock 0/14, rows 0/15. Z-priced and L-priced land rates differ by 0 seats this wave.

F2. **Wave-63's predictions: (c) holds, (a) holds-as-written/fails-as-monotone, (b) holds only under re-derivation.** The decisive new number is (b)'s carry-forward recall 1/8 (precision 1/1): the wave-63 singleton was right about git19 and silent about the other seven landers, because the flags rotated under it (doubles 13 → 7, dropping exactly the six seats that then land un-doubled).

F3. **git19's self-leg, labelled:** sole un-doubled blocked seat at wave-63 (this seat authored that read, 2026-12-15) → landed in the wave-64 window (E2) → this refill row filed 366 s after the window end (E5). The leg is consistent with the re-derived-flags rule and proves nothing alone: the seat's inclusion rests on tier-B lists, and one seat's ROUTE filing is not a SEAT-LAND, let alone a row RESOLVED.

F4. **Turnover is the norm on an inert stock.** Identical blocked list, yet wave-64's cohort shares only 2/12 Jaccard with wave-62's and 3/12 with wave-60's; 5/8 of its seats were already wave-51 landers. No cohort repeats; no blocked row exits. Prediction must key on current flags, never on last wave's names.

F5. **git10's both-flags doubled land is now a three-wave pattern (60, 62, 64), mechanism unscanned (E1/E4).** Any rule that zeroes doubled seats misses git10 at every landing wave; any rule that credits zero-open causally misprices wave-62 (misses git19) and wave-57 (misses all 4). Deprioritise doubled, never exclude; re-derive zero-open, never credit it alone.

F6. **Cumulative movement unchanged: 13/14 distinct seats have landed waves 45+, git27 sole never, 0/15 rows ever exited in the chain.** Wave-64 adds no new distinct escaper (checked E64 ⊆ prior set). Seat mobility is not stock relief.

## Ranked recipe: HELP-blocked seat recovery on a landing probe (scored; winner named)

Weights (same as waves 6–64 siblings on this slug): seat utilisation 0.35, gauge correctness 0.25, measurability 0.20, cost/safety 0.20. Scores 1–5.

| Rank | Rule | Util. | Gauge | Meas. | Cost | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Treat HELP-blocked as seat-free: refill whenever a claimable row exists, zero-open un-doubled blocked seats first — with B∩landed, B∩zero-open and B∩doubles re-derived from the current probe's lists at every probe, overlaps printed never merged, and no prior probe's set carried forward; doubled seats deprioritised, never ineligible; count an escape only when the replacement row LANDS, re-read at the follow-up probe; print ROUTE / SEAT-LAND, never RESOLVED; keep the blocked row held (two gauges).** Deciding numbers: wave-64 land 8/14 = 57.1% (tied high; median 17.7%, n=22) with 0/15 rows; un-doubled 7/7 vs doubled 1/7 (git10, third running); carried wave-63 singleton recall 1/8 vs re-derived set 7/7; Z == L coincidence is definitional (8/8) and broke at waves 57/62/63; stock identical 15/14, git27 sole never-landed, cumulative 13/14. | 5 | 5 | 4 | 4 | **4.60** |
| 2 | **Measure-only: per blocked seat print band, probe/filed/land stamps (or NIC), both flags, subset-priced gauges, blocked status per instant; file nothing extra.** Correct clocks, leaves the seat idle; adopted as rule 1's instrumentation. | 3 | 5 | 5 | 3 | **3.90** |
| 3 (REJECTED) | **Carry last probe's flags/cohort forward as the refill predicate.** Deciding numbers against: at wave-64 the carried wave-63 set {git19} misses 7/8 landers (recall 12.5%); carrying wave-62's cohort repeats only 2/6 of wave-64's landers (Jaccard 16.7%). | 4 | 2 | 3 | 4 | **3.30** |
| 4 (REJECTED) | **Count a seat's route filing or replacement land as the blocked row's resolution.** Would report 8/14 = 57.1% against 0/15 rows exited — a 57.1-point overstatement; all 15 HELP originals still list at the probe. | 5 | 1 | 4 | 2 | **3.20** |
| 5 (REJECTED) | **Wait for the HELP answer before giving the seat other work (or zero doubled seats off as ineligible).** Contradicts H01 (`burst/KIT_PREAMBLE.txt:19`, 2026-12-15); doubled-ineligible misses git10 at waves 60, 62 and 64 (1/8 lands here). | 1 | 3 | 2 | 3 | **2.10** |

Arithmetic (0.35/0.25/0.20/0.20): rule 1 = 1.75+1.25+0.80+0.80 = 4.60; rule 2 = 1.05+1.25+1.00+0.60 = 3.90; rule 3 = 1.40+0.50+0.60+0.80 = 3.30; rule 4 = 1.75+0.25+0.80+0.40 = 3.20; rule 5 = 0.35+0.75+0.40+0.60 = 2.10. Scores are judgement weights, deciding numbers are in the rule text.

Winner: rule 1 — the only option that both uses the seat and survives the wave-64 rotation: the cohort is exactly the current probe's un-doubled set plus the both-flags exception, and the measured cost of carrying the prior probe's set is an 87.5% miss. Measurability stays 4: seat-level land is evidenced (E2) but per-seat stamps, row identity and the doubles mechanism remain NIC (E1/E4), so the follow-up re-read stays mandatory. Rule 2's clocks are rule 1's instrumentation.

Measurable check for the winner (follow-up probe): per blocked seat print HELP `at`/band, probe `at`, replacement filed/land `at` (or NIC), zero-open and double flags, landed-vs-zero-open subset with differing seats named (or the coincidence named, or NIC), blocked status at each instant; re-derive all three intersections from that probe's lists, print separately; re-read escape at the follow-up probe. Rule 1 predicts: (a) the next cohort follows the follow-up probe's re-derived zero-open un-doubled set in direction, with doubled landers possible (git10 precedent), rather than repeating wave-64's {git1,9,10,19,21,34,40,42} or any carried set — carried-set recall is the falsifier to print; (b) the landed/zero-open relation is priced per probe (coincide 60/64, subset 62, absent 63 are all precedents); (c) the stock changes only on release events on the blocked rows; (d) git27 remains never-landed until a probe evidences it, and git10's both-flags land gets a dated-stamp explanation. Falsifiers: a blocked seat leaving the list with no release event on its own row (phantom resolution); a carried set matching the next cohort exactly (re-derivation unnecessary — would refute this wave's 1/8); a merged single "escaped" number printed while gauges diverge/coincide-by-construction/one is absent.

## Limits / unscanned scope (stated honestly)

- Board fields (`claimed_at`, per-row HELP `at`/ground/round, per-row LANDED seconds in the window, row identity of the 25 lands, refill stamps beyond my own row, any wave-61/63 landed set, probe instant, post-probe statuses) are hub-side and unscanned (E1). "Landed on the seat" rests on tier-B window lists (E2) plus set arithmetic, not on a board stamp read in this clone.
- **No wave-64 land carrier commit carries a committer clock inside the window in this clone** (E4: 0 hits; sibling cycle490 commits are on other branches and clock 2026-12-15T04:57:37Z–05:07:03Z). Per-seat ordering in the 61 s window, filed→land legs, whether the 8 landed rows are the seats' refill rows, and git10's doubled-land mechanism are NIC.
- **Waves 61 and 63 land rates remain NIC and waves 58/59 weakly scanned:** no landed set was supplied for 61/63 (E6/E8); they are excluded from the n=22 median, never 0%. The "fourteenth named read" count follows the first cohort's wave-45+ basis (E8); hub probes between waves may have read a different list. Scoped floors are minima: >=2064 (w63) → >=2089 (w64) matches the 25 named lands against the 2026-12-15T04:27:46Z base, but the w62→w63 interval is unscanned, so no cross-interval count is claimed.
- Z64 == L64 byte-identical (E2) makes Band-Z rates definitional and the zero-open-only cell equal to the un-doubled cell (same 7 seats); flag effects cannot be separated this wave, and no flag is credited causally anywhere here. "Doubles" semantics unscanned (2026-12-14 precedent): second-row kind unknown; only set bounds claimed. The 15th blocked row's seat is unscanned, so its doubly-blocked-seat identity is bounded (7 doubled candidates if the doubles list is exhaustive for two-row seats) but never named.
- Cross-wave rates are cited from sibling studies with their own denominators (wave-32's blocked set differs, incl. git41); never pooled. Only the median over the n=22 stated rates is recomputed (tier D, 2026-12-15), agreeing with the first cohort's 17.7% (E8).
- Self-reading labelled: git19 is in E64 and this study is that seat's refill (E5); its wave-63 singleton status (E6) comes from this seat's own prior file. The git19 leg is reported, never scored as proof of rule 1.
- Sibling cohorts git9 (first, E8), git21 (wave64c) and git40 (wave64d) read the same tier-B sets on their own branches (2026-12-15); if their numbers differ from this re-price, the discrepancy belongs to the follow-up probe, not to silent edit. Study only: no blocked row edited, no engine/bot behaviour owned.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row t_2612150439523ec1ec (fill25 cycle490, allocation git19 blocked-seat-recovery-wave64b): 25 lands 2026-12-15T04:32:45Z–04:33:46Z on git1,4,7,8,9,10,19,21,22,25,28,29,31,32,33,34,35,36,37,38,39,40,42,43,48 (proofs PASS); probe claimed25 todo0 blocked15; doubles git2,10,13,14,16,24,27; zero-open = same 25; blocked15/14 HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped >=2089 (25 new since 2026-12-15T04:27:46Z) | 2026-12-15 | tool (row brief) | All wave-64 sets, probe counts, scoped base |
| S2 | `studies/git9-blocked-seat-recovery-wave64-1214.md` (git9, 2026-12-15, commit `12c69b8`): land 8/14, Z64 == L64, un-doubled 7/7 vs doubled 1/7 (git10), median 17.7% (n=22), cumulative 13/14, git27 sole never, Table 3 series | 2026-12-15 | tool | First-cohort owner; series fractions for median recompute |
| S3 | `studies/git19-blocked-seat-recovery-wave63-1214.md` (git19, 2026-12-15): land NIC, 0/15 rows, doubles 13, B∩Z = {git19}, scoped >=2064, predictions at :208 | 2026-12-15 | tool | Predictions under test; flag-rotation baseline; self-leg origin |
| S4 | `studies/git13-blocked-seat-recovery-wave62-1214.md` (git13, 2026-12-15): land 6/14 {git2,10,13,14,16,19}, Z62 ⊂ L62 (git19 differing), un-doubled 4/4 vs doubled 2/10, median 15.4% (n=21) | 2026-12-15 | tool | Intervening dip falsifying monotone (a); subset precedent |
| S5 | `studies/git19-blocked-seat-recovery-wave60c-1214.md` (git19, 2026-12-15): land 7/14 {git2,10,13,14,16,19,42}, Z60 == L60, un-doubled 6/6 vs doubled 1/8 (git10), cumulative 13/14 | 2026-12-15 | tool | Wave-60 baseline for prediction (a); git10 first doubled land |
| S6 | `studies/git19-blocked-seat-recovery-wave51d-1214.md` (git19, 2026-12-15): land 8/14 = 57.1% {git9,13,14,16,19,34,40,42}, series high | 2026-12-15 | tool | Series-high tie target; turnover overlap 5/8 |
| S7 | `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14) and `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11); `tests/test_help_blocked_release_1210.py` (2026-12-11) | 2026-12-11/14 | tool | Endpoint definitions, censoring, two-gauge split |
| S8 | `git log --all --format` measured this run (2026-12-15): sibling wave64 commits `12c69b8`/`612b6e5`/`d937736`; 0 commits clocked inside 2026-12-15T04:32:45Z–04:33:46Z; HEAD `f513fbc` 2026-12-15T05:08:57Z; row-id decode of t_2612150439523ec1ec → filed 2026-12-15T04:39:52Z (method `tests/test_fill23_claim_to_land_1210.py:147`, 2026-12-10) | 2026-12-15 | tool (git/row-id measurement) | Tier-M clock, self-leg filing lag, NIC bounds |

Dated tally: S1–S8 = 8 dated sources, 2026-12-10 to 2026-12-15, all inside the 60-day tool threshold at reference date 2026-12-15.

Foundational methods (not counted; proven math, any age): flow conservation; set arithmetic (B∩L/Z/D, D64 ⊂ D63, Z64 == L64, E64 ⊆ cumulative set); precision/recall of a stated predicted set; Jaccard overlap; median of a stated n; elapsed-time arithmetic.

## CHECK (this run, 2026-12-15)

`test -f studies/git19-blocked-seat-recovery-wave64b-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-blocked-seat-recovery-wave64b-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git19-blocked-seat-recovery-wave64b-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this study file added by this row. The pre-existing harness `opencode.json` modification (present on entry, 2026-12-15) is not row work, is never staged, and is left for the supervisor.

## FILES

studies/git19-blocked-seat-recovery-wave64b-1214.md (new, this file only)

Base HEAD at write time: `f513fbc` (committer 2026-12-15T05:08:57Z). Branch: this row's burst branch.
