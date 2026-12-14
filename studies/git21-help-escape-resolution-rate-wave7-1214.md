# SL-GOAL study: git21 HELP escape resolution rate — wave-7 cohort (fill23 cycle396)

Slug: `git21-help-escape-resolution-rate-wave7-1214` · Seat: git21 · Row: t_261214121349b39b52 (SL-GOAL fill23, cycle396)
Study date: 2026-12-14. Censor clocks: wave-7 hub landing window 2026-12-14T12:01:09-43Z; the next dated probe 2026-12-14T12:16:44Z (wave-8); the later dated probe 2026-12-14T13:17Z (wave-12).

FILES: studies/git21-help-escape-resolution-rate-wave7-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the body of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it does not exist in this checkout (measured 2026-12-14: `ls tools/test_study_door.py` -> No such file; `tools/` holds only `study_freshness_check.py`). Per the in-tree precedent (`studies/git24-help-escape-resolution-rate-wave6-1214.md:10-13`, 2026-12-14) the five-part note ships inside the deliverable and no door pass is claimed.

- **ASKS**: one dated-source study answering the git21 cycle396 allocation: HELP escape resolution rate on the wave-7 cohort — of the 12 HELP-blocked seats present at the wave-7 probe, how many resolve (the HELP-original row's own LANDED flip), how many leave the blocked gauge, and how many are only *routed* (a replacement row lands while the blocked row stays held), by HELP-age band; plus what the seat-level routes in the 12:01:09-43Z batch (git2, git21, git24) do and do not count as. Deliverable: this one new study file; no code, no other study, no engine/bot edit.
- **BEST**: reuse-after-audit, gap only. The two-gauge split is owned by `studies/git27-help-landed-recovery-1214.md` (2026-12-14: 5/5 topic seats still blocked at 09:35:45Z after landing new rows); the wave-6 reading by `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14: 0/12 at 11:17Z, 3/12 routed); the wave-8 reading by `studies/git14-help-escape-resolution-rate-wave8-1214.md` (2026-12-14: 0/12 at 12:16:44Z, 3/12 routed); the endpoint discipline by `tests/test_git40_help_escape_latency_1214.py` (2026-12-14: land/unblock/route kept apart, route 531 s, FILES 0/7 at 82515 s); the strict row-own-LANDED definition by `tests/test_git42_blocked_row_recovery_rate_1214.py` (2026-12-14: r4 0/6 censored). Gap owned here: nobody has read the wave-7 **seat** list as a seat gauge across three consecutive probes (wave-6 11:17Z -> wave-7 -> wave-8 12:16:44Z -> wave-12 13:17Z) and separated "seat leaves the blocked list" from "the HELP-original row lands" from "the seat is only refilled"; nobody has joined the 15 measured 11:58Z commits (the wave-7 batch) to the blocked12.
- **DATA**: measured 2026-12-14 in this worktree. Tier B = brief-supplied hub readings (wave-7 landing window 12:01:09-43Z; blocked12 seat list; probe mix claimed35/todo3/blocked12; doubles and zero-open lists; scoped landed >=1715, 15 new since 11:52:33Z) and the dated brief quotes in the wave-6/wave-8/wave-12 siblings. Tier C = the 15 wave-7 commits read this run (`git log`), 11:58:01-48Z, with row ids. Tier D = row-id filed stamp (first 12 digits after `t_` = YYMMDDHHMMSS UTC) and interval arithmetic with stdlib `datetime`. Tier P = prior in-tree studies/tests. Per-row board `claimed_at`, per-row HELP note `at`, and per-row LANDED instants are not in this clone (`burst/supervisor.py:102-106` drops the note event `at`; `.superleader/` is gitignored), so row-level resolution is censored, never a point.
- **PLAN**: (1) pin the wave-7 batch (15 measured commits), the blocked12 seat list, and the route intersection; (2) separate the three gauges — seat exits, HELP-original row LANDED flips, seat routes — and name which rows have ids; (3) recompute ages and censoring bounds at the wave-7 batch end, the wave-8 probe and the wave-12 probe; (4) results tables with n + rates/medians, bounds never points; (5) ranked handling rule with deciding numbers and a falsifier; (6) limits/unscanned scope; (7) checker sub-agent runs the brief CHECK, freshness check and full suite.
- **DONE-10/10**: this file exists; >=5 dated citations; question, method (row sets + time fields, bands), results tables (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope; `git status` shows only this file; full suite green with its last line on the RESULT line.

## Question

At the wave-7 probe the brief reads **git claimed35 / todo3 / blocked12**, and the wave-7 batch landed 15 rows at 2026-12-14T12:01:09-43Z (git2,5,6x2,8,9,15,17,21,23,24,26,30,41,50; including 8 fill18 rows; proofs PASS sampled as git50 `a05660b00b38`). The 12 blocked seats are git1,2,10,13,14,16,19,21,24,27,40,42 (the HELP originals). Three of them — git2, git21, git24 — also have a row in the wave-7 batch.

What is the HELP escape **resolution** rate on wave-7: how many of the 12 blocked seats resolve their HELP-original row, how many only leave the blocked seat list, and how many are only routed by a replacement row landing? Sub-questions: (a) is the wave-7 rate 0/12 or do the three landings count as escapes? (b) does the answer hold at the next dated probe (wave-8 12:16:44Z) and the later one (wave-12 13:17Z)? (c) what handling rule follows, with deciding numbers?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask (`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked row does not count as open and the seat reads zero-open while still holding it. **Resolution** = the HELP-original row's own LANDED flip, per row-id; **route** = a replacement row on the same seat lands while the HELP-original row/seat stays blocked; **seat exit** = the seat id leaves the blocked list (`tests/test_git42_blocked_row_recovery_rate_1214.py:111`, 2026-12-14; `tests/test_git40_help_escape_latency_1214.py:117`, 2026-12-14). The three are never pooled.

One-line answer: **wave-7's seat-level resolution rate is 0/12 = 0% and its named-row resolution rate is 0/10 = 0% (git1 and git21 have no row id in this clone); the same 12 seats are still blocked at the next dated probe (12:16:44Z) and all 12 still appear at 13:17Z, so the zero is confirmed, not merely censored at one instant. The three wave-7 landings on blocked seats (git2, git21, git24) are routes: 3/12 = 25% of the blocked seats were refilled and landed a replacement row (3/15 = 20.0% of the batch) while their HELP-original rows stayed held. Counting a route as resolution would overstate the rate by 25 percentage points (3/12 vs 0/12) — the same false escape the wave-6 and wave-8 files warn against. DECIDED: report seat exits (0/12), named-row resolutions (0/10, 2 id-NIC), and routes (3/12) on three separate lines; close a blocked row only on its own LANDED flip, and apply the mechanism the row's ground names (DECIDED+re-pass or repair+READY) instead of waiting.**

## Prior work read (named, read 2026-12-14 before writing)

| Source | What it already settles | Reused here as |
|---|---|---|
| `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14) | Wave-6 0/12 at 11:17Z, 3/12 routed (git2,21,24); two-gauge print | Wave-6 comparator; the "next probe" the wave-6 file could not yet read |
| `studies/git14-help-escape-resolution-rate-wave8-1214.md` (2026-12-14) | Wave-8 0/12 at 12:16:44Z, 3/12 routed (git1,13,14) | The confirmed next dated probe |
| `studies/git40-help-escape-resolution-rate-wave12-1214.md` (2026-12-14) | Wave-12 blocked13 = blocked12 + git9 at 13:17Z; 5/13 routed | Later dated probe; blocked-stock entry |
| `studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14) | Wave-6 3/12 escape-by-land; 08:52:39Z blocked11; git40 round-4 HELP 08:44:34Z | Prior seat reading; wave-5 blocked set |
| `studies/git27-help-landed-recovery-1214.md` (2026-12-14) | 5/5 topic seats still in blocked11 at 09:35:45Z after landing new rows | Two-gauge split |
| `tests/test_git40_help_escape_latency_1214.py` (2026-12-14) | Endpoint discipline; route 531 s; FILES 0/7 at 82515 s; batch proximity 151-201 s | Endpoint terms |
| `tests/test_git42_blocked_row_recovery_rate_1214.py` (2026-12-14) | Strict own-LANDED recovery; r4 0/6 censored; DECIDED 11/11 in 1258 s; repair 4849 s | Resolution definition; historical mechanisms |
| `tests/test_git24_help_round4_escape_1214.py` (2026-12-14) | Aged cohort git2/10/24 ids, HELP 08:14-08:15Z, 0/3 at 08:23:11Z (491-551 s) | Named row ids; aged HELP window |
| `tests/test_git16_blocked_seat_workload_1214.py` (2026-12-14) | Fresh cohort git13/14/16/19/27/42 HELP 08:31:07-08:32:53Z; probe->filed 33-40 s | Named row ids; fresh HELP window |
| `studies/help-release-outcomes-1210.md` (2026-12-11) | DECIDED+re-pass: git36 HELP 23:56:10Z -> DECIDED 00:06:55Z -> LANDED 00:17:08Z (1258 s) | Historical resolution mechanism |
| `studies/git34-pool-health-help-escalation-1212.md` (2026-12-12) | HELP7 7 FILES rows, rounds 11-15, 0/7 at ~22.9 h | Waiting/re-posting does not resolve |
| `studies/git4-help-ready-landing-1212.md` (2026-12-12) | git4 HELP -> READY 4849 s, still blocked 47129 s later | READY is not LANDED |
| `studies/git18-seat-claim-age-distribution-wave8-1214.md` (2026-12-14) | 11:58Z sweep measured: 13 SL-GOAL commits, 47 s span, fresh legs 23.27-24.18 min, 5 carried 154.47-214.53 min | Independent cross-check of the 15-commit wave-7 sweep |
| `burst/supervisor.py:102-106` (read 2026-12-14) | `notes_of` keeps `by`+note, drops event `at` | Why hub instants are NIC |
| `tools/study_freshness_check.py:30,73-78` (read 2026-12-14) | Tool sources 60 d, method sources 2 y | Dating rules |

## Method

Row sets (all dates 2026-12-14; B = brief hub reading, C = commit measured this run, D = row-id decode/derived, P = prior in-tree source, M = fresh / carried grouping):

- **Wave-7 batch W15** (n=15 rows, 14 seats; C+B): git2,5,6x2,8,9,15,17,21,23,24,26,30,41,50, hub LANDED 12:01:09-43Z; commits measured 11:58:01-48Z (15 commits, 47 s). The brief's "8 fill18 rows" are the 8 fresh rows filed 11:34:28-49Z; the other 7 are carried from earlier fills.
- **Blocked set B12** (n=12 seats; B): git1,2,10,13,14,16,19,21,24,27,40,42, still blocked at the wave-7 probe. The same 12 seats are still blocked at the wave-8 probe 12:16:44Z (B, `studies/git14-help-escape-resolution-rate-wave8-1214.md`); at 13:17Z the list is B13 = B12 + git9 (B, `studies/git40-help-escape-resolution-rate-wave12-1214.md`).
- **Route intersection I3** (n=3 seats; B): B12 ∩ seats(W15) = {git2, git21, git24} = 3/12 = 25.0%. These seats landed a replacement row in the wave-7 batch; the blocked12 set still lists them at the same probe.
- **Named HELP-original rows** (n=10; P/D): git2 `t_261214065620e3ecc9`, git10 `t_261214065621df7053`, git24 `t_26121406564423b4ee` (aged, HELP 08:14-08:15Z); git13 `t_261214065626b39059`, git14 `t_2612140656285e8e75`, git16 `t_261214065631cc43e4`, git19 `t_2612140656364f033a`, git27 `t_26121406564998d25c`, git42 `t_261214065728e69a8d` (fresh, HELP 08:31:07-08:32:53Z); git40 `t_26121406572321c18b` (round-4 HELP 08:44:34Z). The other two, git1 and git21, have no HELP-original row id in this clone (git1 newly blocked; git21 blocked since at least 2026-12-12, P via the wave-6 file) and are id-NIC.
- **Prior cohorts held out of the denominator** (P): wave-5 08:52:39Z blocked11 (git2,10,13,14,16,19,21,24,27,40,42, `tests/test_git40_help_escape_latency_1214.py:69`); wave-6 11:17Z blocked12 (same as B12, `studies/git24-help-escape-resolution-rate-wave6-1214.md`); wave-8 12:16:44Z blocked12 (same, `studies/git14-help-escape-resolution-rate-wave8-1214.md`); wave-12 13:17Z blocked13 (B12 + git9, `studies/git40-help-escape-resolution-rate-wave12-1214.md`). These are the same seats across probes, not new cohorts; they are used as a persistence series, never pooled into one rate.

Time fields: `t_HELP` (B/P: cohort windows 08:14-08:15Z, 08:31:07-08:32:53Z, 08:44:34Z; git21 >= 2026-12-12; git1 >= wave-6 probe 11:17Z) -> `t_route` (C: the replacement row's commit, 11:58:01-48Z) -> `t_hub` (B: 12:01:09-43Z) -> wave-7 probe (B: timestamp NIC, bounded `12:01:43Z <= t < 12:16:44Z`) -> wave-8 probe 12:16:44Z -> wave-12 probe 13:17Z. A leg whose either stamp is absent is censored at the last probe, reported as `>= X s`, never interpolated. Board `claimed_at` is unscanned everywhere.

Bands (by HELP age at the wave-7 batch end 12:01:43Z; no new cap invented):
- **A aged**: git2, git10, git24 — HELP 08:14-08:15Z, age 13603-13663 s (3h46m43s-3h47m43s), censored.
- **F fresh**: git13, git14, git16, git19, git27, git42 — HELP 08:31:07-08:32:53Z, age 12530-12636 s (3h28m50s-3h30m36s), censored.
- **X cross-wave**: git21 (>= 2 days, origin unscanned) and git40 (round-4 08:44:34Z, age 11829 s = 3h17m09s), censored.
- **W wave-new**: git1 (no HELP stamp; already in blocked12 at 11:17Z, so age >= 2683 s = 44m43s at the wave-7 batch end), censored.

Censoring: a still-blocked HELP-original row is `>=` its HELP age at the probe, never a duration (`studies/git8-prefill-row-outcomes-1214.md:58`, 2026-12-14, via carriers). The wave-7 probe is a 15-minute bracket; the blocked set is identical at the bracket's end (12:16:44Z), so the rate does not depend on where the probe falls inside it.

## Results

### Table 1 — wave-7 resolution / route by HELP-age band (probe = wave-7 brief; set confirmed at 12:16:44Z)

| Band | Blocked seats (B12) | n | HELP-original row LANDED by probe | Seat exits by probe | Routes in the wave-7 batch (replacement row lands) | Route rate | Still blocked at 12:16:44Z |
|---|---|---:|---|---|---|---|---|
| W wave-new | git1 | 1 | 0 | 0 | 0 | 0% | 1 |
| F fresh | git13,14,16,19,27,42 | 6 | 0 | 0 | 0 | 0/6 = 0% | 6 |
| A aged | git2,10,24 | 3 | 0 | 0 | 2 (git2, git24) | 2/3 = 66.7% | 3 |
| X cross-wave | git21, git40 | 2 | 0 | 0 | 1 (git21) | 1/2 = 50.0% | 2 |
| **Total B12** | all blocked seats | **12** | **0/12 = 0%** (0/10 named rows; 2 id-NIC) | **0/12 = 0%** | **3** (git2,21,24) | **3/12 = 25.0%** | **12** |

The route rate is a seat-level rate. The row-level rate is 0/10 named rows = 0% (git1 and git21 are id-NIC and censored, not counted as resolved). No row in either gauge lands its HELP-original row.

### Table 2 — censored HELP ages at the wave-7 probe and the two later probes

| Band | HELP window (B/P) | Age at 12:01:43Z (wave-7 batch end) | Age at 12:16:44Z (wave-8 probe) | Age at 13:17Z (wave-12 probe) | Rows |
|---|---|---|---|---|---|
| F fresh | 08:31:07-08:32:53Z | 12530-12636 s (3h28m50s-3h30m36s) | 13431-13537 s (3h43m51s-3h45m37s) | 17047-17153 s (4h44m07s-4h45m53s) | git13,14,16,19,27,42 |
| A aged | 08:14-08:15Z | 13603-13663 s (3h46m43s-3h47m43s) | 14504-14564 s (4h01m44s-4h02m44s) | 18120-18180 s (5h02m-5h03m) | git2,10,24 |
| X git40 | 08:44:34Z | 11829 s (3h17m09s) | 12730 s (3h32m10s) | 16346 s (4h32m26s) | git40 |
| X git21 | >= 2026-12-12 | >= 2 days | >= 2 days | >= 2 days | git21 |
| W git1 | no stamp; blocked at 11:17Z | >= 2683 s (44m43s) | >= 3584 s (59m44s) | >= 7200 s (2h) | git1 |

Median censored HELP age of the 10 named rows at 12:01:43Z = 12530-12636 s (a bound; the 5th/6th sorted values are both in the fresh cohort). Every age above is a lower bound, never a duration.

### Table 3 — per-seat wave-7 outcome (B12)

| Seat | Band | Replacement row in W15 | Outcome at wave-7 probe | Endpoint |
|---|---|---|---|---|
| git2 | A | yes, `t_261214113428799680` (filed 11:34:28Z, commit 11:58:27Z) | replacement row landed; HELP-original row still held | Route |
| git21 | X | yes, `t_261214113431eb534f` (filed 11:34:31Z, commit 11:58:39Z) | replacement row landed; HELP-original row still held | Route |
| git24 | A | yes, `t_26121411343729bf0d` (filed 11:34:37Z, commit 11:58:48Z) | replacement row landed; HELP-original row still held | Route |
| git1 | W | no | newly blocked in this series; no HELP-original id in clone | Censored |
| git10 | A | no | still blocked | Censored |
| git13 | F | no | still blocked | Censored |
| git14 | F | no | still blocked | Censored |
| git16 | F | no | still blocked | Censored |
| git19 | F | no | still blocked | Censored |
| git27 | F | no | still blocked | Censored |
| git40 | X | no | still blocked | Censored |
| git42 | F | no | still blocked | Censored |

The three route legs (filed -> commit) are 1439 s, 1448 s and 1451 s (median 1448 s = 24m08s; min 23m59s, max 24m11s). Their HELP-original rows were already 3h44m+ old at commit (git2/git24 aged; git21 >= 2 days), so the route lands a *fresh* row, not the blocked one.

### Table 4 — the blocked gauge across five dated probes (seat level; same seats, not pooled)

| Probe / window | Blocked seats | n | Seat exits since previous probe | Routes in that wave | Named-row resolutions |
|---|---|---:|---|---|---|
| 08:52:39Z (wave-5) | git2,10,13,14,16,19,21,24,27,40,42 | 11 | — | unscanned | 0 observed; git40 round-4 HELP 08:44:34Z |
| 11:17:00Z (wave-6) | + git1 | 12 | 0 of 11 | 3 (git2,21,24) | 0 |
| wave-7 (hub 12:01:09-43Z; probe in [12:01:43,12:16:44)) | same 12 | 12 | 0 | 3 (git2,21,24) | 0 |
| 12:16:44Z (wave-8) | same 12 | 12 | 0 | 3 (git1,13,14) | 0 |
| 13:17:00Z (wave-12) | + git9 | 13 | 0 | 5 (git2,10,21,24,40) | 0 |

Flow reading: the original 11 seats blocked at 08:52:39Z never leave the blocked gauge by 13:17:00Z (15861 s = 4h24m21s); two seats join (git1 by 11:17Z, git9 by 13:17Z); zero leave. The blocked stock is an entry-only stock in this window. The 12 blocked seats at the wave-7 probe are all still blocked 901 s later at 12:16:44Z, and all 12 still appear at 13:17Z (inside B13).

### Table 5 — the wave-7 batch measured (15 commits, 11:58:01-48Z; C/D)

| Seat | Row id | Kind | Filed (D) | Commit (C) | filed -> commit | Group |
|---|---|---|---|---|---|---:|---|
| git50 | `t_261214113449509e6b` | SL-GOAL | 11:34:49 | 11:58:05 | 23m16s (23.27 min) | fresh |
| git5 | `t_2612141134295e4e91` | SL-GOAL | 11:34:29 | 11:58:15 | 23m46s (23.77 min) | fresh |
| git6 | `t_261214091939141a65` | SL-GOAL | 09:19:39 | 11:58:17 | 158m38s (158.63 min) | carried |
| git2 | `t_261214113428799680` | SL-GOAL | 11:34:28 | 11:58:27 | 23m59s (23.98 min) | fresh (**route**) |
| git15 | `t_2612140843380624d6` | SL-GOAL | 08:43:38 | 11:58:29 | 194m51s (194.85 min) | carried |
| git30 | `t_26121411344549c20c` | SL-GOAL | 11:34:45 | 11:58:31 | 23m46s (23.77 min) | fresh |
| git17 | `t_26121408240197b49c` | SL-GOAL | 08:24:01 | 11:58:33 | 214m32s (214.53 min) | carried |
| git26 | `t_26121411344015f7f8` | SL-GOAL | 11:34:40 | 11:58:35 | 23m55s (23.92 min) | fresh |
| git6 | `t_261214092333d1b88a` | SL-PLAN | 09:23:33 | 11:58:37 | 155m04s (155.07 min) | carried |
| git21 | `t_261214113431eb534f` | SL-GOAL | 11:34:31 | 11:58:39 | 24m08s (24.13 min) | fresh (**route**) |
| git23 | `t_261214113434658719` | SL-GOAL | 11:34:34 | 11:58:42 | 24m08s (24.13 min) | fresh |
| git8 | `t_261214091943e44c84` | SL-GOAL | 09:19:43 | 11:58:45 | 159m02s (159.03 min) | carried |
| git24 | `t_26121411343729bf0d` | SL-GOAL | 11:34:37 | 11:58:48 | 24m11s (24.18 min) | fresh (**route**) |
| git41 | `t_2612141022289f38e1` | SL-GOAL | 10:22:28 | 11:58:04 | 95m36s (95.60 min) | carried |
| git9 | `t_26121409233367b5c8` | SL-PLAN | 09:23:33 | 11:58:01 | 154m28s (154.47 min) | carried |

Reconciliation: 8 fresh legs span 23.27-24.18 min; 7 carried legs span 95.60-214.53 min. The 8 fresh values match the independent `studies/git18-seat-claim-age-distribution-wave8-1214.md` reading of the same sweep (23.27-24.18 min); the 15-row roster here adds the two SL-PLAN rows (both carried) and git41. Commit span 47 s; hub window 34 s; commit -> hub lag [141, 222] s (12:01:09 - 11:58:48 = 141 s; 12:01:43 - 11:58:01 = 222 s), consistent with the 2-3.5 min hub lag measured for wave-8 (`studies/git18-seat-claim-age-distribution-wave8-1214.md:110`, 2026-12-14).

### Table 6 — route recurrence across the observed waves

| Wave | Probe | Blocked n | Routed seats | Route rows that recur |
|---|---|---:|---|---|
| wave-6 | 11:17:00Z | 12 | git2, git21, git24 | — |
| wave-7 | [12:01:43,12:16:44) | 12 | git2, git21, git24 | git2, git21, git24 |
| wave-8 | 12:16:44Z | 12 | git1, git13, git14 | — |
| wave-12 | 13:17:00Z | 13 | git2, git10, git21, git24, git40 | git2, git21, git24 |

Route events over the four waves = 3+3+3+5 = 14; git2/git21/git24 contribute 3+3+0+3 = 9 of 14 (64.3%). Those three seats routed in three of the four observed waves and their HELP-original rows never land. A route is a recurring refill cycle, not a recovery event.

### Deciding numbers (recomputed 2026-12-14)

- **Seat-level resolution rate at wave-7 = 0/12 = 0%.** The 12 seats in the wave-7 blocked list are still blocked at 12:16:44Z (901 s later) and all 12 still appear at 13:17Z (7200 s after wave-6). The zero is confirmed at two later probes, not just censored at one.
- **Named-row resolution rate = 0/10 = 0%.** Ten HELP-original row ids are in the clone (aged 3, fresh 6, git40 1); none has a LANDED flip. git1 and git21 are id-NIC; their rows are censored, not resolved.
- **Route rate = 3/12 = 25.0%.** git2, git21, git24 landed replacement rows in the wave-7 batch; 3/15 = 20.0% of the batch is route work, 12/15 = 80.0% is by seats not in the blocked set. Counting routes as resolutions overstates the rate by 25 percentage points.
- **The blocked gauge is entry-only in the window.** Original 11 seats blocked at 08:52:39Z -> still blocked at 13:17:00Z (15861 s = 4h24m21s); +git1 by 11:17Z; +git9 by 13:17Z; zero exits. The 12 -> 12 -> 12 -> 13 series is a stuck stock, not a draining queue.
- **Route is the fastest event and the only false one.** The three route legs are 1439-1451 s (median 1448 s = 24m08s) on fresh replacement rows, while the HELP-original rows had been blocked 3h44m+ (and git21 >= 2 days). The route cycle is minutes; the block is hours.
- **The only measured 100% resolution mechanism is a decision, not time.** DECIDED+re-pass 11/11 in 1258 s (sole detailed leg 645 s + 613 s, `studies/help-release-outcomes-1210.md`, 2026-12-11); repair to READY takes 4849 s and still may not land (47129 s standing READY, `studies/git4-help-ready-landing-1212.md`, 2026-12-12); waiting/re-posting is 0/7 at 22.9 h (`studies/git34-pool-health-help-escalation-1212.md`, 2026-12-12).

## Findings

F1. **Wave-7 resolution is 0/12 at the seat gauge and 0/10 at the named-row gauge, confirmed at two later probes.** The 12 seats blocked at the wave-7 probe are still blocked at 12:16:44Z, and the wave-12 list contains all 12. The honest reading is "0 resolved of 12 seats, 0/10 named rows, censored >= 3h28m-3h47m at wave-7 and >= 4h44m-5h03m at 13:17Z" — not a final rate, but no longer a single-instant censor.

F2. **Seat routes are real and are not resolution.** 3/12 blocked seats (git2, git21, git24) landed replacement rows in the wave-7 batch while their HELP-original rows stayed held. This is the two-gauge split at a new cohort (`studies/git27-help-landed-recovery-1214.md`, 2026-12-14: 5/5 still blocked at 09:35:45Z; `tests/test_help_blocked_release_1210.py:147`, 2026-12-11). The route legs are 24m08s-24m11s on fresh rows, while the blocked rows are hours old.

F3. **The blocked gauge is entry-only across the observed morning.** The original 11 seats blocked at 08:52:39Z are all still in the 13:17Z list (4h24m21s later); git1 joins by 11:17Z and git9 by 13:17Z; zero seats leave. Wave-7 itself is a 12 -> 12 step: no exit, no entry. A landing batch does not drain the blocked stock by proximity.

F4. **Route is recurring and concentrated, not incidental.** git2, git21 and git24 route in wave-6, wave-7 and wave-12 (9 of 14 route events = 64.3%) and never resolve their HELP-original rows. The other route events are one-off (wave-8 git1/13/14; wave-12 git10/40). A lead who counts routes will see the same three seats "escape" every wave while the blocked stock grows.

F5. **Waiting, re-posting and fixed-age reaping are not resolution.** The HELP7 cohort is 0/7 at ~22.9 h (`studies/git34-pool-health-help-escalation-1212.md`, 2026-12-12); the r4 fresh cohort is 0/6 at 95-201 s (`tests/test_git42_blocked_row_recovery_rate_1214.py`, 2026-12-14); the wave-7 blocked seats add 4h24m of zero exits. Age alone has never produced a row-level resolution here; the only 100% recovery is DECIDED+re-pass in 1258 s.

F6. **The mechanism must be chosen by ground kind, and the wave-7 grounds are NIC.** Gate-passing rows resolve by DECIDED+re-pass (1258 s); real-ground rows reach READY in 4849 s and may still not land (47129 s); FILES rows do not resolve by waiting (0/7 at 22.9 h). The wave-7 brief names seats, not per-row grounds, so no mechanism can be assigned to the 12 yet. That is the next step: classify each HELP-original row, then apply the matching escape — not another wait.

F7. **Do not read the seat list as a row list.** The brief's blocked12 is a *seat* list. It proves 0/12 seats left the blocked gauge; it does not by itself prove the 10 named HELP-original rows stayed blocked (a seat could resolve one row and take a new blocked one). The named rows are the HELP originals (brief: "HELP originals"), and none has a LANDED flip, so the row-level reading is 0/10 — but for git1 and git21 it stays censored, not zero. This is the precision the earlier "0/12 rows" phrasings can hide.

## Ranked recipe: the wave-7 handling rule (scored; winner named)

Weights: gauge/row correctness 0.30, seat utilisation 0.25, measurability 0.20, cost/safety 0.15, falsifiability 0.10. Scores 1-5.

| Rank | Rule | Row-corr | Util | Meas | Cost | Fals | Weighted |
|---|---|---|---|---|---|---|---|
| 1 (WINNER) | **Three-gauge close: print (a) seat exits, (b) HELP-original row LANDED flips (only rows with an id), (c) routes as their own line with censored HELP ages. Classify each HELP-original row by ground kind and apply the matching escape in the same wake: gate-passing -> DECIDED+re-pass (1258 s); real ground -> repair+READY (4849 s); FILES -> parser recompute / brief rewrite; route only as a refill, never as closure.** Deciding numbers: 0/12 seat exits, 0/10 named-row resolutions, 3/12 = 25.0% routes at wave-7, still 0/12 at 12:16:44Z; 11 original seats blocked 15861 s with 2 entries and 0 exits; DECIDED 11/11 in 1258 s is the only measured 100% path. | 5 | 5 | 4 | 4 | 5 | **4.65** |
| 2 | **Mechanism-first only: quote ground + kind on first HELP, then apply the matching escape (DECIDED/repair/FILES recompute); no three-gauge print.** Correct mechanism, but without the gauges a route reads as closure and the rate is overstated. Adopted as rule 1's per-row action, not instead of its print. | 5 | 4 | 3 | 4 | 4 | **4.10** |
| 3 | **Measure-only: per-row HELP -> escape clocks with censoring at every probe, bands by age; file nothing extra.** Correct clocks, leaves the seats idle and the blocked stock growing. Adopted as rule 1's instrumentation. | 3 | 3 | 5 | 3 | 5 | **3.60** |
| 4 (REJECTED) | **Count a seat route as resolution ("landed a replacement row" = resolved).** Against: reports 3/12 = 25% resolved when 0/12 seats leave the blocked list and 0/10 named rows land; 9 of 14 route events come from the same 3 seats whose rows never land. Repeats the seat-vs-row error named in `studies/git27-help-landed-recovery-1214.md` and `tests/test_git40_help_escape_latency_1214.py:171` (2026-12-14). | 1 | 5 | 4 | 2 | 2 | **2.85** |
| 5 (REJECTED) | **Wait for HELP age to elapse, re-post, or reap at a fixed age.** Against: 0/7 FILES rows at 22.9 h; 0/6 r4 at 95-201 s; 0 exits over 15861 s across five probes; 47129 s standing READY still blocked. A fixed age cap is not in the brief (exam class 11) and would reap mid-flight rows, contradicting H01 (`burst/KIT_PREAMBLE.txt:19`). | 1 | 2 | 2 | 5 | 2 | **2.15** |

Winner: rule 1. It is the only rule consistent with all four dated readings: 0/12 seat exits and 3/12 routes at wave-7 (B/C/D, 2026-12-14), 0/12 still blocked at 12:16:44Z (2026-12-14), 11 original seats with 0 exits over 15861 s (2026-12-14), and DECIDED 11/11 in 1258 s (2026-12-11). DECIDED: rule 1; rule 2's classification is the next action per HELP-original row; rule 3's clocks are its instrumentation.

Measurable check (falsifier for wave-7): for each of the 12 blocked seats record the HELP-original row id (or NIC), HELP `at` (or band), next replacement row filed/commit `at`, route y/n, and the blocked status at the next probe. Rule 1 predicts: no seat leaves the blocked gauge by waiting or re-posting; a row-level close appears only after a DECIDED note or a new-sha READY on that row; route seats keep the blocked row. Three falsifiers: (a) a blocked seat disappears from the list with no LANDED/SHA event on its HELP-original row — investigate as a phantom resolution (kit S01) or a seat-id reuse, not a rule win; (b) a named row closes after only a status flip or a re-post — the mechanism claim is wrong; (c) a fixed-age reap closes a row without a land — exam class 11, not a resolution.

## Limits / unscanned scope

- **The wave-7 probe instant is NIC.** The brief gives the landing window (12:01:09-43Z) and the probe counts, but not the probe's timestamp. This file bounds it `12:01:43Z <= t < 12:16:44Z` and computes ages at the batch end; the blocked set is identical at the bracket's end, so the rate is robust, but the exact instant is not claimed.
- **The blocked12 is a seat list, not a row list.** Row-level persistence is proven only for the 10 named HELP-original rows (and their status is inferred from the seat list plus the "HELP originals" brief line). git1 and git21 have no row id here; their rows are censored, not counted as zero. A seat that resolved one row and took a new blocked one would look identical in the seat list.
- **Per-row hub fields are unscanned.** Board `claimed_at`, per-row HELP note `at`/ground, and per-row LANDED instants are not in this clone (`burst/supervisor.py:102-106`; `.superleader/` gitignored, read 2026-12-14). Ages are bounds; the route legs are measured from row-id filed stamps and commit instants, not from board events.
- **The route rows' exact hub LANDED seconds are unscanned.** The batch window (12:01:09-43Z) and the commits (11:58:01-48Z) are known; the per-row hub flip is not. Route legs here are filed -> commit (1439-1451 s), a lower bound on filed -> hub land if the hub lag is added.
- **Small n, one morning, one fleet.** B12 n=12 (W 1, F 6, A 3, X 2); route n=3; named rows n=10. The rates are probe-instant readings of 2026-12-14, not fleet constants. The four-wave route series is four observations, not a distribution.
- **Cohorts are not pooled.** Wave-5/6/7/8/12 are the same seats at different probes, used as a persistence series; their HELP windows differ (08:14-08:15Z, 08:31-08:33Z, 08:44:34Z, >= 12-12, >= 11:17Z) and their rows are not interchangeable. Historical mechanisms (DECIDED, git4, HELP7) price escapes and are never added to the B12 denominator.
- **The wave-7 roster's 15 rows are measured, but the brief's "8 fill18" grouping is tier B.** The reconciliation with the git18 wave-8 file's 23.27-24.18 min fresh legs is a cross-check of the commit sweep, not an independent board read.
- **Filed stamps are decoded** from the row-id digits (D), consistent with commit ordering this run; the authoritative `created_at` is board-side.
- Fleet repo only; one new study file; no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py:30,73-78` (read 2026-12-14): tool sources within 60 days; method sources within 2 years; proven math any age.

| # | Source | Date | Use |
|---|---|---|---|
| S1 | This row's brief (t_261214121349b39b52): wave-7 landing 2026-12-14T12:01:09-43Z (git2,5,6x2,8,9,15,17,21,23,24,26,30,41,50; 8 fill18; proofs PASS sampled git50 `a05660b00b38`); blocked12 git1,2,10,13,14,16,19,21,24,27,40,42 HELP originals; probe claimed35/todo3/blocked12, doubles and zero-open lists; scoped landed >=1715, 15 new since 11:52:33Z | 2026-12-14 | Tier-B wave-7 probe + batch + blocked set |
| S2 | `git log` measured this run: 15 wave-7 commits 2026-12-14T11:58:01-48Z (47 s), row ids and commit shas; `a05660b` 11:58:05Z | 2026-12-14 | Tier-C batch roster, legs, hub-lag bracket |
| S3 | `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14): wave-6 0/12 at 11:17Z, 3/12 routed (git2,21,24); L13 10:46-11:15Z | 2026-12-14 | Wave-6 comparator; the "next probe" answered here |
| S4 | `studies/git14-help-escape-resolution-rate-wave8-1214.md` (2026-12-14): wave-8 0/12 at 12:16:44Z, 3/12 routed (git1,13,14); window 12:15:54-12:16:44Z | 2026-12-14 | Confirmed next probe |
| S5 | `studies/git40-help-escape-resolution-rate-wave12-1214.md` (2026-12-14): wave-12 blocked13 = blocked12 + git9 at 13:17Z; 5/13 routed | 2026-12-14 | Later probe; entry git9 |
| S6 | `studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14): wave-6 3/12 escape-by-land; 08:52:39Z blocked11; git40 round-4 HELP 08:44:34Z | 2026-12-14 | Wave-5 blocked set; seat reading |
| S7 | `studies/git27-help-landed-recovery-1214.md` (2026-12-14): 5/5 topic seats still in blocked11 at 09:35:45Z after landing 09:34:04-17Z | 2026-12-14 | Two-gauge split |
| S8 | `tests/test_git40_help_escape_latency_1214.py` (2026-12-14): endpoints land/unblock/route kept apart; route 531 s; FILES 0/7 at >=82515 s; batch proximity 151-201 s | 2026-12-14 | Endpoint terms; false escape |
| S9 | `tests/test_git42_blocked_row_recovery_rate_1214.py` (2026-12-14): recovery = own LANDED flip; r4 0/6 censored; DECIDED 11/11 in 1258 s; repair 4849 s; 47129 s standing READY | 2026-12-14 | Resolution definition; historical mechanisms |
| S10 | `tests/test_git24_help_round4_escape_1214.py` (2026-12-14): git2/10/24 ids, HELP 08:14-08:15Z, 0/3 at 08:23:11Z (491-551 s) | 2026-12-14 | Named aged rows |
| S11 | `tests/test_git16_blocked_seat_workload_1214.py` (2026-12-14): fresh cohort git13/14/16/19/27/42 HELP 08:31:07-08:32:53Z; probe->filed 33-40 s | 2026-12-14 | Named fresh rows; HELP window |
| S12 | `studies/help-release-outcomes-1210.md` (2026-12-11): git36 HELP 23:56:10Z -> DECIDED 00:06:55Z -> LANDED 00:17:08Z (1258 s = 645 + 613) | 2026-12-11 | Historical resolution mechanism |
| S13 | `studies/git34-pool-health-help-escalation-1212.md` (2026-12-12): HELP7 7 FILES rows, rounds 11-15, 0/7 at ~22.9 h (82515-82591 s) | 2026-12-12 | Waiting/re-posting does not resolve |
| S14 | `studies/git4-help-ready-landing-1212.md` (2026-12-12): git4 HELP 2026-12-11T11:23:39Z -> READY 12:44:28Z (4849 s), still blocked at 2026-12-12T01:49:57Z (47129 s) | 2026-12-12 | READY is not LANDED |
| S15 | `studies/git18-seat-claim-age-distribution-wave8-1214.md` (2026-12-14): 11:58Z sweep 13 SL-GOAL commits, 47 s span, fresh legs 23.27-24.18 min, 5 carried 154.47-214.53 min; hub lag [136,212] s | 2026-12-14 | Independent cross-check of the 15-commit sweep |
| S16 | `burst/supervisor.py:102-106` (read 2026-12-14): `notes_of` keeps `by`+note, drops event `at` | 2026-12-14 | Why hub instants are unscanned |
| S17 | `tests/test_help_blocked_release_1210.py:139,147` (2026-12-11, via carriers): seat-free ≠ row-released | 2026-12-11 | Two-gauge term |
| S18 | `tools/study_freshness_check.py:30,73-78` (2026-12-10): tool 60 d, method 2 y | 2026-12-10 | Dating rules |

Proven math (flagged, not counted): flow conservation on a stock (entries minus exits); ordinary median of a stated n; set intersection B12 ∩ seats(W15) = {git2, git21, git24}; set difference B12 \ seats(W15) (9 seats); censoring as lower bound; interval arithmetic (12530-12636 s, 13431-13537 s, 17047-17153 s; 13603-13663 s, 14504-14564 s, 18120-18180 s; 11829/12730/16346 s; 2683/3584/7200 s; 15861 s; 1439/1448/1451 s; 3/12 = 25.0%, 3/15 = 20.0%, 12/15 = 80.0%, 9/14 = 64.3%; 4849/1258 = 3.85; 47129/1258 = 37.5; 82515/1258 = 65.6).

In-threshold tally: 18 dated sources, 2026-12-10 to 2026-12-14 (all within 60 days for tool rows; method rows within 2 years).

## CHECK

`test -f studies/git21-help-escape-resolution-rate-wave7-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-help-escape-resolution-rate-wave7-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git21-help-escape-resolution-rate-wave7-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this study file added by this row (the harness `opencode.json` edit is restored, never staged).

## FILES

studies/git21-help-escape-resolution-rate-wave7-1214.md (new, this file only)
