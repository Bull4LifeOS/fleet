# SL-GOAL study: git40 blocked-seat recovery wave-28 — HELP escape outcomes on the wave-28 cohort (fill8 cycle434)

Slug: `git40-blocked-seat-recovery-wave28-1214` · Seat: git40 · Row: t_261214184342966aea (SL-GOAL fill8 cycle434; filed 2026-12-14T18:43:42Z by row-id decode)
Study date: 2026-12-14. Censor clocks: wave-28 probe ~2026-12-14T18:43Z (tier B) and the wave-28 pass 2026-12-14T18:28:38Z-18:29:30Z (tier M).

FILES: studies/git40-blocked-seat-recovery-wave28-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this checkout (measured 2026-12-14, `test -f tools/test_study_door.py` negative), so per the in-tree precedent (`studies/git14-help-escape-resolution-rate-wave15-1214.md:9-13`, 2026-12-14) the note ships inside the deliverable and no door pass is claimed.

- **ASKS**: one dated-source study answering the git40 fill8-cycle434 allocation: blocked-seat recovery outcomes on wave-28 — at the ~2026-12-14T18:43Z probe (claimed20/todo26/blocked13, zero-open git25,31,35,37,39,40,48,50), git40 is in blocked13 AND in the zero-open set because its replacement row t_261214141100335d2d landed at 18:28:53Z (position 6 of the 16-landing wave-28 pass) while its blocked row still stands. What is git40's wave-28 recovery outcome — escape by land, unblock, route, or retained — and what does seat history (wave-12 and wave-15 escapes, blocked row held through all three, round-4 HELP stamp 08:44:34Z) decide about handling? Deliverable: this one new study file; no code, no other study, no engine/bot edits.
- **BEST**: reuse-after-audit, gap only. Endpoint labels and censoring discipline are owned by `studies/git24-help-escape-resolution-rate-wave6-1214.md` and `studies/git9-blocked-seat-recovery-wave12-1214.md` (2026-12-14); the two-gauge term (seat-free ≠ row-released) by `tests/test_help_blocked_release_1210.py` (2026-12-11) and `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11); the zero-open gate by `studies/git22-zero-open-seat-detector-1210.md:25` (2026-12-10); resolution defined strictly as the blocked row's own LANDED flip by `studies/git40-help-escape-resolution-rate-wave12-1214.md:66-70` (2026-12-14). The wave-28 pass card itself (16 landings 18:28:38-29:30Z) is owned by `studies/git31-verdict-cluster-timing-wave28-1214.md` (2026-12-14) — cited gap-only, not re-derived. The FIX-recovery reading (git48), claim-age distribution (git39), claimed-to-land cycle time (git37), verdict ordering (git35) and seat pace (git25) are all wave-28 siblings owned by their own landed studies — cited gap-only, not duplicated here. **Gap owned here**: no file reads git40's blocked-seat recovery at wave-28 — the third same-day escape-by-land (wave-12, wave-15, wave-28) with the blocked row still held — priced against its escape history and the zero-open gate.
- **DATA**: measured 2026-12-14 in this worktree at HEAD `606b1c1` (committer 2026-12-14T21:29:23Z). Tier B = this row's brief: probe ~2026-12-14T18:43Z; claimed20/todo26/blocked13; blocked13 = git1,2,9,10,13,14,16,19,21,24,27,40,42; doubles git1,2,9,10,13,14,16,19,21,24,27,41,42; zero-open git25,31,35,37,39,40,48,50; "verified limit100 at probe"; scoped landed >=1786. Tier M = git-log commits: wave-28 pass 16 first-parent-contiguous landings 18:28:38Z-18:29:30Z; git40's row t_261214141100335d2d = commit `ecca11e` at 18:28:53Z (position 6), filed 14:11:00Z; all 16 commits ancestors of HEAD. Tier D = `datetime` recompute of intervals below. Per-row HELP `at`/ground, board `claimed_at`, per-seat LANDED seconds and gate states are NIC in this clone (`burst/supervisor.py:102-106` drops the event `at`); every blocked age is a censored lower bound, never a point.
- **PLAN**: (1) pin B13, Z, doubles and the wave-28 pass membership at probe; (2) read git40's endpoint at wave-28 (escape-by-land via blocked13 ∩ Z = {git40}); (3) build the per-seat escape ledger across wave-12 / wave-15 / wave-28; (4) compute the outcome table (n + rates), median prior escapes, band rates, the deciding splits; (5) rank the handling rules with deciding numbers and a falsifier; (6) limits/unscanned scope; (7) checker sub-agent runs the brief CHECK + freshness + full suite.
- **DONE-10/10**: this file exists; question, method (row sets + time fields + bands), results tables (n + medians/rates), ranked recipe with deciding numbers and a named winner, limits/unscanned scope all present; >=5 dated citations; `git status` shows only this file; full suite green.

## Question

At the ~2026-12-14T18:43Z probe, 13 seats hold a HELP-blocked row (git1,2,9,10,13,14,16,19,21,24,27,40,42) and 8 seats read zero-open (git25,31,35,37,39,40,48,50), emptied by the 16 board-row landings at 18:28:38Z-18:29:30Z. **For git40 — in blocked13 AND in the zero-open set because its replacement row t_261214141100335d2d landed at 18:28:53Z while its blocked row still stands — what is its wave-28 recovery outcome — escape by land, unblock, route, or continued retention — and what does seat history say about that outcome?** Sub-questions: (a) git40's endpoint at wave-28, by which escape number, and what fraction of the blocked stock that is; (b) is git40 a new or repeat escaper, and what is the per-seat escape distribution over wave-12 / wave-15 / wave-28; (c) does blocked-row age or zero-open status or escape history decide who escapes, and what handling rule follows with deciding numbers?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask (`studies/git16-help-escalation-threshold-1210.md:16`, 2026-12-10); "open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked row does not count as open and the seat reads zero-open while still holding it (two-gauge split, `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). Endpoints are kept separate because they are not the same event (`studies/git24-help-escape-resolution-rate-wave6-1214.md`, 2026-12-14): **escape-by-land** = a LANDED flip on a replacement row while the blocked row stays held (the wave-28 outcome for git40); **unblock** = a READY/LANDED flip on the blocked row itself; **route** = the seat is refilled while the blocked row still stands; **retained** = no movement observed by the probe (censored, not refuted). Resolved = the blocked row's own LANDED flip (`studies/git40-help-escape-resolution-rate-wave12-1214.md:66-70`, 2026-12-14).

One-line answer: **wave-28 shows git40 escaping by land for the third time the same day: its replacement row t_261214141100335d2d landed at 18:28:53Z (position 6 of the 16-landing pass) while the blocked row (round-4 HELP stamp 08:44:34Z) still stands, so git40's seat emptied → zero-open at probe but git40 stays in blocked13. Escape-by-land at wave-28 = 1/13 = 7.7% of the blocked stock (git40 only; blocked13 ∩ zero-open = {git40}); 0/13 rows resolved (own LANDED flip); 12/13 = 92.3% retained (censored). git40 is a repeat escaper (wave-12 #1, wave-15 #2, wave-28 #3; tied most with git14 at 3), the blocked row has 0 own-LANDED flips day-long and is >=18952 s old at the probe (censored, ≈35900 s at ~18:43Z), and the gap escape #2→#3 is ≈16107-16111 s. Seat-free is not row-released: git40's blocked row survived three routes and is still held. DECIDED: print RESOLVED / ROUTE / RETAINED as three separate lines, keep a per-seat escape counter, refill zero-open blocked seats under H01 and log every escape as ROUTE, and assign an explicit row-level escape to the 12 non-zero-open blocked rows this wake — the refill loop will never reach them.**

## Method

Row sets (all dates 2026-12-14; B = brief hub reading, M = git-log measured, D = recomputed interval):

- **Blocked cohort B13**, n=13, tier B, at probe ~2026-12-14T18:43Z: git1,2,9,10,13,14,16,19,21,24,27,40,42. Unchanged all day (blocked11 → blocked12 → blocked13 → same blocked13; entries only, 0 exits).
- **Zero-open set Z**, n=8, tier B at probe: git25,31,35,37,39,40,48,50.
- **B13 ∩ Z**, n=1: {git40} — the only blocked seat whose seat is empty at probe, i.e. the only escape-by-land candidate.
- **Doubles list**, n=12, tier B, cited as a label set only: git1,2,9,10,13,14,16,19,21,24,27,41,42; B13 ∩ doubles = 11 seats (git40 unflagged).
- **Wave-28 pass P28**, n=16 landings, tier M, 2026-12-14T18:28:38Z-18:29:30Z (52 s span), first-parent contiguous, no merge/Feed/non-row commit inside; seats git2,4,21,37,12,40,35,17,15,8,25,48,50,16,39,31; git40's row t_261214141100335d2d = commit `ecca11e` at 18:28:53Z = position 6; all 16 commits ancestors of HEAD `606b1c1`. Owned gap-only by `studies/git31-verdict-cluster-timing-wave28-1214.md` (2026-12-14) — its burst card, sub-clusters and positions are cited, not re-derived.
- **Escape-history panel** (tier D, recomputed 2026-12-14 from cited prior waves; each cited, none re-measured):
  - wave-12: probe 13:17Z, blocked13, landing 13:15:50-13:16:37Z → escapee {git40}, 1/13 = 7.7% (`studies/git9-blocked-seat-recovery-wave12-1214.md`, 2026-12-14).
  - wave-15: probe 14:00:22Z-14:00:26Z, blocked13, landing 14:00:22Z-14:00:26Z → escapees {git14, git40}, 2/13 = 15.4% (`studies/git40-blocked-seat-recovery-wave15-1214.md`, 2026-12-14).
  - wave-28: probe ~18:43Z, blocked13, landing 18:28:53Z (git40, position 6) → escapee {git40}, 1/13 = 7.7% (this brief + tier M).
- **git40's repeat-route case** (tier B/M/D): round-4 HELP stamp on the blocked row 08:44:34Z (`studies/git40-help-escape-resolution-rate-wave12-1214.md:147,185`, 2026-12-14); post-wave-15 refill t_261214141100335d2d filed 14:11:00Z (tier M); landed 18:28:53Z (wave-28, tier M).

Time fields: `t_HELP` (tier B, git40 round-4 stamp 08:44:34Z only; the other 12 seats' HELP `at` is NIC) → `t_escape` (DECIDED / land of replacement row) → `t_LANDED` (tier B wave window; tier M commits as provenance) → probe ~18:43Z. Any leg with an absent stamp is censored at the probe and reported as `>=` or as an interval, never interpolated. Board `claimed_at` is unscanned everywhere.

Bands (blocked-row age at the ~2026-12-14T18:43Z probe; bounds; per-row HELP `at` NIC for 12/13 seats so only git40 is band-stamped):

- **X band-stamped**: git40 (round-4 stamp 08:44:34Z → >=18952 s at the probe, censored; best-effort ≈35900 s at ~18:43Z = 9h58m+, still held). n=1.
- **Unscanned**: git1,2,9,10,13,14,16,19,21,24,27,42 — per-row HELP `at`/ground NIC, band not readable. n=12.

Censoring: every age is a lower bound at the probe; none of the 13 rows has a row-level LANDED stamp in this clone; 12/13 seats are retained at the probe so their statistics are lower bounds, not final states.

## Results

### Table 1 — wave-28 blocked-seat recovery outcome by seat (n=13, probe ~18:43Z)

| Seat | Zero-open at probe | Landed in P28 (pos, UTC) | Wave-28 endpoint | Blocked row still held | Blocked-row age at probe (censored) |
|---|---|---|---|---|---|
| git1 | no | no | retained (censored) | yes | unscanned |
| git2 | no | yes (pos 1, 18:28:38Z; plan row) | retained (censored) | yes | unscanned |
| git9 | no | no | retained (censored) | yes | unscanned |
| git10 | no | no | retained (censored) | yes | unscanned |
| git13 | no | no | retained (censored) | yes | unscanned |
| git14 | no | no | retained (censored) | yes | unscanned |
| git16 | no | yes (pos 14, 18:29:24Z) | retained (censored) | yes | unscanned |
| git19 | no | no | retained (censored) | yes | unscanned |
| git21 | no | yes (pos 3, 18:28:43Z) | retained (censored) | yes | unscanned |
| git24 | no | no | retained (censored) | yes | unscanned |
| git27 | no | no | retained (censored) | yes | unscanned |
| **git40** | **yes** | **yes (pos 6, 18:28:53Z)** | **escape-by-land (#3 of day)** | **yes** | **>=18952 s, ≈35900 s at ~18:43Z** |
| git42 | no | no | retained (censored) | yes | unscanned |

Outcome distribution (n=13): escape-by-land 1/13 = 7.7% (git40 only; B13 ∩ Z = {git40}); unblock (READY/LANDED on the blocked row itself) 0/13 = 0%; route-only (refill inside the window without a land) 0/13 = 0%; retained/censored 12/13 = 92.3%; resolved (own LANDED flip of the blocked row) 0/13 = 0%. Escape share of pass output: git40's landing is 1/16 = 6.25% of the pass; the other 15 landings are free-seat work on non-blocked seats or open-seat refills (git2's pos-1 row is a plan row with 2 docs files, not a recovery landing). The escape set {git40} equals B13 ∩ Z exactly.

### Table 2 — per-seat escape ledger across wave-12 / wave-15 / wave-28 (tier D, recomputed 2026-12-14)

"Prior escapes" = seat was in both its wave's blocked set and that wave's landing set. Source per row named; each prior wave's own study is untouched.

| Seat | wave-12 (13:17Z) | wave-15 (14:00:22Z) | wave-28 (~18:43Z) | Escapes by wave-28 |
|---|---|---|---|---:|
| git1 | no | no | no | 1 (wave-8) |
| git2 | no | no | no | 1 (wave-6) |
| git9 | no (newly blocked) | no | no | 0 |
| git10 | no | no | no | 0 |
| git13 | no | no | no | 1 (wave-8) |
| git14 | no | **E** | no | 3 (09:16Z, wave-8, wave-15) |
| git16 | no | no | no | 1 (09:16Z) |
| git19 | no | no | no | 0 |
| git21 | no | no | no | 1 (wave-6) |
| git24 | no | no | no | 1 (wave-6) |
| git27 | no | no | no | 0 |
| **git40** | **E** | **E** | **E** | **3 (wave-12, wave-15, wave-28)** |
| git42 | no | no | no | 0 |

Prior-escape panel (n=13 seats): escaped >=1 time before wave-28 = 8/13 (git1,2,13,14,16,21,24,40; median prior escapes = 1, max 3 = git14 and git40); never escaped = 5/13 (git9,10,19,27,42). At wave-28: 1/8 repeat escapers re-escaped (git40, 12.5%), 0/5 never-escapers escaped (0%). git40 and git14 are tied for most escapes (3 each) through wave-28. Median prior escapes of the wave-28 escapee (git40) = 2; of the 12 retained seats = 1 (censored at wave-28, lower bound). Both wave-15 escapees (git14, git40): git14 retained at wave-28, git40 re-escaped — a fresh-escape reading would not predict git40's re-escape over git14's retention.

### Table 3 — the deciding splits at the ~18:43Z probe (tier B, set algebra D)

| Split | Set | n | Escaped by land at wave-28 | Rate |
|---|---|---|---|---:|
| Zero-open blocked seats | B13 ∩ Z = {git40} | 1 | 1 | 1/1 = 100% |
| Non-zero-open blocked seats | B13 \ Z | 12 | 0 | 0/12 = 0% |
| Repeat escapers (>=1 prior escape) | Table 2 panel | 8 | 1 | 1/8 = 12.5% |
| Never escaped | Table 2 panel | 5 | 0 | 0/5 = 0% |
| Doubles-flagged blocked seats | B13 ∩ doubles | 11 | 0 | 0/11 = 0% |
| Doubles-free blocked seats | B13 \ doubles = {git14, git40} | 2 | 1 | 1/2 = 50% |

The escape set {git40} is the zero-open blocked set; it is not the doubles-free set alone (git14 is doubles-free but retained) and not the repeat-escaper set alone (git14 is a repeat escaper but retained). Age does not order it: git40's blocked row is the oldest continuously-held row (>=18952 s, ≈35900 s at probe) yet it escaped, while the unscanned 12 seats include unknown ages. The zero-open gate is the operative condition (1/1 vs 0/12).

### Table 4 — retention of the blocked stock across the day's probes (tier B sets, D legs)

| Probe (2026-12-14) | Blocked set | n | Prior retained | Exits (own LANDED flip) | Escaped by land in that wave |
|---|---|---|---|---|---|
| 09:19:06Z | blocked11 | 11 | — | 0 | 2/11 = 18.2% (git14, git16) |
| 12:16:44Z | blocked12 = blocked11 + git1 | 12 | 11/11 | 0 | 3/12 = 25.0% (git1, git13, git14) |
| 13:17:00Z | blocked13 = blocked12 + git9 | 13 | 12/12 | 0 | 1/13 = 7.7% (git40) |
| 14:00:22Z | same blocked13 | 13 | 13/13 | 0 | 2/13 = 15.4% (git14, git40) |
| ~18:43Z | same blocked13 (wave-28) | 13 | 13/13 | 0 | 1/13 = 7.7% (git40) |

Legs: 14:00:22Z → ~18:43Z ≈ 16900 s+, 13/13 retained, +0 entries, 0 exits; the stock grows by entries only; no landing wave has removed a blocked row all day, and wave-28 is no exception — git40's escape-by-land emptied its seat but left its blocked row standing.

### Table 5 — git40's repeat-route / repeat-escape case (this seat's own rows; tier B/M/D)

| Event | Time (2026-12-14) | Source |
|---|---|---|
| git40 round-4 HELP stamp on the blocked row | 08:44:34Z | tier B via `studies/git40-help-escape-resolution-rate-wave12-1214.md:147,185` |
| wave-12 escape-by-land (#1) | landed 13:15:50Z-13:16:37Z | tier B, `studies/git9-blocked-seat-recovery-wave12-1214.md` |
| wave-15 escape-by-land (#2) | landed 14:00:22Z-14:00:26Z | tier B, `studies/git40-blocked-seat-recovery-wave15-1214.md` |
| Blocked-row age at wave-15 | 18948-18952 s (5h15m48s-5h15m52s) | tier D from the round-4 stamp |
| Gap escape #1→#2 | 2672-2689 s (44m32s-44m49s) | tier D, wave-15 study Table 5 |
| Post-wave-15 refill filed (t_261214141100335d2d) | 14:11:00Z | tier M, `git log` (commit `ecca11e` provenance) |
| wave-28 escape-by-land (#3) | landed 18:28:53Z (P28 position 6) | tier M, commit `ecca11e` 18:28:53Z |
| Blocked-row age at wave-28 escape | 35059 s (9h44m19s) | tier D, 08:44:34Z → 18:28:53Z |
| Blocked-row age at wave-28 probe | >=18952 s; ≈35900 s at ~18:43Z (censored) | tier D; row still held |
| Gap escape #2→#3 | ≈16107-16111 s (4h28m27s-4h28m31s) | tier D, 14:00:22Z-26Z → 18:28:53Z |

Three escapes in one day, zero change to the blocked row. git14 is the cross-check: 3 escapes (09:16Z, wave-8, wave-15) and still blocked >=19649 s at wave-15, retained at wave-28 — an escape-by-land event never closes the blocked row.

## Findings

F1. **git40's wave-28 outcome is escape-by-land, its third of the day.** Its replacement row t_261214141100335d2d landed at 18:28:53Z (position 6 of P28) while the blocked row (round-4 HELP 08:44:34Z) still stands, so the seat emptied → zero-open at probe but git40 remains in blocked13. Escape-by-land at wave-28 = 1/13 = 7.7% of the blocked stock; 0/13 rows resolved; 12/13 = 92.3% retained (censored). Blocked13 is unchanged all day (13/13 retained at every probe, 0 own-LANDED flips day-long).

F2. **Escape-by-land is a recurring seat event, and git40 is its leading case.** 8/13 seats escaped at least once earlier (Table 2); git40 escaped at wave-12, wave-15 and wave-28 (3 total, tied with git14). 1/8 repeat escapers re-escaped at wave-28 (git40) versus 0/5 never-escapers, and git14 (the other 3-escape seat) was retained — escape history prices recurrence but does not determine the next escape.

F3. **The zero-open gate decides who escapes at wave-28; age and doubles do not.** B13 ∩ Z = {git40}: 1/1 zero-open blocked seat escaped, 0/12 non-zero-open escaped. git40's blocked row is the oldest continuously-held row (>=18952 s, ≈35900 s at probe) yet it escaped, so age is not a barrier; doubles flags git14 (doubles-free, retained) and git40 (doubles-free, escaped) identically, so doubles is not decisive either. The refill loop fills seats reading zero-open (`studies/git11-claimed-to-land-cycle-time-wave8-1214.md:139`, 2026-12-14) — this row's own subject (t_261214141100335d2d, filed 14:11:00Z, landed 18:28:53Z) is that loop's output for the escaped git40 seat.

F4. **Route never closes the blocked row; the falsifiers are dated and now three deep.** git16 escaped by land at 09:16Z and was still blocked at 14:00:22Z (>=19649 s); git14 holds its blocked row through 3 escapes; git40's blocked row survived three routes (wave-12, wave-15, wave-28) over >=35059 s with 0 own-LANDED flips. Flow identity: blocked11 → blocked13 across the day is entries (+git1, +git9) minus exits (0) — no landing wave removed a blocked row, wave-28 included.

F5. **Escape history, zero-open status and doubles are partially confounded at wave-28.** git40 is simultaneously the only zero-open blocked seat, a repeat escaper and doubles-free; at n=13 (1 positive cell) the splits cannot be scored independently (1/1 vs 0/12 on zero-open, 1/8 vs 0/5 on history, 1/2 vs 0/11 on doubles-free). Value of the history panel: escape must be logged per seat as a counter (git40's counter = 3), never as a one-time recovery flag. Stated as unscanned: whether non-zero-open blocked seats would escape if the loop reached them is not observable in any wave.

F6. **The one mechanism that has ever resolved HELP rows is a decision, not time.** DECIDED-override + lander re-pass: 11/11 decisive rows landed 2026-12-11T00:17:08Z-00:17:56Z with zero seat re-pushes since 00:12:52Z, sole detailed leg 23:56:10Z HELP → 00:06:55Z DECIDED → 00:17:08Z LANDED = 1258 s (`studies/help-release-outcomes-1210.md:24-27`, 2026-12-11). Waiting: the 7-row HELP7 population was still blocked 22.92-22.94 h later at census 2026-12-12T10:24:31Z (`studies/git34-pool-health-help-escalation-1212.md:11,36-38`, 2026-12-12). For the 12 non-zero-open blocked rows at wave-28, the loop has no path; only a row-level mechanism does.

## Ranked recipe: reading and acting on blocked-seat recovery outcomes (scored; winner named)

Weights: row-level correctness 0.30, seat utilisation 0.25, measurability 0.20, cost/safety 0.15, falsifiability 0.10. Scores 1-5 (same weights as the wave-15 sibling chain, for comparability).

| Rank | Rule | Row-corr | Util | Meas | Cost | Fals | Weighted |
|---|---|---|---|---|---|---|---|
| 1 (WINNER) | **Zero-open gate + per-seat escape ledger: at every probe print RESOLVED (own LANDED flip of the blocked row) / ROUTE (seat refilled or replacement landed while the blocked row stood, counted per seat as a counter) / RETAINED; refill every zero-open blocked seat now under H01 and log its escape as ROUTE; for the non-zero-open blocked seats assign one explicit row-level escape this wake (gate-passing → DECIDED+re-pass, 1258 s precedent; real ground → repair+READY; FILES → rewrite the FILES section).** Deciding numbers: 1/1 zero-open blocked seat escaped at wave-28 vs 0/12 non-zero-open; 1/13 = 7.7% escape-by-land against 0/13 resolved; git40's blocked row held through 3 escapes (wave-12/15/28), age >=18952 s (≈35900 s at probe); gap escape #2→#3 ≈16107-16111 s; median prior escapes 1, max 3 (git14, git40), 1/8 repeat escapers re-escaped. | 5 | 5 | 5 | 4 | 5 | **4.85** |
| 2 | **Row-level escape assignment for the non-zero-open 12 only** (classify ground per row, then DECIDED/repair/rewrite). The action complement of rule 1, sequenced this wake; without it 92.3% of the blocked stock sits outside the refill path (0/12 escaped at wave-28). | 5 | 3 | 3 | 4 | 4 | **3.85** |
| 3 | **Measure-only: per-seat escape ledger and endpoint clocks with censoring at each probe; file nothing extra.** Correct clocks and recurrence data — this file's instrumentation — but alone it leaves the 12 rows held. Adopted as rule 1's logging step, never as a rival. | 3 | 3 | 5 | 3 | 5 | **3.70** |
| 4 (REJECTED) | **Count the seat route as recovery (release or auto-close the blocked row when its seat lands a replacement).** Against: 0/13 own-LANDED flips at wave-28; git16's dated falsifier (escaped 09:16Z, blocked 14:00:22Z, >=19649 s); git40's 3 routes with the row held >=35059 s; flow conservation on the blocked stock (0 exits day-long); repeats the seat-vs-row error in `tests/test_help_blocked_release_1210.py:147` (2026-12-11). | 1 | 5 | 4 | 2 | 2 | **2.85** |
| 5 (REJECTED) | **Wait for HELP age / re-post count before acting.** Against: git40's blocked row is the oldest held row (>=35059 s at escape #3) yet it escaped, while unscanned seats of unknown age were retained; HELP7 still 0/7 blocked at 22.92-22.94 h (2026-12-12 census); the day's five probes read 0 exits with ages climbing. Contradicts H01 (`burst/KIT_PREAMBLE.txt:19`). | 1 | 2 | 2 | 5 | 2 | **2.15** |

Winner: rule 1. It is the only rule consistent with every dated reading in this cohort: 1/13 escape-by-land with 0/13 resolved at ~2026-12-14T18:43Z; 1/1 zero-open versus 0/12 non-zero-open; the recurrence panel (median prior escapes 1, max 3, git40 at 3); and the historical mechanisms (1258 s DECIDED+re-pass, 22.9 h of re-posts resolving nothing). DECIDED: rule 1 — three-line gauge, per-seat escape counter (git40 = 3), H01 refill for zero-open blocked seats logged as ROUTE, and a row-level escape assigned to each of the 12 non-zero-open blocked rows this wake — with rule 2 as its action half and rule 3 as its logging half.

Measurable check (falsifier for wave-28): at the next probe record, per blocked seat: zero-open y/n, cumulative escape counter (lands on replacement rows), the blocked row's own LANDED state and any DECIDED/repair note. Rule 1 predicts: (a) every escape-by-land remains a zero-open-seat event and the blocked stock falls only when a row-level note appears; (b) the 12 non-zero-open rows do not resolve until assigned a mechanism — if any resolves with no DECIDED/repair note between HELP and LANDED, treat it as a phantom (kit S01), not a rule win; (c) if a non-zero-open blocked seat escapes by land while a zero-open blocked seat is retained with claimable work available, the zero-open gate loses; (d) if the escape counter is logged as a state flag (a seat escaping twice would still read "escaped: true"), use a counter instead — recurrence is the signal (git40 = 3 escapes would collapse to "escaped: true" under a flag).

## Limits / unscanned scope

- **Hub fields unscanned.** Per-row HELP `at`/ground/round, board `claimed_at`, per-seat LANDED seconds inside P28 and gate states are hub-side and not in this clone (`burst/supervisor.py:102-106` drops the event `at`; no board export is committed, read 2026-12-14). Route legs inside P28 are bounds, never points. The tier-M commit (18:28:53Z) is provenance for the landing row, not the hub LANDED stamp. Per-row grounds are NIC, so no mechanism (DECIDED vs repair vs FILES rewrite) can be assigned to git40's blocked row in-file.
- **Doubles list is a label only.** Its semantics are undefined in-clone; the zero-open split is the operative reading and the doubles overlap (11 non-escapees flagged, git40 unflagged) is an exact label relation, reported as such.
- **Escape-history panel is confounded.** git40 is simultaneously the only zero-open blocked seat, a repeat escaper and doubles-free; at n=13 (1 positive cell) the three splits cannot be separated. The panel's recurrence statistic (median prior escapes = 1, max 3, 8/13 seats with >=1 escape, 1/8 re-escaped at wave-28) is the defensible reading.
- **Prior-wave sets are cited, not re-measured.** The escape events before wave-28 come from cited studies (Table 2 source column, dated 2026-12-14); whether additional escapes happened in waves without a surviving blocked∩landed reading is unscanned; prior-escape counts are therefore lower bounds.
- **Censoring.** 12/13 seats are retained at the probe, so all retained-seat statistics are lower bounds at ~18:43Z, not final states. One probe instant; seat states between probes are invisible. git40's blocked-row age at probe is a censored lower bound (>=18952 s, best-effort ≈35900 s), not a point.
- **Gap-only citations.** The wave-28 pass card (`studies/git31-verdict-cluster-timing-wave28-1214.md`, 2026-12-14), the FIX-recovery reading (`studies/git48-fix-landed-recovery-wave28-1214.md`, 2026-12-14), the claim-age distribution (`studies/git39-seat-claim-age-distribution-wave28-1214.md`, 2026-12-14), the claimed-to-land cycle time (`studies/git37-claimed-to-land-cycle-time-wave28-1214.md`, 2026-12-14), the verdict ordering (`studies/git35-verdict-wave28-ordering-1214.md`, 2026-12-14) and the seat pace (`studies/git25-...-wave28`, 2026-12-14) are cited gap-only; none is re-derived here and no per-row data from them is pooled into this file's denominators.
- **Scope.** Fleet repo only; one new study file; no engine/bot code, keys, account ids, or network. The per-seat land order inside P28 beyond git40's position 6, and git40's hub LANDED instant, are out of scope.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py` (read 2026-12-14): tool sources within 60 days of 2026-12-14; method sources within 2 years; proven math any age. Every file cited below was verified present in this checkout on 2026-12-14.

| # | Source | Date | Use |
|---|---|---|---|
| S1 | This row's brief (t_261214184342966aea): probe ~2026-12-14T18:43Z; claimed20/todo26/blocked13; blocked13 = git1,2,9,10,13,14,16,19,21,24,27,40,42; doubles git1,2,9,10,13,14,16,19,21,24,27,41,42; zero-open git25,31,35,37,39,40,48,50; "verified limit100 at probe"; scoped landed >=1786 | 2026-12-14 | Tier-B cohort, B13, Z, outcome table |
| S2 | `studies/git40-blocked-seat-recovery-wave15-1214.md` (fill3 cycle408): same-cohort sibling — 2/13 escaped by land at wave-15 (git14, git40), 0/13 resolved, blocked row held, round-4 HELP stamp 08:44:34Z, post-probe refill t_261214141100335d2d filed 14:11:00Z | 2026-12-14 | git40 escape #2, blocked-row age, refill filing |
| S3 | `studies/git9-blocked-seat-recovery-wave12-1214.md`: wave-12 outcome — 1/13 escaped (git40), endpoint labels, land-share | 2026-12-14 | git40 escape #1; endpoint labels |
| S4 | `studies/git40-help-escape-resolution-rate-wave12-1214.md:66-70,147,185`: resolution defined strictly by own LANDED flip; round-4 HELP stamp 08:44:34Z; wave-12 route | 2026-12-14 | Resolution definition; git40 age and repeat-route case |
| S5 | `studies/git31-verdict-cluster-timing-wave28-1214.md` (gap-only): wave-28 pass card — 16 landings 18:28:38Z-18:29:30Z, 52 s, seats table, git40 at position 6 (commit `ecca11e`, 18:28:53Z); not re-derived | 2026-12-14 | P28 membership, git40's landing position and time |
| S6 | `studies/git39-seat-claim-age-distribution-wave28-1214.md` (gap-only): wave-28 probe mix claimed20/todo26/blocked13, zero-open eight seats; not re-derived | 2026-12-14 | Probe mix; zero-open set |
| S7 | `studies/git48-fix-landed-recovery-wave28-1214.md` (gap-only): wave-28 FIX recovery reading; not re-derived | 2026-12-14 | Gap-only citation (FIX recovery not this file's facet) |
| S8 | `tests/test_git14_blocked_plus_landed_seat_1214.py:161-164,305-307`: probe 09:19:06Z, blocked11, batch 09:16:11-23Z, escapees {git14, git16} 2/11 = 18.2% | 2026-12-14 | Earliest escape-history event; zero-open∩blocked reading |
| S9 | `studies/git21-blocked-seat-recovery-wave6-1214.md`: wave-6 — blocked12, escapees {git2, git21, git24} 3/12 = 25.0% | 2026-12-14 | Escape-history panel |
| S10 | `studies/git14-help-escape-resolution-rate-wave8-1214.md`: wave-8 — blocked12, escape set {git1, git13, git14} 3/12 by set arithmetic | 2026-12-14 | Escape-history panel |
| S11 | `studies/help-release-outcomes-1210.md:24-27`: 11/11 decisive rows landed 2026-12-11T00:17:08Z-00:17:56Z; git36 23:56:10Z HELP → 00:06:55Z DECIDED → 00:17:08Z LANDED = 1258 s | 2026-12-11 | The only historical resolution mechanism |
| S12 | `studies/git34-pool-health-help-escalation-1212.md:11,36-38`: 7 rows blocked since 2026-12-11T11:28Z still blocked at census 2026-12-12T10:24:31Z, ages 22.92-22.94 h | 2026-12-12 | Waiting/re-posting rejects (0/7 by 22.9 h) |
| S13 | `tests/test_help_blocked_release_1210.py:139,147` + `studies/blocked-to-todo-migration-1210.md:59-73`: seat-free ≠ row-released; status vs note gauges | 2026-12-11 | Two-gauge term; rejects auto-release |
| S14 | `studies/git22-zero-open-seat-detector-1210.md:25`: open = todo+claimed+running; a blocked row is not open | 2026-12-10 | Zero-open gate definition |
| S15 | `studies/git11-claimed-to-land-cycle-time-wave8-1214.md:139`: fill size = zero-open count | 2026-12-14 | The refill loop's gate |
| S16 | `burst/KIT_PREAMBLE.txt:19` (H01): "a READY or blocked row frees its seat, not its assignee" | 2026-12-14 (read) | Rule under test |
| S17 | `burst/supervisor.py:102-106`: `notes_of` keeps `by`+note, drops the event `at` | 2026-12-14 (read) | Why hub instants are unscanned |
| S18 | `tools/study_freshness_check.py`: age classes (tool 60 d, method 2 y) | 2026-12-10 | Dating rules |
| S19 | `git log` in this clone: commit `ecca11e` 2026-12-14T13:28:53-05:00 (=18:28:53Z) for row t_261214141100335d2d (filed 14:11:00Z); all 16 wave-28 commits ancestors of HEAD `606b1c1` | 2026-12-14 | Tier-M provenance; git40's wave-28 landing |

Proven math (flagged, not counted): set intersection and difference (B13 ∩ Z = {git40}; B13 ∩ doubles = 11; B13 \ doubles = {git14, git40}); prior-escape panel counts (8/13 escaped, 5/13 never; max 3 = git14 and git40); median of stated ns; censoring as lower bound; interval arithmetic (18948-18952, 2672-2689, 35059, ≈35900, ≈16107-16111, ≈16900+ s); rates (1/13 = 7.7%, 2/13 = 15.4%, 12/13 = 92.3%, 1/1 = 100%, 0/12 = 0%, 1/8 = 12.5%, 0/5 = 0%, 1/2 = 50%, 1/16 = 6.25%); flow conservation (stock 11→13 = +2 entries − 0 exits; 13/13 retained at all five probes).

In-threshold tally: 19 dated source rows, 2026-12-10 to 2026-12-14 (tool rows within 60 days of 2026-12-14; method rows within 2 years).

## CHECK

```sh
test -f studies/git40-blocked-seat-recovery-wave28-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git40-blocked-seat-recovery-wave28-1214.md) -ge 5 && python3 -m pytest -q
```

Freshness: `python3 tools/study_freshness_check.py studies/git40-blocked-seat-recovery-wave28-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this study file added by this row; the pre-existing harness `opencode.json` edit is restored to HEAD at the end and never staged.

## FILES

studies/git40-blocked-seat-recovery-wave28-1214.md (new, this file only)
