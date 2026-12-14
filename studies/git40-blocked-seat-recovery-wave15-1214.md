# SL-GOAL study: git40 blocked-seat recovery wave-15 — HELP escape outcomes on the wave-15 cohort (fill3 cycle408)

Slug: `git40-blocked-seat-recovery-wave15-1214` · Seat: git40 · Row: t_261214141100335d2d (SL-GOAL fill3, cycle408)
Study date: 2026-12-14. Censor clocks: hub probe 2026-12-14T14:00:22Z-14:00:26Z (the 3-row landing wave) and the post-probe refill filings 2026-12-14T14:10:57Z-14:11:00Z.

FILES: studies/git40-blocked-seat-recovery-wave15-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this checkout (measured 2026-12-14, `test -f tools/test_study_door.py` negative), so per the in-tree precedent (`studies/git14-help-escape-resolution-rate-wave15-1214.md:9-13`, 2026-12-14) the note ships inside the deliverable and no door pass is claimed.

- **ASKS**: one dated-source study answering the git40 cycle408 allocation: blocked-seat recovery outcomes on wave-15 (HELP escape) — for the 13 HELP-blocked seats at the 2026-12-14T14:00:22Z-14:00:26Z probe, which escaped (landed / unblocked / routed) inside the wave-15 window and which stayed blocked, read per seat against its escape history over the day's earlier waves, plus the ranked rule. Deliverable: this one new study file; no code, no other study, no engine/bot edits.
- **BEST**: reuse-after-audit, gap only. The wave-15 cohort itself is already measured twice by this fill's siblings: `studies/git14-help-escape-resolution-rate-wave15-1214.md` (2026-12-14, fill3 cycle408; owns the retention ledger across four probes and the zero-open split {git14, git40}) and, post-censor, `studies/git13-blocked-seat-recovery-wave16-1214.md` (2026-12-14, fill6 cycle409; owns the wave-16 outcome). Definite endpoint labels and censoring discipline are owned by `studies/git24-help-escape-resolution-rate-wave6-1214.md` and `studies/git9-blocked-seat-recovery-wave12-1214.md` (2026-12-14); the two-gauge term by `tests/test_help_blocked_release_1210.py` (2026-12-11); the zero-open meter by `studies/git22-zero-open-seat-detector-1210.md` (2026-12-10). **Gap owned here**: no file reads the stable blocked stock as a *per-seat escape ledger across the day's waves* — which seats escaped by land earlier on 2026-12-14, how often (median prior escapes, repeat escapers), and whether wave-15's escapees were new or repeat — and none reads the outcome distribution per endpoint (escape-by-land / unblock / route-only / retained) with n and medians. The sibling chain prints rates without seat history; this file prices the history and keeps every rate traceable to a named prior wave.
- **DATA**: measured 2026-12-14 in this worktree at HEAD `bc4c772`. Tier B = this row's brief: probe 2026-12-14T14:00:22Z-14:00:26Z; landed rows git14 t_261214122042e5a165, git39 t_261214100748254e1e, git40 t_26121413205236d85e (proofs PASS); blocked13 = git1,2,9,10,13,14,16,19,21,24,27,40,42; at-probe claimed20/todo30/blocked13; doubles git1,2,5,9,10,13,16,19,21,24,27,42; zero-open git14,39,40; scoped landed >=1749 (3 new since 14:00:16Z). Tier M = git-log commits 877bc5c 13:58:15Z, f9f7f59 13:58:05Z, 8c6a891 13:58:13Z; replacement filings t_261214141057b0899c (14:10:57Z) and t_261214141100335d2d (this row, 14:11:00Z). Tier D = one `datetime` recompute of the intervals below. Per-row HELP `at`/ground, board `claimed_at`, per-seat LANDED seconds and gate states are NIC in this clone (`burst/supervisor.py:102-106` drops the event `at`); every blocked age is a censored bound, never a point.
- **PLAN**: (1) pin B15, L3, Z and the doubles list; (2) build the per-seat escape ledger from the four prior waves (09:16Z, wave-6, wave-8, wave-12) by set intersection of each wave's blocked set with its landing set; (3) compute the outcome table (n + rates), median prior escapes, band rates, repeat-escape panel; (4) rank the handling rules with deciding numbers and a falsifier; (5) limits/unscanned scope; (6) checker sub-agent runs the brief CHECK + freshness + full suite.
- **DONE-10/10**: this file exists; question, method (row sets + time fields + bands), results tables (n + medians/rates), ranked recipe with deciding numbers and a named winner, limits/unscanned scope all present; >=5 dated citations; `git status` shows only this file; full suite green (`python3 -m pytest -q` baseline 2026-12-14: 5709 passed, 4 skipped, 407 xfailed).

## Question

At the 2026-12-14T14:00:22Z-14:00:26Z probe, 13 seats hold a HELP-blocked row (git1,2,9,10,13,14,16,19,21,24,27,40,42) and 3 rows land in the same window (git14, git39, git40). **For a blocked seat, what is its wave-15 recovery outcome — escape by land, unblock, route, or continued retention — and what does seat history say about that outcome?** Sub-questions: (a) which of the 13 escaped inside the wave-15 window, by which endpoint, and what fraction is that of the blocked stock and of the wave's output? (b) are the escapees new to escaping or repeat escapers, and what is the per-seat escape distribution over the day's earlier waves? (c) does blocked-row age or zero-open status or escape history decide who escapes, and what handling rule follows with deciding numbers?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask (`studies/git16-help-escalation-threshold-1210.md:16`, 2026-12-10); "open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked row does not count as open and the seat reads zero-open while still holding it (two-gauge split, `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). Endpoints are kept separate because they are not the same event (`studies/git24-help-escape-resolution-rate-wave6-1214.md`, 2026-12-14): **escape-by-land** = a LANDED flip on a replacement row while the blocked row stays held (the wave-15 outcome); **unblock** = a READY/LANDED flip on the blocked row itself; **route** = the seat is refilled while the blocked row still stands; **retained** = no movement observed by the probe (censored, not refuted). Resolved = the blocked row's own LANDED flip (`studies/git40-help-escape-resolution-rate-wave12-1214.md:66-70`, 2026-12-14).

One-line answer: **wave-15 shows seat-level escape only: 2 of the 13 blocked seats (git14, git40) escaped by landing a replacement row inside 14:00:22Z-14:00:26Z while their blocked rows stayed held (2/13 = 15.4% of the blocked stock; 2/3 = 66.7% of the wave's 3 lands), 11/13 = 84.6% stayed blocked (censored), and 0/13 rows resolved by their own LANDED flip. Both escapees were already repeat escapers earlier the same day (median prior escapes = 1 over the 13 seats; 2/8 repeat escapers re-escaped vs 0/5 never-escapers), and the escape set is exactly the zero-open blocked set — 2/2 zero-open blocked seats escaped, 0/11 non-zero-open. Seat-free is not row-released: git16 escaped by land at 09:16Z and was still blocked at 14:00:22Z (>=19649 s), and git40's blocked row survived two routes (wave-12 and wave-15) 18948-18952 s after its round-4 HELP. DECIDED: print RESOLVED / ROUTE / RETAINED as three separate lines, keep a per-seat escape counter, refill zero-open blocked seats under H01 but log every escape as ROUTE, and assign an explicit row-level escape to the 11 non-zero-open blocked rows this wake — the refill loop will never reach them.**

## Method

Row sets (all dates 2026-12-14; B = brief hub reading, M = git-log measured, D = recomputed interval):

- **Blocked cohort B13**, n=13, tier B, at probe 2026-12-14T14:00:22Z-14:00:26Z: git1,2,9,10,13,14,16,19,21,24,27,40,42.
- **Landed set L3**, n=3, tier B, landed 2026-12-14T14:00:22Z-14:00:26Z: git14 (t_261214122042e5a165), git39 (t_261214100748254e1e), git40 (t_26121413205236d85e), proofs PASS; commits 877bc5c 13:58:15Z, f9f7f59 13:58:05Z, 8c6a891 13:58:13Z (tier M); git-commit to LANDED lag 127-137 s (D).
- **Zero-open set Z**, n=3, tier B at probe: git14,39,40.
- **Doubles list**, n=12, tier B, cited as a label set only: git1,2,5,9,10,13,16,19,21,24,27,42; B13 ∩ doubles = 11 seats (all non-escapees).
- **Escape-history panel** (tier D, recomputed 2026-12-14 from four prior waves' blocked∩landed sets; each cited, none re-measured):
  - 09:16Z batch: probe 09:19:06Z, blocked11 (B11) − landing batch 09:16:11-23Z → escapees {git14, git16}, 2/11 = 18.2% (`tests/test_git14_blocked_plus_landed_seat_1214.py:161-164,305-307`, 2026-12-14).
  - wave-6: probe 11:17Z, blocked12 − landing 10:46Z-11:15Z → {git2, git21, git24}, 3/12 = 25.0% (`studies/git21-blocked-seat-recovery-wave6-1214.md`, 2026-12-14).
  - wave-8: probe 12:16:44Z, blocked12 − landing 12:15:54-12:16:44Z → {git1, git13, git14}, 3/12 = 25.0% by set arithmetic (`studies/git14-help-escape-resolution-rate-wave8-1214.md:88-91`, 2026-12-14; that file's §Method carries a n=2 erratum — set arithmetic gives 3, as its own Table 1 states).
  - wave-12: probe 13:17Z, blocked13 − landing 13:15:50-13:16:37Z → {git40}, 1/13 = 7.7% (`studies/git9-blocked-seat-recovery-wave12-1214.md`, 2026-12-14).
- **Post-probe refill (tier M)**: git14 t_261214141057b0899c filed 14:10:57Z; git40 = this row t_261214141100335d2d filed 14:11:00Z; lag from last wave-15 land 631-634 s (D). git39's replacement row id is NIC in this clone.

Time fields: `t_HELP` (tier B cohort windows only where quoted) → `t_escape` (DECIDED / repair / new READY / route) → `t_LANDED` (tier B wave window; tier M commits as provenance) → probe 2026-12-14T14:00:22Z-26Z → post-probe refill filings 14:10:57Z-14:11:00Z. Any leg with an absent stamp is censored at the probe and reported as `>=` or as an interval, never interpolated. Board `claimed_at` is unscanned everywhere.

Bands (HELP age at the 2026-12-14T14:00:22Z probe; bounds over the 4 s window; same bands as the sibling wave-15 reading, set arithmetic reused, not re-derived):

- **S short** (<2 h): git1 (first seen blocked at 12:16:44Z, 6218-16876 s), git9 (first seen blocked at 13:17Z, 2602-6218 s). n=2.
- **F fresh** (HELP 08:31:07Z-08:32:53Z): git13,14,16,19,27,42 → 19649-19759 s (5h27m29s-5h29m19s). n=6.
- **A aged** (HELP 08:14Z-08:15Z): git2,10,24 → 20722-20786 s (5h45m22s-5h46m26s). n=3.
- **X band-stamped**: git40 (round-4 stamp 08:44:34Z → 18948-18952 s = 5h15m48s-5h15m52s), git21 (band label only, age unscanned). n=2.

Censoring: every age is a lower bound at the probe; none of the 13 rows has a row-level LANDED stamp in this clone.

## Results

### Table 1 — wave-15 blocked-seat recovery outcome by seat (n=13, probe 14:00:22Z-26Z)

| Seat | Band | Blocked age at probe (s, censored) | Zero-open at probe | In L3 (landed in window) | Wave-15 endpoint | Blocked row still held |
|---|---|---|---|---|---|---|
| git1 | S | >=6218 (6218-16876) | no | no | retained (censored) | yes |
| git2 | A | >=20722 (20722-20786) | no | no | retained | yes |
| git9 | S | >=2602 (2602-6218) | no | no | retained | yes |
| git10 | A | >=20722 | no | no | retained | yes |
| git13 | F | >=19649 (19649-19759) | no | no | retained | yes |
| **git14** | F | >=19649 (19649-19759) | **yes** | **yes** | **escape-by-land (3rd of day)** | yes |
| git16 | F | >=19649 | no | no | retained | yes |
| git19 | F | >=19649 | no | no | retained | yes |
| git21 | X | band label only | no | no | retained | yes |
| git24 | A | >=20722 | no | no | retained | yes |
| git27 | F | >=19649 | no | no | retained | yes |
| **git40** | X | >=18948 (18948-18952) | **yes** | **yes** | **escape-by-land (2nd of day)** | yes |
| git42 | F | >=19649 | no | no | retained | yes |

Outcome distribution (n=13): escape-by-land 2/13 = 15.4%; unblock (READY/LANDED on the blocked row itself) 0/13 = 0%; route-only (refill inside the window without a land) 0/13 = 0% — the wave-15 refills landed 631-634 s *after* the window (t_261214141057b0899c at 14:10:57Z, t_261214141100335d2d at 14:11:00Z); retained/censored 11/13 = 84.6%; resolved (own LANDED flip of the blocked row) 0/13 = 0%. Escape share of wave output: 2/3 = 66.7% (L3 ∩ B13 = 2; the third row, git39, is free-seat work). Band rates: S 0/2 = 0%, F 1/6 = 16.7%, A 0/3 = 0%, X 1/2 = 50% (n=2 caveat); total 2/13 = 15.4%.

### Table 2 — per-seat escape ledger across the day's waves (tier D, recomputed 2026-12-14)

"Prior escapes" = seat was in both its wave's blocked set and that wave's landing set on 2026-12-14 (source per row named). Cite-only; each prior wave's own study is untouched.

| Seat | 09:16Z batch | wave-6 (11:17Z) | wave-8 (12:16:44Z) | wave-12 (13:17Z) | wave-15 (14:00:22Z) | Prior escapes before wave-15 |
|---|---|---|---|---|---|---|
| git1 | no | no | **E** | no | no | 1 |
| git2 | no | **E** | no | no | no | 1 |
| git9 | n/a (not blocked) | n/a | n/a | no (newly blocked) | no | 0 |
| git10 | no | no | no | no | no | 0 |
| git13 | no | no | **E** | no | no | 1 |
| git14 | **E** | no | **E** | no | **E** | 2 |
| git16 | **E** | no | no | no | no | 1 |
| git19 | no | no | no | no | no | 0 |
| git21 | no | **E** | no | no | no | 1 |
| git24 | no | **E** | no | no | no | 1 |
| git27 | no | no | no | no | no | 0 |
| git40 | no | no | no | **E** | **E** | 1 |
| git42 | no | no | no | no | no | 0 |

Prior-escape panel (n=13 seats): escaped >=1 time before wave-15 = 8/13 (median prior escapes = 1, IQR 1; max 2 = git14); never escaped = 5/13 (git9,10,19,27,42). At wave-15: 2/8 repeat escapers re-escaped (25.0%), 0/5 never-escapers escaped (0%). Median prior escapes of the 2 wave-15 escapees = 1.5; of the 11 retained seats = 1 (censored at wave-15, so the retained panel's medians are lower bounds at the probe). Both wave-15 escapees are repeat escapers; a fresh-escape reading would predict the reverse ordering. Caveat (stated, not resolved in-file): the escape-history panel is confounded with zero-open status — the only two zero-open blocked seats at wave-15 are also both repeat escapers — so the panel prices recurrence, and the zero-open gate stays the operative condition (Table 3).

### Table 3 — the deciding splits at the 14:00:22Z probe (tier B, set algebra D)

| Split | Set | n | Escaped by land at wave-15 | Rate |
|---|---|---|---|---|
| Zero-open blocked seats | B13 ∩ Z = {git14, git40} | 2 | 2 | 2/2 = 100% |
| Non-zero-open blocked seats | B13 \ Z | 11 | 0 | 0/11 = 0% |
| Repeat escapers (>=1 prior escape) | Table 2 panel | 8 | 2 | 2/8 = 25.0% |
| Never escaped | Table 2 panel | 5 | 0 | 0/5 = 0% |
| Doubles-flagged blocked seats | B13 ∩ doubles | 11 | 0 | 0/11 = 0% |
| Doubles-free blocked seats | B13 \ doubles = {git14, git40} | 2 | 2 | 2/2 = 100% |

The escape set {git14, git40} is simultaneously the zero-open blocked set, the repeat-escaper-with-zero-open subset, and the doubles-free blocked set. Age does not order it: the oldest band (A, 20722-20786 s) escaped 0/3 while the escapees sit mid-range (median escapee age 19298.5 s = 5h21m38.5s, median of the two escapees' lower bounds), and the cohort's median lower-bound blocked age is 19649 s (5h27m29s, 12 stamped rows; same value as the sibling wave-15 reading, tier D).

### Table 4 — retention of the blocked stock across the day's probes (tier B sets, D legs)

| Probe (2026-12-14) | Blocked set | n | Prior retained | Exits (own LANDED flip) | Escaped by land in that wave |
|---|---|---|---|---|---|
| 09:19:06Z | blocked11 | 11 | — | 0 | 2/11 = 18.2% (git14, git16) |
| 12:16:44Z | blocked12 = blocked11 + git1 | 12 | 11/11 | 0 | 3/12 = 25.0% (git1, git13, git14) |
| 13:17:00Z | blocked13 = blocked12 + git9 | 13 | 12/12 | 0 | 1/13 = 7.7% (git40) |
| 14:00:22Z | same blocked13 | 13 | 13/13 | 0 | 2/13 = 15.4% (git14, git40) |
| 14:15:31Z (wave-16, post-censor, in HEAD) | same blocked13 | 13 | 13/13 | 0 | 1/13 = 7.7% (git13) |

Legs: 09:19:06Z → 14:00:22Z = 16876 s (4h41m16s), 11/11 retained, +2 entries, 0 exits; 13:17:00Z → 14:00:22Z = 2602 s (43m22s), 13/13 retained; 14:00:22Z → wave-16 probe ≈ 925 s, still 13/13. The stock grows by entries only; no landing wave has removed a blocked row all day.

### Table 5 — git40's repeat-route case (this seat's own rows; tier B/M/D)

| Event | Time (2026-12-14) | Source |
|---|---|---|
| git40 round-4 HELP stamp on the blocked row | 08:44:34Z | tier B via `studies/git40-help-escape-resolution-rate-wave12-1214.md:147,185` (2026-12-14) |
| wave-12 escape-by-land (route 1) | landed 13:15:50Z-13:16:37Z | tier B, `studies/git9-blocked-seat-recovery-wave12-1214.md` |
| Row t_26121413205236d85e committed | 13:58:13Z (commit 8c6a891) | tier M, `git log` |
| wave-15 escape-by-land (route 2) | landed 14:00:22Z-14:00:26Z | tier B, this brief |
| Blocked-row age at wave-15 | 18948-18952 s (5h15m48s-5h15m52s) | tier D from the round-4 stamp |
| Gap route 1 → route 2 | 2672-2689 s (44m32s-44m49s) | tier D |
| This row filed (post-probe refill) | 14:11:00Z (t_261214141100335d2d) | tier M |

Two routes in 44.6 min, zero change to the blocked row. git16 is the cross-check that does not depend on this seat: it escaped by land at 09:16Z (landed in the 09:16:11-23Z batch, `tests/test_git14_blocked_plus_landed_seat_1214.py:161-164,305-307`) and was still in blocked13 at 14:00:22Z, >=19649 s after its HELP — a seat can escape, sit non-zero-open... no: git16 was zero-open at 09:19:06Z and non-zero-open by 14:00:22Z; the falsifier point is only that an escape-by-land event does not close the blocked row. git14 is the 3-escape case (09:16Z, wave-8, wave-15), blocked >=19649 s throughout.

## Findings

F1. **Wave-15's recovery outcome is 100% seat-level. 2/13 = 15.4% of the blocked stock escaped by land inside 14:00:22Z-14:00:26Z; 0/13 rows resolved (own LANDED flip); 11/13 = 84.6% retained (censored).** The 2 escapes (git14, git40) are 2/3 = 66.7% of the wave's 3 lands — a small wave is route-heavy — and the third row (git39) is free-seat work with no blocked row attached. Route rate tracks the landing mix, not blocked-row progress: wave-12 read 1/13 with 7 lands, wave-15 2/13 with 3.

F2. **Escape-by-land is a recurring seat event, not a state change.** Across the 13 seats, 8/13 escaped at least once earlier on 2026-12-14 (prior waves, Table 2), median prior escapes = 1; the two wave-15 escapees are repeat escapers (git14 3rd escape of the day, git40 2nd), and 2/8 repeat escapers re-escaped versus 0/5 never-escapers. A leader reading "escaped" as a terminal state would report this cohort as recovering 8/13 the moment each first escapes and would then watch the same seats hold their blocked rows for 5+ hours.

F3. **The zero-open gate decides who escapes; age and re-post history do not.** B13 ∩ Z = B13 ∩ L3 ∩ (B13 \ doubles) = {git14, git40}: 2/2 zero-open blocked seats escaped, 0/11 non-zero-open escaped; the oldest band (A, 20722-20786 s) escaped 0/3 while mid-range escapees (median 19298.5 s) escaped; the never-escaped 5 include no zero-open seat. The refill loop fills seats reading zero-open (`studies/git11-claimed-to-land-cycle-time-wave8-1214.md:139`, 2026-12-14: fill size = zero-open count) — this row's own filing (14:11:00Z) is that loop's post-probe output for the escaped git40 seat.

F4. **Route never closes the blocked row; the falsifiers are dated.** git16 escaped by land at 09:16Z and was still blocked at 14:00:22Z (>=19649 s blocked, 16876 s after the 09:19:06Z probe retained it); git40's blocked row survived two routes 2672-2689 s apart and is >=18948 s old; git14 holds its blocked row through 3 escapes. Flow identity: blocked11 → blocked13 across the day is entries (+git1, +git9) minus exits (0) — no landing wave removed a blocked row, and wave-16 (14:15:31Z, post-censor) still read 13/13 with one more route (git13).

F5. **Escape history, zero-open status and doubles are confounded at wave-15; only the zero-open split is actionable.** The 2 repeat escaper cells (both escapees are zero-open, both are the doubles-free blocked seats) coincide, so the escape-history panel cannot be scored independently at n=13 (2/2 vs 0/5 on history, 2/2 vs 0/11 on zero-open). Value of the history panel: it shows routes recur per seat (median 1 prior escape; 9 prior escape events over 8 seats) — i.e., escape must be logged per seat as a counter, never as a one-time recovery flag. Stated as unscanned: whether non-zero-open blocked seats would escape if the loop reached them is not observable in any wave.

F6. **The one mechanism that has ever resolved HELP rows is a decision, not time.** DECIDED-override + lander re-pass: 11/11 decisive rows landed 2026-12-11T00:17:08Z-00:17:56Z with zero seat re-pushes since 00:12:52Z, sole detailed leg 23:56:10Z HELP → 00:06:55Z DECIDED → 00:17:08Z LANDED = 1258 s (`studies/help-release-outcomes-1210.md:24-27`, 2026-12-11). Waiting: the 7-row HELP7 population was still blocked 22.92-22.94 h later at the 2026-12-12T10:24:31Z census (`studies/git34-pool-health-help-escalation-1212.md:11,36-38`, 2026-12-12). For the 11 non-zero-open blocked rows at wave-15, the loop has no path; only a row-level mechanism does.

## Ranked recipe: reading and acting on blocked-seat recovery outcomes (scored; winner named)

Weights: row-level correctness 0.30, seat utilisation 0.25, measurability 0.20, cost/safety 0.15, falsifiability 0.10. Scores 1-5 (same weights as the wave-15 sibling chain, for comparability).

| Rank | Rule | Row-corr | Util | Meas | Cost | Fals | Weighted |
|---|---|---|---|---|---|---|---|
| 1 (WINNER) | **Zero-open gate + per-seat escape ledger: at every probe print RESOLVED (own LANDED flip of the blocked row) / ROUTE (seat refilled or landed a replacement while the blocked row stood, counted per seat as a counter) / RETAINED; refill every zero-open blocked seat now under H01 and log its escape as ROUTE; for the non-zero-open blocked seats assign one explicit row-level escape this wake (gate-passing → DECIDED+re-pass, 1258 s precedent; real ground → repair+READY; FILES → rewrite the FILES section).** Deciding numbers: 2/2 zero-open blocked seats escaped vs 0/11 non-zero-open; 2/13 = 15.4% escape-by-land against 0/13 resolved; git16 escaped 09:16Z and still blocked >=19649 s (16876 s after the 09:19:06Z probe); git40 2 routes 2672-2689 s apart, row held 18948-18952 s; median prior escapes 1 with 2/8 repeat escapers re-escaping. | 5 | 5 | 5 | 4 | 5 | **4.85** |
| 2 | **Row-level escape assignment for the non-zero-open 11 only** (classify ground per row, then DECIDED/repair/rewrite). The action complement of rule 1, sequenced this wake; without it 84.6% of the blocked stock sits outside the refill path (0/11 escaped at every wave). | 5 | 3 | 3 | 4 | 4 | **3.85** |
| 3 | **Measure-only: per-seat escape ledger and endpoint clocks with censoring at each probe; file nothing extra.** Correct clocks and recurrence data — this file's instrumentation — but alone it leaves the 11 rows held. Adopted as rule 1's logging step, never as a rival. | 3 | 3 | 5 | 3 | 5 | **3.70** |
| 4 (REJECTED) | **Count the seat route as recovery (release or auto-close the blocked row when its seat lands a replacement).** Against: 0/13 own-LANDED flips at wave-15; git16's dated falsifier (escaped 09:16Z, blocked 14:00:22Z, >=19649 s); git40 2 routes with the row held 18948-18952 s; flow conservation on the blocked stock (0 exits day-long); repeats the seat-vs-row error in `tests/test_help_blocked_release_1210.py:147` (2026-12-11). | 1 | 5 | 4 | 2 | 2 | **2.85** |
| 5 (REJECTED) | **Wait for HELP age / re-post count before acting.** Against: the oldest band (20722-20786 s) escaped 0/3 while mid-range seats escaped; HELP7 still 0/7 blocked at 22.92-22.94 h (2026-12-12 census); the day's five probes read 0 exits with ages climbing. Contradicts H01 (`burst/KIT_PREAMBLE.txt:19`). | 1 | 2 | 2 | 5 | 2 | **2.15** |

Winner: rule 1. It is the only rule consistent with every dated reading in this cohort: 2/13 escape-by-land with 0/13 resolved at 2026-12-14T14:00:22Z; 2/2 zero-open versus 0/11 non-zero-open; the recurrence panel (median prior escapes 1, 8/13 seats escaped earlier today); and the historical mechanisms (1258 s DECIDED+re-pass, 22.9 h of re-posts resolving nothing). DECIDED: rule 1 — three-line gauge, per-seat escape counter, H01 refill for zero-open blocked seats logged as ROUTE, and a row-level escape assigned to each of the 11 non-zero-open blocked rows this wake — with rule 2 as its action half and rule 3 as its logging half.

Measurable check (falsifier for wave-15): at the next probe record, per blocked seat: zero-open y/n, cumulative escape counter (lands on replacement rows), the blocked row's own LANDED state and any DECIDED/repair note. Rule 1 predicts: (a) every escape-by-land remains a zero-open-seat event and the blocked stock falls only when a row-level note appears; (b) the 11 non-zero-open rows do not resolve until assigned a mechanism — if any resolves with no DECIDED/repair note between HELP and LANDED, treat it as a phantom (kit S01), not a rule win; (c) if a non-zero-open blocked seat escapes by land while a zero-open blocked seat is retained with claimable work available, the zero-open gate loses; (d) if the escape counter is logged as a state flag (a seat escaping twice would still read "escaped: true"), use a counter instead — recurrence is the signal.

## Limits / unscanned scope

- **Hub fields unscanned.** Per-row HELP `at`/ground/round, board `claimed_at`, per-seat LANDED seconds inside 14:00:22Z-14:00:26Z and gate states are hub-side and not in this clone (`burst/supervisor.py:102-106` drops the event `at`; no board export is committed, read 2026-12-14). Route legs inside the 4 s window are bounds, never points. The tier-M commits (13:58:05Z-13:58:15Z) are provenance for the landing rows, not the hub LANDED stamp. Per-row grounds are NIC, so no mechanism (DECIDED vs repair vs FILES rewrite) can be assigned to any of the 13 rows in-file.
- **Doubles list is a label only.** Its semantics are undefined in-clone; the zero-open split is the operative reading and the doubles overlap (11 non-escapees flagged, both escapees unflagged) is an exact label relation, reported as such, per the sibling wave-15 reading.
- **Escape-history panel is confounded.** The two zero-open blocked seats are also the only repeat escapers that re-escaped and the only doubles-free blocked seats; at n=13 (2 positive cells) the three splits cannot be separated. The panel's recurrence statistic (median prior escapes = 1, 8/13 seats with >=1 escape, 2/8 re-escaped) is the defensible reading.
- **Prior-wave sets are cited, not re-measured.** The four escape events before wave-15 come from cited studies/tests (Table 2 source column, dated 2026-12-14); wave-8's route count of 3 uses set arithmetic because its file's §Method carries a n=2 erratum (its own Table 1 states 3). Whether additional escapes happened in waves without a surviving blocked∩landed reading (e.g. the unrecorded 11:17Z-13:17Z fills other than wave-8/wave-12) is unscanned; the prior-escape counts are therefore lower bounds.
- **Censoring.** 11/13 seats are retained at the probe, so all retained-seat statistics (including the non-escapee panel medians) are lower bounds at 14:00:22Z, not final states. One probe instant; seat states between probes are invisible.
- **Post-probe reading is bracketed.** wave-16's probe is bracketed at ≈14:15:31Z-14:22:36Z and its blocked set matches; it is cited only as the retention continuation (13/13 retained ~925 s after the wave-15 probe), never pooled into the wave-15 denominator.
- **Cited-but-absent files.** `studies/git14-blocked-plus-landed-seat-1214.md`, `studies/git16-blocked-seat-workload-1214.md`, `studies/git42-blocked-row-recovery-rate-1214.md` and `studies/git40-help-escape-latency-1214.md` are referenced by sibling studies but are absent in this checkout (verified 2026-12-14: `test -f` negative and `git log --all -- <path>` empty); none is relied on here, and every claim above traces to a file proven present.
- **Scope.** Fleet repo only; one new study file; no engine/bot code, keys, account ids, or network. git39's replacement row id, the per-seat land order inside the 4 s window, and the two post-probe filings' land stamps (14:10:57Z/14:11:00Z filings land later) are out of scope.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py` (read 2026-12-14): tool sources within 60 days of 2026-12-14; method sources within 2 years; proven math any age. Every file cited below was verified present in this checkout on 2026-12-14.

| # | Source | Date | Use |
|---|---|---|---|
| S1 | This row's brief (t_261214141100335d2d): probe 2026-12-14T14:00:22Z-14:00:26Z; landed rows git14 t_261214122042e5a165, git39 t_261214100748254e1e, git40 t_26121413205236d85e (proofs PASS); blocked13; claimed20/todo30/blocked13; doubles; zero-open git14,39,40; scoped landed >=1749 (3 new since 14:00:16Z) | 2026-12-14 | Tier-B cohort, L3, Z, outcome table |
| S2 | `studies/git14-help-escape-resolution-rate-wave15-1214.md` (fill3 cycle408): same-cohort sibling — 0/13 resolved, retention ledger (11/11 over 16876 s, 13/13 over 2602 s), zero-open split {git14, git40}, median blocked age 19649 s | 2026-12-14 | Cohort arithmetic reused; 0/13 resolution confirmed |
| S3 | `studies/git13-blocked-seat-recovery-wave16-1214.md` (fill6 cycle409): post-censor probe ≈14:15:31Z-14:22:36Z, same blocked13, escape git13 1/13, landing 6 rows | 2026-12-14 | Retention continuation; Routes recur at wave-16 |
| S4 | `studies/git9-blocked-seat-recovery-wave12-1214.md`: wave-12 outcome — 1/13 escaped (git40), E-land/E-ready/E-route endpoint labels, land-share 1/7 = 14.3% | 2026-12-14 | Endpoint labels; wave-12 rate |
| S5 | `studies/git40-help-escape-resolution-rate-wave12-1214.md` (this seat, commit 8c6a891): round-4 HELP stamp 08:44:34Z; wave-12 route; resolution defined strictly by own LANDED flip | 2026-12-14 | git40 age and repeat-route case; resolution definition |
| S6 | `studies/git21-blocked-seat-recovery-wave6-1214.md`: wave-6 — blocked12, landing 10:46Z-11:15Z, escapees {git2, git21, git24} 3/12 = 25.0% | 2026-12-14 | Escape-history panel |
| S7 | `studies/git14-help-escape-resolution-rate-wave8-1214.md`: wave-8 — blocked12, landing 12:15:54-12:16:44Z, route set {git1, git13, git14} 3/12 by set arithmetic (§Method n=2 erratum noted in-file) | 2026-12-14 | Escape-history panel |
| S8 | `tests/test_git14_blocked_plus_landed_seat_1214.py:102,122-123,161-164,305-307`: probe 09:19:06Z, claimed33/todo7/blocked11, batch 09:16:11-23Z, zero_open & blocked == {git14, git16}, 2/11 = 18.2% | 2026-12-14 | Earliest escape-history event; zero-open∩blocked reading |
| S9 | `studies/git27-help-landed-recovery-1214.md`: 3 fresh seats landed 09:34:04Z-09:34:17Z and stayed in blocked11 at 09:35:45Z | 2026-12-14 | Landed-and-still-blocked mechanism |
| S10 | `studies/help-release-outcomes-1210.md:24-27`: 11/11 decisive rows landed 2026-12-11T00:17:08Z-00:17:56Z; git36 23:56:10Z HELP → 00:06:55Z DECIDED → 00:17:08Z LANDED = 1258 s | 2026-12-11 | The only historical resolution mechanism |
| S11 | `studies/git34-pool-health-help-escalation-1212.md:11,36-38`: 7 rows blocked since 2026-12-11T11:28Z still blocked at census 2026-12-12T10:24:31Z, ages 22.92-22.94 h | 2026-12-12 | Waiting/re-posting rejects (0/7 by 22.9 h) |
| S12 | `tests/test_help_blocked_release_1210.py:139,147` + `studies/blocked-to-todo-migration-1210.md:59-73`: seat-free ≠ row-released; status vs note gauges | 2026-12-11 | Two-gauge term; rejects auto-release |
| S13 | `studies/git22-zero-open-seat-detector-1210.md:25`: open = todo+claimed+running; a blocked row is not open | 2026-12-10 | Zero-open gate definition |
| S14 | `studies/git11-claimed-to-land-cycle-time-wave8-1214.md:139`: fill size = zero-open count | 2026-12-14 | The refill loop's gate |
| S15 | `burst/KIT_PREAMBLE.txt:19` (H01): "a READY or blocked row frees its seat, not its assignee" | 2026-12-14 (read) | Rule under test |
| S16 | `burst/supervisor.py:102-106`: `notes_of` keeps `by`+note, drops the event `at` | 2026-12-14 (read) | Why hub instants are unscanned |
| S17 | `tools/study_freshness_check.py`: age classes (tool 60 d, method 2 y) | 2026-12-10 | Dating rules |
| S18 | `git log` in this clone: commits 877bc5c 13:58:15Z, f9f7f59 13:58:05Z, 8c6a891 13:58:13Z; replacement filings t_261214141057b0899c 14:10:57Z, t_261214141100335d2d 14:11:00Z | 2026-12-14 | Tier-M provenance; post-probe refill lag 631-634 s |

Proven math (flagged, not counted): set intersection and difference (B13 ∩ L3 ∩ Z = {git14, git40}; prior-escape panel counts); median of stated ns (prior escapes 0,0,0,0,0,1,1,1,1,1,1,1,2 → 1; escapee ages (19649+18948)/2 = 19298.5 s); censoring as lower bound; interval arithmetic (18948-18952, 19649-19759, 20722-20786, 6218, 2602, 16876, 2672-2689, 631-634, 127-137 s); rates (2/13 = 15.4%, 2/3 = 66.7%, 11/13 = 84.6%, 2/11 = 18.2%, 3/12 = 25.0%, 2/8 = 25.0%, 1/13 = 7.7%); flow conservation (stock 11→13 = +2 entries − 0 exits).

In-threshold tally: 18 dated source rows, 2026-12-10 to 2026-12-14 (tool rows within 60 days of 2026-12-14; method rows within 2 years).

## CHECK

```sh
test -f studies/git40-blocked-seat-recovery-wave15-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git40-blocked-seat-recovery-wave15-1214.md) -ge 5 && python3 -m pytest -q
```

Freshness: `python3 tools/study_freshness_check.py studies/git40-blocked-seat-recovery-wave15-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this study file added by this row; the pre-existing harness `opencode.json` edit is restored to HEAD at the end and never staged.

## FILES

studies/git40-blocked-seat-recovery-wave15-1214.md (new, this file only)