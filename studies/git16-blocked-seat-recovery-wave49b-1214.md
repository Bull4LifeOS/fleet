# SL-GOAL study: git16 blocked-seat recovery wave-49b — HELP escape outcomes, second cohort (fill13 cycle467)

Slug: `git16-blocked-seat-recovery-wave49b-1214` · Seat: git16 · Row: t_261215003726e4f76a (SL-GOAL fill13, cycle467)
Study date: 2026-12-15. Censor clocks: hub landing window 2026-12-15T00:31:16Z-00:31:43Z (tier B, this row's brief); git-clock carrier commits 2026-12-15T00:28:39Z-00:29:08Z (tier M, measured in this clone); prior probe 2026-12-15T00:01:17Z-00:01:26Z wave-47 (tier B via `studies/git19-blocked-seat-recovery-wave47-1214.md:5`, 2026-12-15).

FILES: studies/git16-blocked-seat-recovery-wave49b-1214.md (new, only changed file)

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this
checkout (measured 2026-12-15, `ls tools/` shows only `study_freshness_check.py`), so per
the in-tree precedent (`studies/git16-blocked-seat-recovery-wave45b-1214.md:10-13`,
2026-12-14) the note ships inside the deliverable and no door pass is claimed. DECIDED:
no separate gates file — the brief allows only this one new study file, so the gates live
in DONE-10/10 below and the CHECK section; an extra file would itself fail DONE WHEN 3.

- **ASKS**: one dated-source study answering the git16 cycle467 allocation:
  blocked-seat recovery outcomes on wave-49, second cohort (HELP escape; study only) —
  for the 15 HELP-blocked rows / 14 seats named at the wave-49 hub probe, which seats
  escaped by landing a replacement row in the 13-row wave (git1,8,11,12,13,14,15,16,17,
  18,19,20,31), which stayed blocked, and the ranked rule. Deliverable: this one new
  study file; no code, no other study, no engine/bot edits.
- **BEST**: reuse-after-audit, gap only. The mechanism is already owned: H01
  (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-15) frees a blocked seat; the two-gauge
  split (seat-free vs row-held) is owned by
  `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11); the seat-free proof by
  `tests/test_help_blocked_release_1210.py:139,147` (2026-12-11); the wave-43/45b/47
  cohorts by `studies/git10-help-escape-resolution-rate-wave43-1214.md` (2026-12-14),
  `studies/git16-blocked-seat-recovery-wave45b-1214.md` (2026-12-14) and
  `studies/git19-blocked-seat-recovery-wave47-1214.md` (2026-12-15). Gap owned here:
  nobody has joined the wave-49 13-row landing set to the blocked14 list as the second
  concurrent cohort — this file's own seat git16 is one of the five escape-by-land
  seats, the wave-49 HELP→replacement-land median has never been printed, and whether
  wave-49 routed new seats or repeat escapers is unmeasured.
- **DATA**: Tier B = this row's brief (row t_261215003726e4f76a, 2026-12-15): 13 rows
  landed 2026-12-15T00:31:16Z-00:31:43Z (git1,8,11,12,13,14,15,16,17,18,19,20,31;
  proofs PASS); at probe git claimed15/todo24/blocked15, doubles
  git2,3,9,10,21,24,27,34,40,42, zero-open git1,8,11,12,13,14,15,16,17,18,19,20,31
  (identical to the landing set); blocked15 rows / 14 seats
  git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (HELP originals, cite, do not edit);
  scoped landed >=1914 (13 new since 2026-12-15T00:27:29Z).
  Tier M = in-clone git carriers measured 2026-12-15: the same 13 seats' commits at
  2026-12-15T00:28:39Z-00:29:08Z (hub lag +128 s to +184 s, derived bound).
  Tier D = `datetime`/set arithmetic over tier-B/M stamps. Hub `claimed_at`, per-row
  HELP `at`/ground/round and per-row hub LANDED instants are not in this clone
  (`burst/supervisor.py:102-106` drops the event `at`; no `.superleader/` board export)
  — labelled unscanned, never interpolated.
- **PLAN**: (1) stand-down (slug free, verified 2026-12-15: no
  `blocked-seat-recovery-wave49b` file or hit in this worktree); (2) define escape
  endpoints and cohort as the second concurrent read of the whole wave-49 batch over
  B14; (3) intersect blocked14 with the 13 landing seats and recompute HELP-age bands
  to the 00:31:43Z probe end; (4) compute escape-by-land vs stayed-blocked rates, land
  share, doubles/zero-open split, repeat-escaper union vs waves 43/45b/47, and the
  tier-M HELP→land median for the five escaped seats (hub legs only as the +128…184 s
  lag bound); (5) ranked recipe with deciding numbers and a named winner;
  (6) limits/unscanned scope; (7) checker sub-agent runs the brief CHECK + freshness +
  full suite.
- **DONE-10/10**: file exists and is non-empty; question, method (row sets + time
  fields + bands), results table (n + medians/rates), ranked recipe with deciding
  numbers and a named winner, limits/unscanned scope all present; >=5 dated citations
  (2026-12-15 dates); brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5;
  `python3 tools/study_freshness_check.py` exits 0; `git status` shows only this file
  added (pre-existing harness `opencode.json` edit restored, never committed);
  full suite green.

Stand-down: `studies/git16-blocked-seat-recovery-wave49b-1214.md` did not exist before
this round (verified 2026-12-15, slug search clean across the worktree); no earlier
study owns this slug. Sibling wave-49 allocations git13 (`-wave49-`, first cohort) and
git19 (`-wave49c-`, third cohort) are concurrent fills in cycle467, not landed priors —
this file does not duplicate them; it owns the git16-seat second-cohort join and the
five-seat median. A/b/c labels in waves 45/46 were concurrent re-reads of one batch by
different seats over the whole blocked set, not seat subsets
(`studies/git16-blocked-seat-recovery-wave45b-1214.md:63-65,72-73`, 2026-12-14); wave-49b
uses that allocation-cohort definition, stated here so the denominator is never halved.

## Question

At the 2026-12-15T00:31:16Z-00:31:43Z hub reading, 15 rows sit HELP-blocked on 14
seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42) while 13 replacement rows landed on
seats git1,8,11,12,13,14,15,16,17,18,19,20,31 (proofs PASS; scoped landed >=1914, 13
new since 00:27:29Z). **For a HELP-blocked seat at this wave-49 probe — the second
concurrent cohort read of this batch — did its seat escape by landing a replacement
row while the blocked row stayed held, or did it stay blocked, did the wave route new
seats or repeat escapers, and what rule should a leader run first?** Sub-questions:
(a) of the 14 blocked seats, how many landed a replacement row in the wave
(escape-by-land / route) vs stayed censored? (b) what share of the 13 wave landings
are HELP-escape lands rather than free-seat work? (c) what is the HELP→replacement-
land leg for the escaped seats, and does any blocked row itself resolve?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask
(`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a
seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`,
2026-12-10), so a blocked row does not count as open and the seat reads zero-open
while still holding the blocked row (two-gauge split,
`studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). Three escape
endpoints are kept separate because they are not the same event
(`studies/git24-help-escape-resolution-rate-wave6-1214.md`, 2026-12-14;
`studies/git19-blocked-seat-recovery-wave47-1214.md:25`, 2026-12-15): **land**
(a LANDED note on a replacement row while the blocked row stays held), **unblock**
(a READY flip on the blocked row itself), **route** (the seat is refilled with a
replacement row while the blocked row still stands). Landing a replacement while
blocked is the land/route reading, never a resolution of the blocked row.

One-line answer: **wave-49b repeats wave-45b's seat rate with a different, entirely
repeat escaper set — 5 of the 14 blocked seats (git1,13,14,16,19) landed replacement
rows in the 13-row wave: 5/14 = 35.7% escape-by-land (route), 5/13 = 38.5% of wave
landings are HELP-escape lands, and the HELP→replacement-land median is 57414 s
(n=5, tier-M git clock; hub legs +128…184 s, labelled bound, never relabeled). All
five escapers had already escaped in a cited reading (wave-43/45b/47), so wave-49
adds 0 new escaper seats; the other 9 blocked seats stayed blocked (censored), and
0/15 blocked rows show their own LANDED flip. DECIDED: treat HELP-blocked as
seat-free, file replacement work at the naming probe (undoubled/zero-open blocked
seats first, as a probe-time filing order only), count an escape only when the
replacement row LANDS, and print the blocked-row gauge beside it — ranked recipe
rule 1 below.**

## Prior work read (named, read 2026-12-15 before writing)

1. `burst/KIT_PREAMBLE.txt:19` (H01, read 2026-12-15) — "Fill idle agents and open
   rows now; a READY or blocked row frees its seat, not its assignee." The rule this
   study times and scores.
2. `studies/git19-blocked-seat-recovery-wave47-1214.md` (git19, 2026-12-15, read in
   full this run) — preceding probe: same blocked15/14 list, 1/14 = 7.1% escaped by
   land (git19 sole), 1/5 land-share, all-aged cohort, cross-wave median 7.7% (n=10,
   `:128`). Structural template reused; numbers not pooled.
3. `studies/git16-blocked-seat-recovery-wave45b-1214.md` (git16, 2026-12-14, read in
   full this run) — this seat's wave-45b sibling: 5/14 = 35.7% escaped by land
   {git13,14,16,24,40}, median HELP→land 52918 s (n=5, tier-M), 0/15 rows resolved,
   zero-open split 5/5 vs 0/9, F/A/S/E/W/U bands and HELP windows reused here
   (`:146,184-195`, 2026-12-14). Wave-49b is the next reading of that same stock.
4. `studies/git10-help-escape-resolution-rate-wave43-1214.md` (git10, 2026-12-14) —
   wave-43 cohort cited via the wave-45b file (`studies/git16-blocked-seat-recovery-wave45b-1214.md:257`,
   2026-12-14): 3/14 routed {git1, git10, git21}, 0/15 rows resolved.
5. `studies/blocked-to-todo-migration-1210.md:59-73` (git46, 2026-12-11) — owns the
   status-gauge vs decisive-note split.
6. `tests/test_help_blocked_release_1210.py:139,147` (2026-12-11) — E7 precedent:
   "seat-free is not row-released" (`:147`), cited via the wave-45b file (2026-12-14).

## Evidence availability (measured 2026-12-15)

| # | Claim | Evidence |
|---|---|---|
| E1 | Brief tier-B probe: 13 lands 00:31:16Z-00:31:43Z on git1,8,11,12,13,14,15,16,17,18,19,20,31 (proofs PASS); claimed15/todo24/blocked15; zero-open = the same 13 seats; doubles git2,3,9,10,21,24,27,34,40,42; blocked15/14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1914, 13 new since 00:27:29Z | this row's brief t_261215003726e4f76a (2026-12-15), tier B |
| E2 | Tier-M git carriers for the same 13 seats at 00:28:39Z (git31, `49b5c05`), 00:28:40Z (git1, `1c0e005`), 00:28:42Z (git15, `c860111`), 00:28:44Z (git8, `0238d4d`), 00:28:47Z (git13, `25462c9`), 00:28:50Z (git17, `539a19d`), 00:28:52Z (git18, `fd426d9`), 00:28:54Z (git16, `0602af3`), 00:28:55Z (git14, `077e89b`), 00:28:57Z (git19, `03b1ba0`), 00:29:00Z (git12, `9dbed18`), 00:29:02Z (git20, `a765c03`), 00:29:08Z (git11, `9f8ddf0`) on 2026-12-15 | `git log --all` in this clone, tier M, measured 2026-12-15 |
| E3 | Hub lag vs git clock: +128 s (hub start minus last carrier) to +184 s (hub end minus first carrier), derived bound; per-seat pairing unscanned | tier-D arithmetic over E1/E2, recomputed 2026-12-15; hub and git clocks never relabeled |
| E4 | Blocked14 ∩ landing13 = {git1, git13, git14, git16, git19}, n=5; free-seat landings = {git8,11,12,15,17,18,20,31}, n=8 | derived (D) from E1, recomputed 2026-12-15 |
| E5 | Blocked14 ∩ doubles = {git2,9,10,21,24,27,34,40,42} (exactly the stayed-blocked set); Blocked14 ∩ zero-open = E5 set {git1,13,14,16,19} | derived (D) from E1, recomputed 2026-12-15 |
| E6 | HELP cohort windows: F git13,14,16,19,27,42 HELP 2026-12-14T08:31:07Z-08:32:53Z; A git2,10,24 HELP 08:14Z-08:15Z; S stock swept 08:52:39Z; E git1 in wave-12 window 13:06Z-13:15Z, git9 bounded by 16:58:01Z probe | `studies/git16-blocked-seat-recovery-wave45b-1214.md:146,184-195` (2026-12-14) |
| E7 | Wave-47 probe 2026-12-15T00:01:17Z-00:01:26Z: same blocked14 list, escaper {git19} only; scoped landed >=1897 then, >=1914 now (17 = 13 wave-49 + 4 lands in the unscanned gap 00:01:26Z-00:27:29Z, tier D) | `studies/git19-blocked-seat-recovery-wave47-1214.md:47-49,181` (2026-12-15) joined to E1, recomputed 2026-12-15 |
| E8 | Board rows (`claimed_at`, per-row HELP `at`/ground/round, assignee stamps, per-row hub LANDED instants) are hub-side, not exported to this clone | `burst/supervisor.py:102-106` drops the event `at` (read 2026-12-15); no `.superleader/` export in this worktree |

## Method

Row sets (all dates 2026-12-15 unless stated; B = brief, M = git carrier, D = derived):

- **Blocked cohort B14/B15** (n=14 seats / 15 rows, the open HELP rows at the hub
  probe): git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (E1). The 15th row's seat is
  NIC (15 rows on 14 seats; as at wave-43/45b,
  `studies/git16-blocked-seat-recovery-wave45b-1214.md:154-156`, 2026-12-14).
- **Escaped-by-land cohort E5** (n=5): B14 ∩ landing13 = {git1, git13, git14, git16,
  git19} (E4). Each landed a replacement row in the wave while its blocked row stayed
  held (two-gauge reading).
- **Stayed-blocked cohort SB9** (n=9 seats): git2,9,10,21,24,27,34,40,42 — in B14,
  not in the landing set, no landing observed by probe (censored). SB9 is exactly
  B14 ∩ doubles (E5).
- **Free-seat landings F8** (n=8): git8,11,12,15,17,18,20,31 — wave landings by seats
  holding no blocked row. Baseline for the wave's non-recovery throughput.
- **Precedent cohorts (cited, not pooled):** wave-43 (git10, 2026-12-14), wave-45b
  (git16, 2026-12-14), wave-47 (git19, 2026-12-15), and the wave-6…36 series printed
  in the wave-47 file (`studies/git19-blocked-seat-recovery-wave47-1214.md:115-128`,
  2026-12-15).

Time fields:

- `HELP_at` — hub-side; only cohort windows are available (E6), so HELP→land legs
  are ranges over the window bounds, labelled. Per-row `at` is unscanned (E8).
- `land_at (M)` — tier-M git carrier stamps (E2), per seat. `land_at (B)` — the hub
  window 00:31:16Z-00:31:43Z (E1). The two clocks differ by +128…184 s (E3); legs
  are computed on the M clock and the B clock is quoted only as that lag bound.
- `probe_at` — hub window end 2026-12-15T00:31:43Z for age bands (tier D).
- Derived legs: HELP→replacement-land per escaped seat (M clock); median over
  n=5 window-midpoints.

Bands (HELP age at probe end 00:31:43Z, tier D over E6; bands overlap as at wave-43,
decomposition F 6 + A 3 + E 2 + S-only 2 (git21, git40) + W 1 (git34) + U 1 (15th
row) = 15 rows):

- **F fresh round-4** (HELP 2026-12-14T08:31:07Z-08:32:53Z): git13,14,16,19,27,42 —
  age 57530-57636 s, censored for the rows; escaped 4/6 (git13,14,16,19).
- **A aged** (HELP 2026-12-14T08:14Z-08:15Z): git2,10,24 — age 58603-58663 s;
  escaped 0/3.
- **S stock-era** (swept 2026-12-14T08:52:39Z): git2,10,13,14,16,19,21,24,27,40,42 —
  age >= 56344 s; escaped 4/11 (the whole F escaper set lies inside S).
- **E wave-entry**: git1 (HELP age 40603-41143 s), git9 (>= 27222 s); escaped 1/2
  (git1). **W**: git34, age NIC; escaped 0/1. **U**: 15th row, seat + age NIC; 0/1.

Censoring: a seat with no landing observed by the probe is censored at probe
(leg >= probe − HELP), never counted as zero or as a point, per
`studies/git19-blocked-seat-recovery-wave47-1214.md:78` (2026-12-15).

## Results table

Wave-49b outcome by seat (n=14 blocked seats at the 2026-12-15T00:31 hub probe):

| Seat | Band | Doubled at probe? | In wave landing set? | Tier-M land (git clock) | Outcome at probe | Escape endpoint |
|---|---|---|---|---|---|---|
| git1 | E | no | yes | 00:28:40Z | landed replacement, blocked row held | land (route) |
| git13 | F | no | yes | 00:28:47Z | landed replacement, blocked row held | land (route) |
| git14 | F | no | yes | 00:28:55Z | landed replacement, blocked row held | land (route) |
| git16 | F | no | yes | 00:28:54Z | landed replacement, blocked row held | land (route) |
| git19 | F | no | yes | 00:28:57Z | landed replacement, blocked row held | land (route) |
| git2 | A | yes | no | — | still blocked | censored |
| git9 | E | yes | no | — | still blocked | censored |
| git10 | A | yes | no | — | still blocked | censored |
| git21 | S-only | yes | no | — | still blocked | censored |
| git24 | A | yes | no | — | still blocked | censored |
| git27 | F | yes | no | — | still blocked | censored |
| git34 | W | yes | no | — | still blocked | censored |
| git40 | S-only | yes | no | — | still blocked | censored |
| git42 | F | yes | no | — | still blocked | censored |

Outcome counts (n=14 seats): escape-by-land 5 (5/14 = 35.7%), censored 9
(9/14 = 64.3%). Row gauge: 0/15 blocked rows resolved by their own LANDED flip
(0%; the brief still lists blocked15 at probe, E1). E-unblock 0 observed,
E-route-only unscanned (E8). Escape-by-any observed (seat gauge) = 5/14;
row-level resolution = 0/15.

Wave-49 landings composition (n=13 lands, hub 00:31:16Z-00:31:43Z, span 27 s;
tier-M carriers span 29 s, 00:28:39Z-00:29:08Z): HELP-escape lands 5
(git1,13,14,16,19) = 38.5%; free-seat lands 8 (git8,11,12,15,17,18,20,31) = 61.5%.

HELP→replacement-land legs, escaped seats (tier-M git clock, 2026-12-15):

| Seat | HELP window (B) | Land (M) | Leg range (s) | Leg midpoint (s) |
|---|---|---|---|---|
| git1 | 2026-12-14T13:06Z-13:15Z | 00:28:40Z | 40420-40960 | 40690 |
| git13 | 2026-12-14T08:31:07Z-08:32:53Z | 00:28:47Z | 57354-57460 | 57407 |
| git16 | 2026-12-14T08:31:07Z-08:32:53Z | 00:28:54Z | 57361-57467 | 57414 |
| git14 | 2026-12-14T08:31:07Z-08:32:53Z | 00:28:55Z | 57362-57468 | 57415 |
| git19 | 2026-12-14T08:31:07Z-08:32:53Z | 00:28:57Z | 57364-57470 | 57417 |

Median leg (n=5 midpoints, sorted 40690, 57407, **57414**, 57415, 57417):
**57414 s** (15h56m54s), midpoint range 40690-57417 s. The four F-band legs sit
within 10 s of each other (same HELP window, lands 10 s apart); the E-band git1 leg
is ~4.6 h younger. Hub-clock legs are each +128…184 s higher (E3) — quoted as a lag
bound (hub-clock median bound 57542-57598 s), not relabeled onto the median.

Band escape rates (small n, second-cohort reading): F 4/6 = 66.7%; A 0/3; S 4/11 =
36.4%; E 1/2; W 0/1; U 0/1. Doubles split: undoubled blocked seats 5/5 = 100%
escaped, doubled blocked seats 0/9 = 0% (E5). The only stable readings are the
totals 5/14 seats, 5/13 land-share, 0/15 rows and the n=5 median.

Cross-wave escape-by-land comparison (cited, not pooled):

| Wave | Probe | Blocked seats | Lands in wave | HELP-escape lands | Escape-by-land rate | Source |
|---|---|---|---|---|---|---|
| wave-49b (this file) | 00:31:16Z-00:31:43Z | 14 | 13 | 5 {git1,13,14,16,19} | 5/14 = 35.7% | this file, 2026-12-15 |
| wave-47 | 00:01:17Z-00:01:26Z | 14 | 5 | 1 {git19} | 1/14 = 7.1% | `studies/git19-blocked-seat-recovery-wave47-1214.md:126` (2026-12-15) |
| wave-45b | 2026-12-14T23:17:13Z-23:17:45Z | 14 | 12 | 5 {git13,14,16,24,40} | 5/14 = 35.7% | `studies/git16-blocked-seat-recovery-wave45b-1214.md:256` (2026-12-14) |
| wave-43 | 2026-12-14T22:47:40Z-22:48:12Z | 14 | 15 | 3 {git1,10,21} | 3/14 = 21.4% | `studies/git16-blocked-seat-recovery-wave45b-1214.md:257` (2026-12-14) |

Cross-wave median escape-by-land rate over the wave-47 file's n=10 cited rates was
7.7% (`studies/git19-blocked-seat-recovery-wave47-1214.md:128`, 2026-12-15); adding
wave-49b's 35.7% as an 11th cited rate leaves the median at 7.7% (tier D,
recomputed 2026-12-15). Wave-49b's 35.7% is the joint-highest land rate among the
four readings above, tied with wave-45b.

Deciding numbers (all recomputed 2026-12-15):

- **Seat recovery repeats, row recovery stays zero.** 5/14 blocked seats (35.7%)
  landed replacements in a 27 s hub window; 0/15 blocked rows resolved. The two
  gauges diverge by 35.7 points — wider than wave-47's 7.1-point gap (1/14 vs 0/15
  seat/row basis, `studies/git19-blocked-seat-recovery-wave47-1214.md:27`, 2026-12-15)
  and equal to wave-45b's.
- **Zero new escaper seats.** Wave-43 routed {git1,10,21}, wave-45b {git13,14,16,
  24,40}, wave-47 {git19}; wave-49b routed {git1,13,14,16,19} — every wave-49b
  escaper had escaped in an earlier cited reading (git1 at wave-43, git13/14/16 at
  wave-45b, git19 at wave-47). Union over the four cited readings = 9/14 seats
  (64.3%, tier D); never-escaped in those readings = {git2,9,27,34,42} (5 seats).
  Wave-49 added landings, not breadth.
- **The probe-time doubles/zero-open split is exact, and labelled association.**
  Undoubled blocked seats 5/5 escaped; doubled blocked seats 0/9 (E5). The brief's
  zero-open list is identical to the 13-seat landing set (E1), so zero-open ∩ B14 is
  the same five seats. Three lists coincide on B14 at probe; order and the
  `doubles` definition are unscanned (E8), so this is used below only as a
  probe-time filing order with a falsifier, never as a causal claim.
- **HELP→land needs ~15.9 h for the F stock, ~11.3 h for the E entry.** Median
  escaped leg 57414 s (n=5); the youngest escaped seat (git1, E band) needed
  40420-40960 s; no A-band seat (age 58603-58663 s, the oldest band) escaped.
  Age is necessary on this evidence but not sufficient — F routed 4/6, A 0/3,
  S 4/11, all at >15.6 h median ages.

## Findings

F1. **Escape-by-land ties the highest cited rate: 5/14 = 35.7% (wave-45b: 35.7%;
wave-47: 7.1%; wave-43: 21.4%; cross-wave median 7.7%).** Recovery per wave is not
automatic, but a 13-land wave routes more blocked seats than wave-47's 5-land wave
did — throughput and escape move together in these four readings (13 lands → 5
escapes; 12 → 5; 15 → 3 routed; 5 → 1). Land and route must never be pooled (F2).

F2. **Row-level resolution is still 0/15 = 0%.** No blocked row carries its own
LANDED flip at probe (blocked15 still listed, E1); the five lands are on replacement
rows. Counting them as resolutions would overstate the rate by 35.7 points (5/14 vs
0/15) — the endpoint-pooling error the wave-12 and wave-45b files warn against.

F3. **Wave-49b routed only repeat escapers.** All five escapers appear in the
wave-43/45b/47 route sets; the four-reading union is 9/14 seats (64.3%) while the
blocked-row stock shows 0 exits and the blocked-seat list is byte-identical across
all four probes. A leader counting per-wave routes as cumulative recovery reads
21.4% + 35.7% + 7.1% + 35.7%; the seat union reads 64.3% and the row gauge 0% —
three different numbers for three different gauges, never summed.

F4. **HELP→replacement-land median is 57414 s (n=5, tier-M clock), midpoint range
40690-57417 s.** Four F-band legs cluster at 57407-57417 s (HELP age ~15.9 h); the
E-band git1 leg is 40690 s (~11.3 h). The A band, oldest at 58603-58663 s, routed
0/3. Age alone does not explain escape; the probe-time undoubled/zero-open status
(E5) separates the cohort exactly.

F5. **Undoubled/zero-open at probe separates escapers perfectly: 5/5 vs 0/9.**
Every escaped seat is undoubled and zero-open at probe and no stayed-blocked seat
is (E5). This repeats wave-45b's zero-open split (5/5 vs 0/9) with a different
five-seat set. Stated honestly: with zero-open identical to the landing set (E1)
and `doubles` semantics unscanned, the split may be partly definitional downstream
of landing; the recipe therefore uses it as filing order at a naming probe, with a
two-probe falsifier, not as proof of mechanism.

F6. **Clock discipline decides the median's honesty.** Hub lands
00:31:16Z-00:31:43Z vs git carriers 00:28:39Z-00:29:08Z (lag bound +128…184 s, E3).
The 57414 s median is a git-clock number; a hub-clock median would be
57542-57598 s (bound, not measured). Quoting either clock under the other's name
misstates every leg by ~2-3 min — small against 57414 s (0.2-0.3%) but exactly the
relabelling error prior studies forbid.

## Ranked recipe: HELP-blocked seat recovery on a landing wave (scored; winner named)

Weights: row-level correctness 0.30, seat utilisation 0.25, measurability 0.20,
cost/safety 0.15, falsifiability 0.10. Scores 1-5.

| Rank | Rule | Row-corr | Util | Meas | Cost | Fals | Weighted |
|---|---|---|---|---|---|---|---|
| 1 (WINNER) | **Treat HELP-blocked as seat-free with two gauges printed side by side: at the probe that names an undoubled/zero-open blocked seat, file replacement work for it first; count an escape only when the replacement row LANDS; keep the blocked row held and report its age censored (`>=`) on its own line; route on a third line, never merged.** Deciding numbers: wave-49b 5/14 = 35.7% routed vs 0/15 rows resolved; median HELP→land 57414 s (n=5); split undoubled/zero-open blocked seats 5/5 vs doubled 0/9; repeat-escaper union 9/14 seats, 0 new seats at wave-49. | 5 | 5 | 4 | 4 | 5 | **4.65** |
| 2 | **Mechanism-first classification then escape: quote ground + kind on first HELP; FILES → parser recompute/brief rewrite same wake; real ground → repair+READY or DECIDED+re-pass; kinds 3-5 → escalation ladder.** Correct mechanism, but needs per-row grounds, which are NIC for B15 (E8). Adopted as rule 1's next step per blocked row, not instead of it. | 5 | 4 | 3 | 4 | 4 | **4.10** |
| 3 | **Measure-only: per-row HELP→escape clocks with censoring at each probe, bands by age; file nothing extra.** Correct clocks, leaves seats idle and rows held. Adopted as rule 1's instrumentation. | 3 | 3 | 5 | 3 | 5 | **3.60** |
| 4 (REJECTED) | **Count the seat route as resolution (report "landed a replacement" as resolved).** Against: would report 5/14 (35.7%) resolved against 0/15 rows landed — a 35.7-point overstatement; the blocked15 stock is unchanged at probe (E1). | 1 | 5 | 4 | 2 | 2 | **2.85** |
| 5 (REJECTED) | **Wait for HELP age to elapse / re-post count to climb before acting.** Against: 0 row exits across waves 43/45b/47/49 on the identical blocked14 list (E7); contradicts H01 (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-15); the A band already waited 58603-58663 s with 0/3 escapes. | 1 | 2 | 2 | 5 | 2 | **2.15** |

Winner: rule 1. It is the only option consistent with all wave-49b readings:
5/14 routed vs 0/15 resolved at 00:31:16Z-00:31:43Z (B/D, 2026-12-15), the
5/5 vs 0/9 undoubled/zero-open split (B/D, 2026-12-15, association labelled), and
the repeat-escaper union (9/14 seats, 0 new seats, 0 row exits). Rule 2's
classification and rule 3's clocks are adopted as rule 1's next step and
instrumentation.

Measurable check for the winner (follow-up probe): for every HELP-blocked seat
print HELP `at` (or band label), probe `at`, `doubles`/`zero-open` status at the
naming probe, replacement-row filed `at`, land `at` (clock named: hub or git), and
the blocked row's status, in elapsed bands (<5 min, 5-30 min, 30-180 min, >180 min).
Rule 1 predicts: undoubled/zero-open blocked seats route at the next wave regardless
of HELP age once claimable rows exist, while blocked rows resolve only after a
row-level escape mechanism (DECIDED note, new-sha READY, or repair), never by a
seat's land. Two falsifiers: (a) a blocked row gaining a LANDED stamp with no escape
note between HELP and LANDED — investigate as a phantom resolution (kit S01);
(b) a doubled blocked seat escaping by land while an undoubled zero-open blocked
seat with claimable rows and filed replacement work does not, at two consecutive
probes — the F5 split is falsified; investigate the seat (kit S06), not the rule's
other gauges.

## Limits / unscanned scope (stated honestly)

- **Hub fields unscanned.** Per-row HELP `at`/ground/round, board `claimed_at`,
  per-row hub LANDED instants for the 13 wave rows and all 15 blocked rows, and
  gate states are hub-side and not in this clone (`burst/supervisor.py:102-106`
  drops note `at`; `.superleader/` board DB gitignored/absent, read 2026-12-15).
  HELP→land legs are window ranges (tier B windows × tier M lands), not per-row
  hub points; "landed" rests on the brief's landing-set reading (E1, tier B)
  corroborated by tier-M carriers (E2).
- **Two clocks, never relabeled.** Hub window 00:31:16Z-00:31:43Z vs git carriers
  00:28:39Z-00:29:08Z, lag bound +128…184 s (E3). The 57414 s median is git-clock;
  the hub-clock equivalent is a +128…184 s bound (57542-57598 s), not measured.
- **The 15th row's seat is NIC.** 15 rows on 14 seats forces exactly one
  doubly-blocked seat by arithmetic; no source in this clone names it. Seat
  rates use n=14 seats; row rates use n=15 rows; the two denominators are
  never mixed.
- **`doubles` semantics and probe order are unscanned.** The brief's doubles list
  (includes git3, who holds no blocked row here) is cited as given (E1); its
  definition is not in this clone, and whether undoubled/zero-open status was read
  before or after the lands is unscanned. The F5 split (5/5 vs 0/9) is therefore a
  probe-instant association that may be partly definitional, and rule 1 uses it
  only as filing order with falsifier (b).
- **Stayed-blocked ≠ never escapes.** The 9 censored seats may escape by unblock
  or route-only refill after the probe; neither endpoint is evidenced here (E8).
  Their status is "not escaped by land in wave-49b", not "not escaped".
  Rates are probe-instant readings of 2026-12-15T00:31:16Z-00:31:43Z.
- **Cohorts are not pooled.** Waves 43, 45b and 47 are cited with their own stamps;
  their seat identities overlap this cohort's (the same blocked14 list persists
  across all four probes, E7) but their HELP windows and probe instants differ, and
  no historical row is added to B15's denominator. The four-reading union (9/14,
  0 new seats at wave-49) is set arithmetic over cited readings, labelled tier D,
  not a pooled rate. **Wave-48 is unscanned**: scoped landed rose >=1897 (wave-47)
  to >=1914 (wave-49), a delta of 17 = 13 wave-49 lands + 4 lands in the gap
  00:01:26Z-00:27:29Z whose seats are not named in this clone (E7); if any of those
  4 was a blocked-seat escape, the "0 new escaper seats" reading is a lower bound
  over cited waves only.
- **Concurrent siblings unscanned here.** git13 (`-wave49-`) and git19
  (`-wave49c-`) are same-cycle fills; their files did not exist in this worktree at
  filing (2026-12-15). This study owns the git16-seat second-cohort join and the
  five-seat median; overlap in the shared denominator (B14, landing13) is the
  brief's own allocation, not duplication of their seat readings.
- **Small n, one morning, censored.** B14 n=14 seats (F 6, A 3, E 2, W 1, U 1 row,
  S 11 overlapping), of which 5 escapes and 0 resolutions are observed. Band rates
  over n<=6 are printed for completeness; the stable readings are 5/14, 5/13, 0/15
  and the n=5 median.
- **Proven math (flagged, not counted):** flow conservation (a stock changes only
  by entries minus exits on that row); ordinary median of a stated n=5; set
  intersection {git1,13,14,16,19} and union with waves 43/45b/47 route sets
  (9/14); censoring as lower bound; interval arithmetic over the probe window
  (F 57530-57636 s, A 58603-58663 s, S >= 56344 s); ratios 5/14 = 35.7%,
  5/13 = 38.5%, 9/14 = 64.3%, lag 128-184/57414 = 0.22-0.32%; subtraction across
  UTC timestamps.

In-threshold tally: 11 dated sources, 2026-12-10 to 2026-12-15 (all within 60 days
for tool rows; method rows within 2 years), listed below.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py:73-77` (read 2026-12-15): tool
sources within 60 days of 2026-12-15; method sources within 2 years; proven math
flagged and excluded.

| # | Source | Date | Use |
|---|---|---|---|
| S1 | This row's brief (t_261215003726e4f76a, SL-GOAL fill13 cycle467): 13 lands 2026-12-15T00:31:16Z-00:31:43Z on git1,8,11,12,13,14,15,16,17,18,19,20,31 (proofs PASS); claimed15/todo24/blocked15; doubles git2,3,9,10,21,24,27,34,40,42; zero-open = the 13 landing seats; blocked15/14 HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1914 (13 new since 00:27:29Z) | 2026-12-15 | Tier-B probe + wave + blocked set + doubles/zero-open split |
| S2 | Tier-M carriers in this clone: git31 `49b5c05` 00:28:39Z, git1 `1c0e005` 00:28:40Z, git15 `c860111` 00:28:42Z, git8 `0238d4d` 00:28:44Z, git13 `25462c9` 00:28:47Z, git17 `539a19d` 00:28:50Z, git18 `fd426d9` 00:28:52Z, git16 `0602af3` 00:28:54Z, git14 `077e89b` 00:28:55Z, git19 `03b1ba0` 00:28:57Z, git12 `9dbed18` 00:29:00Z, git20 `a765c03` 00:29:02Z, git11 `9f8ddf0` 00:29:08Z (2026-12-15) | 2026-12-15 | Git-clock land stamps; hub lag E3 |
| S3 | `studies/git19-blocked-seat-recovery-wave47-1214.md` (probe 2026-12-15T00:01:17Z-00:01:26Z; same blocked15/14 list; 1/14 escaped {git19}; 1/5 land-share; scoped landed >=1897; cross-wave median 7.7% n=10) | 2026-12-15 | Preceding probe; template; median |
| S4 | `studies/git16-blocked-seat-recovery-wave45b-1214.md:63-65,72-73,146,154-156,184-195,256-257` (5/14 escaped {git13,14,16,24,40}; 0/15 resolved; median 52918 s n=5; F/A/S/E/W/U bands and HELP windows; a/b/c concurrent-cohort definition) | 2026-12-14 | This seat's prior wave; bands; windows |
| S5 | `studies/git10-help-escape-resolution-rate-wave43-1214.md` (3/14 routed {git1,10,21}; 0/15 resolved), cited via S4 | 2026-12-14 | Wave-43 route set for the union |
| S6 | `studies/blocked-to-todo-migration-1210.md:59-73` (status gauge vs decisive-note gauge) | 2026-12-11 | Two-gauge mechanism |
| S7 | `studies/git22-zero-open-seat-detector-1210.md:25` (open = todo+claimed+running) and `studies/git16-help-escalation-threshold-1210.md:16-24` (HELP-blocked = open ask) | 2026-12-10 | Seat-gauge definitions |
| S8 | `tests/test_help_blocked_release_1210.py:139,147` ("seat-free is not row-released") | 2026-12-11 | Mechanism proof |
| S9 | `burst/KIT_PREAMBLE.txt:19` (H01: "a READY or blocked row frees its seat, not its assignee"), read 2026-12-15 | 2026-12-15 (read) | The rule under test |
| S10 | `burst/supervisor.py:102-106` (`notes_of` keeps `by` + note, drops event `at`), read 2026-12-15 | 2026-12-15 (read) | Why hub instants are unscanned |
| S11 | `tools/study_freshness_check.py:73-77` (60-day tool window, 2-year method window), read 2026-12-15 | 2026-12-15 (read) | Dating rules |

- proven-math (flagged, not counted): flow conservation; median of n=5
  midpoints; set intersection/union over named seats; censoring as lower
  bound; interval arithmetic over stated windows.

## CHECK

`test -f studies/git16-blocked-seat-recovery-wave49b-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-blocked-seat-recovery-wave49b-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git16-blocked-seat-recovery-wave49b-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this study file added by this row
(the harness `opencode.json` edit present at start was restored unstaged and is
never committed).

## FILES

studies/git16-blocked-seat-recovery-wave49b-1214.md (new, this file only)
