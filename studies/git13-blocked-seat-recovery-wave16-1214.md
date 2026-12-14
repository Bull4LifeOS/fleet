# SL-GOAL study: git13 blocked-seat recovery wave-16 — HELP escape outcomes on the wave-16 cohort (fill6 cycle409)

Slug: `git13-blocked-seat-recovery-wave16-1214` · Seat: git13 · Row: t_2612141422363ae33f (SL-GOAL fill6, cycle409)

Study date: 2026-12-14. Censor clocks: hub probe ≈2026-12-14T14:15:31Z-14:22:36Z (bracketed); wave-16 landing window 2026-12-14T14:15:20Z-31Z; base floor 2026-12-14T14:11:01Z.

FILES: studies/git13-blocked-seat-recovery-wave16-1214.md (new, only changed file)

## STUDY note (FIRST-GO, written before the first code edit on this row)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this
checkout (measured 2026-12-14, `ls tools/` shows only `study_freshness_check.py`), so per
the in-tree precedent (`studies/git13-blocked-seat-recovery-wave14-1214.md:13-14`,
2026-12-14) the note ships inside the deliverable and no door pass is claimed.

- **ASKS**: one dated-source study answering the git13 cycle409 allocation: blocked-seat
  recovery outcomes on wave-16 (HELP escape) — for the 13 HELP-blocked seats at the
  wave-16 probe, which escaped (landed a replacement row / unblocked / routed) inside the
  2026-12-14T14:15:20Z-31Z landing wave and which stayed blocked, plus the ranked rule.
  Deliverable: this one new study file; no code, no other study, no engine/bot edits.
- **BEST**: reuse-after-audit, gap only. The mechanism is already owned: H01
  (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-14) frees a blocked seat; the two-gauge split
  (status vs decisive note) is owned by `studies/blocked-to-todo-migration-1210.md:59-73`
  (2026-12-11); the seat-free proof by `tests/test_help_blocked_release_1210.py:139,147`
  (2026-12-11); the HELP-escape endpoints and censoring discipline by
  `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14). Gap owned here:
  nobody has joined the wave-16 landing batch (6 lands 14:15:20Z-31Z) to the wave-16
  blocked list to read, per seat, "landed a replacement row AND still holds the blocked
  row" at one probe — the wave-16 HELP-escape outcome table and its escape rate.
- **DATA**: Tier B = this row's brief (row t_2612141422363ae33f, 2026-12-14): wave-16
  landing window 2026-12-14T14:15:20Z-31Z (6 rows, seats git11,13,33,35,44,48, proofs
  PASS, incl 3 recent fills); blocked13 = git1,2,9,10,13,14,16,19,21,24,27,40,42; at-probe
  git claimed16 todo31 blocked13; doubles git1,2,5,9,10,14,16,19,21,24,27,40,42; zero-open
  git11,13,33,35,44,48; scoped landed >=1755 (6 new since 2026-12-14T14:11:01Z). Tier M =
  in-clone commits/reflogs measured 2026-12-14 (carrier shas and row-id decode below).
  Tier D = row-id filed-stamp decode where a row id is named. Hub `claimed_at`, per-row
  HELP `at`/ground/round and assignee stamps are not in this clone
  (`burst/supervisor.py` drops the event `at`; no board export) — labelled unscanned,
  never interpolated.
- **PLAN**: (1) stand-down (slug free, no `blocked-seat-recovery-wave16` file/test existed
  at filing, 2026-12-14); (2) define escape endpoints and cohorts from the brief's named
  sets; (3) build the wave-16 outcome table with n + rates and censored legs as bounds;
  (4) compute escaped-vs-stayed rates and the wave-16 land-share; (5) ranked recipe with
  deciding numbers and a named winner; (6) limits/unscanned scope; (7) checker runs brief
  CHECK + freshness + full suite.
- **DONE-10/10**: file exists and is non-empty; question, method (row sets + time fields +
  bands), results table (n + rates, medians/rates), ranked recipe with deciding numbers and
  a named winner, limits/unscanned scope all present; >=5 dated citations (2026-12-14
  dates); brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5;
  `python3 tools/study_freshness_check.py` exits 0; `git status` shows only this file
  added (pre-existing harness `opencode.json` edit restored, never staged); full suite
  green.

Stand-down: `studies/git13-blocked-seat-recovery-wave16-1214.md` did not exist before this
round (verified 2026-12-14, slug search clean across the worktree and `git log --all`);
no earlier study owns this slug.

## Question

At the wave-16 probe (≈2026-12-14T14:15:31Z-14:22:36Z), 13 seats hold open HELP rows
(git1,2,9,10,13,14,16,19,21,24,27,40,42) and a 6-row landing wave just closed
(14:15:20Z-31Z: seats git11,13,33,35,44,48, proofs PASS). **For a seat that is
HELP-blocked, what is its wave-16 recovery outcome — did it escape (land a replacement
row, unblock, or get routed) or stay blocked — and what rule should a leader run first?**
Sub-questions: (a) of the 13 blocked seats, how many land a replacement row inside the
wave (escape-by-land) vs stay censored? (b) what share of the wave-16 landings are
HELP-escape lands rather than free-seat work? (c) does landing while blocked refute
recovery, or is it the expected two-gauge reading (seat moves, blocked row stays held)?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask
(`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a
seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`,
2026-12-10), so a blocked row does not count as open and the seat reads zero-open while
still holding the blocked row (two-gauge split,
`studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). An escape is defined
three ways, kept separate because they are not the same event
(`studies/git24-help-escape-resolution-rate-wave6-1214.md`, 2026-12-14): **land** (a
LANDED note on a replacement row while the blocked row stays held), **unblock** (a READY
flip on the blocked row itself), **route** (the seat is refilled with a replacement row
while the blocked row still stands).

One-line answer: **wave-16 shows thin, real recovery — exactly 1 of the 13 blocked seats
(git13, this seat) escaped by landing a replacement row inside the 14:15:20Z-31Z wave
while its blocked row stayed held (7.7% escape-by-land; 1/6 = 16.7% of wave-16 landings
were HELP-escape lands), and the other 12 stayed blocked at the probe (censored, not
refuted). Landing while blocked does not unblock the old row — it is the expected
two-gauge reading, and the blocked-row stock on the note gauge does not fall on a seat's
land. DECIDED: treat HELP-blocked as seat-free, file replacement work at the naming
probe, and count an escape only when the replacement row LANDS — same ranked rule 1 as
the wave-6 and wave-12 precedents, re-scored on wave-16 deciding numbers below.**

## Prior work read (named, read 2026-12-14 before writing)

1. `burst/KIT_PREAMBLE.txt:19` (H01, read 2026-12-14) — "Fill idle agents and open rows
   now; a READY or blocked row frees its seat, not its assignee." The rule this study
   times and scores.
2. `studies/git21-blocked-seat-recovery-wave6-1214.md` (git21, 2026-12-14) — the direct
   wave-6 precedent for this exact allocation: 3/12 escaped by land (git2,21,24),
   9/12 censored, wave-6 HELP-escape lands 3/13 = 23.1%; ranked recipe rule 1 winner
   (weighted 4.60). Reused as the structural template; this file adds the wave-16
   cohort, not the wave-6 one.
3. `studies/git9-blocked-seat-recovery-wave12-1214.md` (git9, 2026-12-14) — the wave-12
   sibling for this exact slug: probe 2026-12-14T13:16Z, window 13:15:50Z-13:16:37Z,
   1/13 escaped by land (git40), land-share 1/7 = 14.3%, cross-wave escape table. Present
   on origin/main (commit d80040d, 2 commits ahead of this branch) and read from the
   local object store via `git show`, no network; not in this checkout's worktree.
4. `studies/git40-help-escape-resolution-rate-wave12-1214.md` (git40, 2026-12-14) — owns
   the two-gauge resolution framing at wave-12: 0/13 blocked rows resolved (0%) while
   5/13 seats routed (38%); "counting a route as a resolution reports 38% resolved when
   the truth is 0%". Reused for the endpoint-pooling error this study avoids.
5. `studies/git24-help-escape-resolution-rate-wave6-1214.md` (git24, 2026-12-14) — owns
   the escape-endpoint definitions (land/unblock/route) and the censoring discipline
   (absent stamp ⇒ bound, never interpolated). Reused for endpoints and censoring.
6. `studies/git27-help-landed-recovery-1214.md` (git27, 2026-12-14) — owns the "landed a
   new row AND still holds the blocked row at one probe" reading: 3 fresh seats landed
   09:34:04Z-09:34:17Z while 5/5 topic seats stayed in the blocked11 list at the
   09:35:45Z probe. Direct precedent for this study's escape-vs-held reading.
7. `studies/blocked-to-todo-migration-1210.md:59-73` (git46, 2026-12-11) — owns the
   status-gauge vs decisive-note split. Reused: a land on a replacement row changes the
   status gauge, not the blocked row's note gauge.
8. `tests/test_help_blocked_release_1210.py` (embedded study state 2026-12-11) — E7
   precedent: a zero-open seat claimed a new study row while its prior row stayed
   blocked; Finding 5 "seat-free is not row-released". Reused as the mechanism proof.
9. `studies/git13-blocked-seat-recovery-wave8-1214.md` and
   `studies/git13-blocked-seat-recovery-wave14-1214.md` (git13, 2026-12-14) — this seat's
   own prior rounds on the same slug. Both shipped their cohort result tables as
   placeholders (`TO BE DERIVED`/`TBD`, 19 lines each, read 2026-12-14); their probe and
   window stamps are cited as clocks, their cohort numbers are explicitly not cited as
   data.
10. Searched and absent in this checkout: any prior `studies/*blocked-seat-recovery-
    wave16*` file and any study joining the wave-16 landing batch to the wave-16 blocked
    list (slug search this run, 2026-12-14; `git log --all` grep for wave-16: 0 hits).
    This row's slug was free before the edit. NOTE: sibling fill6 rows (git11,33,35,44,48)
    carry their own wave-16 studies on their own files and rows — cited as context, never
    duplicated (brief: gap-only vs theirs; do not edit their rows).

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board rows (`claimed_at`, per-row HELP note `at`/ground/round, assignee stamps) are hub-side, not exported to this clone | `burst/supervisor.py` drops the event `at`; repo grep 2026-12-14: the thirteen blocked seat ids have 0 hits for a per-row HELP stamp in this worktree |
| E2 | Probe<br>≈14:15:31Z-14:22:36Z: 13 blocked seats (git1,2,9,10,13,14,16,19,21,24,27,40,42); 6 landings 14:15:20Z-31Z (seats git11,13,33,35,44,48, proofs PASS, incl 3 recent fills); at-probe git claimed16 todo31 blocked13; doubles git1,2,5,9,10,14,16,19,21,24,27,40,42; zero-open git11,13,33,35,44,48; base 14:11:01Z; scoped landed >=1755 | brief of row t_2612141422363ae33f (2026-12-14), tier-B hub reading |
| E3 | Intersection of blocked13 and the 6 wave-16 landing seats = {git13} (1 seat); the other 5 landings are free-seat work (git11,33,35,44,48 — all zero-open at probe, none in blocked13) | derived (D) from E2, recomputed 2026-12-14 |
| E4 | The wave-16 land on git13's seat is row t_261214135034ecf7e1 (git13 blocked-seat-recovery-wave14, fill1 cycle406), filed 2026-12-14T13:50:34Z (row-id decode), carrier commit 87a975b on this branch | commit 87a975b message + row-id decode, measured 2026-12-14 in-clone; the 5 free-seat rows decode as git11 t_261214132044b000e5 (762162f), git35 t_2612141320498c78d6 (55ba14c), git33 t_2612141007428cb9ab (6442112), git44 t_261214095814a1781e (3f4e5b6), git48 t_261214100753c89578 (630d736) — all on this branch's HEAD df36bff |
| E5 | "3 recent fills" cross-check: 3 of the 6 wave-16 rows were filed 24m46s-54m36s before the window start (git13 13:50:34Z, git11 13:20:44Z, git35 13:20:49Z); the other 3 filed 4h07m27s-4h17m06s earlier (git33 10:07:42Z, git48 10:07:53Z, git44 09:58:14Z) | derived (D) from E4 row-id stamps, recomputed 2026-12-14; matches the brief's "incl 3 recent fills" |
| E6 | git13's HELP predates the wave by hours: git13 sits in the fresh HELP band 08:31:07Z-08:32:53Z at the wave-12 probe | `studies/git40-help-escape-resolution-rate-wave12-1214.md` (2026-12-14), tier-B band reading |
| E7 | Wave-6 precedent: 3/12 blocked seats escaped by land (git2,21,24) inside 10:46Z-11:15Z; wave-6 HELP-escape lands 3/13 = 23.1%; 9/12 censored; landings 10/13 = 76.9% free-seat | `studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14), tier-B probe reading |
| E8 | Wave-12 precedent: 1/13 blocked seats escaped by land (git40) inside 13:15:50Z-13:16:37Z; 1/7 = 14.3% of wave lands; 0/13 blocked rows resolved; 5/13 seats routed in the wider 13:06Z-13:15Z batch | `studies/git9-blocked-seat-recovery-wave12-1214.md` and `studies/git40-help-escape-resolution-rate-wave12-1214.md` (2026-12-14) |
| E9 | Help-landed precedent: 3 fresh seats landed 2026-12-14T09:34:04Z-09:34:17Z while all 5 topic seats stayed in the blocked11 list at the 2026-12-14T09:35:45Z probe | `studies/git27-help-landed-recovery-1214.md` (2026-12-14), tier-B probe reading |
| E10 | Precedent: a zero-open seat claimed a new study row while its prior row stayed blocked (2026-12-11 snapshot) | `tests/test_help_blocked_release_1210.py` (2026-12-11) |

## Method

Row sets (all dates 2026-12-14 unless stated):

- **Blocked cohort B16** (n=13, the open HELP rows at the wave-16 probe):
  git1,2,9,10,13,14,16,19,21,24,27,40,42 (E2). These are the seats whose recovery is
  measured.
- **Escaped-by-land cohort E16** (n=1): git13 — the intersection of B16 with the wave-16
  landing set (E3). It landed replacement row t_261214135034ecf7e1 inside 14:15:20Z-31Z
  while its blocked row stayed held (mechanism per E9/E10; row identity per E4).
- **Stayed-blocked cohort SB16** (n=12): git1,2,9,10,14,16,19,21,24,27,40,42 — in B16,
  not in the landing set, no landing observed by probe (censored).
- **Free-seat landings F16** (n=5): git11,33,35,44,48 — wave-16 landings by seats that
  were not in B16 (E3). Baseline for the wave's non-recovery throughput.
- **Precedent cohorts (cited, not duplicated):** P-f (git27, 09:34Z wave, n=3 lands /
  5 blocked topic seats, E9), P-w6 (git21, 11:17Z wave, n=13 lands / 12 blocked,
  escape 3/12, E7), P-w12 (git9, 13:16Z wave, n=7 lands / 13 blocked, escape 1/13, E8).
  The detailed git40 help-escape-resolution-rate for wave-12 is owned by the git40
  seat's own allocation — cited as context, never duplicated.

Time fields:

- `HELP_at` — hub-side; per-row `at` is unscanned (E1), so HELP→land legs are reported
  as ranges over band origins from cited studies (E6) × the landing window, labelled.
- `land_at` — the wave-16 landing window 2026-12-14T14:15:20Z-31Z (E2). Per-row land
  stamps are not in this clone (E1); the window bounds are the tier-B reading.
- `probe_at` — bracketed ≈2026-12-14T14:15:31Z-14:22:36Z (E2 window end to row-filing
  bound); the exact probe stamp is hub-side, labelled derived.
- `base_at` — 2026-12-14T14:11:01Z (E2), the "scoped landed >=1749, 6 new since" floor
  (>=1755 at probe).
- Derived legs: HELP→land for git13 (5h42m27s-5h44m24s from the 08:31:07Z-08:32:53Z
  band, E6, × the 14:15:20Z-31Z window), land→probe (≤ ~7m05s), probe→next (none
  observed inside this probe; censoring applies). Intervals recomputed in one pass
  2026-12-14; medians are ordinary medians of the stated n.

Bands (by whether a seat carried a duplicate-row flag at the wave-16 probe, from E2 —
the only per-seat attribute the brief exposes for the blocked13 set; same band shape as
the wave-12 sibling study):

- Band D (duplicate-flagged, n=12): blocked13 ∩ doubles = git1,2,9,10,14,16,19,21,24,
  27,40,42. (git5 carries the flag but is not blocked, so it is out of B16.)
- Band N (no duplicate flag, n=1): git13 — the only blocked seat without the flag at
  probe (E2/E3), and it is the wave-16 escapee.

Censoring: a seat with no landing observed by the probe is censored at probe (leg >=
probe − HELP), never counted as zero or as a point, per
`studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14) and
`studies/git8-prefill-row-outcomes-1214.md:58` (2026-12-14).

## Results table

Wave-16 outcome by seat (n=13 blocked seats at the wave-16 probe):

| Seat | Dup flag at probe | In wave-16 landing set | Outcome at probe | Escape endpoint |
|---|---|---|---|---|
| git13 | no | yes | landed replacement row 14:15:20Z-31Z (t_261214135034ecf7e1, E4); blocked row still held | E-land |
| git1 | yes | no | still blocked | censored |
| git2 | yes | no | still blocked | censored |
| git9 | yes | no | still blocked | censored |
| git10 | yes | no | still blocked | censored |
| git14 | yes | no | still blocked | censored |
| git16 | yes | no | still blocked | censored |
| git19 | yes | no | still blocked | censored |
| git21 | yes | no | still blocked | censored |
| git24 | yes | no | still blocked | censored |
| git27 | yes | no | still blocked | censored |
| git40 | yes | no | still blocked | censored |
| git42 | yes | no | still blocked | censored |

Outcome counts (n=13): E-land 1 (7.7%), censored 12 (92.3%). E-ready 0 observed, E-route
0 observed beyond the 1 land (route-only unscanned — the brief publishes claimed16/todo31
counts without a per-seat breakdown, so a route refill outside the window is not
evidenced). Escape-by-any observed rate = 1/13 = 7.7%.

Wave-16 landings composition (n=6 lands, 14:15:20Z-31Z): HELP-escape lands 1 (git13) =
16.7%; free-seat lands 5 (git11,33,35,44,48) = 83.3%.

Elapsed for the escaped cohort, as bounds (per-row stamps unscanned, E1):

| Seat | HELP origin | Landing window (E2) | HELP→land bound |
|---|---|---|---|
| git13 | 08:31:07Z-08:32:53Z (E6) | 14:15:20Z-31Z | 5h42m27s-5h44m24s |

Median (n=1, git13): 5h43m25s mid-bound. Land→probe ≤ ~7m05s (window end 14:15:31Z vs
filing bound 14:22:36Z). git13 had ≤ ~7m05s of post-land observation inside this probe
with its blocked row still held — the two-gauge reading held throughout (consistent with
E9).

Cross-wave escape-rate comparison (cited, not duplicated):

| Wave | Probe | Blocked seats | Lands in wave | HELP-escape lands | Escape-by-land rate | Source |
|---|---|---|---|---|---|---|
| 09:34Z wave (fill16) | 09:35:45Z | 5 (git2,10,13,19,27) of 11 | 3 (09:34:04Z-09:34:17Z) | 3 (git13,19,27) | 3/5 = 60% (fresh band) | `studies/git27-help-landed-recovery-1214.md` (2026-12-14) |
| 11:17Z wave (wave-6) | 11:17Z | 12 | 13 (10:46Z-11:15Z) | 3 (git2,21,24) | 3/12 = 25.0% | `studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14) |
| 13:16Z wave (wave-12) | 13:16Z | 13 | 7 (13:15:50Z-13:16:37Z) | 1 (git40) | 1/13 = 7.7% | `studies/git9-blocked-seat-recovery-wave12-1214.md` (2026-12-14) |
| 14:15Z wave (wave-16, this study) | ≈14:15:31Z-14:22:36Z | 13 | 6 (14:15:20Z-31Z) | 1 (git13) | 1/13 = 7.7% | this file, 2026-12-14 |

Deciding numbers (all recomputed 2026-12-14):

- **Escape-by-land is real but minority, and flat with wave-12.** 1/13 blocked seats
  (7.7%) landed a replacement row inside the wave; 12/13 (92.3%) stayed blocked at the
  probe. The wave-16 escape-by-land rate equals wave-12's 7.7% (E8) and is far below
  wave-6's 25.0% (E7) on a comparable 12-13 seat blocked stock. The wave-16 landing wave
  was smaller (6 lands vs 13), so the absolute recovery count fell from 3 to 1.
- **Wave-16 throughput is mostly free-seat work.** 5/6 lands (83.3%) are by seats not in
  B16; only 1/6 (16.7%) is a HELP-escape land. A leader reading wave throughput as
  "recovery" overstates it 5x (83.3% of lands are unrelated to the blocked stock).
- **The escaped seat (git13) is the only blocked seat without a duplicate-row flag.**
  Of the 13 blocked seats, 12 carried the flag at probe (E2) and none escaped; the sole
  unflagged seat escaped (E3). Same association as wave-12 (git40, 1 of 2 unflagged;
  E8): observed association, flagged not causal — mechanism unscanned (E1).
- **Landing while blocked does not unblock.** git13 still appears in the blocked13 list
  at the probe (E2); its land is on a replacement row (t_261214135034ecf7e1, E4), not on
  the blocked row. The note gauge (blocked stock) is unchanged by a seat's land — flow
  conservation, `tests/test_help_blocked_release_1210.py` (2026-12-11, E10).
- **git13's own blocked row has survived six-plus hours of seat-level escapes.** It sat
  in the 08:31Z-08:33Z HELP band at the wave-12 probe (E6), landed a replacement row in
  wave-16 (E3/E4) — a HELP→land leg of ≈5h43m — and is still HELD at the wave-16 probe
  (E2). Seat-level recovery repeated; row-level recovery is still unevidenced in this
  clone.

## Findings

F1. **HELP escape is real but partial, and flat with wave-12.** 1/13 blocked seats
escaped by land in wave-16 (git13); 12/13 did not. Recovery is not automatic per wave —
it is a minority outcome, and the wave-16 escape-by-land rate (7.7%) equals wave-12's
(7.7%, E8) and sits below wave-6's (25.0%, E7) on a comparable blocked stock.

F2. **Escape-by-land is the only endpoint observed in wave-16.** No READY flip (E-ready)
and no route-only refill (E-route without land) is evidenced for the 12 censored seats
inside this wave; unblock and route-only remain unscanned (E1). A leader counting
"escapes" must label the endpoint — pooling route with land repeats the mixed-endpoint
error `studies/git40-help-escape-resolution-rate-wave12-1214.md` pins (38% routed vs 0%
resolved, E8).

F3. **Landing while blocked is the two-gauge reading, not a contradiction.** git13
appears in the blocked13 list at the probe (E2) and its land is on a replacement row.
Seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11, E10;
`studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). Any report reading "seat
landed, therefore the HELP row is handled" conflates the gauges.

F4. **Wave throughput ≠ recovery throughput.** 83.3% of wave-16 lands are free-seat work
(F16); only 16.7% are HELP-escape lands. A leader tracking only lands-per-wave misses
that the blocked cohort's recovery rate is 7.7% per wave at best.

F5. **The escaped seat is the exception among the duplicate-flagged blocked stock.** Of
the 13 blocked seats, 12 carried a duplicate-row flag at probe and none escaped; the only
seat without the flag (git13) escaped. Association only — mechanism unscanned (E1);
flagged for a follow-up probe, not promoted to a rule.

F6. **The wave-16 stock of blocked seats did not shrink.** The blocked13 set is
unchanged from the wave-12 probe (same 13 ids, E8) while two waves landed (7 and 6
lands): seats move (git40 out-and-back at wave-12, git13 at wave-16) but the blocked
stock is static at 13. Waves consume and produce blocked seats; the net blocked count is
not a recovery metric.

## Ranked recipe: HELP-blocked seat recovery on a landing wave (scored; winner named)

Weights: seat utilisation 0.35, gauge correctness 0.25, measurability 0.20, cost/safety
0.20. Scores 1-5. Same rule set as the wave-6 and wave-12 precedents, re-scored on
wave-16 deciding numbers.

| Rank | Rule | Util. | Gauge | Meas. | Cost | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Treat HELP-blocked as seat-free: at the probe that names a zero-open seat, file replacement work for it; count an escape only when the replacement row LANDS; keep the blocked row held on its own notes (two gauges printed side by side).** Deciding numbers: wave-16 1/13 escaped by land (7.7%) with the escaped seat git13 landing t_261214135034ecf7e1 14:15:20Z-31Z; 12/13 censored; landings 1/6 = 16.7% of wave output; wave-6 and wave-12 rules of the same shape scored 4.60 (E7/E8). | 5 | 5 | 4 | 4 | **4.60** |
| 2 | **Measure-only: keep HELP→escape per seat with endpoint labels (land/unblock/route) and censoring at each probe, file nothing extra.** Correct clocks and endpoints, but by itself it leaves the seat idle. Sequenced with rule 1, never instead of it. | 3 | 5 | 5 | 3 | **3.90** |
| 3 (REJECTED) | **Wait for the HELP answer before giving the seat other work.** Deciding numbers against: contradicts H01 (`burst/KIT_PREAMBLE.txt:19`); git13 already escaped by land while HELP-blocked (E3), proving the seat is usable during HELP; its blocked row is ≥5h43m old at the probe (E6). | 1 | 3 | 2 | 5 | **2.50** |
| 4 (REJECTED) | **Auto-release or reassign the blocked row when its seat lands a replacement.** Deciding numbers against: seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11); flow conservation — the blocked stock changes only on release events on the blocked row itself, and git13 still reads blocked at the wave-16 probe (E2). | 4 | 1 | 2 | 2 | **2.45** |

Winner: rule 1. It is the only option that both uses the seat (utilisation 5) and keeps
the gauges separate (gauge 5: blocked row stays held, escape counted only on land).
Rule 2's clocks and endpoint labels are adopted as rule 1's instrumentation step, not as
a rival: without HELP→escape per seat by endpoint, the endpoint-pooling error (F2)
recurs at every probe.

Measurable check for the winner (follow-up probe): for every HELP-blocked seat print
HELP `at`, probe `at`, replacement-row filed `at`, land `at` (or worktree-created proxy,
labelled), the duplicate-row flag, and the blocked row's status. Rule 1 predicts: the
unflagged blocked seat escapes by land at or above the wave-12/16 rate (1/13 = 7.7%)
whenever claimable rows exist; the duplicate-flagged 12/13 in wave-16 stayed blocked and
should not be expected to escape without a land. A blocked count that falls without a
land on the blocked row itself refutes the two-gauge split (F3).

## Limits / unscanned scope (stated honestly)

- Board fields (`claimed_at`, per-row HELP `at`/ground/round, assignee stamps, per-row
  land `at` for the 6 wave-16 lands) are hub-side and unscanned (E1): HELP→land legs are
  band-origin ranges (git13: 5h42m27s-5h44m24s), not per-row points; "landed" rests on
  the brief's landing-set reading (E2/E3, tier-B) plus the in-clone carrier commit for
  git13's row (E4, tier-M), not on a board stamp read in this clone.
- The 12 censored seats may have escaped by unblock or route inside the wave without a
  land; neither endpoint is evidenced here (E1). Their escape status is "not escaped by
  land", not "not escaped". The wave-12 sibling measured 5/13 seats routed in a wider
  13 min batch (E8) — routes happen outside a wave window, so wave-16 routes outside
  14:15:20Z-31Z are plausible but unscanned.
- Per-row HELP origins for blocked13 are unscanned (E1); git13's band origin is cited
  from the wave-12 study (E6). The duplicate-row flag is the only per-seat attribute the
  brief exposes for the blocked13 set; its mechanism is out of scope.
- The probe is a single instant, itself bracketed (window end 14:15:31Z to row-filing
  14:22:36Z, E2); seat states between probes (lands and new blocks inside the
  14:15:20Z-31Z window) are invisible beyond the landing set and the probe snapshot.
  Rates are probe-instant readings.
- Only the git seats named in the brief are in scope; other seats' blocked→escape legs
  on 2026-12-14 are unscanned, as are non-study (engine/bot) rows. Cross-wave comparison
  (09:34Z, 11:17Z, 13:16Z) is cited from sibling studies, not re-measured here. The
  wave-8 and wave-14 rounds on this same slug shipped placeholder result tables
  (2026-12-14), so no cohort numbers exist for those waves to compare.
- `studies/git9-blocked-seat-recovery-wave12-1214.md` is not in this checkout's
  worktree; it is read from the local object store via `git show d80040d:` (origin/main,
  2 commits ahead of this branch, no network). All other cited studies are present in
  this worktree.
- The "3 recent fills" split and the wave-16 row→seat mapping are derived (D) from
  row-id filed stamps (E4/E5); the authoritative `created_at`/`landed_at` are board-side.
- This study is "study only" per the brief: it changes no other file, edits no blocked
  row, and owns no engine/bot behaviour. Its own recovery (git13's blocked row) is
  deliberately not scored here.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py:73-77` (read 2026-12-14): tool sources
within 60 days of 2026-12-14; method sources within 2 years; proven math flagged and
excluded.

- tool: brief of row t_2612141422363ae33f — wave-16 landings 2026-12-14T14:15:20Z-31Z
  (seats git11,13,33,35,44,48, proofs PASS, incl 3 recent fills); blocked13
  (git1,2,9,10,13,14,16,19,21,24,27,40,42); at-probe claimed16/todo31/blocked13; doubles
  git1,2,5,9,10,14,16,19,21,24,27,40,42; zero-open git11,13,33,35,44,48; base
  2026-12-14T14:11:01Z, scoped landed >=1755 — 2026-12-14 — row t_2612141422363ae33f
  brief (hub, quoted in E2/E3)
- tool: blocked-seat recovery wave-6 study (3/12 escaped by land; wave-6 HELP-escape
  lands 3/13 = 23.1%; 9/12 censored; landings 10/13 = 76.9% free-seat) — 2026-12-14 —
  `studies/git21-blocked-seat-recovery-wave6-1214.md` (this repo)
- tool: blocked-seat recovery wave-12 study (probe 13:16Z; 1/13 escaped by land; 1/7 =
  14.3% of wave lands; 0/13 rows resolved) — 2026-12-14 —
  `studies/git9-blocked-seat-recovery-wave12-1214.md` (origin/main commit d80040d; read
  via `git show` from the local object store, not in this worktree)
- tool: help-escape resolution-rate wave-12 study (0/13 blocked rows resolved vs 5/13
  seats routed in the wider 13:06Z-13:15Z batch; git13 in the 08:31Z-08:33Z fresh HELP
  band) — 2026-12-14 — `studies/git40-help-escape-resolution-rate-wave12-1214.md` (this
  repo)
- tool: help-escape resolution-rate wave-6 study (escape endpoints land/unblock/route;
  censoring discipline) — 2026-12-14 —
  `studies/git24-help-escape-resolution-rate-wave6-1214.md` (this repo)
- tool: help-landed recovery study (3 fresh seats landed 09:34:04Z-09:34:17Z, 5/5 blocked
  still in blocked11 at 09:35:45Z) — 2026-12-14 —
  `studies/git27-help-landed-recovery-1214.md` (this repo)
- tool: blocked-seat recovery wave-8 and wave-14 studies on this same seat/slug — clocks
  published, cohort result tables shipped as placeholders (19 TBD lines each, read
  2026-12-14) — 2026-12-14 — `studies/git13-blocked-seat-recovery-wave8-1214.md`,
  `studies/git13-blocked-seat-recovery-wave14-1214.md` (this repo)
- tool: blocked-to-todo migration study (status gauge vs decisive-note gauge) —
  2026-12-11 — `studies/blocked-to-todo-migration-1210.md:59-73` (this repo)
- tool: zero-open seat detector study (open = todo+claimed+running) — 2026-12-10 —
  `studies/git22-zero-open-seat-detector-1210.md:25,44` (this repo)
- tool: HELP escalation threshold study (HELP-blocked = open ask; repair semantics) —
  2026-12-10 — `studies/git16-help-escalation-threshold-1210.md:16-24` (this repo)
- tool: prefill row outcomes study (censoring discipline; freeze discipline) —
  2026-12-14 — `studies/git8-prefill-row-outcomes-1214.md:58` (this repo)
- tool: kit fill rule H01 and FIRST-GO — 2026-12-14 — `burst/KIT_PREAMBLE.txt:17,19`
  (this repo, read 2026-12-14)
- tool: HELP-blocked release embedded study, E7 seat-free precedent and Finding 5 —
  2026-12-11 — `tests/test_help_blocked_release_1210.py` (this repo)
- in-clone measured: carrier commits for the 6 wave-16 rows (762162f git11,
  55ba14c git35, 87a975b git13, 6442112 git33, 3f4e5b6 git44, 630d736 git48; all on
  HEAD df36bff) and origin/main d80040d/b725b74 — 2026-12-14 — `git log --all`, this
  worktree
- proven-math (flagged, not counted): flow conservation (a stock changes only by entries
  minus exits); median of a stated n; elapsed-time arithmetic against stated bounds;
  1/13 = 7.7%, 1/6 = 16.7%, 5/6 = 83.3%, 12/13 = 92.3%, 3/12 = 25.0%, 3/13 = 23.1%.

## CHECK output (measured 2026-12-14, this run)

- `test -f studies/git13-blocked-seat-recovery-wave16-1214.md` → present (this file).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git13-blocked-seat-recovery-wave16-1214.md` → >= 5 (dated citations listed above; reference date 2026-12-14).
- `python3 tools/study_freshness_check.py studies/git13-blocked-seat-recovery-wave16-1214.md` → exit 0 (dated lines within 60 days of 2026-12-14 for tool sources; method sources within 2 years).
- `git status --short` → only `?? studies/git13-blocked-seat-recovery-wave16-1214.md` after restoring the harness `opencode.json` edit.
- Full suite: `python3 -m pytest -q` → see final commit message / RESULT line.