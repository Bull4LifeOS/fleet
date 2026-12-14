# SL-GOAL study: git9 blocked-seat recovery wave-18 — HELP escape outcomes on the wave-18 cohort (fill2 cycle412)

Slug: `git9-blocked-seat-recovery-wave18-1214` · Seat: git9 · Row: t_2612141451072d0911 (SL-GOAL fill2, cycle412)

Study date: 2026-12-14. Censor clocks: hub probe ≈2026-12-14T14:45:01 (brief writes 14:45:01-04Z; exact hub stamp unscanned); wave-18 landing window base 2026-12-14T14:40:37Z → probe ≈14:45:01 (observed lands 14:43:07Z git29, 14:43:10Z git9); base floor 2026-12-14T14:40:37Z.

FILES: studies/git9-blocked-seat-recovery-wave18-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first code edit on this row)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this checkout (measured 2026-12-14, `ls tools/` shows only `study_freshness_check.py`), so per the in-tree precedent (`studies/git13-blocked-seat-recovery-wave16-1214.md:9-14`, 2026-12-14) the note ships inside the deliverable and no door pass is claimed. No separate GATES file is kept: done-when 3 allows only this one study file in git status.

- **ASKS:** One dated-source study answering the git9 cycle412 allocation: blocked-seat recovery outcomes on wave-18 (HELP escape) — for the 13 HELP-blocked seats at the ≈14:45:01 probe, which escaped (landed a replacement row / unblocked / routed) inside the wave-18 landing window (base 14:40:37Z, observed lands 14:43:07Z git29 and 14:43:10Z git9) and which stayed blocked, plus the ranked rule. Deliverable: this one new study file; no code, no other study, no engine/bot edits.
- **BEST:** Reuse-after-audit, gap only. The mechanism is already owned: H01 (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-14) frees a blocked seat; the two-gauge split (status vs decisive note) is owned by `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11); the seat-free proof by `tests/test_help_blocked_release_1210.py:139,147` (2026-12-11); the HELP-escape endpoints and censoring discipline by `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14); the landed-and-still-held reading by `studies/git27-help-landed-recovery-1214.md` (2026-12-14). Gap owned here: nobody has joined the wave-18 landing batch (2 rows, git9 t_261214132042b62e95 and git29 t_261214122046555ce4, proofs PASS) to the ≈14:45:01 blocked list to read, per seat, "landed a replacement row AND still holds the blocked row" at one probe — the wave-18 HELP-escape outcome table and its escape rate. Sibling fill2 row git29's own allocation (`seat-wave18-pace`) is a separate file/row — cited as context, never duplicated (brief: gap-only vs theirs; do not edit their rows).
- **DATA:** Tier B = this row's brief (2026-12-14): probe ≈14:45:01-04Z; blocked13 = git1,2,9,10,13,14,16,19,21,24,27,40,42; doubles git1,2,5,10,13,14,16,19,21,24,27,40,42; zero-open git9,29; at-probe claimed24 todo27 blocked13; scoped landed >=1759 (2 new since 14:40:37Z); 2 landings at 14:45:01-04Z (git9 t_261214132042b62e95, git29 t_261214122046555ce4, proofs PASS). Tier M = in-clone commits measured 2026-12-14 (`git log --all`: git29's row → commit b725b74 committed 09:43:07-05:00; git9's row → commit d80040d committed 09:43:10-05:00). Tier D = row-id filed-stamp decode where a row id is named (t_261214132042b62e95 filed 13:20:42Z; t_261214122046555ce4 filed 12:20:46Z). Hub `claimed_at`, per-row HELP `at`/ground/round and assignee stamps are not in this clone (`burst/supervisor.py` drops the event `at`; no board export) — labelled unscanned, never interpolated.
- **PLAN:** (1) stand-down (slug free, no `blocked-seat-recovery-wave18` file/test existed at filing, 2026-12-14; verified below); (2) define escape endpoints and cohorts from the brief's named sets; (3) build the wave-18 outcome table with n + rates and censored legs as bounds; (4) compute escaped-vs-stayed rates and the wave-18 land-share; (5) ranked recipe with deciding numbers and a named winner; (6) limits/unscanned scope; (7) checker runs brief CHECK + freshness + full suite.
- **DONE-10/10:** file exists and is non-empty; question, method (row sets + time fields + bands), results table (n + rates, median bound), ranked recipe with deciding numbers and a named winner, limits/unscanned scope all present; >=5 dated citations (2026-12-14 dates); brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py` exits 0; `git status` shows only this file added (pre-existing harness `opencode.json` edit restored, never staged); full suite green.

Stand-down: `studies/git9-blocked-seat-recovery-wave18-1214.md` did not exist before this round (verified 2026-12-14, slug search clean across the worktree and `git log --all`: 0 hits); no earlier study owns this slug. Sibling fill2 row git29 (`seat-wave18-pace`, row t_261214122046555ce4) carries its own study on its own file and row — cited as context only, never duplicated (brief: gap-only vs theirs). NOTE: this study cites only files proven present in this checkout (verified 2026-12-14).

## Question

At the ≈2026-12-14T14:45:01 probe (brief writes 14:45:01-04Z), 13 seats hold open HELP rows (git1,2,9,10,13,14,16,19,21,24,27,40,42) and a 2-row landing wave just closed (base 14:40:37Z; observed lands 14:43:07Z git29 t_261214122046555ce4 and 14:43:10Z git9 t_261214132042b62e95, proofs PASS). **For a seat that is HELP-blocked, what is its wave-18 recovery outcome — did it escape (land a replacement row, unblock, or get routed) or stay blocked — and what rule should a leader run first?** Sub-questions: (a) of the 13 blocked seats, how many land a replacement row inside the wave (escape-by-land) vs stay censored? (b) what share of the wave-18 landings are HELP-escape lands rather than free-seat work? (c) does landing while blocked refute recovery, or is it the expected two-gauge reading (seat moves, blocked row stays held)?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask (`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked row does not count as open and the seat reads zero-open while still holding the blocked row (two-gauge split, `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). An escape is defined three ways, kept separate because they are not the same event (`studies/git24-help-escape-resolution-rate-wave6-1214.md`, 2026-12-14): **land** (a LANDED note on a replacement row while the blocked row stays held), **unblock** (a READY flip on the blocked row itself), **route** (the seat is refilled with a replacement row while the blocked row still stands).

One-line answer: **wave-18 shows thin, real recovery — exactly 1 of the 13 blocked seats (git9) escaped by landing a replacement row inside the wave (7.7% escape-by-land; 1/2 = 50.0% of wave-18 landings were HELP-escape lands), while git9 still reads blocked at the probe; the other 12 stayed blocked (censored, not refuted). Landing while blocked does not unblock the old row — it is the expected two-gauge reading. DECIDED: treat HELP-blocked as seat-free, file replacement work at the naming probe, and count an escape only when the replacement row LANDS — same ranked rule 1 as the wave-6/12/16 precedents, re-scored on wave-18 deciding numbers below.**

## Prior work read (named, read 2026-12-14 before writing)

1. `burst/KIT_PREAMBLE.txt:19` (H01, read 2026-12-14) — "Fill idle agents and open rows now; a READY or blocked row frees its seat, not its assignee." The rule this study times and scores.
2. `studies/git21-blocked-seat-recovery-wave6-1214.md` (git21, 2026-12-14) — the direct wave-6 precedent for this exact allocation: 3/12 escaped by land (git2,21,24), 9/12 censored, wave-6 HELP-escape lands 3/13 = 23.1%; ranked recipe rule 1 winner (weighted 4.60). Reused as the structural template; this file adds the wave-18 cohort, not the wave-6 one.
3. `studies/git9-blocked-seat-recovery-wave12-1214.md` (git9, 2026-12-14) — the wave-12 sibling for this exact slug: probe 13:16Z, window 13:15:50Z-13:16:37Z, 1/13 escaped by land (git40), land-share 1/7 = 14.3%, git9 newly HELP-blocked at the 13:16Z probe. Present in this worktree and read directly.
4. `studies/git13-blocked-seat-recovery-wave16-1214.md` (git13, 2026-12-14) — the wave-16 sibling: probe ≈14:15:31Z, window 14:15:20Z-31Z, 1/13 escaped by land (git13), land-share 1/6 = 16.7%. Present in this worktree and read directly.
5. `studies/git24-help-escape-resolution-rate-wave6-1214.md` (git24, 2026-12-14) — owns the escape-endpoint definitions (land/unblock/route) and the censoring discipline (absent stamp ⇒ bound, never interpolated). Reused for endpoints and censoring.
6. `studies/git27-help-landed-recovery-1214.md` (git27, 2026-12-14) — owns the "landed a new row AND still holds the blocked row at one probe" reading: 3 fresh seats landed 09:34:04Z-09:34:17Z while 5/5 topic seats stayed in the blocked11 list at the 09:35:45Z probe. Direct precedent for this study's escape-vs-held reading.
7. `studies/blocked-to-todo-migration-1210.md:59-73` (git46, 2026-12-11) — owns the status-gauge vs decisive-note split. Reused: a land on a replacement row changes the status gauge, not the blocked row's note gauge.
8. `tests/test_help_blocked_release_1210.py` (embedded study state 2026-12-11) — E7 precedent: a zero-open seat claimed a new study row while its prior row stayed blocked; Finding 5 "seat-free is not row-released". Reused as the mechanism proof.
9. `studies/git22-zero-open-seat-detector-1210.md:25` (git22, 2026-12-10) — owns the zero-open definition and H01-as-fill-rule. Reused for the open gauge.
10. `studies/git8-prefill-row-outcomes-1214.md:58` (git8, 2026-12-14) — owns the cycle372 freeze and censoring discipline (unobserved legs as lower bounds, never points). Reused for freeze/censoring discipline.
11. `studies/git13-claim-latency-scoreband-1214.md:59-63` (git13, 2026-12-14) — owns the derived-vs-measured labelling discipline. Reused for labelling E5 carrier-commit times vs tier-B brief quotes.
12. Searched and absent in this checkout: any prior `studies/*blocked-seat-recovery-wave18*` file (slug search + `git log --all`: 0 hits) and any study joining the wave-18 landing batch to the ≈14:45:01 blocked list. This row's slug was free before the edit.

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board rows (`claimed_at`, per-row HELP note `at`/ground/round, assignee stamps) are hub-side, not exported to this clone | `burst/supervisor.py` drops the event `at`; repo grep 2026-12-14: the thirteen blocked seat ids have 0 hits for a per-row HELP stamp in this worktree |
| E2 | Probe ≈2026-12-14T14:45:01 (brief writes 14:45:01-04Z): 13 blocked seats (git1,2,9,10,13,14,16,19,21,24,27,40,42); 2 landings at 14:45:01-04Z (git9 t_261214132042b62e95, git29 t_261214122046555ce4, proofs PASS); at-probe claimed24 todo27 blocked13; doubles git1,2,5,10,13,14,16,19,21,24,27,40,42; zero-open git9,29; scoped landed >=1759 (2 new since 14:40:37Z) | brief of row t_2612141451072d0911 (2026-12-14), tier-B hub reading |
| E3 | Intersection of blocked13 and the wave-18 landing set {git9, git29} = {git9} (1 seat); git29's land is free-seat work (git29 is zero-open, not in blocked13); git9 is in blocked13 AND zero-open — the two-gauge reading (seat free, blocked row held) | derived (D) from E2, recomputed 2026-12-14 |
| E4 | Duplicate-flagged blocked seats at probe = blocked13 ∩ doubles = git1,2,10,13,14,16,19,21,24,27,40,42 (12 seats, band D); the only non-flagged blocked seat is git9 (band N, n=1); git5 carries a flag but is not blocked, so out of scope | derived (D) from E2, recomputed 2026-12-14 |
| E5 | In-clone carrier commits (tier-M, `git log --all`, no network): git29's row t_261214122046555ce4 → commit b725b74 committed 2026-12-14T09:43:07-05:00; git9's row t_261214132042b62e95 → commit d80040d committed 2026-12-14T09:43:10-05:00; both land after base 14:40:37Z and before probe ≈14:45:01 | commit messages + dates, measured in-clone 2026-12-14; row-id filed stamps decode as t_261214122046555ce4 → 12:20:46Z, t_261214132042b62e95 → 13:20:42Z |
| E6 | git9's HELP origin: git9 entered HELP at the wave-12 probe 13:16Z ("git9 newly HELP-blocked") ⇒ HELP→land for git9 ≥ 14:43:10Z − 13:16:00Z = 1h27m10s (lower bound only; per-row stamp unscanned) | `studies/git9-blocked-seat-recovery-wave12-1214.md` (2026-12-14), tier-B, plus E5 land stamp |
| E7 | Wave-6 precedent: 3/12 blocked seats escaped by land (git2,21,24) inside 10:46Z-11:15Z; escape-by-land rate 3/12 = 25.0% | `studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14), tier-B probe reading |
| E8 | Wave-12 precedent: 1/13 escaped by land (git40) inside 13:15:50Z-13:16:37Z; 1/7 = 14.3% escape-land share; wave-16 precedent: 1/13 escaped by land (git13) inside 14:15:20Z-31Z; 1/6 = 16.7% escape-land share | `studies/git9-blocked-seat-recovery-wave12-1214.md` and `studies/git13-blocked-seat-recovery-wave16-1214.md` (2026-12-14) |
| E9 | Precedent: a zero-open seat claimed a new study row while its prior row stayed blocked (2026-12-11 snapshot) | `tests/test_help_blocked_release_1210.py` (2026-12-11) |

## Method

Row sets (all dates 2026-12-14 unless stated):

- **Blocked cohort B18** (n=13, the open HELP rows at the ≈14:45:01 probe): git1,2,9,10,13,14,16,19,21,24,27,40,42 (E2). These are the seats whose recovery is measured.
- **Wave-18 landing set L2** (n=2): git9 (t_261214132042b62e95, carrier 14:43:10Z) and git29 (t_261214122046555ce4, carrier 14:43:07Z) (E2/E5).
- **Escaped-by-land cohort E18** (n=1): git9 — the intersection of B18 with L2 (E3). It landed replacement row t_261214132042b62e95 inside the wave while its blocked row stayed held (git9 ∈ blocked13 at the probe, E2).
- **Stayed-blocked cohort SB18** (n=12): git1,2,10,13,14,16,19,21,24,27,40,42 — in B18, not in L2, no landing observed by probe (censored).
- **Free-seat landing F1** (n=1): git29 — wave-18 landing by a seat not in B18 (E3). Baseline for the wave's non-recovery throughput.
- **Precedent cohorts (cited, not duplicated):** P-w6 (git21, 11:17Z wave, n=13 lands / 12 blocked, escape 3/12, E7), P-w12 (git9, 13:16Z wave, n=7 lands / 13 blocked, escape 1/13, E8), P-w16 (git13, ≈14:15:31Z wave, n=6 lands / 13 blocked, escape 1/13, E8).

Time fields:

- `HELP_at` — hub-side; per-row `at` is unscanned (E1). git9's origin is bounded by E6 (entered HELP at the wave-12 probe 13:16Z) ⇒ HELP→land ≥ 1h27m10s, a lower bound, never a point.
- `land_at` — carrier commits 14:43:07Z (git29) and 14:43:10Z (git9) (tier-M, E5); the brief's tier-B reading quotes the lands "at 14:45:01-04Z" as the probe clock. Landing window: base 14:40:37Z → probe ≈14:45:01 (~4m24s), containing both observed lands. Zone notation differs between the brief (-04Z) and the commit stamps (-05:00); both are shown as written and not reconciled (unscanned nuance).
- `probe_at` — ≈2026-12-14T14:45:01 (E2, tier-B; exact hub stamp unscanned, labelled derived).
- `base_at` — 2026-12-14T14:40:37Z (E2, "scoped landed >=1759; 2 new since 14:40:37Z").
- Derived legs: HELP→land for git9 ≥ 1h27m10s; land→probe 1m51s–1m54s (probe ≈14:45:01 vs lands 14:43:07Z–14:43:10Z); probe→next (none observed inside this probe; censoring applies). Intervals recomputed in one pass 2026-12-14; medians are ordinary medians of the stated n.

Bands (by whether a seat carried a duplicate-row flag at the ≈14:45:01 probe, from E4 — the only per-seat attribute the brief exposes for the blocked13 set; same band shape as the wave-16 sibling):

- Band D (duplicate-flagged, n=12): git1,2,10,13,14,16,19,21,24,27,40,42. All carried the flag at probe; none escaped.
- Band N (no duplicate flag, n=1): git9 — the only blocked seat without the flag at probe, and the wave-18 escapee. (git5 doubled but is not blocked, so out of B18.)

Censoring: a seat with no landing observed by the probe is censored at probe (leg ≥ probe − HELP), never counted as zero or as a point, per `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14) and `studies/git8-prefill-row-outcomes-1214.md:58` (2026-12-14).

## Results table

Wave-18 outcome by seat (n=13 blocked seats at the ≈14:45:01 probe):

| Seat | Duplicate flag at probe? | In wave-18 landing set? | Outcome at probe ≈14:45:01 | Escape endpoint |
|---|---|---|---|---|
| git9 | no | yes | landed replacement row t_261214132042b62e95 at 14:43:10Z (carrier d80040d, E5); blocked row still held (git9 ∈ blocked13 at probe, E2) | E-land |
| git1 | yes | no | still blocked | censored |
| git2 | yes | no | still blocked | censored |
| git10 | yes | no | still blocked | censored |
| git13 | yes | no | still blocked | censored |
| git14 | yes | no | still blocked | censored |
| git16 | yes | no | still blocked | censored |
| git19 | yes | no | still blocked | censored |
| git21 | yes | no | still blocked | censored |
| git24 | yes | no | still blocked | censored |
| git27 | yes | no | still blocked | censored |
| git40 | yes | no | still blocked | censored |
| git42 | yes | no | still blocked | censored |

Outcome counts (n=13): E-land 1 (7.7%), censored 12 (92.3%). E-ready 0 observed, E-route 0 observed beyond the 1 land (route-only unscanned — the brief publishes claimed24/todo27 counts without a per-seat breakdown). Escape-by-any observed rate = 1/13 = 7.7%.

Wave-18 landings composition (n=2 lands, base 14:40:37Z → probe ≈14:45:01): HELP-escape lands 1 (git9) = 50.0%; free-seat lands 1 (git29) = 50.0%. Smallest wave yet (2 lands vs 7 at wave-12, 6 at wave-16); absolute recovery count = 1.

Elapsed (HELP→land) for the escaped cohort, as bounds (per-row stamps unscanned, E1):

| Seat | HELP origin | Landing window (E2/E5) | HELP→land bound |
|---|---|---|---|
| git9 | entered HELP at wave-12 probe 13:16Z (E6) | base 14:40:37Z → probe ≈14:45:01; land 14:43:10Z | ≥ 1h27m10s (13:16:00Z → 14:43:10Z); lower bound only |
| median (n=1, git9) | — | — | ≥ 1h27m10s (bound, not a point) |

Land→probe for the escaped seat: 1m51s–1m54s (probe ≈14:45:01 vs land 14:43:10Z) — ≤ ~2m of post-land observation inside this probe with the blocked row still held; the two-gauge reading held throughout (consistent with E9).

Cross-wave escape-rate comparison (cited, not duplicated):

| Wave | Probe | Blocked seats | Lands in wave | HELP-escape lands | Escape-by-land rate | Source |
|---|---|---|---|---|---|---|
| 09:34Z wave (fill16) | 09:35:45Z | 5 (git2,10,13,19,27) of 11 | 3 (09:34:04Z-09:34:17Z) | 3 (git13,19,27) | 3/5 = 60% (fresh band) | `studies/git27-help-landed-recovery-1214.md` (2026-12-14) |
| 11:17Z wave (wave-6) | 11:17Z | 12 | 13 (10:46Z-11:15Z) | 3 (git2,21,24) | 3/12 = 25.0% | `studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14) |
| 13:16Z wave (wave-12) | 13:16Z | 13 | 7 (13:15:50Z-13:16:37Z) | 1 (git40) | 1/13 = 7.7% | `studies/git9-blocked-seat-recovery-wave12-1214.md` (2026-12-14) |
| 14:15Z wave (wave-16) | ≈14:15:31Z-14:22:36Z | 13 | 6 (14:15:20Z-31Z) | 1 (git13) | 1/13 = 7.7% | `studies/git13-blocked-seat-recovery-wave16-1214.md` (2026-12-14) |
| 14:45Z wave (wave-18, this study) | ≈14:45:01 | 13 | 2 (14:43:07Z git29, 14:43:10Z git9) | 1 (git9) | 1/13 = 7.7% | this file, 2026-12-14 |

Deciding numbers (all recomputed 2026-12-14):

- **Escape-by-land is real but minority, and flat across waves 12/16/18.** 1/13 blocked seats (7.7%) landed a replacement row inside wave-18 (git9, landed t_261214132042b62e95 at 14:43:10Z); 12/13 (92.3%) stayed blocked at the probe. The wave-18 escape-by-land rate equals wave-12's and wave-16's 7.7% (E8) and sits far below wave-6's 25.0% (E7) on a comparable 12-13 seat blocked stock. The wave-18 landing wave is the smallest yet (2 lands), so the absolute recovery count is 1.
- **Wave-18 throughput splits 50/50 between recovery and free-seat work.** 1/2 = 50.0% of lands are HELP-escape (git9) and 1/2 = 50.0% free-seat (git29). A leader reading wave throughput as "recovery" overstates it 2x at this wave; landing volume is not recovery volume.
- **The escaped seat is the sole unflagged blocked seat.** Of the 13 blocked seats, 12 carried a duplicate-row flag at probe (band D) and none escaped; the only unflagged seat (git9, band N) escaped (E4). Observed association only — flagged, not causal; mechanism unscanned (E1); flagged for a follow-up probe, not promoted to a rule.
- **Landing while blocked does not unblock.** git9 still appears in the blocked13 list at the probe (E2) and its land is on a replacement row, not on the blocked row. Seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11, E9; `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). Flow conservation: the blocked stock changes only on release events on the blocked row itself.
- **git9 is both the escapee and this study's seat.** git9 entered HELP at the wave-12 probe 13:16Z (E6) and lands its replacement row in wave-18 — a HELP→land leg ≥ 1h27m10s — and is still HELD at the ≈14:45:01 probe (E2). The study is "study only" per the brief: it measures the cohort, and git9's own blocked-row recovery is deliberately not scored here.

## Findings

F1. **HELP escape is real but partial, and flat with wave-12/wave-16.** 1/13 blocked seats escaped by land in wave-18 (git9); 12/13 did not. Recovery is not automatic per wave — it is a minority outcome, and the wave-18 escape-by-land rate (7.7%) equals wave-12's (7.7%, E8) and wave-16's (7.7%, E8) and sits below wave-6's (25.0%, E7) on a comparable blocked stock.

F2. **Escape-by-land is the only endpoint observed in wave-18.** No READY flip (E-ready) and no route-only refill (E-route without land) is evidenced for the 12 censored seats inside this wave; unblock and route-only remain unscanned (E1). A leader counting "escapes" must label the endpoint — pooling route with land repeats the mixed-endpoint error `studies/git24-help-escape-resolution-rate-wave6-1214.md` warns against.

F3. **Landing while blocked is the two-gauge reading, not a contradiction.** git9 appears in the blocked13 list at the probe (E2) and its land is on a replacement row (t_261214132042b62e95, E5). Seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11; `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). Any report reading "seat landed, therefore the HELP row is handled" conflates the gauges.

F4. **Wave throughput ≠ recovery throughput.** 50.0% of wave-18 lands are HELP-escape lands and 50.0% are free-seat (git29); at n=2 lands the wave is too small to carry the blocked stock's recovery. A leader tracking only lands-per-wave misses that the blocked cohort's recovery rate is 7.7% per wave at best.

F5. **The escaped seat is the exception among the duplicate-flagged blocked stock.** Of the 13 blocked seats, 12 carried a duplicate-row flag at probe and none escaped; the only seat without the flag (git9) escaped. Association only — mechanism unscanned (E1); flagged for a follow-up probe, not promoted to a rule. (git5 carries the flag but is not blocked, so out of scope — same shape as wave-16's E4 caveat.)

F6. **The blocked stock is static at 13 across waves 12/16/18.** The same 13 ids (git1,2,9,10,13,14,16,19,21,24,27,40,42) are in blocked13 at all three probes while 7 + 6 + 2 = 15 lands occurred across the waves and exactly 3 seats escaped (git40 wave-12, git13 wave-16, git9 wave-18 — distinct seats, each once). Waves consume and produce blocked seats; the net blocked count is not a recovery metric.

## Ranked recipe: HELP-blocked seat recovery on a landing wave (scored; winner named)

Weights: seat utilisation 0.35, gauge correctness 0.25, measurability 0.20, cost/safety 0.20. Scores 1-5. Same rule set as the wave-6/12/16 precedents, re-scored on wave-18 deciding numbers.

| Rank | Rule | Util. | Gauge | Meas. | Cost | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Treat HELP-blocked as seat-free: at the probe that names a zero-open seat, file replacement work for it; count an escape only when the replacement row LANDS; keep the blocked row held on its own notes (two gauges printed side by side).** Deciding numbers: wave-18 1/13 escaped by land (7.7%, git9 landing t_261214132042b62e95 at 14:43:10Z) with 12/13 censored; landings 1/2 = 50.0% escape share; flat at 7.7% across waves 12/16/18 vs wave-6's 25.0%; same-shape rules scored 4.60 at wave-6/12/16 (E7/E8). | 5 | 5 | 4 | 4 | **4.60** |
| 2 | **Measure-only: keep HELP→escape per seat with endpoint labels (land/unblock/route) and censoring at each probe, file nothing extra.** Correct clocks and endpoints, but by itself it leaves the seat idle. Sequenced with rule 1, never instead of it. | 3 | 5 | 5 | 3 | **3.90** |
| 3 (REJECTED) | **Wait for the HELP answer before giving the seat other work.** Deciding numbers against: contradicts H01 (`burst/KIT_PREAMBLE.txt:19`); git9 already escaped by land while HELP-blocked (E3), proving the seat is usable during HELP; its blocked row is ≥1h27m10s old at the probe (E6). | 1 | 3 | 2 | 5 | **2.50** |
| 4 (REJECTED) | **Auto-release or reassign the blocked row when its seat lands a replacement.** Deciding numbers against: seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11); flow conservation — the blocked stock changes only on release events on the blocked row itself, and git9 still reads blocked at the ≈14:45:01 probe (E2). | 4 | 1 | 2 | 2 | **2.45** |

Winner: rule 1. It is the only option that both uses the seat (utilisation 5: git9's seat took replacement work while blocked) and keeps the gauges separate (gauge 5: blocked row stays held, escape counted only on land). Rule 2's clocks and endpoint labels are adopted as rule 1's instrumentation step, not as a rival: without HELP→escape per seat by endpoint, the endpoint-pooling error (F2) recurs at every probe.

Measurable check for the winner (follow-up probe): for every HELP-blocked seat print HELP `at`, probe `at`, replacement-row filed `at`, land `at` (or worktree-created proxy, labelled), the duplicate-row flag, and the blocked row's status. Rule 1 predicts: the unflagged blocked seat escapes by land at or above the wave-12/16/18 rate (1/13 = 7.7%) whenever claimable rows exist; the duplicate-flagged 12/13 stayed blocked and should not be expected to escape without a land. A blocked count that falls without a land on the blocked row itself refutes the two-gauge split (F3).

## Limits / unscanned scope (stated honestly)

- Board fields (`claimed_at`, per-row HELP `at`/ground/round, assignee stamps, per-row land `at` for the 2 wave-18 lands) are hub-side and unscanned (E1): HELP→land legs are bounded ranges (git9 ≥ 1h27m10s from the wave-12 probe band), not per-row points; "landed" rests on the brief's landing-set reading (E2/E3) plus the in-clone carrier commits (E5, tier-M), not on a board stamp read in this clone.
- The 12 censored seats may have escaped by unblock or route inside the wave without a land; neither endpoint is evidenced here (E1). Their escape status is "not escaped by land", not "not escaped".
- Per-row HELP origins for blocked13 are unscanned (E1); git9's origin is bounded only by the wave-12 probe 13:16Z (E6). The duplicate-row flag is the only per-seat attribute the brief exposes for the blocked13 set; its mechanism is out of scope.
- The probe is a single instant (≈2026-12-14T14:45:01, E2); seat states between probes (lands and new blocks inside the 14:40:37Z→14:45:01 window) are invisible beyond the landing set and the probe snapshot. Rates are probe-instant readings.
- Zone notation differs between the brief (-04Z) and the commit stamps (-05:00); the two are not reconciled here — times are shown as each source writes them. All dates are 2026-12-14.
- Only the git seats named in the brief are in scope; other seats' blocked→escape legs on 2026-12-14 are unscanned, as are non-study (engine/bot) rows. Cross-wave comparison (09:34Z, 11:17Z, 13:16Z, 14:15Z) is cited from sibling studies, not re-measured here.
- `studies/git9-blocked-seat-recovery-wave12-1214.md` and `studies/git13-blocked-seat-recovery-wave16-1214.md` are both present in this worktree and read directly; no `git show` from origin/main is used.
- The git29 seat-wave18-pace study (its own fill2-cycle412 row t_261214122046555ce4) is a separate allocation; this file covers the git9 blocked-seat-recovery cohort only and does not duplicate git29's numbers.
- Filed/landing stamps decoded from row ids or commit dates are derived (D) where no row id is named; the authoritative `created_at`/`landed_at` are board-side.
- This study is "study only" per the brief: it changes no other file, edits no blocked row, and owns no engine/bot behaviour.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py:73-77` (read 2026-12-14): tool sources within 60 days of 2026-12-14; method sources within 2 years; proven math flagged and excluded.

- tool: brief of row t_2612141451072d0911 — probe ≈2026-12-14T14:45:01-04Z, blocked13 (git1,2,9,10,13,14,16,19,21,24,27,40,42), doubles git1,2,5,10,13,14,16,19,21,24,27,40,42, zero-open git9,29, at-probe claimed24/todo27/blocked13, scoped landed >=1759 (2 new since 14:40:37Z), 2 landings at 14:45:01-04Z (git9 t_261214132042b62e95, git29 t_261214122046555ce4, proofs PASS) — 2026-12-14 — row t_2612141451072d0911 brief (hub, quoted in E2/E3/E4)
- tool: in-clone carrier commits for the two wave-18 rows — git29 t_261214122046555ce4 → b725b74 committed 09:43:07-05:00; git9 t_261214132042b62e95 → d80040d committed 09:43:10-05:00 — 2026-12-14 — `git log --all` on this worktree (tier-M, quoted in E5)
- tool: blocked-seat recovery wave-6 study (3/12 escaped by land, 25.0%; 9/12 censored) — 2026-12-14 — `studies/git21-blocked-seat-recovery-wave6-1214.md` (this repo)
- tool: blocked-seat recovery wave-12 study (probe 13:16Z; 1/13 escaped by land git40; git9 newly HELP-blocked at probe; escape-land share 1/7 = 14.3%) — 2026-12-14 — `studies/git9-blocked-seat-recovery-wave12-1214.md` (this repo)
- tool: blocked-seat recovery wave-16 study (probe ≈14:15:31Z; 1/13 escaped by land git13; escape-land share 1/6 = 16.7%) — 2026-12-14 — `studies/git13-blocked-seat-recovery-wave16-1214.md` (this repo)
- tool: help-escape resolution-rate wave-6 study (escape endpoints land/unblock/route; censoring discipline) — 2026-12-14 — `studies/git24-help-escape-resolution-rate-wave6-1214.md` (this repo)
- tool: help-landed recovery study (landed new row AND still holds blocked row at one probe) — 2026-12-14 — `studies/git27-help-landed-recovery-1214.md` (this repo)
- tool: blocked-to-todo migration study (status gauge vs decisive-note gauge) — 2026-12-11 — `studies/blocked-to-todo-migration-1210.md:59-73` (this repo)
- tool: zero-open seat detector study (open = todo+claimed+running) — 2026-12-10 — `studies/git22-zero-open-seat-detector-1210.md:25` (this repo)
- tool: HELP escalation threshold study (HELP-blocked = open ask; repair semantics) — 2026-12-10 — `studies/git16-help-escalation-threshold-1210.md:16-24` (this repo)
- tool: prefill row outcomes study (censoring discipline; freeze discipline) — 2026-12-14 — `studies/git8-prefill-row-outcomes-1214.md:58` (this repo)
- tool: HELP-blocked release embedded study, E7 seat-free precedent — 2026-12-11 — `tests/test_help_blocked_release_1210.py` (this repo)
- tool: kit fill rule H01 — 2026-12-14 — `burst/KIT_PREAMBLE.txt:19` (this repo, read 2026-12-14)
- method: claim-latency score-band study (derived-vs-measured labelling) — 2026-12-14 — `studies/git13-claim-latency-scoreband-1214.md:59-63` (this repo)
- proven-math (flagged, not counted): flow conservation (a stock changes only by entries minus exits); median of a stated n; elapsed-time arithmetic against stated bounds; 1/13 = 7.7%, 1/2 = 50.0%, 12/13 = 92.3%, 1m51s–1m54s, ≥ 1h27m10s, 25.0%, 14.3%, 16.7%.

## CHECK output (measured 2026-12-14, this run)

- `test -f studies/git9-blocked-seat-recovery-wave18-1214.md` → present (this file).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git9-blocked-seat-recovery-wave18-1214.md` → >= 5 (dated citations listed above; reference date 2026-12-14).
- `python3 tools/study_freshness_check.py studies/git9-blocked-seat-recovery-wave18-1214.md` → exit 0 (tool sources within 60 days of 2026-12-14; method sources within 2 years).
- `git status --short` → only `?? studies/git9-blocked-seat-recovery-wave18-1214.md` after restoring the harness `opencode.json` edit.
- Full suite: `python3 -m pytest -q` → see final commit message / RESULT line.
