# SL-GOAL study: git25 pulse-release-outcomes-wave9 - AGENT-PULSE claimed->todo releases -> reclaim/land outcomes on the wave-9 cohort (fill4 cycle399)

Slug: `git25-pulse-release-outcomes-wave9-1214` · Seat: git25 · Row: `t_261214124237d66eda`
(SL-GOAL fill4 cycle399, filed 2026-12-14T12:42:37Z, tier D) · Study date: 2026-12-14 ·
Subject: the wave-9 cohort - the 6 rows that emptied 6 seats when they landed at
2026-12-14T12:30:50Z-12:31:02Z (git6, git7, git19, git22, git25, git28; proofs PASS, brief) -
and the recorded refill state at this row's filing probe (claimed33 / todo18 / blocked12).

Scope boundary vs siblings (all 2026-12-14, same fill4 cycle399): git19 owns blocked-seat
recovery (`git19-blocked-seat-recovery-wave9`), git22 owns claimed->land cycle time
(`git22-claimed-to-land-cycle-time-wave9`), git28 owns seat pace (`git28-seat-wave9-pace`);
the landed wave-8 siblings (`studies/git29-seat-wave8-pace-1214.md`,
`studies/git13-blocked-seat-recovery-wave8-1214.md`,
`studies/git11-claimed-to-land-cycle-time-wave8-1214.md`,
`studies/git18-seat-claim-age-distribution-wave8-1214.md`,
`studies/git14-help-escape-resolution-rate-wave8-1214.md`) are cited as cohorts, not rebuilt.
This file owns only the pulse-release -> reclaim/land outcome accounting of the wave-9
cohort and adds the re-occupancy split (landed + seat straight back on a row) that none of
those cuts make. Prior fill4 rows (git25/git36/git32 pulse studies) are cited as cohorts.

FILES: studies/git25-pulse-release-outcomes-wave9-1214.md (new, this file only)

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file answering the fill4 cycle399 git25 allocation: after the wave-9
  landings released 6 seats (2026-12-14T12:30:50Z-12:31:02Z), what actually happened - who
  landed, did the row duplicate, did the seat come out clean (zero-open, unblocked), land
  still-blocked, or get straight back onto other work - and which clock (landing sweep,
  hub note, or refill) decides what a lead should expect? Done-when: question; method (row
  sets + time fields + bands); results table (n + medians/rates); ranked recipe with
  deciding numbers; limits/unscanned scope; >=5 dated citations; only this new file in the
  committed diff; full suite green.
- **BEST:** Reuse-after-audit, gap only. The pre-state lesson is already owned by
  `studies/git25-pulse-release-outcomes-1214.md` (2026-12-14: live holder 166 s to commit vs
  silent todo row routed at median 818.79 min) and `studies/pulse-revert-outcomes-1210.md`
  (2026-12-11/12: five claimed->todo flips, seat-matched landed 5/5). The wave-6 cohort cut
  is `studies/git25-pulse-release-outcomes-wave6-1214.md` (2026-12-14: 13/13 L-same, 0 D,
  recovered 10/13, landed-but-blocked 3/13). This file does not re-derive either; its gap is
  the wave-9 cohort: a per-row filing->landing ledger from row ids and landing commits, the
  18 s sweep, the commit->hub-note bracket re-measured against wave-8, the
  blocked-but-not-double sub-shape, and the re-occupancy class (landed and back on a row
  within the same cycle) that a zero-open-only count hides.
- **DATA:** Tier B = this row's brief (6 landings git6,7,19,22,25,28 at 12:30:50-12:31:02Z;
  filing probe claimed33/todo18/blocked12; zero-open git19,22,25,28; doubles
  git1,2,3,4,5,10,13,14,16,21,24,27,40,42; blocked12 git1,2,10,13,14,16,19,21,24,27,40,42;
  scoped landed >=1729, 6 new since 12:30:12Z; proofs PASS). Tier M = measured in this clone
  this run at HEAD `d80040de7062804d3ab036af2e20d5677ad6887e` (`git show` of the 6 landing
  commits, commit times in UTC, 1 file each, one commit per row id; `.superleader/board.db`
  holds 0 rows). Tier D = row-id decode (first 12 digits after `t_` as YYMMDDHHMMSS UTC)
  and stdlib interval arithmetic. Wave-9 AGENT-PULSE stamps and all hub `claimed_at` /
  reclaim stamps are **NIC** in this clone: a repo-wide search for a 2026-12-14 12:2x-12:3x
  pulse stamp returned 0 hits this run, the local board export is empty, and
  `burst/supervisor.py:102-106` `notes_of` drops the event `at`. That gap is stated, not
  filled.
- **PLAN:** (1) stand-down check (slug absent, 0 commits); (2) tabulate the 6 wave-9 rows:
  row id -> filing (D), landing commit (M), filing->commit, form, files, commits naming the
  row, probe outcome; (3) score outcome classes incl. the new re-occupancy split;
  (4) re-measure the commit->hub-note bracket and contrast wave-8; (5) measure the
  landing->refill chain for the 4 zero-open seats against wave-6's 33 s; (6) contrast the
  recorded pulse cohorts (C5, P2, T4); (7) ranked recipe with deciding numbers; (8) brief
  CHECK, freshness, full suite; (9) commit only this file.
- **DONE-10/10:** file exists non-empty; `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5;
  question/method/results/ranked recipe/limits present; `tools/study_freshness_check.py`
  exits 0; full `python3 -m pytest -q` green; `git status` shows only this new file added.

Stand-down: `git log --all --oneline -- studies/git25-pulse-release-outcomes-wave9-1214.md`
returned 0 lines and the path was absent before the first write (measured 2026-12-14,
this run). `tools/test_study_door.py` is absent in this checkout (`tools/` holds
`study_freshness_check.py` only, measured this run), so no door pass is claimed and the
5-part note ships inside the deliverable, as in the wave-6 precedent
(`studies/git25-pulse-release-outcomes-wave6-1214.md:53-57`, 2026-12-14).

## Question

An AGENT-PULSE `claimed`->`todo` release is the mechanism that lets the next supervisor loop
re-claim a row: the seat loop claims only `todo`/`open` (`burst/supervisor.py:38`,
`:612-613`), and a refused claim still lets the seat work the row unclaimed (`:612-621`).
In wave-9 the seats were emptied by landing, not by a pulse stamp: 6 rows landed in one
12 s hub window and the next probe found 4 of the 6 seats zero-open. So the release does
not by itself say whether the row will be reclaimed by the same seat, taken by another
agent, land, or stall.

Question: **on the wave-9 cohort, after the landings that emptied the 6 seats at
2026-12-14T12:30:50Z-12:31:02Z, what actually happened - who landed, did anything
duplicate, which seats came out clean, and which clock decided when the seat had work
again?**

One-line answer: **6/6 wave-9 rows landed under their own seat and row id, 0 duplicates and
0 other-agent landings, but only 3/6 seats came out clean: git19 landed a carrier and is
still in blocked12 (1/6, blocked before and after), and git6/git7 left the zero-open list
by taking other work while the engine refilled the 4 zero-open seats in fill4 cycle399,
git25's refill row filed 695 s (11.6 min) after the landing window closed - so a lead
should score a release on the landing commit plus next-probe clearance, budget the refill
at ~12 min, and never on the pulse stamp.**

## Method

Row sets, time fields and bands (all dates/times UTC, 2026-12-14 unless stated; tiers as in
the STUDY note):

- **Set W - wave-9 landing cohort (n=6; B seats + M commits + D row ids).** The brief names
  the 6 seats: git6, git7, git19, git22, git25, git28, landed in the window
  12:30:50-12:31:02Z (B). This run matched each seat to the single landing commit that
  names its row id (M): git6 `9dc98a1`, git7 `a2210d8`, git19 `fced390`, git22 `b9a59e6`,
  git25 `8152fe0`, git28 `e5d4fb5`. Fields per row: `t(filed)` from the row id (D);
  `t(commit)` = commit time (M); `filing->commit` = t(commit)-t(filed) (D); form = study
  file vs carrier test/code in the landed diff (M); files changed (M); number of commits in
  all refs naming that row id (M); probe outcome from this row's filing probe (B:
  claimed33/todo18/blocked12; zero-open git19,22,25,28).
- **Set R - zero-open refill chain (n=4 seats; B zero-open + D + M).** Seats
  git19/git22/git25/git28 were zero-open at the filing probe (B). Their fill4 cycle399
  refill rows followed the landing window; git25's refill row is this row
  `t_261214124237d66eda`, filed 12:42:37Z (D), so `landing-window-end -> refill-filed` is
  measured for git25 (695 s) and NIC for the other three seats.
- **Set C - recorded pulse cohorts, context only, never pooled.** C5 = the 2026-12-11
  claimed->todo batch, 5 flips in 6 s, seat-matched landed 5/5, median flip->land 5624 s,
  87.9% of it burst-off wait (`studies/pulse-revert-outcomes-1210.md`, 2026-12-11/12). T4 =
  a 2026-12-13T12:04:16Z pulse on a silent `todo` row, routed claims at median 818.79 min,
  0/4 git-seat claims (`studies/git32-pulse-claim-lag-1214.md`, 2026-12-14). P2 = the
  2026-12-14T09:11 pair: git36 L-same, pulse->SEEN 321 s and pulse->LANDED 1332 s; git20
  censored (`studies/git36-pulse-to-landed-lag-1214.md`, 2026-12-14).
- **Outcome classes (defined before counting; wave-6 classes plus one new):**
  - **L-same:** a landing commit names the row id under the row's own seat.
  - **L-other:** the row lands under another agent/seat.
  - **D (duplicate):** more than one commit names the same row id.
  - **U (open):** no landing commit and the seat is not zero-open at the probe.
  - **B (landed-but-blocked):** an L-same landing exists **and** the seat is in the probe's
    blocked list - a landing that did not recover the seat.
  - **R-hold (new, landed-and-reoccupied):** an L-same landing exists, the seat is **not**
    zero-open at the probe and **not** blocked - the seat took other work inside the same
    cycle (claiming a todo row, todo18 at the probe, or a faster engine refill; the path is
    unscanned).
  - **Recovered:** L-same **and** zero-open at the probe **and** not blocked.
- **Bands:** a landing burst is a maximal run of commits whose consecutive gaps are < 60 s;
  the commit->hub-note bracket is the probe window (B) minus the commit stamps (M);
  filing cohorts are cut at the row-id hour. Medians are ordinary medians of the stated n;
  rates are counts with a denominator, never fleet rates.
- **Unscanned scope:** wave-9 AGENT-PULSE and hub `claimed_at`/reclaim stamps; the probe
  second for the filing probe; the hub LANDED note instant per row (the commit time is the
  landing proxy); the R-hold path (claim vs refill); git19/git22/git28's refill row ids;
  live session reads. No board export exists in this clone (`.superleader/board.db` holds
  0 rows, measured this run).

Mechanism anchors (read 2026-12-14): `CLAIM_STATUS = ('todo','open')`
(`burst/supervisor.py:38`) is why a `claimed`->`todo` flip is exactly a re-claim
opportunity; `AGENT_S = 60*60` (`:34`) bounds one turn; `notes_of` keeps `by` and `note` but
drops the event `at` (`:102-106`), which is why hub clocks are NIC; a refused claim (403)
still works the row unclaimed (`:612-621`), so a landing proves work continued, not which
claim path carried it (`studies/claim-lease-lifecycle-1210.md`, 2026-12-11).

## Results

### Set W - the 6 wave-9 rows, filing to landing (D/M), probe outcome (B)

| Seat | Row id | Filed (D) | Landing commit (M) | Filing->commit (s) | Form | Files | Commits naming row | Probe outcome |
|---|---|---|---|---:|---|---:|---:|---|
| git6 | t_2612141207556e773d | 12:07:55Z | 9dc98a1 12:28:26Z | 1231 | carrier | 1 | 1 | **R-hold** (not zero-open, not blocked) |
| git7 | t_2612140919417f90a2 | 09:19:41Z | a2210d8 12:28:20Z | 11319 | carrier | 1 | 1 | **R-hold** (not zero-open, not blocked) |
| git19 | t_2612141007356dca42 | 10:07:35Z | fced390 12:28:08Z | 8433 | carrier | 1 | 1 | **B** (zero-open + blocked12) |
| git22 | t_261214113433dc7df1 | 11:34:33Z | b9a59e6 12:28:10Z | 3217 | study | 1 | 1 | recovered (zero-open) |
| git25 | t_2612141134388f450a | 11:34:38Z | 8152fe0 12:28:17Z | 3219 | study | 1 | 1 | recovered (zero-open) |
| git28 | t_261214113442de2a4b | 11:34:42Z | e5d4fb5 12:28:14Z | 3212 | study | 1 | 1 | recovered (zero-open) |

Aggregates (n=6, D/M): filing->commit **median 3218 s (53.63 min), range 1231-11319 s
(9.2x)**. The cohort splits by filing hour into two groups that land in the *same* sweep:
09:19-12:07 filed (n=3) median 8433 s (140.55 min); 11:34 filed (n=3) median 3217 s
(53.62 min). All six land inside one sweep, so filing age does not order landings here
either (wave-6 found the same: earliest-filed landed last).

### The sweep clock and the hub-note bracket (M + B)

| Measure | Wave-9 (this run) | Wave-8 (cited) |
|---|---|---|
| Commits in the cohort burst | 6 in **18 s** (12:28:08-12:28:26Z; gaps 2,4,3,3,6 s) | 8 in **26 s** (12:13:12Z-12:13:38Z) |
| Hub landing window (B) | 12:30:50Z-12:31:02Z | 12:15:54Z-12:16:44Z |
| Commit -> window bracket | **144-174 s** | 136-212 s |
| Filing ages landing in that burst | 1231-11319 s (9.2x) | 20.57-200.37 min |

The hub note trails the commit by ~2.5 min in both waves, and both waves land a 9x spread
of filing ages inside one sub-30 s sweep: the landing instant is gated by the sweep, not by
the row's age (same rule wave-8 named its winner with, `studies/git29-seat-wave8-pace-1214.md`,
2026-12-14).

### Outcome classes (n=6; brief B + M)

| Class | Definition | n | Rate |
|---|---|---:|---:|
| L-same | same-seat landing commit names the row id | 6 | 6/6 = 100% |
| D | more than one commit names the row id | 0 | 0/6 |
| L-other | another agent/seat lands the row | 0 | 0/6 |
| U | no landing and not zero-open at probe | 0 | 0/6 |
| B | landed, but seat in blocked12 at the probe | 1 | 1/6 = 16.7% (git19) |
| R-hold | landed, seat back on a row, not blocked | 2 | 2/6 = 33.3% (git6, git7) |
| Recovered | landed and zero-open and not blocked | 3 | 3/6 = 50.0% (git22, git25, git28) |

Three details a landing-only count hides:

1. **git19 is blocked-but-not-double.** It is in blocked12 at the filing probe and was in
   blocked11 at the 10:33:02Z probe (`studies/git25-pulse-release-outcomes-1214.md:36-41`,
   2026-12-14), so the block survived its landing - landing a carrier does not clear a HELP
   original, the same reading git27 made at 09:34-09:35Z (3 fresh seats landed 09:34:04Z-
   09:34:17Z while 5/5 topic seats stayed in blocked11 at the 09:35:45Z probe,
   `studies/git27-help-landed-recovery-1214.md:61-64`, 2026-12-14). Unlike wave-6's three B
   rows (git2/git21/git24, all in the current doubles list), git19 is **not** in the
   doubles list at the probe: 11 of the 12 blocked seats are doubles, git19 is the twelfth
   and its fill4 cycle399 refill row is in flight, so a second landing on that row id is
   censored, not absent.
2. **The doubles list is a disjoint population.** The 14 doubles seats (git1,2,3,4,5,10,
   13,14,16,21,24,27,40,42) share **0 seats** with the 6-seat wave-9 cohort: no wave-9
   landing produced a duplicate in this window, and no cohort seat is a double at the probe.
3. **R-hold is a third outcome, not a recovery.** git6/git7 landed, are not blocked, and
   are not zero-open: they took other work inside the same cycle. The 18-row todo pool at
   the probe means a seat leaving zero-open can self-serve without an engine fill; which
   path each took (claim vs refill) is unscanned. Counting all 6 landings as "6 seats
   freed" overstates clean recovery 2x (6 vs 3).

### Set R - landing -> refill chain (n=4 seats; B zero-open + D + M)

| Seat | State at filing probe (B) | Refill row | Refill filed (D) | Window-end -> filed |
|---|---|---|---|---:|
| git19 | zero-open + blocked12 | fill4 cycle399 row (id NIC) | NIC | NIC |
| git22 | zero-open | fill4 cycle399 row (id NIC) | NIC | NIC |
| git25 | zero-open | `t_261214124237d66eda` (this row) | 12:42:37Z | **695 s** (11.58 min) |
| git28 | zero-open | fill4 cycle399 row (id NIC) | NIC | NIC |

All four zero-open seats were refilled by one engine fill (fill4 cycle399, brief
allocation); only git25's refill row id is measurable in this clone because it is this row.
Measured bracket: the landing window closed 12:31:02Z and git25's refill row was filed
12:42:37Z - **707 s after the window opened, 695 s after it closed**. Wave-6's Set R was
faster (probe 10:33:02Z -> filing 10:33:32-38Z, median 33 s, n=4), but the anchors differ:
the wave-9 brief relays no probe second, so the wave-9 probe->refill leg is NIC and only
the landing->refill bracket is measured. What is comparable is the fill's shape: one engine
fill refilled all four zero-open seats at once, and the two seats that did not stay
zero-open (git6/git7) left it by their own action.

### Contrast with the recorded pulse cohorts (context, not pooled)

| Cohort | Pre-state | n | Outcome | Deciding lag |
|---|---|---|---|---|
| C5 (2026-12-11 claimed->todo batch) | claimed, released | 5 | seat-matched landed 5/5 | flip->land median 5624 s; 87.9% burst-off |
| P2 git36 (2026-12-14T09:11:52Z) | claimed, live holder | 1 | L-same | pulse->SEEN 321 s; ->LANDED 1332 s |
| P2 git20 (2026-12-14T09:11:45Z) | claimed, row id NIC | 1 | censored | >4601 s to HEAD |
| T4 (2026-12-13T12:04:16Z) | todo, silent | 4 | routed claims (0/4 git) | pulse->claim median 818.79 min |
| Wave-6 (2026-12-14) | zero-open/blocked seats refilled | 13 | L-same 13/13; recovered 10/13; B 3/13 | filing->land median 6664 s; all in 1786 s |
| Wave-9 (2026-12-14) | seats emptied by landing | 6 | L-same 6/6; D 0/6; recovered 3/6; B 1/6; R-hold 2/6 | filing->commit median 3218 s; sweep 18 s; refill 695 s |

Wave-9 is the same-seat shape of C5 and wave-6 (6/6 and 13/13 vs 5/5) at the tightest
landing sweep yet (18 s), and it adds the class wave-6 could not see: a landed seat that
takes other work inside the same cycle (R-hold 2/6), plus the blocked-but-not-double
sub-shape (git19). T4 remains the opposite pre-state (silent todo -> routed, 818.79 min),
so no single pulse clock fits both.

## Deciding numbers

1. **Same-seat landing is total and duplication is zero.** 6/6 rows landed under their own
   seat and row id; 0/6 have a second commit naming the row; every landing changed exactly
   1 file (M). A release did not split a row across holders in this cohort.
2. **A landing is not a recovery - now at two levels.** 3/6 (50.0%) seats came out clean;
   git19 landed and stayed blocked (blocked before and after, and not a double), and
   git6/git7 came out occupied, not empty. Counting the 6-row landing window as "6 seats
   recovered" overstates recovery 2x (6 vs 3); wave-6's same check read 13 landings vs 10
   recoveries (30% overcount) and git27 read a 09:34Z landing batch against 5/5 still-
   blocked seats.
3. **The sweep owns the landing instant; the hub note trails it ~2.5 min.** 6 commits in
   18 s against filing ages of 1231-11319 s (9.2x); the hub window sits 144-174 s after the
   commits (wave-8: 136-212 s). A row queued behind a sweep waits for the sweep, not for its
   age - and a note-side window read is always ~2.5 min behind the git evidence.
4. **The refill is the ~12-minute leg, and a todo pool lets a seat self-serve.**
   Landing window 12:30:50-12:31:02Z -> git25's refill row filed 12:42:37Z = 695 s after
   the window closed (n=1 measured; probe second NIC), against wave-6's 33 s probe->refill
   on a different anchor. Meanwhile 18 rows sat in todo at the probe, and 2/6 seats took
   other work without an engine fill.
5. **The pulse stamp is again the least informative field.** No wave-9 pulse stamp exists
   in this clone (0 hits for a 12:2x-12:3x stamp this run; board.db holds 0 rows;
   `notes_of` drops `at`). The two-field record (landed commit + probe clearance) classifies
   all 6 rows; the pulse alone would classify none.

## Ranked recipe: reading a claimed->todo release outcome (first = do first; winner named)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable
next wave; **D** = decidable from records today; **C** = cost (5 = smallest);
**N** = not an unchanged repeat (S02). Totals /25; ties break on G.

| Rank | Rule | G | M | D | C | N | Total |
|---|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Score every release on two fields - (a) landed = a same-seat commit naming the row id; (b) cleared = zero-open AND absent from the blocked list at the next probe - and report three outcomes separately: recovered, B (landed-but-blocked), R-hold (landed-and-reoccupied). Never call a landing a recovery.** Deciding numbers: wave-9 L-same 6/6, D 0/6, but recovered 3/6; B 1/6 (git19, blocked at 10:33:02Z and at filing, survived its landing, not a double); R-hold 2/6 (git6/git7 back on rows with todo18 waiting). Wave-6 reads the same way (10/13 recovered, 3/13 B) and git27's 09:34Z batch read 5/5 still blocked, so the check spans cohorts. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Budget a zero-open seat's refill at ~12 min from the landing window, in the engine's fill cycle - and let the seat self-serve from the todo pool instead of waiting.** Deciding numbers: wave-9 landing window 12:30:50-12:31:02Z -> refill filed 12:42:37Z = 695 s after the close (n=1 measured, probe second NIC; wave-6's 33 s used a different anchor); all 4 zero-open seats were refilled by one fill (fill4 cycle399); todo18 waited at the probe and 2/6 seats took other work inside the cycle. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Read the landing instant from the sweep and the hub note ~2.5 min after the commit; never read filing->commit as seat speed.** Deciding numbers: 6 commits in 18 s vs filing ages 1231-11319 s (9.2x); commit->hub-window bracket 144-174 s (wave-9) and 136-212 s (wave-8, `git29-seat-wave8-pace-1214.md`); a note-side window read is ~2.5 min stale against git. | 4 | 5 | 5 | 4 | 4 | **22** |
| 4 | **Log per row: pulse_at, pre-flip status, holder-live verdict, reclaim_at, commit_at, refill_at, and next-probe state; join on row id.** Deciding numbers: wave-9 pulse/reclaim stamps are NIC again (0 hits; board.db 0 rows; `notes_of` drops `at`), so the R-hold path (claim vs refill) and 3 of 4 refill row ids are unobservable; without the log the next wave inherits the same censoring and the probe second stays unrelayed. | 5 | 5 | 3 | 4 | 4 | **21** |
| 5 (REJECTED) | **Count the landing window as seats freed, or auto-reassign on the pulse stamp.** Deciding numbers against: 6 landed, 3 clean (2x overcount); git19 landed and stayed blocked; a live holder's commit can arrive in 166 s while a silent todo row routes at 818.79 min (T4), so one pulse clock mixes opposite pre-states, and auto-reassign risks two holders on one row (flip/re-claim is mechanical, `burst/supervisor.py:38,612-613`). | 1 | 2 | 3 | 5 | 1 | **12** |

**Winner: rule 1.** It is the only rule that separates "landed" from "recovered" before the
next wave spends anything, and wave-9 makes the gap concrete at a new precision: three
outcomes, not two (recovered 3, B 1, R-hold 2). Rule 2 makes the ~12-minute refill leg and
the self-serve path explicit; rule 3 stops the lead from reading a ~2.5-min-stale note
window as the landing instant or blaming a seat for a sweep wait; rule 4 makes the next
measurement a count instead of a harvest. Falsifiable check for the winner: on the next
wave, if seats that land a same-seat commit are zero-open-clean at the next probe far more
often than wave-9's 3/6 (wave-6 read 10/13), the three-way split can be collapsed; if B
(landed-but-blocked) repeats, rule 1 is confirmed and the overcount is structural.

## Limits and unscanned scope

- **L1. Wave-9 pulse stamps are NIC.** No 2026-12-14 pulse timestamp in the 12:2x-12:3x
  window exists in this clone (search run this round, 0 hits); the local board export holds
  0 rows; the brief supplies the landing window and the filing probe lists only. This study
  measures the outcome side and uses the probe's zero-open list as the recorded release-side
  state; it does not claim a pulse time for any of the 6 rows.
- **L2. The refill leg is one measurement on a mixed anchor.** git25's refill row id and
  filing are measured (D); the probe second is NIC, so the 695 s is a landing-window->filing
  bracket, not wave-6's probe->filing 33 s. The two numbers are quoted side by side, never
  differenced.
- **L3. Row-id decode is a tier-D assumption.** Filing times come from the first 12 digits
  after `t_`. It reproduces published filings (git25 row `t_2612141134388f450a` ->
  11:34:38Z against the 11:34Z fill batch; this row `t_261214124237d66eda` -> 12:42:37Z).
  A mis-decoded id would move a delta, never the landing/outcome counts.
- **L4. Landing proxy.** Commit time (M) is the landing instant; the hub LANDED note time
  is NIC. The brief's window (12:30:50-12:31:02Z) and the measured commits
  (12:28:08-12:28:26Z) differ by 144-174 s, matching wave-8's 136-212 s bracket; window
  statements are approximate, commit deltas exact.
- **L5. Probe lists are tier B at this row's filing (12:42:37Z, D).** A seat that cleared
  before that instant would be misread, and a live board read is unavailable here. The
  claimed33/todo18/blocked12 counts are quoted as relayed, not re-measured.
- **L6. n=6, one cohort, landed-only.** 6 is a count of landings, not a fleet rate; there
  is no control group. The R-hold path (claiming a todo row vs a faster engine refill) is
  unobserved, so R-hold is an outcome class, not a mechanism claim.
- **L7. Form is confounded with filing cohort.** The 3 study-form rows are all from the
  11:34Z filing batch and the 3 carrier-form rows from 09:19-12:07Z filings, so no causal
  claim is made about form and speed.
- **L8. Sibling scopes.** git19-blocked-seat-recovery-wave9 owns HELP escape;
  git22-claimed-to-land-cycle-time-wave9 owns claimed->land cycle time;
  git28-seat-wave9-pace owns seat pace. This file cites them as boundaries and does not
  repeat their tables; `studies/git13-blocked-seat-recovery-wave8-1214.md` (2026-12-14)
  landed with its results table still `[TBD]`, so only its winner rule is cited, none of
  its numbers.
- Fleet repo only; one study file; no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days, method within 2
years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (t_261214124237d66eda, SL-GOAL fill4 cycle399): 6 landings git6,7,19,22,25,28 at 12:30:50-12:31:02Z, proofs PASS; filing probe claimed33/todo18/blocked12; zero-open git19,22,25,28; doubles git1,2,3,4,5,10,13,14,16,21,24,27,40,42; blocked12 git1,2,10,13,14,16,19,21,24,27,40,42; scoped landed >=1729 (6 new since 12:30:12Z) | 2026-12-14 | data (0 d) | Set W row set, probe outcome classes, refill allocation |
| S2 | Measured this run: `git show` of 9dc98a1, a2210d8, fced390, b9a59e6, 8152fe0, e5d4fb5 (commit times 12:28:08-12:28:26Z, 1 file each) + `git log --all --grep` per row id (1 commit each); `.superleader/board.db` 0 rows; repo-wide pulse-stamp search 0 hits; HEAD `d80040de7062804d3ab036af2e20d5677ad6887e` | 2026-12-14 | tool (0 d) | Landing instants, form, files, duplicate count, NIC bounds |
| S3 | `studies/git29-seat-wave8-pace-1214.md`: wave-8 commits 12:13:12Z-12:13:38Z vs hub window 12:15:54Z-12:16:44Z; filed->commit median 125.99 min; winner "read the sweep, never eight seat paces" | 2026-12-14 | tool (0 d) | Sweep clock, commit->note bracket cross-check |
| S4 | `studies/git27-help-landed-recovery-1214.md:61-64`: 3 fresh seats landed 09:34:04Z-09:34:17Z while 5/5 topic seats stayed in blocked11 at the 09:35:45Z probe | 2026-12-14 | tool (0 d) | Landing-is-not-unblock precedent |
| S5 | `studies/git25-pulse-release-outcomes-wave6-1214.md`: wave-6 L-same 13/13, D 0/13, recovered 10/13, B 3/13; inter-burst median 833.5 s; refill 30-36 s (median 33 s, n=4) | 2026-12-14 | tool (0 d) | Wave-6 contrast, class definitions |
| S6 | `studies/git25-pulse-release-outcomes-1214.md:36-41`: 10:33:02Z probe claimed20/todo32/blocked11 incl. git19; C5 and T4 numbers | 2026-12-14 | tool (0 d) | git19 blocked-before evidence, context cohorts |
| S7 | `studies/pulse-revert-outcomes-1210.md`: five claimed->todo flips 2026-12-11T00:40:33Z-00:40:39Z, seat-matched landed 5/5, median flip->land 5624 s, 87.9% burst-off; scan 2026-12-12 | 2026-12-11 / 12 | tool (3 d) | C5 cohort |
| S8 | `studies/git32-pulse-claim-lag-1214.md`: 2026-12-13T12:04:16Z pulse on a silent todo row, routed claims median 818.79 min, 0/4 git-seat claims | 2026-12-14 | tool (0 d) | T4 cohort, pre-state contrast |
| S9 | `studies/git36-pulse-to-landed-lag-1214.md`: git36 pulse 09:11:52Z -> SEEN 321 s -> LANDED 1332 s; git20 censored | 2026-12-14 | tool (0 d) | P2 cohort |
| S10 | `studies/git13-blocked-seat-recovery-wave8-1214.md`: winner rule (treat HELP-blocked as seat-free; count an escape only when the replacement row lands); results table still `[TBD]` at filing | 2026-12-14 | tool (0 d) | Escape-endpoint definition, sibling boundary |
| S11 | `studies/claim-lease-lifecycle-1210.md`: claimed->todo flip/re-claim pair is the pulse mechanically; 2026-12-10 48-row flip wave; no claim TTL | 2026-12-11 | method (3 d) | Mechanism anchor |
| S12 | `burst/supervisor.py:34` (AGENT_S 3600 s), `:38` (CLAIM_STATUS todo/open), `:102-106` (notes_of drops `at`), `:612-621` (works unclaimed on 403) | 2026-12-09 / 14 | tool (5 d) | Mechanism, NIC boundary |

In-threshold tally: 12 dated sources, 2026-12-09 to 2026-12-14 (all within 60 days for tool
sources and 2 years for the method source). Proven math (flagged, not counted): ordinary
medians/ratios of stated n, stdlib `datetime` interval arithmetic, row-id decoding - all
recomputed this run.

## CHECK

`test -f studies/git25-pulse-release-outcomes-wave9-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git25-pulse-release-outcomes-wave9-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git25-pulse-release-outcomes-wave9-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file added (the pre-existing
harness `opencode.json` edit is left unstaged and uncommitted, as in the wave-6 precedent).

## FILES

- studies/git25-pulse-release-outcomes-wave9-1214.md (new, this file only)