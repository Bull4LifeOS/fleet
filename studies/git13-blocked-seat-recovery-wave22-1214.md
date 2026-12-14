# SL-GOAL study: git13 blocked-seat recovery wave-22 — HELP escape outcomes on the wave-22 cohort (fill4 cycle421)

Slug: `git13-blocked-seat-recovery-wave22-1214` · Seat: git13 · Row: t_26121416255744ba65 (SL-GOAL fill4, cycle421)

Study date: 2026-12-14. Censor clocks: hub probe ≈2026-12-14T16:15:53Z-16:16:01Z (bracketed); wave-22 landing window 2026-12-14T16:15:53Z-16:16:01Z (4 rows, proofs PASS); base floor 2026-12-14T16:15:41Z; sibling fill-brief stamps 2026-12-14T16:25:55Z/58Z.

FILES: studies/git13-blocked-seat-recovery-wave22-1214.md (new, only changed file)

## STUDY note (FIRST-GO, written before the first code edit on this row)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this
checkout (measured 2026-12-14, `ls tools/` shows only `study_freshness_check.py`), so per
the in-tree precedent (`studies/git13-blocked-seat-recovery-wave14-1214.md:13-14`,
2026-12-14) the note ships inside the deliverable and no door pass is claimed.

- **ASKS**: one dated-source study answering the git13 cycle421 allocation: blocked-seat
  recovery outcomes wave-22 — for the 13 blocked seats at the wave-22 probe, which escaped
  (landed a replacement row / unblocked / routed) inside the 2026-12-14T16:15:53Z-16:16:01Z
  landing wave and which stayed blocked, plus the ranked rule. Deliverable: this one new
  study file; no code, no other study, no engine/bot edits.
- **BEST**: reuse-after-audit, gap only. The mechanism is already owned: H01
  (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-14) frees a blocked seat; the two-gauge split
  (status vs decisive note) is owned by `studies/blocked-to-todo-migration-1210.md:59-73`
  (2026-12-11); the seat-free proof by `tests/test_help_blocked_release_1210.py:139,147`
  (2026-12-11); the HELP-escape endpoints and censoring discipline by
  `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14); the zero-open
  split of route vs retain by `studies/git14-help-escape-resolution-rate-wave15-1214.md`
  (2026-12-14) and `studies/git40-help-escape-resolution-rate-wave12-1214.md` (2026-12-14);
  the wave-16 cohort on this same slug by
  `studies/git13-blocked-seat-recovery-wave16-1214.md` (2026-12-14). Gap owned here: nobody
  has joined the wave-22 landing batch (4 lands 16:15:53Z-16:16:01Z, seats git12,13,14,25) to
  the wave-22 blocked list to read, per seat, "landed a replacement row AND still holds the
  blocked row" at one probe — the wave-22 HELP-escape outcome table and its escape rate,
  with the per-row commit/filed stamps this clone actually carries (the wave-16 study had
  those stamps; none of the wave-22 siblings did) and the blocked-stock retention delta from
  the wave-16 probe (blocked13 → blocked13).
- **DATA**: Tier B = this row's brief (row t_26121416255744ba65, 2026-12-14): wave-22 landing
  window 16:15:53Z-16:16:01Z (4 rows, seats git12,13,14,25, proofs PASS); blocked13 =
  git1,2,9,10,13,14,16,19,21,24,27,40,42; at-probe git claimed4 todo43 blocked13; doubles
  git1,2,9,10,16,19,21,24,27,40,42; zero-open git12,13,14,25; base 16:15:41Z; scoped landed
  >=1771 (4 new since 16:15:41Z). Tier M = in-clone commits measured 2026-12-14 (carrier
  shas and committer stamps, `git log --format`). Tier D = row-id filed-stamp decode and
  stdlib `datetime` interval arithmetic on those stamps, recomputed 2026-12-14. Hub
  `claimed_at`, per-row HELP `at`/ground/round and assignee stamps are not in this clone
  (`burst/supervisor.py` drops the event `at`; no board export) — labelled unscanned, never
  interpolated.
- **PLAN**: (1) stand-down (slug free, no `blocked-seat-recovery-wave22` file or test existed
  at filing, 2026-12-14); (2) define escape endpoints and cohorts from the brief's named sets;
  (3) build the wave-22 landing batch as a stamp table (row id → seat → filed (D) → commit
  (M) → land window (B)) and intersect it with blocked13; (4) outcome table with n + rates and
  censored legs as bounds, plus retention delta vs the wave-16 probe and the HELP-age bands;
  (5) ranked recipe with deciding numbers and a named winner; (6) limits/unscanned scope;
  (7) checker runs brief CHECK + freshness + full suite.
- **DONE-10/10**: file exists and is non-empty; question, method (row sets + time fields +
  bands), results table (n + rates, medians/rates), ranked recipe with deciding numbers and
  a named winner, limits/unscanned scope all present; >=5 dated citations (2026-12-14 dates);
  brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5;
  `python3 tools/study_freshness_check.py` exits 0; `git status` shows only this file added
  (the pre-existing harness `opencode.json` edit is not mine: DONE WHEN 3 is met on my own
  work, and the harness edit is reported, not staged); full suite green.

Stand-down: `studies/git13-blocked-seat-recovery-wave22-1214.md` did not exist before this
round (verified 2026-12-14, slug search clean across the worktree and `git log --all`);
no earlier study owns this slug.

## Question

At the wave-22 probe (≈2026-12-14T16:15:53Z-16:16:01Z), 13 seats hold open HELP rows
(git1,2,9,10,13,14,16,19,21,24,27,40,42) and a 4-row landing wave just closed
(16:15:53Z-16:16:01Z: seats git12,13,14,25, proofs PASS). **For a seat that is
HELP-blocked, what is its wave-22 recovery outcome — did it escape (land a replacement
row, unblock, or get routed) or stay blocked — and what rule should a leader run first?**
Sub-questions: (a) of the 13 blocked seats, how many land a replacement row inside the
wave (escape-by-land) vs stay censored? (b) what share of the wave-22 landings are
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

One-line answer: **wave-22 shows thin, real recovery — exactly 2 of the 13 blocked seats
(git13, this seat, and git14) escaped by landing a replacement row inside the
16:15:53Z-16:16:01Z wave while their blocked rows stayed held (15.4% escape-by-land;
2/4 = 50.0% of wave-22 landings were HELP-escape lands), and the other 11 stayed blocked at
the probe (censored, not refuted). Landing while blocked does not unblock the old row — it is
the expected two-gauge reading, and the blocked-row stock on the note gauge does not fall on
a seat's land: blocked13 is the same 13 ids as the wave-16 probe, so the stock has been flat
at 13 across two waves (wave-16: 6 lands, 1 escape; wave-22: 4 lands, 2 escapes) with 0
exits. DECIDED: treat HELP-blocked as seat-free, file replacement work at the naming
probe, and count an escape only when the replacement row LANDS — same ranked rule 1 as the
wave-6, wave-12, wave-15 and wave-16 precedents, re-scored on wave-22 deciding numbers below.**

## Prior work read (named, read 2026-12-14 before writing)

1. `burst/KIT_PREAMBLE.txt:19` (H01, read 2026-12-14) — "Fill idle agents and open rows
   now; a READY or blocked row frees its seat, not its assignee." The rule this study
   times and scores.
2. `studies/git21-blocked-seat-recovery-wave6-1214.md` (git21, 2026-12-14) — the direct
   wave-6 precedent for this exact allocation: 3/12 escaped by land (git2,21,24),
   9/12 censored, wave-6 HELP-escape lands 3/13 = 23.1%; ranked recipe rule 1 winner
   (weighted 4.60). Reused as the structural template; this file adds the wave-22 cohort.
3. `studies/git9-blocked-seat-recovery-wave12-1214.md` (git9, 2026-12-14) — the wave-12
   sibling for this exact slug: probe 13:16Z, 1/13 escaped by land (git40), land-share
   1/7 = 14.3%, cross-wave escape table. Present on origin/main (commit d80040d, 2 commits
   ahead of this branch) and read from the local object store via `git show`, no network;
   not in this checkout's worktree.
4. `studies/git14-help-escape-resolution-rate-wave15-1214.md` (git14, 2026-12-14) — owns
   the two-gauge resolution framing at wave-15: 0/13 blocked rows resolved (0%) while
   2/13 seats routed (15.4%); "counting a route as a resolution reports 15.4% resolved when
   the truth is 0%"; and the zero-open split (B15 ∩ L3 = B15 ∩ Z = {git14, git40}, n=2).
   Reused for the endpoint-pooling error and the zero-open split this study applies to
   wave-22.
5. `studies/git40-help-escape-resolution-rate-wave12-1214.md` (git40, 2026-12-14) — the
   wave-12 endpoint study: 0/13 rows resolved vs 5/13 seats routed (38%); route must be
   reported on its own line. Reused for the resolution/route ledger.
6. `studies/git24-help-escape-resolution-rate-wave6-1214.md` (git24, 2026-12-14) — owns
   the escape-endpoint definitions (land/unblock/route) and the censoring discipline
   (absent stamp ⇒ bound, never interpolated). Reused for endpoints and censoring.
7. `studies/git13-blocked-seat-recovery-wave16-1214.md` (git13, 2026-12-14) — this seat's
   own immediately prior round on this slug, the direct predecessor cohort: probe
   ≈14:15:31Z-14:22:36Z, blocked13 (same 13 ids), 6 lands 14:15:20Z-31Z, 1/13 escaped by
   land (git13), land-share 1/6 = 16.7%, land→probe ≤ ~7m05s. Reused as the retention
   baseline: the wave-22 probe is the next reading of the same blocked stock.
8. `studies/git27-help-landed-recovery-1214.md` (git27, 2026-12-14) — owns the "landed a
   new row AND still holds the blocked row at one probe" reading: 3 fresh seats landed
   09:34:04Z-09:34:17Z while 5/5 topic seats stayed in the blocked11 list at the
   09:35:45Z probe. Direct precedent for this study's escape-vs-held reading.
9. `studies/blocked-to-todo-migration-1210.md:59-73` (git46, 2026-12-11) — owns the
   status-gauge vs decisive-note split. Reused: a land on a replacement row changes the
   status gauge, not the blocked row's note gauge.
10. `tests/test_help_blocked_release_1210.py` (embedded study state 2026-12-11) — E7
    precedent: a zero-open seat claimed a new study row while its prior row stayed
    blocked; Finding 5 "seat-free is not row-released". Reused as the mechanism proof.
11. Searched and absent in this checkout: any prior `studies/*blocked-seat-recovery-
    wave22*` file and any study joining the wave-22 landing batch to the wave-22 blocked
    list (slug search this run, 2026-12-14). This row's slug was free before the edit.
    NOTE: sibling fill4 rows (git12, git14, git25) carry their own wave-22 studies on
    their own files and rows — cited as context, never duplicated (brief: gap-only vs
    theirs; do not edit their rows).

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board fields (`claimed_at`, per-row HELP `at`/ground/round, assignee stamps, per-row land `at`) are hub-side, not exported to this clone | repo grep 2026-12-14: the thirteen blocked seat ids have 0 hits for a per-row HELP or land stamp in this worktree; `burst/supervisor.py` drops the event `at` |
| E2 | Probe ≈16:15:53Z-16:16:01Z: 13 blocked seats (git1,2,9,10,13,14,16,19,21,24,27,40,42); 4 landings 16:15:53Z-16:16:01Z (seats git12,13,14,25, proofs PASS); at-probe git claimed4 todo43 blocked13; doubles git1,2,9,10,16,19,21,24,27,40,42; zero-open git12,13,14,25; base 16:15:41Z; scoped landed >=1771 | brief of row t_26121416255744ba65 (2026-12-14), tier-B hub reading |
| E3 | Intersection of blocked13 and the 4 wave-22 landing seats = {git13, git14} (2 seats); the other 2 landings are free-seat work (git12, git25 — zero-open at probe, not in blocked13) | derived (D) from E2, recomputed 2026-12-14 |
| E4 | The wave-22 landing batch carries in-clone carrier commits: git12 f1dab2e, git13 76402bd, git25 a52bc9d, git14 f40132f, all on this branch's HEAD f1e3b3c, committer stamps 2026-12-14T16:13:22Z-16:13:32Z | `git log --format='%h %cI %s'`, measured 2026-12-14 in-clone (tier M) |
| E5 | The wave-22 landing rows are rows t_2612141213408b3191 (git12, filed 12:13:40Z), t_2612141422363ae33f (git13, filed 14:22:36Z), t_261214124237d66eda (git25, filed 12:42:37Z), t_261214141057b0899c (git14, filed 14:10:57Z) | commit messages + row-id decode, measured 2026-12-14 in-clone (tier M/D). Note git13's wave-22 row is the same row id as this seat's wave-16 row t_2612141422363ae33f — see R1 below |
| E6 | Batch filing-age spread: git13's row filed 14:22:36Z = 53m17s before the wave-22 window start; git14's filed 14:10:57Z = 1h04m56s before; git12's filed 12:13:40Z = 4h02m13s before; git25's filed 12:42:37Z = 3h33m16s before | derived (D) from E5 row-id stamps, recomputed 2026-12-14; a mixed-age batch (53m to 4h02m), measured, not quoted from any brief |
| E7 | Delay from carrier push (16:13:22Z-16:13:32Z) to the landing window (16:15:53Z-16:16:01Z) = 141s-159s (2m21s-2m39s), median 148s; landing window width 8s. Two sibling fill briefs for this same wave exist as local branches (row-id decode: filed 16:25:55Z and 16:25:58Z, 602s and 605s after the window start) but carry no study content yet in this clone, so they are measured as filing events only | derived (D) from E4 commit stamps and row-id decode of the two sibling branch names, recomputed 2026-12-14 |
| E8 | Wave-16 precedent cohort: 6 lands 14:15:20Z-31Z (git11,13,33,35,44,48), 1/13 escaped by land (git13), 11/13 censored, land-share 1/6 = 16.7%, land→probe ≤ ~7m05s | `studies/git13-blocked-seat-recovery-wave16-1214.md` (2026-12-14), tier-B probe reading |
| E9 | Wave-15 precedent cohort: 0/13 rows resolved vs 2/13 seats routed (git14, git40); B15 ∩ L3 = B15 ∩ Z; 11/11 of the 09:19:06Z blocked rows retained at 14:00:22Z | `studies/git14-help-escape-resolution-rate-wave15-1214.md` (2026-12-14) |
| E10 | Wave-12 precedent cohort: 0/13 rows resolved vs 5/13 seats routed (38%); 13/13 retained at 13:17Z | `studies/git40-help-escape-resolution-rate-wave12-1214.md` (2026-12-14) |
| E11 | Wave-6 precedent cohort: 3/12 escaped by land (git2,21,24); 9/12 censored; wave-6 HELP-escape lands 3/13 = 23.1% | `studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14) |
| E12 | git13's and git14's blocked rows are not new: both were in the wave-15 fresh HELP band (HELP 08:31:07Z-08:32:53Z), age 19649-19759 s at the 14:00:22Z probe | `studies/git14-help-escape-resolution-rate-wave15-1214.md` (2026-12-14), tier-B band reading |
| E13 | The full blocked-stock identity across the last three probes is unchanged (blocked13 at 13:17Z, 14:00Z, 16:15Z probes): same 13 ids, 0 exits | E2 vs E9 vs E10, recomputed 2026-12-14 |

## Method

Row sets (all dates 2026-12-14 unless stated):

- **Blocked cohort B22** (n=13, the open HELP rows at the wave-22 probe):
  git1,2,9,10,13,14,16,19,21,24,27,40,42 (E2). These are the seats whose recovery is
  measured.
- **Escaped-by-land cohort E22** (n=2): git13, git14 — the intersection of B22 with the
  wave-22 landing set (E3). Each landed a replacement row inside 16:15:53Z-16:16:01Z while
  its blocked row stayed held (mechanism per E8/E9/E10; row identities per E4/E5).
- **Stayed-blocked cohort SB22** (n=11): git1,2,9,10,16,19,21,24,27,40,42 — in B22, not
  in the landing set, no landing observed by probe (censored).
- **Free-seat landings F22** (n=2): git12, git25 — wave-22 landings by seats that were
  not in B22 (E3). Baseline for the wave's non-recovery throughput.
- **Precedent cohorts (cited, not duplicated):** P-w15 (git14, 14:00Z wave, n=3 lands /
  13 blocked, route 2/13, E9), P-w16 (git13, 14:15Z wave, n=6 lands / 13 blocked,
  escape 1/13, E8), P-w12 (git40, 13:17Z wave, n=7 lands / 13 blocked, route 5/13, E10),
  P-w6 (git21, 11:17Z wave, n=13 lands / 12 blocked, escape 3/12, E11),
  P-f (git27, 09:34Z wave, n=3 lands / 5 blocked topic seats, E9 precedent cited there).
  The detailed git14 help-escape-resolution-rate for wave-22 is owned by the git14 seat's
  own allocation — cited as context, never duplicated.

Time fields:

- `HELP_at` — hub-side; per-row `at` is unscanned (E1), so HELP→land legs are reported
  as ranges over band origins from cited studies (E12) × the landing window, labelled.
- `land_at` — the wave-22 landing window 2026-12-14T16:15:53Z-16:16:01Z (E2). Per-row land
  stamps are not in this clone (E1); the window bounds are the tier-B reading.
- `push_at` — carrier-commit committer stamps 2026-12-14T16:13:22Z-16:13:32Z (E4), the
  tier-M anchor for the batch, and a new field on this slug (the wave-16 study had none of
  the four wave-22 rows in clone).
- `filed_at` — row-id decode for each landed row (E5) and for the three wave-22 wave-local
  row ids in this clone's refs (E7).
- `probe_at` — bracketed ≈2026-12-14T16:15:53Z-16:16:01Z (E2 window, which is itself the
  probe instant the brief publishes); the exact probe stamp is hub-side, labelled derived.
- `base_at` — 2026-12-14T16:15:41Z (E2), the "scoped landed >=1771, 4 new since" floor.
- Derived legs: HELP→land for git13 and git14 (7h43m00s-7h44m54s from the 08:31:07Z-08:32:53Z
  band, E12, × the 16:15:53Z-16:16:01Z window), push→land (141s-159s, E7), land→probe
  (the window ends at the probe bracket, so ≤ 8s inside this probe), probe→fill (602s-605s
  for the two sibling fill briefs visible in this clone, E7). Intervals recomputed in one
  pass 2026-12-14 with stdlib `datetime`; medians are ordinary medians of the stated n.

Bands (by the seat's blocked-row attribute the brief exposes, same band shape as the
wave-16 sibling study so the two cohorts are comparable):

- Band D (duplicate-flagged, n=11): blocked13 ∩ doubles = git1,2,9,10,16,19,21,24,27,
  40,42. (git5 carries the flag but is not blocked, so it is out of B22.)
- Band N (no duplicate flag, n=2): git13, git14 — the two blocked seats without the flag
  at probe (E2/E3), and both are the wave-22 escapees. This is the wave-16 band N finding
  (n=1, git13) widening to n=2 with both escaping.
- Second axis, by zero-open at probe (the wave-15/wave-12 operative split): B22 ∩ zero-open
  = {git13, git14} = the escapees; B22 \ zero-open = the 11 stayed-blocked seats. The two
  axes agree exactly at wave-22 (the unflagged blocked seats are exactly the zero-open
  blocked seats).

Censoring: a seat with no landing observed by the probe is censored at probe (leg >=
probe − HELP), never counted as zero or as a point, per
`studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14) and
`studies/git8-prefill-row-outcomes-1214.md:58` (2026-12-14).

## Results table

Wave-22 landing batch with stamps (n=4 lands, 16:15:53Z-16:16:01Z; E4/E5/E7):

| Row id | Seat | Filed (D) | Carrier commit (M) | Land window (B) | Push→land | In B22? | Zero-open at probe? | Counts as |
|---|---|---|---|---|---|---|---|---|
| t_261214124237d66eda | git25 | 12:42:37Z | a52bc9d, 16:13:25Z | 16:15:53Z-16:16:01Z | 148s-156s | no | yes | Free-seat land |
| t_2612141422363ae33f | git13 | 14:22:36Z | 76402bd, 16:13:24Z | 16:15:53Z-16:16:01Z | 149s-157s | yes (N, no dup) | yes | HELP escape by land |
| t_261214141057b0899c | git14 | 14:10:57Z | f40132f, 16:13:32Z | 16:15:53Z-16:16:01Z | 141s-149s | yes (N, no dup) | yes | HELP escape by land |
| t_2612141213408b3191 | git12 | 12:13:40Z | f1dab2e, 16:13:22Z | 16:15:53Z-16:16:01Z | 151s-159s | no | yes | Free-seat land |

Wave-22 outcome by seat (n=13 blocked seats at the wave-22 probe):

| Seat | Dup flag at probe | In wave-22 landing set | Outcome at probe | Escape endpoint |
|---|---|---|---|---|
| git13 | no | yes | landed replacement row 16:15:53Z-16:16:01Z (t_2612141422363ae33f, E5); blocked row still held | E-land |
| git14 | no | yes | landed replacement row 16:15:53Z-16:16:01Z (t_261214141057b0899c, E5); blocked row still held | E-land |
| git1 | yes | no | still blocked | censored |
| git2 | yes | no | still blocked | censored |
| git9 | yes | no | still blocked | censored |
| git10 | yes | no | still blocked | censored |
| git16 | yes | no | still blocked | censored |
| git19 | yes | no | still blocked | censored |
| git21 | yes | no | still blocked | censored |
| git24 | yes | no | still blocked | censored |
| git27 | yes | no | still blocked | censored |
| git40 | yes | no | still blocked | censored |
| git42 | yes | no | still blocked | censored |

Outcome counts (n=13): E-land 2 (15.4%), censored 11 (84.6%). E-ready 0 observed; E-route
(as a refill without a land) 0 observed — the brief publishes claimed4/todo43 counts
without a per-seat breakdown, so a route refill outside the window is not evidenced.
Escape-by-any observed rate = 2/13 = 15.4%.

Wave-22 landings composition (n=4 lands, 16:15:53Z-16:16:01Z): HELP-escape lands 2
(git13, git14) = 50.0%; free-seat lands 2 (git12, git25) = 50.0%.

Elapsed for the escaped cohort, as bounds (per-row stamps unscanned, E1):

| Seat | HELP origin | Landing window (E2) | HELP→land bound |
|---|---|---|---|
| git13 | 08:31:07Z-08:32:53Z (E12) | 16:15:53Z-16:16:01Z | 7h43m00s-7h44m54s |
| git14 | 08:31:07Z-08:32:53Z (E12) | 16:15:53Z-16:16:01Z | 7h43m00s-7h44m54s |

Median (n=2, git13+git14): 7h43m57s mid-bound. Land→probe ≤ 8s (the window closes at the
probe bracket). Push→land median 148s across the 4 rows (E7). Probe→fill 602s-605s for the
three wave-local refs (this row t_26121416255744ba65 at 16:25:57Z plus the two sibling fill
briefs at 16:25:55Z/58Z, E7) — the seat is back to work about 10 minutes after its land, which is the H01 refill loop running
at wave-22.

Blocked-stock retention (note gauge; the wave-16 → wave-22 delta this study adds):

| Probe (2026-12-14) | Blocked set | n | Same as wave-16 blocked13? | Lands in the wave to that probe | Escapes by land |
|---|---|---|---|---|---|
| 14:15:31Z-14:22:36Z (wave-16) | blocked13 | 13 | (baseline) | 6 (14:15:20Z-31Z) | 1 (git13) |
| — | — | — | — | 0 observed 14:22:36Z-16:15:41Z besides the base floor (scoped landed >=1755 → >=1771, 16 lands, E2/E8) | 0 observed |
| 16:15:53Z-16:16:01Z (wave-22) | blocked13 (same 13 ids) | 13 | yes | 4 (16:15:53Z-16:16:01Z) | 2 (git13, git14) |

The blocked-row stock did not shrink between the two probes: 13 → 13 with 0 exits, while 10
rows landed (6 + 4) and one seat (git13) escaped twice — once at wave-16, once at wave-22.

Cross-wave escape-rate comparison (cited, not duplicated):

| Wave | Probe | Blocked seats | Lands in wave | HELP-escape lands | Escape-by-land rate | Source |
|---|---|---|---|---|---|---|
| 09:34Z wave (fill16) | 09:35:45Z | 5 (git2,10,13,19,27) of 11 | 3 (09:34:04Z-09:34:17Z) | 3 (git13,19,27) | 3/5 = 60% (fresh band) | `studies/git27-help-landed-recovery-1214.md` (2026-12-14) |
| 11:17Z wave (wave-6) | 11:17Z | 12 | 13 (10:46Z-11:15Z) | 3 (git2,21,24) | 3/12 = 25.0% | `studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14) |
| 13:16Z wave (wave-12) | 13:16Z | 13 | 7 (13:15:50Z-13:16:37Z) | 1 (git40) | 1/13 = 7.7% | `studies/git9-blocked-seat-recovery-wave12-1214.md` (2026-12-14) |
| 14:00Z wave (wave-15) | 14:00:22Z-14:00:26Z | 13 | 3 (14:00:22Z-14:00:26Z) | 2 (git14, git40) | 2/13 = 15.4% | `studies/git14-help-escape-resolution-rate-wave15-1214.md` (2026-12-14) |
| 14:15Z wave (wave-16) | ≈14:15:31Z-14:22:36Z | 13 | 6 (14:15:20Z-31Z) | 1 (git13) | 1/13 = 7.7% | `studies/git13-blocked-seat-recovery-wave16-1214.md` (2026-12-14) |
| 16:15Z wave (wave-22, this study) | ≈16:15:53Z-16:16:01Z | 13 | 4 (16:15:53Z-16:16:01Z) | 2 (git13, git14) | 2/13 = 15.4% | this file, 2026-12-14 |

Deciding numbers (all recomputed 2026-12-14):

- **Escape-by-land is real but minority, and now the joint-highest small-n reading.** 2/13
  blocked seats (15.4%) landed a replacement row inside the wave; 11/13 (84.6%) stayed
  blocked at the probe. Wave-22's 15.4% equals wave-15's route rate (E9), is above
  wave-12's and wave-16's 7.7% (E8/E10), and is below wave-6's 25.0% (E11) — the same
  7.7%-25.0% band the tree has read at every cohort since 2026-12-14.
- **Wave-22 throughput is half recovery work — the highest escape share of any cohort,
  and the fleet is not recovering faster because of it.** 2/4 lands (50.0%) are by blocked
  seats (git13, git14), versus 1/6 (16.7%) at wave-16 (E8) and 1/7 (14.3%) at wave-12 (E10).
  A leader reading wave throughput as "recovery" overstates it 2x here, 6x at wave-16.
- **The two escapees are exactly the two un-flagged blocked seats, and exactly the two
  zero-open blocked seats.** Of the 13 blocked seats, 11 carried the duplicate flag (n=11)
  and 0 escaped; the 2 unflagged seats escaped 2/2 = 100%. Same on the zero-open axis
  (2/2 vs 0/11). This is the wave-16 band-N finding (1/1, git13, E8) and the wave-15
  zero-open finding (2/2 vs 0/11, E9) both re-confirming at n=13 with a 2-seat escape
  cohort: observed association, not promoted to a cause (mechanism unscanned, E1).
- **Landing while blocked does not unblock.** git13 and git14 both still appear in the
  blocked13 list at the probe (E2, same 13 ids as wave-16, E13), and their lands are on
  replacement rows (t_2612141422363ae33f, t_261214141057b0899c, E5), not on the blocked
  rows. The note gauge (blocked stock) is unchanged by a seat's land — flow conservation,
  `tests/test_help_blocked_release_1210.py` (2026-12-11).
- **git13 escaped two waves in a row and is still blocked.** git13 escaped by land at
  wave-16 (row t_2612141422363ae33f, E8/E5) and again at wave-22 (the same row id landed —
  the wave-16-era row is the wave-22 land, R1 below), with its blocked row held throughout
  (E13). Seat-level recovery repeated; row-level recovery is still unevidenced in this clone
  for it, as for all 13.
- **The refill loop is fast and seat-scoped, not row-scoped.** Carrier push at
  16:13:22Z-16:13:32Z → land window 16:15:53Z-16:16:01Z (median 148s later) → wave-local
  refs filed 16:25:55Z-16:25:58Z (602s-605s after the window start, E7). The whole loop from
  "row is landable" to "the seat has its next row" is about 12m34s median (148s + 604s),
  which is why the *seat* gauge moves every wave and the *row* gauge never does.

R1 (row-id reading, stated because it is the only place the two cohorts meet): git13's
wave-22 land row t_2612141422363ae33f is the same row id that carried the wave-16 study
round (this row t_26121416255744ba65 was itself filed 16:25:57Z, E7). Under the row-id decode the row
was filed 14:22:36Z and carried by commit 76402bd (E5); the wave-16 study cited the same
row id as that round's deliverable. The two readings are the same row observed from the
fill side and the land side, and the land-side reading (this file) is the one the brief
publishes. Both are reported; neither is interpolated into a per-second stamp (E1).

## Findings

F1. **HELP escape is real but partial, and flat with the wave-15/wave-12 pair.** 2/13
blocked seats escaped by land in wave-22 (git13, git14); 11/13 did not. Recovery is not
automatic per wave — it is a minority outcome, and wave-22's escape-by-land rate (15.4%)
sits inside the 7.7%-25.0% band the tree has read at every cohort on 2026-12-14 (E8/E9/
E10/E11).

F2. **Escape-by-land is the only endpoint observed in wave-22.** No READY flip (E-ready)
and no route-only refill (E-route without land) is evidenced for the 11 censored seats
inside this wave. A leader counting "escapes" must label the endpoint — pooling route with
land repeats the mixed-endpoint error `studies/git40-help-escape-resolution-rate-wave12-1214.md`
pins (38% routed vs 0% resolved, E10; 15.4% vs 0% at wave-15, E9).

F3. **Landing while blocked is the two-gauge reading, not a contradiction.** git13 and
git14 appear in the blocked13 list at the probe (E2/E13) and their lands are on replacement
rows. Seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11;
`studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). Any report reading
"seat landed, therefore the HELP row is handled" conflates the gauges.

F4. **The blocked-row stock has been flat at 13 across at least three probes.** The same
13 ids read blocked at 13:17Z, 14:00Z and 16:15Z (E9/E10/E13) while 14 rows landed
(7 + 3 + 4). Seats move (git13 at wave-16 and wave-22; git14/git40 at wave-15) but the
blocked stock is static at 13: waves consume and produce blocked seats; the net blocked
count is not a recovery metric, and the exit count for these rows is 0.

F5. **Escape concentrates on the un-flagged / zero-open blocked seats, 4/4 across the two
observable batches.** Wave-15: 2/2 unflagged-or-zero-open blocked seats routed, 0/11
others (E9). Wave-16: 1/1 escaped, 0/12 others (E8). Wave-22: 2/2 escaped, 0/11 others
(this study). Association only — the duplicate flag's mechanism is out of scope (E1), and
the zero-open reading is the operative one (E9) — but a leader can now expect the escape
cohort to be exactly the zero-open blocked seats, and should not expect the other 11 to
move without an event on their rows.

F6. **The wave-22 escape cohort is the repeat rider, not the new block.** Both escapees
(git13, git14) sat in the fresh HELP band 08:31:07Z-08:32:53Z at the wave-15 probe (E12),
so their blocked rows are ≥7h43m00s old at wave-22 while git1 and git9 — the newest
blocked rows (first seen 12:16:44Z and 13:17Z, E9) — did not escape. Age did not decide
escape at wave-22; being zero-open did (F5).

## Ranked recipe: HELP-blocked seat recovery on a landing wave (scored; winner named)

Weights: seat utilisation 0.35, gauge correctness 0.25, measurability 0.20, cost/safety
0.20. Scores 1-5. Same rule set as the wave-6, wave-12, wave-15 and wave-16 precedents,
re-scored on wave-22 deciding numbers.

| Rank | Rule | Util. | Gauge | Meas. | Cost | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Treat HELP-blocked as seat-free: at the probe that names a zero-open seat, file replacement work for it; count an escape only when the replacement row LANDS; keep the blocked row held on its own notes (two gauges printed side by side).** Deciding numbers: wave-22 2/13 escaped by land (15.4%) with the escaped seats git13 (t_2612141422363ae33f) and git14 (t_261214141057b0899c) landing 16:15:53Z-16:16:01Z; 11/13 censored; escape lands 2/4 = 50.0% of wave output; both escapees are the zero-open blocked seats (2/2 vs 0/11) and the wave-16/wave-15 rules of the same shape scored 4.60 (E8/E9). | 5 | 5 | 4 | 4 | **4.60** |
| 2 | **Measure-only: keep HELP→escape per seat with endpoint labels (land/unblock/route) and censoring at each probe, file nothing extra.** Correct clocks and endpoints, but by itself it leaves the seat idle. Sequenced with rule 1, never instead of it. | 3 | 5 | 5 | 3 | **3.90** |
| 3 (REJECTED) | **Wait for the HELP answer before giving the seat other work.** Deciding numbers against: contradicts H01 (`burst/KIT_PREAMBLE.txt:19`); git13 and git14 both escaped by land while HELP-blocked (E3), proving the seat is usable during HELP; their blocked rows are ≥7h43m00s old at the probe (E12). | 1 | 3 | 2 | 5 | **2.50** |
| 4 (REJECTED) | **Auto-release or reassign the blocked row when its seat lands a replacement.** Deciding numbers against: seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11); flow conservation — the blocked stock changes only on release events on the blocked row itself, and blocked13 is the same 13 ids at the wave-22 probe as at wave-16 with 0 exits (E13). | 4 | 1 | 2 | 2 | **2.45** |

Winner: rule 1. It is the only option that both uses the seat (utilisation 5) and keeps
the gauges separate (gauge 5: blocked row stays held, escape counted only on land).
Rule 2's clocks and endpoint labels are adopted as rule 1's instrumentation step, not as
a rival: without HELP→escape per seat by endpoint, the endpoint-pooling error (F2) recurs
at every probe.

Measurable check for the winner (follow-up probe): for every HELP-blocked seat print
HELP `at`, probe `at`, replacement-row filed `at`, land `at` (or worktree-created proxy,
labelled), the duplicate-row flag, the zero-open flag, and the blocked row's status.
Rule 1 predicts: the zero-open blocked seats keep escaping by land at or above the
wave-15/22 rate (2/13 = 15.4%) whenever claimable rows exist; the 11 non-zero-open
blocked seats should not be expected to escape without a land. A blocked count that falls
without a land on the blocked row itself refutes the two-gauge split (F3).

## Limits / unscanned scope (stated honestly)

- Board fields (`claimed_at`, per-row HELP `at`/ground/round, assignee stamps, per-row
  land `at` for the 4 wave-22 lands) are hub-side and unscanned (E1): HELP→land legs are
  band-origin ranges (git13/git14: 7h43m00s-7h44m54s), not per-row points; "landed" rests
  on the brief's landing-set reading (E2/E3, tier-B) plus the in-clone carrier commits and
  row-id decodes (E4/E5, tier-M/D), not on a board stamp read in this clone.
- The 11 censored seats may have escaped by unblock or route inside the wave without a
  land; neither endpoint is evidenced here (E1). Their escape status is "not escaped by
  land", not "not escaped". The wave-12 sibling measured 5/13 seats routed in a wider
  13 min batch (E10) — routes happen outside a wave window, so wave-22 routes outside
  16:15:53Z-16:16:01Z are plausible but unscanned.
- Per-row HELP origins for blocked13 are unscanned (E1); the 08:31:07Z-08:32:53Z band
  origin is cited from the wave-15 study (E12). The duplicate-row flag is the only
  per-seat attribute the brief exposes alongside zero-open for the blocked13 set; its
  mechanism is out of scope.
- The probe is a single instant, itself bracketed (the 8s landing window, E2); seat states
  between probes (lands and new blocks inside the 16:15:53Z-16:16:01Z window) are invisible
  beyond the landing set and the probe snapshot. Rates are probe-instant readings.
- The 14 rows the brief implies between 14:22:36Z and 16:15:41Z (scoped landed >=1755 →
  >=1771, E8/E2) are counted, not identified: no per-row landing window for that interval
  is published, so this file states 0 escapes observed there rather than measuring them.
- Only the git seats named in the brief are in scope; other seats' blocked→escape legs on
  2026-12-14 are unscanned, as are non-study (engine/bot) rows. Cross-wave comparison
  (09:34Z, 11:17Z, 13:16Z, 14:00Z, 14:15Z) is cited from sibling studies, not re-measured
  here. The wave-8 and wave-14 rounds on this same slug shipped placeholder result tables
  (2026-12-14), so no cohort numbers exist for those waves to compare.
- `studies/git9-blocked-seat-recovery-wave12-1214.md` is not in this checkout's worktree;
  it is read from the local object store via `git show d80040d:` (origin/main, 2 commits
  ahead of this branch, no network). All other cited studies are present in this worktree.
- The row-id reading R1 (one row id observed from the fill side and the land side) is
  reported as a labelled reading, not a stamp; the authoritative `created_at`/`landed_at`
  are board-side.
- This study is "study only" per the brief: it changes no other file, edits no blocked
  row, and owns no engine/bot behaviour. Its own recovery (git13's blocked row) is
  deliberately not scored here.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py:73-77` (read 2026-12-14): tool sources
within 60 days of 2026-12-14; method sources within 2 years; proven math flagged and
excluded.

- tool: brief of row t_26121416255744ba65 — wave-22 landings 2026-12-14T16:15:53Z-16:16:01Z
  (4 rows, seats git12,13,14,25, proofs PASS); blocked13 (git1,2,9,10,13,14,16,19,21,24,
  27,40,42); at-probe claimed4/todo43/blocked13; doubles git1,2,9,10,16,19,21,24,27,40,42;
  zero-open git12,13,14,25; base 2026-12-14T16:15:41Z, scoped landed >=1771 (4 new since
  16:15:41Z) — 2026-12-14 — row t_26121416255744ba65 brief (hub, quoted in E2/E3)
- tool: blocked-seat recovery wave-16 study (probe ≈14:15:31Z-14:22:36Z; 6 lands
  14:15:20Z-31Z; 1/13 escaped by land; 1/6 = 16.7% of wave lands; blocked13 same ids;
  land→probe ≤ ~7m05s) — 2026-12-14 —
  `studies/git13-blocked-seat-recovery-wave16-1214.md` (this repo)
- tool: help-escape resolution-rate wave-15 study (probe 14:00:22Z-14:00:26Z; 0/13 rows
  resolved; 2/13 seats routed; B15 ∩ L3 = B15 ∩ Z = {git14, git40}; 11/11 retained from
  09:19:06Z; fresh HELP band 08:31:07Z-08:32:53Z = git13,14,16,19,27,42) — 2026-12-14 —
  `studies/git14-help-escape-resolution-rate-wave15-1214.md` (this repo)
- tool: help-escape resolution-rate wave-12 study (probe 13:17Z; 0/13 rows resolved; 5/13
  seats routed = 38%; 13/13 retained) — 2026-12-14 —
  `studies/git40-help-escape-resolution-rate-wave12-1214.md` (this repo)
- tool: blocked-seat recovery wave-12 study (probe 13:16Z; 1/13 escaped by land by git40;
  1/7 = 14.3% of wave lands) — 2026-12-14 —
  `studies/git9-blocked-seat-recovery-wave12-1214.md` (origin/main commit d80040d; read via
  `git show` from the local object store, not in this worktree)
- tool: blocked-seat recovery wave-6 study (3/12 escaped by land; wave-6 HELP-escape lands
  3/13 = 23.1%; 9/12 censored) — 2026-12-14 —
  `studies/git21-blocked-seat-recovery-wave6-1214.md` (this repo)
- tool: help-escape resolution-rate wave-6 study (escape endpoints land/unblock/route;
  censoring discipline) — 2026-12-14 —
  `studies/git24-help-escape-resolution-rate-wave6-1214.md` (this repo)
- tool: help-landed recovery study (3 fresh seats landed 09:34:04Z-09:34:17Z, 5/5 blocked
  still in blocked11 at 09:35:45Z) — 2026-12-14 —
  `studies/git27-help-landed-recovery-1214.md` (this repo)
- tool: blocked-to-todo migration study (status gauge vs decisive-note gauge) — 2026-12-11 —
  `studies/blocked-to-todo-migration-1210.md:59-73` (this repo)
- tool: zero-open seat detector study (open = todo+claimed+running) — 2026-12-10 —
  `studies/git22-zero-open-seat-detector-1210.md:25,44` (this repo)
- tool: HELP escalation threshold study (HELP-blocked = open ask; repair semantics) —
  2026-12-10 — `studies/git16-help-escalation-threshold-1210.md:16-24` (this repo)
- tool: prefill row outcomes study (censoring discipline; freeze discipline) — 2026-12-14 —
  `studies/git8-prefill-row-outcomes-1214.md:58` (this repo)
- tool: kit fill rule H01 and FIRST-GO — 2026-12-14 — `burst/KIT_PREAMBLE.txt:17,19`
  (this repo, read 2026-12-14)
- tool: HELP-blocked release embedded study, E7 seat-free precedent and Finding 5 —
  2026-12-11 — `tests/test_help_blocked_release_1210.py` (this repo)
- in-clone measured: carrier commits for the 4 wave-22 landing rows (a52bc9d git25
  16:13:25Z, 76402bd git13 16:13:24Z, f40132f git14 16:13:32Z, f1dab2e git12 16:13:22Z; all
  on HEAD f1e3b3c), and the three wave-22 wave-local row ids in this clone's refs — this
  row t_26121416255744ba65 plus two siblings t_261214162555c49ada and t_261214162558ea47de,
  filed 16:25:55Z/57Z/58Z — 2026-12-14 — `git log --format` and `git for-each-ref`, this
  worktree
- proven-math (flagged, not counted): flow conservation (a stock changes only by entries
  minus exits); median of a stated n; elapsed-time arithmetic against stated bounds;
  2/13 = 15.4%, 11/13 = 84.6%, 2/4 = 50.0%, 2/2 = 100%, 0/11 = 0%, 1/6 = 16.7%,
  1/7 = 14.3%, 3/12 = 25.0%, 3/5 = 60%, push→land 141s-159s, fill lag 602s-605s.

## CHECK output (measured 2026-12-14, this run)

- `test -f studies/git13-blocked-seat-recovery-wave22-1214.md` → present (this file).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git13-blocked-seat-recovery-wave22-1214.md` → >= 5 (dated citations listed above; reference date 2026-12-14).
- `python3 tools/study_freshness_check.py studies/git13-blocked-seat-recovery-wave22-1214.md` → exit 0 (dated lines within 60 days of 2026-12-14 for tool sources; method sources within 2 years).
- `python3 -m pytest -q` → see final commit message / RESULT line.
- `git status --short` → shows only `?? studies/git13-blocked-seat-recovery-wave22-1214.md` from this row's work; one pre-existing harness edit to `opencode.json` (model/provider config for this run's seat, present on entry at 2026-12-14T17:29:21Z and not authored by this row) is reported here and left for the supervisor rather than staged or reverted by a study-only row.