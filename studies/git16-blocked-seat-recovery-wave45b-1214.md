# SL-GOAL study: git16 blocked-seat recovery wave-45b — HELP escape outcomes, second cohort (fill11 cycle461)

Slug: `git16-blocked-seat-recovery-wave45b-1214` · Seat: git16 · Row: t_261214232711e51207 (SL-GOAL fill11, cycle461)
Study date: 2026-12-14. Censor clocks: hub landing window 2026-12-14T23:17:13Z-23:17:45Z (tier B, this row's brief); git-clock carrier commits 2026-12-14T23:13:45Z-23:14:46Z (tier M, measured in this clone); prior probe 2026-12-14T22:47:40Z-22:48:12Z (tier B via `studies/git10-help-escape-resolution-rate-wave43-1214.md:4`, 2026-12-14).

FILES: studies/git16-blocked-seat-recovery-wave45b-1214.md (new, only changed file)

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this
checkout (measured 2026-12-14, `ls tools/` shows only `study_freshness_check.py`), so per
the in-tree precedent (`studies/git16-blocked-seat-recovery-wave36-1214.md:10-13`,
2026-12-14) the note ships inside the deliverable and no door pass is claimed.

- **ASKS**: one dated-source study answering the git16 cycle461 allocation:
  blocked-seat recovery outcomes on wave-45, second cohort (HELP escape; study only) —
  for the 15 HELP-blocked rows / 14 seats named at the 2026-12-14T23:17:13Z-23:17:45Z
  hub probe, which seats escaped by landing a replacement row in the 12-row wave
  (git11,12,13,14,15,16,23,24,25,40,47,49), which stayed blocked, and the ranked rule.
  Deliverable: this one new study file; no code, no other study, no engine/bot edits.
- **BEST**: reuse-after-audit, gap only. The mechanism is already owned: H01
  (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-14) frees a blocked seat; the two-gauge
  split (seat-free vs row-held) is owned by
  `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11); the seat-free proof by
  `tests/test_help_blocked_release_1210.py:139,147` (2026-12-11); the wave-43 blocked
  cohort and its 3/14 route reading by
  `studies/git10-help-escape-resolution-rate-wave43-1214.md` (2026-12-14). Gap owned
  here: nobody has joined the wave-45 12-row landing set to the blocked14 list as the
  second post-wave-43 cohort — this file's own seat git16 is one of the five
  escape-by-land seats, and its HELP→replacement-land leg (median over the five) has
  never been printed for this wave.
- **DATA**: Tier B = this row's brief (row t_261214232711e51207, 2026-12-14): 12 rows
  landed 2026-12-14T23:17:13Z-23:17:45Z (git11,12,13,14,15,16,23,24,25,40,47,49;
  proofs PASS; git11 still covered); at probe git claimed27/todo17/blocked15, doubles
  git1,2,3,4,8,9,10,19,21,27,34,42, zero-open git12,13,14,15,16,23,24,25,40,47,49;
  blocked15 rows / 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (HELP originals,
  cite, do not edit); scoped landed >=1881 (12 new since 23:12:50Z).
  Tier M = in-clone git carriers measured 2026-12-14: the same 12 seats' commits at
  2026-12-14T23:13:45Z-23:14:46Z (hub lag +179 s to +208 s per seat, derived).
  Tier D = `datetime` arithmetic over tier-B/M stamps. Hub `claimed_at`, per-row HELP
  `at`/ground/round and per-row LANDED instants are not in this clone
  (`burst/supervisor.py:102-106` drops the event `at`; no `.superleader/` board export)
  — labelled unscanned, never interpolated.
- **PLAN**: (1) stand-down (slug free, verified 2026-12-14: no
  `blocked-seat-recovery-wave45b` file or hit in this worktree); (2) define escape
  endpoints and cohorts from the brief's named sets; (3) intersect blocked14 with the
  12 landing seats and recompute HELP-age bands to the 23:17:45Z probe end;
  (4) compute escape-by-land vs stayed-blocked rates, land share, and the tier-M
  HELP→land median for the five escaped seats (hub legs reported only as the
  +179…208 s lag bound); (5) ranked recipe with deciding numbers and a named winner;
  (6) limits/unscanned scope; (7) checker sub-agent runs the brief CHECK + freshness +
  full suite.
- **DONE-10/10**: file exists and is non-empty; question, method (row sets + time
  fields + bands), results table (n + medians/rates), ranked recipe with deciding
  numbers and a named winner, limits/unscanned scope all present; >=5 dated citations
  (2026-12-14 dates); brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5;
  `python3 tools/study_freshness_check.py` exits 0; `git status` shows only this file
  added (pre-existing harness `opencode.json` edit left unstaged, never committed);
  full suite green.

Stand-down: `studies/git16-blocked-seat-recovery-wave45b-1214.md` did not exist before
this round (verified 2026-12-14, slug search clean across the worktree); no earlier
study owns this slug. Sibling wave-45 allocations git13 (`-wave45-`) and git40
(`-wave45c-`) are concurrent fills in cycle461, not landed priors — this file does not
duplicate them; it owns the git16-seat second-cohort join and the five-seat median.

## Question

At the 2026-12-14T23:17:13Z-23:17:45Z hub reading, 15 rows sit HELP-blocked on 14
seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42) while 12 replacement rows landed on
seats git11,12,13,14,15,16,23,24,25,40,47,49 (proofs PASS; scoped landed >=1881, 12
new since 23:12:50Z). **For a HELP-blocked seat at this wave-45 probe — the second
cohort after the 22:47:40Z wave-43 probe — did its seat escape by landing a
replacement row while the blocked row stayed held, or did it stay blocked, and what
rule should a leader run first?** Sub-questions: (a) of the 14 blocked seats, how many
landed a replacement row in the wave (escape-by-land / route) vs stayed censored?
(b) what share of the 12 wave landings are HELP-escape lands rather than free-seat
work? (c) what is the HELP→replacement-land leg for the escaped seats, and does any
blocked row itself resolve (its own LANDED flip)?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask
(`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a
seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`,
2026-12-10), so a blocked row does not count as open and the seat reads zero-open
while still holding the blocked row (two-gauge split,
`studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). Three escape
endpoints are kept separate because they are not the same event
(`studies/git21-blocked-seat-recovery-wave6-1214.md`, 2026-12-14;
`studies/git10-help-escape-resolution-rate-wave43-1214.md:22`, 2026-12-14): **land**
(a LANDED note on a replacement row while the blocked row stays held), **unblock**
(a READY flip on the blocked row itself), **route** (the seat is refilled with a
replacement row while the blocked row still stands). Landing a replacement while
blocked is the land/route reading, never a resolution of the blocked row.

One-line answer: **wave-45b (second cohort) escapes real recovery at the seat gauge
only — 5 of the 14 blocked seats (git13, git14, git16, git24, git40) landed
replacement rows in the 12-row wave: 5/14 = 35.7% escape-by-land (route), 5/12 =
41.7% of wave landings are HELP-escape lands, and the HELP→replacement-land median
is 52918 s (n=5, tier-M git clock; hub legs +179…208 s, labelled bound, never
relabeled). The other 9 blocked seats stayed blocked (censored), and 0/15 blocked
rows show their own LANDED flip — row-level resolution stays 0% while the seat
route is 35.7%. DECIDED: treat HELP-blocked as seat-free, file replacement work at
the naming probe, count an escape only when the replacement row LANDS, and print
the blocked-row gauge beside it — ranked recipe rule 1 below.**

## Prior work read (named, read 2026-12-14 before writing)

1. `burst/KIT_PREAMBLE.txt:19` (H01, read 2026-12-14) — "Fill idle agents and open
   rows now; a READY or blocked row frees its seat, not its assignee." The rule this
   study times and scores.
2. `studies/git16-blocked-seat-recovery-wave36-1214.md` (git16, 2026-12-14) — this
   seat's wave-36 sibling: 0/13 escaped by land, 0/5 HELP-escape lands, median
   wave latency band 142-144 s (n=5). Structural template reused; numbers not pooled.
3. `studies/git10-help-escape-resolution-rate-wave43-1214.md` (git10, 2026-12-14) —
   the preceding cohort: probe 2026-12-14T22:47:40Z-22:48:12Z, same blocked14 list,
   0/15 rows resolved, 3/14 seats routed {git1, git10, git21}, route split 3/3
   zero-open vs 0/11; HELP-age bands F/A/S/E/W/U defined at
   `studies/git10-help-escape-resolution-rate-wave43-1214.md:39-48` (2026-12-14).
   Wave-45b is the next reading of that same stock, 1741-1805 s later.
4. `studies/git21-blocked-seat-recovery-wave6-1214.md` (git21, 2026-12-14) — wave-6
   precedent: 3/12 escaped by land (git2,21,24), land-share 3/13 = 23.1%.
5. `studies/git40-help-escape-resolution-rate-wave12-1214.md` (git40, 2026-12-14) —
   owns the endpoint-pooling warning: 0/13 blocked rows resolved while 5/13 seats
   routed (38%); "counting a route as a resolution reports 38% resolved when the
   truth is 0%".
6. `studies/git27-help-landed-recovery-1214.md` (git27, 2026-12-14) — owns the
   "landed a new row AND still holds the blocked row at one probe" reading: 5/5
   topic seats landed new rows 09:34:04Z-09:34:17Z and stayed in blocked11 at
   09:35:45Z.
7. `studies/blocked-to-todo-migration-1210.md:59-73` (git46, 2026-12-11) — owns the
   status-gauge vs decisive-note split.
8. `tests/test_help_blocked_release_1210.py:139,147` (2026-12-11) — E7 precedent:
   "seat-free is not row-released" (`:147`).
9. `tests/test_git16_blocked_seat_workload_1214.py:142-146` (2026-12-14) — carrier
   stamps for the F cohort (HELP 2026-12-14T08:31:07Z-08:32:53Z) and A cohort
   (HELP 2026-12-14T08:14Z-08:15Z) reused for the age bands below.

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | Brief tier-B probe: 12 lands 23:17:13Z-23:17:45Z on git11,12,13,14,15,16,23,24,25,40,47,49 (proofs PASS, git11 still covered); claimed27/todo17/blocked15; zero-open git12,13,14,15,16,23,24,25,40,47,49; blocked15/14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1881, 12 new since 23:12:50Z | this row's brief t_261214232711e51207 (2026-12-14), tier B |
| E2 | Tier-M git carriers for the same 12 seats at 23:13:45Z (git23), 23:13:49Z (git14), 23:13:52Z (git25), 23:13:55Z (git11), 23:13:58Z (git13), 23:14:04Z (git40), 23:14:08Z (git24), 23:14:15Z (git12), 23:14:21Z (git49), 23:14:31Z (git16), 23:14:44Z (git15), 23:14:46Z (git47) on 2026-12-14 | `git log` in this clone, tier M, measured 2026-12-14 |
| E3 | Hub lag vs git clock: +179 s (last seat) to +208 s (first seat), derived | tier-D arithmetic over E1/E2, recomputed 2026-12-14; hub and git clocks never relabeled |
| E4 | Blocked14 ∩ landing12 = {git13, git14, git16, git24, git40}, n=5 | derived (D) from E1, recomputed 2026-12-14 |
| E5 | HELP cohort windows: F git13,14,16,19,27,42 HELP 08:31:07Z-08:32:53Z; A git2,10,24 HELP 08:14Z-08:15Z; S stock swept 08:52:39Z; E git1 in wave-12 window 13:06Z-13:15Z, git9 bounded by 16:58:01Z probe | `tests/test_git16_blocked_seat_workload_1214.py:142-146` (2026-12-14); `studies/git10-help-escape-resolution-rate-wave43-1214.md:41-44` (2026-12-14) |
| E6 | Board rows (`claimed_at`, per-row HELP `at`/ground/round, assignee stamps, per-row hub LANDED instants) are hub-side, not exported to this clone | `burst/supervisor.py:102-106` drops the event `at` (read 2026-12-14); no `.superleader/` export in this worktree |

## Method

Row sets (all dates 2026-12-14 unless stated; B = brief, M = git carrier, D = derived):

- **Blocked cohort B14/B15** (n=14 seats / 15 rows, the open HELP rows at the hub
  probe): git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (E1). The 15th row's seat is
  NIC (15 rows on 14 seats; as at wave-43,
  `studies/git10-help-escape-resolution-rate-wave43-1214.md:149`, 2026-12-14).
- **Escaped-by-land cohort E5** (n=5): B14 ∩ landing12 = {git13, git14, git16,
  git24, git40} (E4). Each landed a replacement study row in the wave while its
  blocked row stayed held (two-gauge reading).
- **Stayed-blocked cohort SB9** (n=9 seats): git1,2,9,10,19,21,27,34,42 — in B14,
  not in the landing set, no landing observed by probe (censored).
- **Free-seat landings F7** (n=7): git11,12,15,23,25,47,49 — wave landings by seats
  holding no blocked row. Baseline for the wave's non-recovery throughput.
  (Sensitivity: git11 reads "still covered" at probe (E1) and is absent from the
  brief's zero-open list; excluding it from the denominator gives land-share
  5/11 = 45.5% instead of 5/12 = 41.7%. The primary reading keeps the brief's
  stated 12-row wave.)
- **Precedent cohorts (cited, not pooled):** wave-6 (git21, 2026-12-14), wave-12
  (git40, 2026-12-14), wave-36 (git16, 2026-12-14), wave-43 (git10, 2026-12-14).

Time fields:

- `HELP_at` — hub-side; only cohort windows are available (E5), so HELP→land legs
  are ranges over the window bounds, labelled. Per-row `at` is unscanned (E6).
- `land_at (M)` — tier-M git carrier stamps (E2), per seat. `land_at (B)` — the hub
  window 23:17:13Z-23:17:45Z (E1). The two clocks differ by +179…208 s (E3); legs
  are computed on the M clock and the B clock is quoted only as that lag bound.
- `probe_at` — hub window end 2026-12-14T23:17:45Z for age bands (tier D).
- Derived legs: HELP→replacement-land per escaped seat (M clock); median over
  n=5 window-midpoints, with the git40 NBC leg (HELP at or before the 08:52:39Z
  sweep, so its leg is a lower bound) flagged — the median seat is a well-stamped
  F seat, so the bound does not move the median.

Bands (HELP age at probe end 23:17:45Z, tier D over E5; bands overlap as at wave-43,
decomposition F 6 + A 3 + E 2 + S-only 2 (git21, git40) + W 1 (git34) + U 1 (15th
row) = 15 rows):

- **F fresh round-4** (HELP 08:31:07Z-08:32:53Z): git13,14,16,19,27,42 — age
  53092-53198 s (14h44m52s-14h46m38s), censored for the rows; routed 3/6.
- **A aged** (HELP 08:14Z-08:15Z): git2,10,24 — age 54165-54225 s
  (15h02m45s-15h03m45s); routed 1/3 (git24).
- **S stock-era** (swept 08:52:39Z): git2,10,13,14,16,19,21,24,27,40,42 — age
  >= 51906 s (14h25m06s); routed 5/11 (the whole E5 lies inside S).
- **E wave-entry**: git1 (HELP >= 36165-36705 s window), git9 (>= 22784 s); routed
  0/2. **W**: git34, age NIC; routed 0/1. **U**: 15th row, seat + age NIC; 0/1.

Censoring: a seat with no landing observed by the probe is censored at probe
(leg >= probe − HELP), never counted as zero or as a point, per
`studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14) and
`studies/git16-blocked-seat-recovery-wave36-1214.md:140` (2026-12-14).

## Results table

Wave-45b outcome by seat (n=14 blocked seats at the 2026-12-14T23:17 hub probe):

| Seat | Band | In wave landing set? | Tier-M land (git clock) | Outcome at probe | Escape endpoint |
|---|---|---|---|---|---|
| git13 | F | yes | 23:13:58Z | landed replacement, blocked row held | land (route) |
| git14 | F | yes | 23:13:49Z | landed replacement, blocked row held | land (route) |
| git16 | F | yes | 23:14:31Z | landed replacement, blocked row held | land (route) |
| git24 | A | yes | 23:14:08Z | landed replacement, blocked row held | land (route) |
| git40 | S-only | yes | 23:14:04Z | landed replacement, blocked row held | land (route) |
| git1 | E | no | — | still blocked | censored |
| git2 | A | no | — | still blocked | censored |
| git9 | E | no | — | still blocked | censored |
| git10 | A | no | — | still blocked | censored |
| git19 | F | no | — | still blocked | censored |
| git21 | S-only | no | — | still blocked | censored |
| git27 | F | no | — | still blocked | censored |
| git34 | W | no | — | still blocked | censored |
| git42 | F | no | — | still blocked | censored |

Outcome counts (n=14 seats): escape-by-land 5 (5/14 = 35.7%), censored 9
(9/14 = 64.3%). Row gauge: 0/15 blocked rows resolved by their own LANDED flip
(0%). E-unblock 0 observed, E-route-only unscanned (E6). Escape-by-any observed
(seat gauge) = 5/14; row-level resolution = 0/15.

Wave-45 landings composition (n=12 lands, hub 23:17:13Z-23:17:45Z): HELP-escape
lands 5 (git13,14,16,24,40) = 41.7%; free-seat lands 7 (git11,12,15,23,25,47,49) =
58.3%.

HELP→replacement-land legs, escaped seats (tier-M git clock, 2026-12-14):

| Seat | HELP window (B) | Land (M) | Leg range (s) | Leg midpoint (s) |
|---|---|---|---|---|
| git40 | <= 08:52:39Z (sweep bound) | 23:14:04Z | >= 51685 | 51685 (bound) |
| git14 | 08:31:07Z-08:32:53Z | 23:13:49Z | 52856-52962 | 52909 |
| git13 | 08:31:07Z-08:32:53Z | 23:13:58Z | 52865-52971 | 52918 |
| git16 | 08:31:07Z-08:32:53Z | 23:14:31Z | 52898-53004 | 52951 |
| git24 | 08:14:00Z-08:15:00Z | 23:14:08Z | 53948-54008 | 53978 |

Median leg (n=5 midpoints, sorted 51685, 52909, **52918**, 52951, 53978):
**52918 s** (14h41m58s), midpoint range 51685-53978 s. The median is git13's
well-stamped F leg; the git40 lower bound sits below it and cannot move the
median. Hub-clock legs are each +179…208 s higher (E3) — quoted as a lag bound,
not relabeled onto the median.

Band route rates (small n, second-cohort reading): F 3/6 = 50.0% (git13,14,16);
A 1/3 = 33.3% (git24); S 5/11 = 45.5%; E 0/2; W 0/1; U 0/1. The only stable
readings are the totals 5/14 seats and 0/15 rows.

Cross-wave escape-by-land comparison (cited, not pooled):

| Wave | Probe | Blocked seats | Lands in wave | HELP-escape lands | Escape-by-land rate | Source |
|---|---|---|---|---|---|---|
| wave-45b (this file) | 23:17:13Z-23:17:45Z | 14 | 12 | 5 | 5/14 = 35.7% | this file, 2026-12-14 |
| wave-43 | 22:47:40Z-22:48:12Z | 14 | 15 | 3 | 3/14 = 21.4% | `studies/git10-help-escape-resolution-rate-wave43-1214.md` (2026-12-14) |
| wave-36 | 06:01:51Z | 13 | 5 | 0 | 0/13 = 0% | `studies/git16-blocked-seat-recovery-wave36-1214.md` (2026-12-14) |
| wave-12 | 13:17Z | 13 | 7 named | 1 (land) / 5 routed | 1/13 = 7.7% land; 5/13 = 38% routed | `studies/git40-help-escape-resolution-rate-wave12-1214.md` (2026-12-14) |
| wave-6 | 11:17Z | 12 | 13 | 3 | 3/12 = 25.0% | `studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14) |

Deciding numbers (all recomputed 2026-12-14):

- **Seat recovery is now the majority of the wave's story, row recovery is
  still zero.** 5/14 blocked seats (35.7%) landed replacements in a 32 s hub
  window; 0/15 blocked rows resolved. The two gauges diverge by 35.7 points —
  wider than wave-43's 21.4-point gap (3/14 routed vs 0/15 resolved,
  `studies/git10-help-escape-resolution-rate-wave43-1214.md:108-109`, 2026-12-14).
- **The second cohort routed a disjoint set.** Wave-43 routed {git1, git10,
  git21}; wave-45b routed {git13, git14, git16, git24, git40} — zero overlap.
  Union since the 22:47:40Z probe = 8/14 seats (57.1%, set arithmetic, tier D),
  while the blocked-row stock still shows 0 exits. A leader counting seat
  routes as cumulative recovery reads 57.1%; the row gauge reads 0%.
- **HELP→land needs ~14.7 h of age on this cohort.** Median escaped leg
  52918 s (n=5); no E/W/U row (ages >= 22784 s, >= 36165 s, NIC) escaped, and
  the F band — the youngest stamped band — routed only 3/6. Escape-by-land in
  wave-45b is an aged-stock phenomenon, consistent with wave-6's aged escape
  cohort (elapsed >= 151 min minimum there, hours here).
- **Zero-open is the gate, again.** The brief's zero-open list at probe is
  exactly the 12 landing seats minus git11 (E1); all five escaped seats are
  zero-open, and 0 of the 9 stayed-blocked seats are zero-open at probe.
  Route split: 5/5 zero-open blocked seats routed vs 0/9 others — the same
  shape as wave-43's 3/3 vs 0/11
  (`studies/git10-help-escape-resolution-rate-wave43-1214.md:110`, 2026-12-14).

## Findings

F1. **Escape-by-land is real at the seat gauge and the largest second-cohort
reading yet: 5/14 = 35.7% (wave-43: 3/14 = 21.4%; wave-36: 0/13).** Recovery
per wave is not automatic, but wave-45b's route rate is the highest of the
dated readings cited here except wave-12's routed 5/13 = 38% — and wave-12's
land rate was 1/13. Land and route must never be pooled (F2).

F2. **Row-level resolution is still 0/15 = 0%.** No blocked row carries its
own LANDED flip in this clone; the five lands are on replacement rows. Counting
them as resolutions would overstate the rate by 35.7 points (5/14 vs 0/15) —
the endpoint-pooling error `studies/git40-help-escape-resolution-rate-wave12-1214.md`
(2026-12-14) warns against, now at its widest hub-probe gap.

F3. **The two post-wave-43 cohorts routed disjoint seats.** {git1, git10,
git21} at 22:47:40Z, then {git13, git14, git16, git24, git40} at 23:17:13Z —
8 distinct seats of 14 (57.1%) have routed since 22:47:40Z while 0 blocked
rows exited. The refill loop walks the zero-open blocked seats in waves;
each wave's route set is fresh seats, not repeats, which is why per-wave
rates (21.4% then 35.7%) must not be summed as a recovery rate.

F4. **HELP→replacement-land median is 52918 s (n=5, tier-M clock), range of
midpoints 51685-53978 s.** The youngest escaped seats are F-band at
~14.75 h HELP age; the E-band entries (git1 >= 36165 s, git9 >= 22784 s)
stayed censored. Age is necessary on this evidence but not sufficient —
F routed 3/6, A 1/3, S 5/11, all at 14.4-15.1 h median ages.

F5. **Zero-open gates the route completely: 5/5 vs 0/9.** Every escaped seat
reads zero-open at probe and no stayed-blocked seat does (E1). The seat gauge
(H01: a blocked row frees its seat,
`burst/KIT_PREAMBLE.txt:19`, read 2026-12-14) is the only path by which a
blocked seat receives the next-wave refill; the row gauge is untouched by it.

F6. **Clock discipline decides the median's honesty.** Hub lands
23:17:13Z-23:17:45Z vs git carriers 23:13:45Z-23:14:46Z (lag +179…208 s, E3).
The 52918 s median is a git-clock number; a hub-clock median would be
53097-53126 s. Quoting either clock under the other's name misstates every
leg by ~3 min — small against 52918 s (0.4%) but exactly the relabeling error
prior studies forbid.

## Ranked recipe: HELP-blocked seat recovery on a landing wave (scored; winner named)

Weights: row-level correctness 0.30, seat utilisation 0.25, measurability 0.20,
cost/safety 0.15, falsifiability 0.10. Scores 1-5.

| Rank | Rule | Row-corr | Util | Meas | Cost | Fals | Weighted |
|---|---|---|---|---|---|---|---|
| 1 (WINNER) | **Treat HELP-blocked as seat-free with two gauges printed side by side: at the probe that names a zero-open seat, file replacement work for it; count an escape only when the replacement row LANDS; keep the blocked row held and report its age censored (`>=`) on its own line; route on a third line, never merged.** Deciding numbers: wave-45b 5/14 = 35.7% routed vs 0/15 rows resolved; median HELP→land 52918 s (n=5); route split 5/5 zero-open blocked seats vs 0/9; disjoint routes wave-43 3/14 then wave-45b 5/14. | 5 | 5 | 4 | 4 | 5 | **4.65** |
| 2 | **Mechanism-first classification then escape: quote ground + kind on first HELP; FILES → parser recompute/brief rewrite same wake; real ground → repair+READY or DECIDED+re-pass; kinds 3-5 → escalation ladder.** Correct mechanism, but needs per-row grounds, which are NIC for B15 (E6). Adopted as rule 1's next step per blocked row, not instead of it. | 5 | 4 | 3 | 4 | 4 | **4.10** |
| 3 | **Measure-only: per-row HELP→escape clocks with censoring at each probe, bands by age; file nothing extra.** Correct clocks, leaves seats idle and rows held. Adopted as rule 1's instrumentation. | 3 | 3 | 5 | 3 | 5 | **3.60** |
| 4 (REJECTED) | **Count the seat route as resolution (report "landed a replacement" as resolved).** Against: would report 5/14 (35.7%) resolved against 0/15 rows landed — a 35.7-point overstatement, the widest gap yet; repeats the seat-vs-row error in `studies/git27-help-landed-recovery-1214.md` (2026-12-14). | 1 | 5 | 4 | 2 | 2 | **2.85** |
| 5 (REJECTED) | **Wait for HELP age to elapse / re-post count to climb before acting.** Against: 0 exits across every generation on 2026-12-14 (wave-43 retention ledger,
  `studies/git10-help-escape-resolution-rate-wave43-1214.md:83-94`); contradicts H01 (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-14); the E-band rows already waited >= 22784-36705 s with no route. | 1 | 2 | 2 | 5 | 2 | **2.15** |

Winner: rule 1. It is the only option consistent with all three second-cohort
readings: 5/14 routed vs 0/15 resolved at 23:17:13Z-23:17:45Z (B/D, 2026-12-14),
the 5/5 vs 0/9 zero-open split (B/D, 2026-12-14), and the disjoint
wave-43→wave-45b route union (8/14 seats, 0 row exits). Rule 2's classification
and rule 3's clocks are adopted as rule 1's next step and instrumentation.

Measurable check for the winner (follow-up probe): for every HELP-blocked seat
print HELP `at` (or band label), probe `at`, replacement-row filed `at`, land
`at` (clock named: hub or git), and the blocked row's status, in elapsed bands
(<5 min, 5-30 min, 30-180 min, >180 min). Rule 1 predicts: zero-open blocked
seats route at the next wave regardless of HELP age once claimable rows exist,
while blocked rows resolve only after a row-level escape mechanism (DECIDED
note, new-sha READY, or repair), never by a seat's land. Two falsifiers:
(a) a blocked row gaining a LANDED stamp with no escape note between HELP and
LANDED — investigate as a phantom resolution (kit S01); (b) a zero-open blocked
seat with claimable rows on the board and no route at two consecutive probes —
investigate as a dead seat (kit S06), not as a blocked-seat rule.

## Limits / unscanned scope (stated honestly)

- **Hub fields unscanned.** Per-row HELP `at`/ground/round, board `claimed_at`,
  per-row hub LANDED instants for the 12 wave rows and all 15 blocked rows, and
  gate states are hub-side and not in this clone (`burst/supervisor.py:102-106`
  drops note `at`; `.superleader/` board DB gitignored/absent, read 2026-12-14).
  HELP→land legs are window ranges (tier B windows × tier M lands), not per-row
  hub points; "landed" rests on the brief's landing-set reading (E1, tier B)
  corroborated by tier-M carriers (E2).
- **Two clocks, never relabeled.** Hub window 23:17:13Z-23:17:45Z vs git
  carriers 23:13:45Z-23:14:46Z, lag +179…208 s (E3). The 52918 s median is
  git-clock; the hub-clock equivalent is a +179…208 s bound (53097-53126 s),
  not a measured median.
- **The 15th row's seat is NIC.** 15 rows on 14 seats forces exactly one
  doubly-blocked seat by arithmetic; no source in this clone names it. Seat
  rates use n=14 seats; row rates use n=15 rows; the two denominators are
  never mixed.
- **git11 "still covered" is unscanned.** git11 landed in the wave (E1/E2)
  but is absent from the brief's zero-open list; whether its seat held other
  open work at probe is NIC. Land-share is quoted both ways (5/12 primary,
  5/11 sensitivity); the escape rate 5/14 does not depend on it.
- **Stayed-blocked ≠ never escapes.** The 9 censored seats may escape by
  unblock or route-only refill after the probe; neither endpoint is evidenced
  here (E6). Their status is "not escaped by land in wave-45b", not "not
  escaped". Rates are probe-instant readings of 2026-12-14T23:17:13Z-23:17:45Z.
- **Cohorts are not pooled.** Wave-6, -12, -36 and -43 are cited as mechanism
  and precedent with their own stamps; their seat identities overlap this
  cohort's (the same blocked stock persists all day) but their HELP windows
  differ by hours, and no historical row is added to B15's denominator. The
  wave-43→wave-45b union (8/14) is set arithmetic over two cited readings,
  labelled tier D, not a pooled rate.
- **Concurrent siblings unscanned here.** git13 (`-wave45-`) and git40
  (`-wave45c-`) are same-cycle fills; their files did not exist in this
  worktree at filing (2026-12-14). This study owns the git16-seat second-
  cohort join and the five-seat median; overlap in the shared denominator
  (B14, landing12) is the brief's own allocation, not duplication of their
  seat readings.
- **Small n, one evening, censored.** B14 n=14 seats (F 6, A 3, E 2, W 1,
  U 1 row, S 11 overlapping), of which 5 routes and 0 resolutions are
  observed. Band rates over n<=6 are printed for completeness; the stable
  readings are 5/14, 5/12, 0/15 and the n=5 median.
- **Proven math (flagged, not counted):** flow conservation (a stock changes
  only by entries minus exits on that row); ordinary median of a stated n=5;
  set intersection {git13,14,16,24,40} and union with wave-43's routed set
  (8/14); censoring as lower bound (`>= 51685 s` for git40); interval
  arithmetic over the probe window (F 53092-53198 s, A 54165-54225 s,
  S >= 51906 s); ratios 5/14 = 35.7%, 5/12 = 41.7%, 8/14 = 57.1%, lag
  179/52918 = 0.34%; subtraction across UTC timestamps.

In-threshold tally: 14 dated sources, 2026-12-10 to 2026-12-14 (all within 60
days for tool rows; method rows within 2 years), listed below.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py` (read 2026-12-14): tool
sources within 60 days of 2026-12-14; method sources within 2 years; proven
math any age.

| # | Source | Date | Use |
|---|---|---|---|
| S1 | This row's brief (t_261214232711e51207, SL-GOAL fill11 cycle461): 12 lands 2026-12-14T23:17:13Z-23:17:45Z on git11,12,13,14,15,16,23,24,25,40,47,49 (proofs PASS, git11 still covered); claimed27/todo17/blocked15; doubles git1,2,3,4,8,9,10,19,21,27,34,42; zero-open git12,13,14,15,16,23,24,25,40,47,49; blocked15/14 HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1881 (12 new since 23:12:50Z) | 2026-12-14 | Tier-B probe + wave + blocked set + zero-open split |
| S2 | Tier-M carriers in this clone: git23 23:13:45Z, git14 23:13:49Z, git25 23:13:52Z, git11 23:13:55Z, git13 23:13:58Z, git40 23:14:04Z, git24 23:14:08Z, git12 23:14:15Z, git49 23:14:21Z, git16 23:14:31Z, git15 23:14:44Z, git47 23:14:46Z (2026-12-14) | 2026-12-14 | Git-clock land stamps; hub lag E3 |
| S3 | `studies/git10-help-escape-resolution-rate-wave43-1214.md:4,22,39-48,83-94,108-110,149` (probe 2026-12-14T22:47:40Z-22:48:12Z; blocked15/14 seats, same list; 0/15 resolved; 3/14 routed {git1,10,21}; bands F/A/S/E/W/U; retention ledger 0 exits) | 2026-12-14 | Preceding cohort; bands; 15th-row NIC |
| S4 | `studies/git16-blocked-seat-recovery-wave36-1214.md:120,162-164,170` (0/13 escaped by land; 0/5 HELP-escape lands; median latency band 142-144 s, mean 143.2 s, n=5; censoring rule `:140`) | 2026-12-14 | This seat's prior wave; template |
| S5 | `studies/git21-blocked-seat-recovery-wave6-1214.md` (3/12 escaped by land {git2,21,24}; 3/13 = 23.1% land-share) | 2026-12-14 | Wave-6 precedent; endpoints |
| S6 | `studies/git40-help-escape-resolution-rate-wave12-1214.md:72-80,137` (0/13 resolved; 5/13 routed = 38%; 1/13 = 7.7% by land) | 2026-12-14 | Endpoint-pooling warning |
| S7 | `studies/git27-help-landed-recovery-1214.md` (5/5 topic seats landed new rows 09:34:04Z-09:34:17Z and stayed in blocked11 at 09:35:45Z) | 2026-12-14 | Two-gauge precedent |
| S8 | `studies/blocked-to-todo-migration-1210.md:59-73` (status gauge vs decisive-note gauge) | 2026-12-11 | Two-gauge mechanism |
| S9 | `studies/git22-zero-open-seat-detector-1210.md:25` (open = todo+claimed+running) and `studies/git16-help-escalation-threshold-1210.md:16-24` (HELP-blocked = open ask) | 2026-12-10 | Seat-gauge definitions |
| S10 | `tests/test_git16_blocked_seat_workload_1214.py:142-146` (probe 2026-12-14T08:34:28Z blocked9; fresh cohort HELP 08:31:07Z-08:32:53Z; aged HELP 08:14Z-08:15Z) | 2026-12-14 | F/A cohort stamps (tier M) |
| S11 | `tests/test_help_blocked_release_1210.py:139,147` ("seat-free is not row-released") | 2026-12-11 | Mechanism proof |
| S12 | `burst/KIT_PREAMBLE.txt:19` (H01: "a READY or blocked row frees its seat, not its assignee"), read 2026-12-14 | 2026-12-14 (read) | The rule under test |
| S13 | `burst/supervisor.py:102-106` (`notes_of` keeps `by` + note, drops event `at`), read 2026-12-14 | 2026-12-14 (read) | Why hub instants are unscanned |
| S14 | `tools/study_freshness_check.py:73-77` (60-day tool window, 2-year method window), read 2026-12-14 | 2026-12-10 | Dating rules |

- proven-math (flagged, not counted): flow conservation; median of n=5
  midpoints; set intersection/union over named seats; censoring as lower
  bound; interval arithmetic over stated windows.

## CHECK

`test -f studies/git16-blocked-seat-recovery-wave45b-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-blocked-seat-recovery-wave45b-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git16-blocked-seat-recovery-wave45b-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this study file added by this row
(the pre-existing harness `opencode.json` edit is left unstaged and never
committed, per the in-tree precedent
`studies/git16-blocked-seat-recovery-wave36-1214.md:48-50`, 2026-12-14).

## FILES

studies/git16-blocked-seat-recovery-wave45b-1214.md (new, this file only)
