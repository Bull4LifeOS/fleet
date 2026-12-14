# SL-GOAL study git19 blocked-seat-recovery-wave23 - blocked-seat recovery outcomes wave-23 (HELP escape; study only)

Slug: `git19-blocked-seat-recovery-wave23-1214` · Seat: git19 · Row: t_261214163548ea22b9 (SL-GOAL fill3, cycle422)
Study date: 2026-12-14. Censor clocks: hub landing window 2026-12-14T16:30:22Z-16:30:27Z; cycle422 filing probe 2026-12-14T16:35:46Z-16:35:49Z (D); base floor 2026-12-14T16:26:01Z; window start (prior-wave probe) 2026-12-14T13:16Z.

FILES: studies/git19-blocked-seat-recovery-wave23-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this checkout (measured 2026-12-14: `ls tools/` shows only `study_freshness_check.py` and `gen_reference.py`), so per the in-tree precedent (`studies/git25-pulse-release-outcomes-1214.md:12-15`, 2026-12-14) the note ships inside the deliverable and no door pass is claimed.

- **ASKS:** One dated-source study answering the git19 cycle422 allocation: blocked-seat recovery outcomes on wave-23 (HELP escape; study only) — for the 13 HELP-blocked seats at the 2026-12-14T16:30:22Z-16:30:27Z landing wave and its 16:35:49Z probe, which escaped (landed a replacement row / unblocked / routed) inside the wave and which stayed blocked, what the blocked stock did across the day's consecutive waves, plus the ranked rule. Deliverable: this one new study file; no code, no other study, no engine/bot edits.
- **BEST:** Reuse-after-audit, gap only. Owned elsewhere: H01 as the fill rule (`burst/KIT_PREAMBLE.txt:19`); the two-gauge split (`studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11); escape endpoints land/unblock/route and the censoring discipline (`studies/git24-help-escape-resolution-rate-wave6-1214.md`, 2026-12-14); seat-free is not row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11); the wave-22 cohort and cross-wave table (`studies/git13-blocked-seat-recovery-wave22-1214.md`, 2026-12-14); the same cycle's sibling accounting of the same 3-seat cohort (`studies/git20-pulse-release-outcomes-wave23-1214.md`, 2026-12-14, whose L7 hands HELP escape to this file). Gap owned here: nobody has read the wave-23 landing batch (3 lands 16:30:22Z-16:30:27Z, seats git15,19,20) against the blocked13 list at one probe for the per-seat escape outcome, and nobody has joined the day's five consecutive waves (13:16Z -> 16:35:49Z) into one blocked-stock retention reading — the wave-23 escape table, the 3h19m stock-retention measurement, and the per-probe escapee-signature record.
- **DATA:** Tier B = this row's brief (window 16:30:22Z-16:30:27Z, seats git15,19,20, proofs PASS; blocked13 = git1,2,9,10,13,14,16,19,21,24,27,40,42; at-probe claimed4/todo44/blocked13; doubles git1,2,9,10,13,14,16,21,24,27,40,42; zero-open git15,19,20; base 16:26:01Z; scoped landed >=1774). Tier M = in-clone commits measured this run (`git log --all`: 05bdeab 16:28:12Z, ea1dd49 16:28:13Z, 47b2308 16:28:15Z; fced390 12:28:08Z). Tier D = row-id filed-stamp decode + stdlib `datetime` arithmetic, recomputed this run. Hub `claimed_at`, per-row HELP `at`/ground/round, assignee and per-seat hub land stamps are not in this clone (`burst/supervisor.py` drops the note `at`; no board export) — labelled unscanned, never interpolated.
- **PLAN:** (1) stand-down (slug free at filing; verified below); (2) define endpoints and cohorts from the brief's named sets; (3) build the wave-23 per-seat escape table with n + rates; (4) join the day's five waves into one blocked-stock retention reading with per-seat escape-land counts; (5) extend the cross-wave series and the per-probe escapee signature; (6) ranked recipe with deciding numbers and a named winner; (7) limits/unscanned scope; (8) checker runs brief CHECK + freshness + full suite.
- **DONE-10/10:** file exists and is non-empty; question, method (row sets + time fields + bands), results tables (n + medians/rates), ranked recipe with deciding numbers and a named winner, limits/unscanned scope all present; >=5 dated citations; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `git status` shows only this file added; full suite green.

Stand-down: `studies/git19-blocked-seat-recovery-wave23-1214.md` did not exist before this round (verified 2026-12-14: `ls studies/ | grep blocked-seat-recovery` returns only the wave6/7/8/9/12/14/16/22 files; no wave23). Sibling fill3 cycle422 rows carry their own studies: git20 `pulse-release-outcomes-wave23` (landed 17:55:54Z, commit 51025b7) and git15 `seat-claim-age-distribution-wave23` (in flight at this writing) — cited as context only, never duplicated (brief: gap-only vs theirs).

## Question

At the wave-23 wave (3 hub landings 2026-12-14T16:30:22Z-16:30:27Z, seats git15,19,20, proofs PASS), 13 seats hold open HELP rows (git1,2,9,10,13,14,16,19,21,24,27,40,42). **For a seat that is HELP-blocked, what is its wave-23 recovery outcome — did it escape (land a replacement row, unblock, or get routed) inside the wave, or stay blocked — what has the blocked stock done across the day's consecutive waves, and what rule should a leader run first?** Sub-questions: (a) of the 13 blocked seats, how many land a replacement row inside the wave-23 window (escape-by-land) vs stay censored? (b) what share of the wave-23 landings are escape lands? (c) does the blocked stock fall when a blocked seat lands? (d) is escape-by-land repeatable, and what marks the seats that escape?

Terms, as the tree defines them: "open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked row does not count as open and the seat reads zero-open while still holding the blocked row (two gauges: `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). An escape is defined three ways, kept separate because they are not the same event (`studies/git24-help-escape-resolution-rate-wave6-1214.md`, 2026-12-14): **land** (a LANDED event on a replacement row while the blocked row stays held), **unblock** (a READY flip on the blocked row itself), **route** (the seat is refilled with a replacement row while the blocked row still stands, no land in-window).

One-line answer: **wave-23 shows thin, repeatable, non-clearing recovery — exactly 1 of the 13 blocked seats (git19) escaped by landing a replacement row inside the 16:30:22Z-16:30:27Z window while its blocked row stayed held (7.7% escape-by-land; 1/3 = 33.3% of wave-23 landings), the other 12 stayed blocked (92.3% censored), and across the day's five consecutive waves the stock read the identical 13 seats at both ends — 23 lands and 7 escape-lands later, 0 exits — because escape-by-land moves work, never the block; the rule stands unchanged and is re-scored on wave-23 numbers: treat HELP-blocked as seat-free, file replacement work at the probe, count an escape only when the replacement row LANDS, and read the blocked row on its own notes.**

## Prior work read (named, read 2026-12-14 before writing)

1. `burst/KIT_PREAMBLE.txt:19` (H01, read 2026-12-14) — "Fill idle agents and open rows now; a READY or blocked row frees its seat, not its assignee." The rule this study times and scores.
2. `studies/git13-blocked-seat-recovery-wave22-1214.md` (git13, 2026-12-14, read in this checkout via `git show 9d0adba:`) — the direct wave-22 precedent for this exact allocation: 2/13 escaped by land (git13, git14), 11/13 censored, escape lands 2/4 = 50.0%, cross-wave table, winner rule 1 (weighted 4.60). Reused as the structural template; this file adds the wave-23 cohort and the retention reading, not the wave-22 one.
3. `studies/git13-blocked-seat-recovery-wave16-1214.md` (git13, 2026-12-14) — wave-16 cohort: 1/13 escaped (git13); wave-16 doubles list (git13 unflagged, the escapee; git14, git5, git19 flagged).
4. `studies/git9-blocked-seat-recovery-wave12-1214.md` (git9, 2026-12-14) — wave-12 cohort: 1/13 escaped (git40, unflagged), git9 newly blocked, 12 censored; the wave-12 doubles list includes git19.
5. `studies/git20-pulse-release-outcomes-wave23-1214.md` (git20, 2026-12-14, read via `git show 51025b7:`) — the same cycle's sibling on the same 3-seat cohort: L-same 3/3, recovered 2/3, B 1/3 (git19), refill median 321 s, commit->window bracket 127-135 s; its L7 hands HELP escape to this file. Cited for its measurements; its cohort accounting is not rebuilt here.
6. `studies/git25-pulse-release-outcomes-wave9-1214.md` (git25, 2026-12-14) — git19's wave-4 row (t_2612141007356dca42, filed 10:07:35Z) landed fced390 12:28:08Z with outcome B (zero-open + blocked12) at the 12:42:37Z probe (:159); the blocked12 list and the doubles list that excludes git19 (:44-45, :204-205).
7. `studies/git25-pulse-release-outcomes-wave6-1214.md` (git25, 2026-12-14) — blocked11 at the 10:33:02Z probe (:177-178) and the precedent reading that a carrier landing does not clear a HELP original (3/3 blocked before and after their landing).
8. `studies/git25-pulse-release-outcomes-1214.md:37-38` (git25, 2026-12-14) — the 10:33:02Z probe itself: blocked11 = git2,10,13,14,16,19,21,24,27,40,42 (git19 first evidenced blocked); zero-open(excl) git5,25,49,50 (git19 not zero-open then — its wave-4 row was in flight).
9. `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11) — status gauge vs decisive-note gauge. Reused: a land changes the status gauge, not the blocked row's note gauge.
10. `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14) — endpoints and censoring discipline. Reused: absent stamp means a bound, never an interpolation; endpoints are never pooled.
11. `tests/test_help_blocked_release_1210.py` (2026-12-11) — seat-free is not row-released; flow conservation for the blocked stock.
12. `studies/git14-help-escape-resolution-rate-wave15-1214.md` (git14, 2026-12-14) — wave-15 cohort (2/13: git14, git40), cited inside the cross-wave table.
13. Searched and absent in this checkout: any prior `studies/*blocked-seat-recovery-wave23*` (verified this run); this row's slug was free before the edit.

## Evidence availability (measured 2026-12-14, this run)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board fields (`claimed_at`, per-row HELP `at`/ground/round, assignee, per-seat hub land stamps) are hub-side, not in this clone | `burst/supervisor.py` drops the note `at`; no board export; tier-B + D only |
| E2 | Wave-23 wave: 3 hub landings 2026-12-14T16:30:22Z-16:30:27Z (git15,19,20, proofs PASS); at probe claimed4/todo44/blocked13; blocked13 = git1,2,9,10,13,14,16,19,21,24,27,40,42; doubles git1,2,9,10,13,14,16,21,24,27,40,42; zero-open git15,19,20; base 16:26:01Z; scoped landed >=1774 | brief of row t_261214163548ea22b9 (2026-12-14), tier-B hub reading |
| E3 | The wave-23 landing commits in this clone: 05bdeab 16:28:12Z (git19, row t_261214124233bc7174), ea1dd49 16:28:13Z (git15, row t_2612141213426e949f), 47b2308 16:28:15Z (git20, row t_261214121347a500d6); git19's earlier row fced390 12:28:08Z (row t_2612141007356dca42) | `git log --all --format='%h %cI %s'`, measured 2026-12-14 this run, tier M |
| E4 | blocked13 and the wave-23 landing set = {git19} (1 seat); git15/git20 are zero-open and not blocked (2 free-seat lands) | derived (D) from E2, recomputed 2026-12-14 |
| E5 | git19 was in blocked11 at 10:33:02Z and blocked12 at 12:42:37Z before this wave; its block has never cleared | `studies/git25-pulse-release-outcomes-1214.md:37-38`; `studies/git25-pulse-release-outcomes-wave9-1214.md:159,204-205` (both 2026-12-14, tier B) |
| E6 | Prior-wave escape table and stock: wave-12 1/13 (git40), wave-15 2/13 (git14,git40), wave-16 1/13 (git13), wave-22 2/13 (git13,git14); blocked13 identical at the 13:16Z, 14:15Z, 16:15Z probes | `studies/git13-blocked-seat-recovery-wave22-1214.md` cross-wave table (2026-12-14), tier B |
| E7 | Doubles lists at the readable probes: 12:42:37Z excludes git19 (14 ids); 13:16Z includes git19 and git5 (12 ids); 14:15Z includes git19, git14, git5 (13 ids); 16:15Z includes git19, excludes git13/git14 (11 ids); 16:35:49Z excludes git19 (12 ids) | git25-wave9, wave-12, wave-16, wave-22 studies + this brief (2026-12-14, tier B) |
| E8 | Escapee signature at each readable probe: the escapee(s) were exactly the blocked seats absent from that probe's doubles list — wave-12 git40, wave-16 git13, wave-22 git13+git14, wave-23 git19; every flagged blocked seat at those probes stayed censored | derived (D) from E2/E6/E7 |

## Method

Row sets (all dates 2026-12-14 unless stated):

- **Blocked cohort B13** (n=13, the open HELP rows at the wave-23 probe): git1,2,9,10,13,14,16,19,21,24,27,40,42 (E2). These are the seats whose recovery is measured.
- **Escaped-by-land cohort E1** (n=1): git19 — B13 intersected with the wave-23 landing set (E4); its replacement row t_261214124233bc7174 landed (commit 05bdeab 16:28:12Z, hub event 16:30:22Z) while its blocked row stayed held (git19 still in blocked13 at the probe, E2/E5).
- **Free-seat lands F2** (n=2): git15, git20 — wave-23 landings by seats not in B13 (E4). The wave's non-recovery throughput.
- **Censored cohort C12** (n=12): the rest of B13 — no land observed in the window (E2/E4).
- **Window set W5** (5 waves from the 13:16Z wave-12 probe to the 16:35:49Z wave-23 probe): waves 12 (7 lands), 15 (3), 16 (6), 22 (4), 23 (3) = 23 lands; escape-lands 7 by 4 seats (E6 + this study's E4).
- **Precedent cohorts (cited, not re-measured):** wave-6 and the fill16 09:34Z wave in the cross-wave table; wave-8 and wave-14 rounds on this slug shipped placeholder result tables, so no cohort numbers exist for them (per `studies/git13-blocked-seat-recovery-wave22-1214.md`, 2026-12-14); git19's own wave-9 file carries row-id decode errors and negative filing->commit deltas, so its numbers are not reused (per `studies/git20-pulse-release-outcomes-wave23-1214.md`, 2026-12-14) — the series lineage runs through the wave-12/15/16/22 cross-wave table.

Time fields:

- `HELP_at` — hub-side, unscanned (E1). Block first-evidenced times come from prior probes: git19 at 10:33:02Z (E5). All HELP->land legs are reported as lower bounds.
- `land_commit_at` — 05bdeab/ea1dd49/47b2308 at 16:28:12Z-16:28:15Z (E3, tier M).
- `land_event_at` — hub window 16:30:22Z-16:30:27Z (E2, tier B); commit->window bracket 127-135 s (D from E2+E3; git20 measured the same bracket with an ordered pairing of 130/132 s).
- `probe_at` — 2026-12-14T16:35:49Z (the cycle422 filing burst 16:35:46Z-16:35:49Z, D from the three refill row ids; the brief's probe reading is tier B, E2).
- `base_at` — 2026-12-14T16:26:01Z (E2; scoped landed >=1771 -> >=1774).
- `refill_lag` — window close 16:30:27Z -> refill rows filed 16:35:46Z / 16:35:48Z / 16:35:49Z = 319 / 321 / 322 s, median 321 s (n=3, D; git20 measured the same).
- Derived legs, recomputed this run with stdlib `datetime`: filing ages, push->land, land->probe (<= 5m27s for the earliest wave-23 land), block->land and block->probe bounds for git19. Intervals recomputed in one pass 2026-12-14; medians are ordinary medians of the stated n.

Bands (the per-seat attributes the brief exposes for B13):

- Band by outcome at the wave-23 probe: **E** (escaped by land, n=1: git19) vs **C** (censored, n=12).
- Band by duplicate-row flag at the 16:35:49Z probe: **F** (flagged, n=12: git1,2,9,10,13,14,16,21,24,27,40,42) vs **U** (unflagged, n=1: git19) — E7/E8.
- Band by window escape history (13:16Z -> 16:35:49Z): **repeat escapers** (n=4: git13, git14, git40, git19) vs **never-escapers** (n=9: git1,2,9,10,16,21,24,27,42) — E6.
- Zero-open and blocked at the probe: n=1 (git19) — the two-gauge seat (E2).

Censoring: a seat with no land observed by the 16:35:49Z probe is censored at probe (leg >= probe - HELP origin), never counted as zero or as a point, per `studies/git8-prefill-row-outcomes-1214.md:58` (2026-12-14) and `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14).

## Results table

Wave-23 outcome by seat (n=13 blocked seats at the 2026-12-14T16:35:49Z probe; window 16:30:22Z-16:30:27Z):

| Seat | Dup flag at probe | Zero-open at probe | In wave-23 landing set | Outcome at probe | Endpoint |
|---|---|---|---|---|---|
| git19 | no | yes | yes | replacement row t_261214124233bc7174 landed (05bdeab 16:28:12Z / 16:30:22Z); blocked row held | E-land |
| git1 | yes | no | no | still blocked | censored |
| git2 | yes | no | no | still blocked | censored |
| git9 | yes | no | no | still blocked (the wave-12 new entrant) | censored |
| git10 | yes | no | no | still blocked | censored |
| git13 | yes | no | no | still blocked (escaped at waves 16 and 22) | censored |
| git14 | yes | no | no | still blocked (escaped at waves 15 and 22) | censored |
| git16 | yes | no | no | still blocked | censored |
| git21 | yes | no | no | still blocked | censored |
| git24 | yes | no | no | still blocked | censored |
| git27 | yes | no | no | still blocked | censored |
| git40 | yes | no | no | still blocked (escaped at waves 12 and 15) | censored |
| git42 | yes | no | no | still blocked | censored |

Counts (n=13): E-land 1 (7.7%), censored 12 (92.3%). E-ready 0 observed; E-route-without-land 0 observed for the censored seats (unscanned, E1). Escape-by-any-observed rate = 1/13 = 7.7%.

Wave-23 landings composition (n=3): escape lands 1 (git19) = 33.3%; free-seat lands 2 (git15, git20) = 66.7%.

Medians (wave-23 lands, n=3, D/M): commit->window bracket 127-135 s (per-seat hub stamps unscanned, so bracket only); refill lag median 321 s (319/321/322 s); filing age of the three landed rows median 15,268 s (range 13,539-15,271 s, spread 1.13x) — the escapee's row is the youngest of the three. Window span 5 s. git19's block age at the probe: >= 6h02m47s (21,767 s, a bound, not a point).

Blocked-stock retention across the day's waves (13:16Z wave-12 probe -> 16:35:49Z wave-23 probe, 3h19m49s):

| Seat | Escape-lands in window (wave) | Stock state at both ends |
|---|---|---|
| git13 | 2 (wave-16, wave-22) | in blocked13 at both ends |
| git14 | 2 (wave-15, wave-22) | in blocked13 at both ends |
| git40 | 2 (wave-12 boundary land, wave-15) | in blocked13 at both ends |
| git19 | 1 (wave-23) | in blocked13 at both ends |
| git1, git2, git9, git10, git16, git21, git24, git27, git42 | 0 | in blocked13 at both ends |

Window totals: 23 lands in 5 waves (7/3/6/4/3); escape-lands 7 by 4 seats (git40, git13, git14 twice each; git19 once); stock exits 0/13; new entries 0 after the 13:16Z probe (the last new entrant, git9, is listed at that probe itself, E6). Escape incidence: 4/13 seats (30.8%) produced at least one escape-land; 9/13 (69.2%) never did. Median per-wave escape-by-land rate across the 5 waves (7.7 / 15.4 / 7.7 / 15.4 / 7.7) = 7.7%.

Cross-wave escape-rate series (cited rows; wave-23 row added by this study):

| Wave | Probe | Blocked | Lands | Escape lands | Rate | Source |
|---|---|---|---|---|---|---|
| 09:34Z (fill16) | 09:35:45Z | 5 of 11 | 3 | 3 | 3/5 = 60% (fresh band) | `studies/git27-help-landed-recovery-1214.md` (2026-12-14) |
| 11:17Z (wave-6) | 11:17Z | 12 | 13 | 3 | 3/12 = 25.0% | `studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14) |
| 13:16Z (wave-12) | 13:16Z | 13 | 7 | 1 (git40) | 1/13 = 7.7% | `studies/git9-blocked-seat-recovery-wave12-1214.md` (2026-12-14) |
| 14:00Z (wave-15) | 14:00:22Z | 13 | 3 | 2 (git14, git40) | 2/13 = 15.4% | `studies/git14-help-escape-resolution-rate-wave15-1214.md` (2026-12-14) |
| 14:15Z (wave-16) | ~14:15:31Z | 13 | 6 | 1 (git13) | 1/13 = 7.7% | `studies/git13-blocked-seat-recovery-wave16-1214.md` (2026-12-14) |
| 16:15Z (wave-22) | 16:15:53Z | 13 | 4 | 2 (git13, git14) | 2/13 = 15.4% | `studies/git13-blocked-seat-recovery-wave22-1214.md` (2026-12-14) |
| 16:30Z (wave-23) | 16:35:49Z | 13 | 3 | 1 (git19) | 1/13 = 7.7% | this file (2026-12-14) |

git19's chain (the wave-23 escapee; bounds because the HELP origin is unscanned, E1/E5):

| Leg | Evidence for the endpoints | Elapsed |
|---|---|---|
| block first evidenced (10:33:02Z) -> land commit 16:28:12Z | E5 probe list + commit 05bdeab (M) | >= 5h55m10s (21,310 s) |
| block first evidenced -> hub land event 16:30:22Z | E5 probe list + window (E2, tier B) | >= 5h57m20s (21,440 s) |
| block first evidenced -> probe 16:35:49Z | E5 probe list + probe (D) | >= 6h02m47s (21,767 s) |
| previous row landed (fced390 12:28:08Z) -> replacement row filed (12:42:33Z) | commit fced390 (M) + row-id decode t_261214124233bc7174 (D) | 865 s (14m25s) |
| replacement row filed -> land commit | row-id decode (D) + commit 05bdeab (M) | 13,539 s (3h45m39s) |

Land->probe for the wave-23 wave: <= 5m27s (327 s). The escapee's blocked row was still held at the probe — the two-gauge reading held throughout (E2/E5).

Deciding numbers (all recomputed 2026-12-14):

1. **Escape-by-land is real, thin, and unchanged from wave-12.** 1/13 (7.7%) escaped inside the window; 12/13 (92.3%) censored. The series median per-wave rate is 7.7%, and no wave this cycle left the 7.7%-25.0% band except the fill16 fresh-band 60% (cited).
2. **The stock never falls on an escape-land.** The same 13 seats read blocked at the 13:16Z and 16:35:49Z probes across 23 lands and 7 escape-lands — 0 exits. Escape-by-land moves work (E-land), not the block; the only endpoint that clears a seat (E-ready, a READY flip on the blocked row itself) has 0 observed occurrences in the series.
3. **Escape is repeatable, not terminal.** 4 seats produced 7 escape events (git40, git13, git14 twice each; git19 once); 3 of the 4 escaped twice inside 3h19m and were still blocked at the wave-23 probe. A leader reading an escape as a release double-counts.
4. **At every readable probe, the escapees were exactly the unflagged blocked seats.** Probes 13:16Z / 14:15Z / 16:15Z / 16:35:49Z: 5 escape events by 4 seats, all unflagged at their probe; 46 flagged seat-probes, 0 escapes at the probe itself (E7/E8). The exception class is new entrants (git9, blocked minutes before the 13:16Z probe: unflagged and censored). Association, not causation — the flag's mechanism is unscanned (E1).
5. **git19 is the durable blocked-not-double seat.** First evidenced blocked 10:33:02Z (E5), still blocked at the wave-23 probe after two of its own rows landed (fced390 12:28:08Z, outcome B per git25-wave9:159; 05bdeab 16:28:12Z, this wave) — >= 6h02m47s, 2 survived landings, 0 clearances. Its escape row in the wave-23 window is itself the previous blocked-seat-recovery study (t_261214124233bc7174, `studies/git19-blocked-seat-recovery-wave9-1214.md`): a row about blocked-seat recovery that landed while its seat stayed blocked. git19's two landed rows today were both study rows and both landed B (blocked-before-and-after: fced390 per `studies/git25-pulse-release-outcomes-wave9-1214.md:159`, 05bdeab per E2/E5 here); the wave-23 study row is in flight at this writing, so a third instance is censored, not claimed.
6. **Wave-23 throughput is one-third recovery work.** 1/3 lands (33.3%) are escape lands; 2/3 (66.7%) are free-seat work. git15/git20 landed as zero-open, never-blocked seats.

## Findings

F1. **Wave-23 recovery is 1 seat of 13, and the rate is a series constant, not a trend.** git19 escaped by land (7.7%); 12/13 censored. The rate matches wave-12 and wave-16 exactly (7.7%) and sits between the 15.4% waves (15, 22); across 7 readable waves the rate never left 7.7%-25.0% outside the fill16 fresh band (60%).

F2. **Escape-by-land never clears the stock — measured for 3h19m49s.** The blocked13 list is byte-identical at the 13:16Z and 16:35:49Z probes after 23 lands and 7 escape-lands. The two-gauge reading is confirmed at scale: a land moves the seat's work, the blocked row stays held. Any report that reads "landed, therefore unblocked" conflates the gauges.

F3. **The clearing endpoint has never been observed.** E-ready (a READY flip on the blocked row itself) has 0 occurrences in every wave of the series; E-route-without-land is unscanned for the censored seats (E1). A blocked count that falls without a land on the blocked row itself would refute the gauge split — it has not happened once today.

F4. **Escapers repeat.** git13, git14 and git40 each escaped twice inside the window and are all still in blocked13. Escape-by-land is a recurring flow, not a terminal state: 4/13 seats (30.8%) produced 7 events while 9/13 (69.2%) produced none.

F5. **The escapee signature is the unflagged blocked seat — 4 probes, 5 events, 0 flagged escapes.** At each of the 13:16Z, 14:15Z, 16:15Z and 16:35:49Z probes, every seat that escaped by land at that probe was absent from the doubles list, and every flagged blocked seat (46 seat-probes) stayed censored. This is a per-probe correlation (the flag likely tracks a seat holding more than one row), flagged for a follow-up probe, not promoted to a rule; the mechanism is unscanned (E1).

F6. **git19's wave is the self-referential one.** The wave-23 escapee's landed row is the previous blocked-seat-recovery study (t_261214124233bc7174) — a row about blocked-seat recovery that landed while its seat stayed blocked. A row's subject does not clear its seat: git19's two landed rows today were both study rows, and both landed B (blocked before and after their landing); the wave-23 study row is in flight at this writing.

F7. **New entrants are the exception class of the signature.** Of the 6 unflagged blocked seat-probes in the window, 5 ended in escape-by-land at that very probe (git40, git13 x2, git14, git19) and 1 stayed censored: git9, which entered HELP minutes before the 13:16Z probe and held no carrier row yet. Unflagged alone does not predict escape; unflagged at a probe where the seat also holds a just-landed carrier predicts it 5/6 in this window.

## Ranked recipe: HELP-blocked seat recovery on a landing wave (scored; winner named)

Weights: seat utilisation 0.35, gauge correctness 0.25, measurability 0.20, cost/safety 0.20. Scores 1-5. Same rule set as the wave-12/16/22 precedent, re-scored on wave-23 deciding numbers.

| Rank | Rule | Util. | Gauge | Meas. | Cost | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Treat HELP-blocked as seat-free: at the probe that names a zero-open seat, file replacement work for it; count an escape only when the replacement row LANDS; keep the blocked row held on its own notes (two gauges printed side by side).** Deciding numbers: wave-23 1/13 escaped by land (git19, 13,539 s after filing, 865 s after the seat's own previous land) with 12/13 censored; escape lands 1/3 = 33.3% of wave output; across 5 waves 23 lands / 7 escape-lands moved work while the stock held 13 with 0 exits — the seat is usable while blocked and a land is not a clearance; wave-22 rule of the same shape scored 4.60. | 5 | 5 | 4 | 4 | **4.60** |
| 2 | **Measure-only: keep HELP->escape per seat with endpoint labels (land/unblock/route) and censoring at each probe, file nothing extra.** Correct clocks and endpoints, but by itself it leaves the seat idle. Sequenced with rule 1, never instead of it. Deciding numbers: 0 E-ready observed in the whole series and E-route unscanned mean endpoint labels are the only way to keep the 92.3% censored from being read as 0% escaped. | 3 | 5 | 5 | 3 | **3.90** |
| 3 (REJECTED) | **Wait for the HELP answer before giving the seat other work.** Deciding numbers against: contradicts H01 (`burst/KIT_PREAMBLE.txt:19`); git19 escaped by land twice while HELP-blocked (12:28:08Z and 16:28:12Z), proving the seat is usable during HELP; 4 seats produced 7 escape-lands inside 3h19m without a single HELP answer in the record. | 1 | 3 | 2 | 5 | **2.50** |
| 4 (REJECTED) | **Auto-release or reassign the blocked row when its seat lands a replacement.** Deciding numbers against: seat-free is not row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11); git19 landed twice and stayed in blocked13; flow conservation — the stock changed 0 in 3h19m49s of 23 lands, and git19 still reads blocked at the 16:35:49Z probe (E2). | 4 | 1 | 2 | 2 | **2.45** |

Winner: rule 1. It is the only option that both uses the seat (utilisation 5) and keeps the gauges separate (gauge 5: the blocked row stays held, and an escape is counted only on a land). Rule 2's clocks and endpoint labels are adopted as rule 1's instrumentation step, not as a rival: without HELP->escape per seat by endpoint, the endpoint-pooling error recurs at every probe.

Measurable check for the winner (follow-up probe): for every HELP-blocked seat print HELP `at`, probe `at`, replacement-row filed `at`, land `at` (or the commit/worktree proxy, labelled), the duplicate-row flag, the zero-open flag, and the blocked row's status. Rule 1 predicts: the zero-open, unflagged blocked seats keep escaping by land at or above the wave-23 rate (1/13 = 7.7%) whenever claimable rows exist, and the flagged 12/13 should not be expected to escape without a land. Falsifier: a blocked count that falls without a land on the blocked row itself refutes the two-gauge split (F2/F3); a flagged blocked seat escaping by land at its probe would retire the escapee signature (F5).

## Limits / unscanned scope (stated honestly)

- Board fields (`claimed_at`, per-row HELP `at`/ground/round, assignee stamps, per-seat hub land stamps for the 3 wave-23 lands and the 20 window lands) are hub-side and unscanned (E1): HELP->land legs are bounds (git19 >= 5h55m10s to commit), not per-row points; "landed" rests on the brief's window plus the in-clone commits (E2/E3), not on a board stamp read in this clone.
- The 12 censored seats may have escaped by unblock or route inside the window without a land; neither endpoint is evidenced here (E1). Their status is "not escaped by land", not "not escaped".
- Per-row HELP origins for blocked13 are unscanned (E1); git19's 10:33:02Z first-evidence time is the earliest readable probe (E5), so its block age is a lower bound and the true age may be larger.
- The 10:33:02Z probe carries no doubles list in-tree, so git19's flag at that instant is unscanned; the sibling `git20-pulse-release-outcomes-wave23-1214.md` phrases git19 as "never a double" across the day, which holds only for the probes whose doubles lists exist and exclude git19 (12:42:37Z and 16:35:49Z) — git19 was flagged at the 13:16Z, 14:15Z and 16:15Z probes (E7). This study uses the observed sequence, not the phrase.
- Each probe is a single instant; rates are probe-instant readings. The 13:16Z-16:35:49Z window sees only the 5 waves' landing sets as relayed by sibling studies (E6), not per-row stamps for waves 15/16/22 — those counts are cited, not re-measured.
- Wave-8 and wave-14 rounds on this slug shipped placeholder result tables; no cohort numbers exist for them (cited via `studies/git13-blocked-seat-recovery-wave22-1214.md`, 2026-12-14).
- git19's own wave-9 file (`studies/git19-blocked-seat-recovery-wave9-1214.md`) carries row-id decode errors (it lists t_2612140919417f90a2 filed 10:17:34Z against the id's 09:19:41Z, and negative filing->commit deltas), so none of its numbers are reused here (per git20's wave-23 file).
- Only the git seats named in the briefs are in scope; engine/bot rows, non-git seats and the hub's own land stamps are unscanned.
- The duplicate-row flag's definition and mechanism are out of scope; the escapee signature (F5) is a per-probe correlation on the flag the brief exposes.
- Study-only: this row does not score its own seat's clearance beyond the in-clone commits and the brief's lists. git19 is both the escapee and the writer, so its escape rests on E3 (commits 05bdeab/fced390) plus E2 (the probe lists), never on self-report.
- Row-id filed stamps are tier D; the authoritative `created_at`/`landed_at` are board-side.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py:73-77` (read 2026-12-14): tool sources within 60 days of 2026-12-14; method sources within 2 years; proven math flagged and excluded.

- tool: brief of row t_261214163548ea22b9 — wave-23 window 2026-12-14T16:30:22Z-16:30:27Z (git15,19,20, proofs PASS), blocked13 (git1,2,9,10,13,14,16,19,21,24,27,40,42), at-probe claimed4/todo44/blocked13, doubles git1,2,9,10,13,14,16,21,24,27,40,42, zero-open git15,19,20, base 2026-12-14T16:26:01Z, scoped landed >=1774 — 2026-12-14 — row t_261214163548ea22b9 brief (hub, quoted in E2/E4)
- tool: measured in-clone commits this run — 05bdeab 16:28:12Z, ea1dd49 16:28:13Z, 47b2308 16:28:15Z, fced390 12:28:08Z — 2026-12-14 — `git log --all --format='%h %cI %s'` (this repo)
- tool: wave-23 pulse-release sibling study (L-same 3/3, recovered 2/3, B 1/3 git19, refill median 321 s, bracket 127-135 s, L7 hands HELP escape to this file) — 2026-12-14 — `studies/git20-pulse-release-outcomes-wave23-1214.md` (this repo)
- tool: blocked-seat recovery wave-22 study (2/13 escaped, 11 censored, cross-wave table, winner rule 1) — 2026-12-14 — `studies/git13-blocked-seat-recovery-wave22-1214.md` (this repo)
- tool: blocked-seat recovery wave-16 study (1/13 escaped git13; wave-16 doubles list) — 2026-12-14 — `studies/git13-blocked-seat-recovery-wave16-1214.md` (this repo)
- tool: blocked-seat recovery wave-12 study (1/13 escaped git40; git9 newly blocked) — 2026-12-14 — `studies/git9-blocked-seat-recovery-wave12-1214.md` (this repo)
- tool: help-escape resolution-rate wave-15 study (2/13 escaped git14, git40) — 2026-12-14 — `studies/git14-help-escape-resolution-rate-wave15-1214.md` (this repo)
- tool: blocked-seat recovery wave-6 study (3/12 escaped; 3/13 = 23.1% escape lands) — 2026-12-14 — `studies/git21-blocked-seat-recovery-wave6-1214.md` (this repo)
- tool: help-escape resolution-rate wave-6 study (escape endpoints land/unblock/route; censoring discipline) — 2026-12-14 — `studies/git24-help-escape-resolution-rate-wave6-1214.md` (this repo)
- tool: pulse-release outcomes wave-9 study (git19's wave-4 row B outcome; blocked12 and its doubles list excluding git19) — 2026-12-14 — `studies/git25-pulse-release-outcomes-wave9-1214.md:44-45,159,204-205` (this repo)
- tool: pulse-release outcomes wave-6 study (blocked11 at 10:33:02Z; landing does not clear a HELP original) — 2026-12-14 — `studies/git25-pulse-release-outcomes-wave6-1214.md:177-178` (this repo)
- tool: pulse-release outcomes study (the 10:33:02Z probe itself: blocked11 list incl. git19; zero-open(excl) git5,25,49,50) — 2026-12-14 — `studies/git25-pulse-release-outcomes-1214.md:37-38` (this repo)
- tool: blocked-to-todo migration study (status gauge vs decisive-note gauge) — 2026-12-11 — `studies/blocked-to-todo-migration-1210.md:59-73` (this repo)
- tool: zero-open seat detector study (open = todo+claimed+running) — 2026-12-10 — `studies/git22-zero-open-seat-detector-1210.md:25` (this repo)
- tool: kit fill rule H01 — 2026-12-14 — `burst/KIT_PREAMBLE.txt:19` (this repo, read 2026-12-14)
- tool: HELP-blocked release embedded study (seat-free is not row-released; flow conservation) — 2026-12-11 — `tests/test_help_blocked_release_1210.py` (this repo)
- tool: study freshness checker (60 d tool / 2 y method thresholds) — 2026-12-10 — `tools/study_freshness_check.py:73-77` (this repo)
- method: prefill row outcomes study (freeze and censoring discipline) — 2026-12-14 — `studies/git8-prefill-row-outcomes-1214.md:58` (this repo)
- method: claim-latency score-band study (leg split; derived-vs-measured labelling) — 2026-12-14 — `studies/git13-claim-latency-scoreband-1214.md:59-63` (this repo)
- proven-math (flagged, not counted): 1/13 = 7.7%, 12/13 = 92.3%, 1/3 = 33.3%, 2/3 = 66.7%, 4/13 = 30.8%, 9/13 = 69.2%, 3/5 = 60%, 3/12 = 25.0%, 2/13 = 15.4%; medians of stated n; elapsed-time differences 865 s, 13,539 s, 21,310 s, 21,440 s, 21,767 s, 327 s, 3h19m49s; flow conservation (a stock changes only by entries minus exits).

## CHECK output (measured 2026-12-14, this run)

- `test -f studies/git19-blocked-seat-recovery-wave23-1214.md` -> present (this file).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-blocked-seat-recovery-wave23-1214.md` -> 68 (>= 5; dated citations listed above; reference date 2026-12-14).
- `python3 tools/study_freshness_check.py studies/git19-blocked-seat-recovery-wave23-1214.md --today 2026-12-14` -> exit 0; `dated=24 oldest=2026-12-10 reference=2026-12-14`; no STALE line.
- `git status --short` -> only `?? studies/git19-blocked-seat-recovery-wave23-1214.md` after restoring the pre-existing harness `opencode.json` edit (never staged).
- Full suite: `python3 -m pytest -q` -> `5709 passed, 4 skipped, 407 xfailed in 83.33s`.

## READY

READY burst/t_261214163548ea22b9 — branch `burst/t_261214163548ea22b9`; commit contains only this studies file.