# SL-GOAL study: git20 pulse-release-outcomes-wave23 - AGENT-PULSE claimed->todo releases -> reclaim/land outcomes on the wave-23 cohort (fill3 cycle422)

Slug: `git20-pulse-release-outcomes-wave23-1214` · Seat: git20 · Row: `t_26121416354964cd14`
(SL-GOAL fill3 cycle422, filed 2026-12-14T16:35:49Z by row-id decode, tier D) · Study date: 2026-12-14 ·
Subject: the wave-23 cohort - the 3 rows that emptied 3 seats when they landed at
2026-12-14T16:30:22Z-16:30:27Z (git15, git19, git20; proofs PASS, brief) - and the recorded
refill state at this row's filing probe (claimed4 / todo44 / blocked13; zero-open git15,19,20).

Scope boundary vs siblings (all 2026-12-14, same fill3 cycle422): git15 owns claim age
(`git15-seat-claim-age-distribution-wave23`), git19 owns blocked-seat recovery
(`git19-blocked-seat-recovery-wave23`). The landed siblings of this cohort are cited as
cohorts, not rebuilt: `studies/git15-seat-claim-age-distribution-wave7-1214.md` (commit
ea1dd49, 16:28:13Z) and `studies/git19-blocked-seat-recovery-wave9-1214.md` (commit 05bdeab,
16:28:12Z) both landed inside this study's own cohort sweep. Prior pulse-release studies
(`studies/git25-pulse-release-outcomes-1214.md`, `-wave6-`, `studies/git20-pulse-release-outcomes-wave7-1214.md`,
`studies/git25-pulse-release-outcomes-wave9-1214.md`) are cited as cohorts. This file owns
only the wave-23 release -> refill(reclaim) -> land-outcome accounting of the 3-seat cohort.

FILES: studies/git20-pulse-release-outcomes-wave23-1214.md (new, this file only)

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file answering the fill3 cycle422 git20 allocation: after the wave-23
  landings released 3 seats (2026-12-14T16:30:22Z-16:30:27Z), what actually happened - who
  landed, did the row duplicate, did the seat come out clean (zero-open, unblocked), land
  still-blocked, or get straight back onto other work - how fast did the engine refill the
  emptied seats, and which clock (sweep, hub note, or refill) decides what a lead should
  expect? Done-when: question; method (row sets + time fields + bands); results table (n +
  medians/rates); ranked recipe with deciding numbers; limits/unscanned scope; >=5 dated
  citations; only this new file in the committed diff; full suite green.
- **BEST:** Reuse-after-audit, gap only. The pre-state lesson is already owned by
  `studies/git25-pulse-release-outcomes-1214.md` (2026-12-14: live holder 166 s to commit vs
  silent todo row routed at median 818.79 min) and `studies/pulse-revert-outcomes-1210.md`
  (2026-12-11/12: five claimed->todo flips, seat-matched landed 5/5). The wave-9 cohort cut
  is `studies/git25-pulse-release-outcomes-wave9-1214.md` (2026-12-14: 6/6 L-same, 0 D,
  recovered 3/6, B 1/6, R-hold 2/6). This file does not re-derive either; its gaps are the
  wave-23 cohort, the first fully measured refill leg (n=3 row ids in the clone, not n=1),
  the second consecutive blocked-but-not-double landing of the same seat (git19), and the
  commit->hub-note bracket re-measured a third time.
- **DATA:** Tier B = this row's brief (3 landings git15,19,20 at 16:30:22-27Z; filing probe
  claimed4/todo44/blocked13; zero-open git15,19,20; doubles
  git1,2,9,10,13,14,16,21,24,27,40,42; blocked13 = those 12 + git19; scoped landed >=1774,
  3 new since 16:26:01Z; proofs PASS). Tier M = measured in this clone this run at HEAD
  `bc4c772` (committer 2026-12-14T17:08:42Z): `git show`/`git log` of the 3 landing commits
  (05bdeab, ea1dd49, 47b2308), commit times in UTC, 1 file each, exactly one commit per row
  id, all three ancestors of HEAD and of `origin/main`; the sweep landscape 14:49-17:08Z;
  `.superleader/` does not exist in this clone (the directory is absent, not merely empty);
  a repo-wide search for a 2026-12-14 16:2x-16:3x pulse stamp returned 0 hits, and the latest
  AGENT-PULSE stamp recorded anywhere in `studies/` is the 2026-12-14T09:11:45-52Z pair.
  Tier D = row-id decode (first 12 digits after `t_` as YYMMDDHHMMSS UTC) and stdlib interval
  arithmetic. Wave-23 AGENT-PULSE stamps and hub `claimed_at`/reclaim stamps are **NIC** in
  this clone (`burst/supervisor.py:102-106` `notes_of` drops the event `at`). That gap is
  stated, not filled.
- **PLAN:** (1) stand-down check (slug absent, 0 commits); (2) tabulate the 3 wave-23 rows:
  row id -> filing (D), landing commit (M), filing->commit, form, files, commits naming the
  row, probe outcome; (3) score outcome classes incl. the R-hold censoring; (4) measure the
  refill chain for all 3 zero-open seats against wave-9's n=1 and wave-6's probe anchor;
  (5) re-measure the commit->hub-note bracket against waves 8/9; (6) contrast the recorded
  pulse cohorts (C5, P2, T4); (7) ranked recipe with deciding numbers; (8) brief CHECK,
  freshness, full suite; (9) commit only this file.
- **DONE-10/10:** file exists non-empty; `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5;
  question/method/results/ranked recipe/limits present; `tools/study_freshness_check.py`
  exits 0; full `python3 -m pytest -q` green; `git status` shows only this new file added.

Stand-down: `git log --all --oneline -- studies/git20-pulse-release-outcomes-wave23-1214.md`
returned 0 lines and the path was absent before the first write (measured 2026-12-14,
this run). `tools/test_study_door.py` is absent in this checkout (`tools/` holds
`study_freshness_check.py` only, measured this run), so no door pass is claimed and the
5-part note ships inside the deliverable, as in the wave-6/wave-7/wave-9 precedents.

## Question

An AGENT-PULSE `claimed`->`todo` release is the mechanism that lets the next supervisor loop
re-claim a row: the seat loop claims only `todo`/`open` (`burst/supervisor.py:38`, `:612-613`),
and a refused claim still lets the seat work the row unclaimed (`:612-621`). In wave-23 the
seats were emptied by landing, not by a readable pulse stamp: 3 rows landed in one 5 s hub
window and the next probe found all 3 seats zero-open, one of them still blocked. So the
release does not by itself say whether the row will be reclaimed by the same seat, taken by
another agent, land, or stall.

Question: **on the wave-23 cohort, after the landings that emptied the 3 seats at
2026-12-14T16:30:22Z-16:30:27Z, what actually happened - who landed, did anything duplicate,
which seats came out clean, how fast was the refill that gave them work again, and which
clock decided when the seat had work again?**

One-line answer: **3/3 wave-23 rows landed under their own seat and row id, 0 duplicates and
0 other-agent landings, but only 2/3 seats came out clean: git19 landed its second row of
the day and stayed in blocked13 (blocked at all three probes of the day, never a double), so
a lead should score a release on the landing commit plus next-probe clearance, budget the
refill at ~5.4 min (median 321 s, n=3, one engine fill), and never on the pulse stamp - none
exists in this clone after 09:11Z.**

## Method

Row sets, time fields and bands (all dates/times UTC, 2026-12-14 unless stated; tiers as in
the STUDY note):

- **Set W - wave-23 landing cohort (n=3; B seats + M commits + D row ids).** The brief names
  the 3 seats: git15, git19, git20, landed in the window 16:30:22-16:30:27Z (B). This run
  matched each seat to the single landing commit that names its row id (M): git19 `05bdeab`
  16:28:12Z, git15 `ea1dd49` 16:28:13Z, git20 `47b2308` 16:28:15Z. Fields per row:
  `t(filed)` from the row id (D); `t(commit)` = commit time (M); `filing->commit` =
  t(commit)-t(filed) (D); form = study file in the landed diff (M); files changed (M);
  number of commits in all refs naming that row id (M); probe outcome from this row's filing
  probe (B: claimed4/todo44/blocked13; zero-open git15,19,20).
- **Set R - zero-open refill chain (n=3 seats; B zero-open + D + M).** All three seats were
  zero-open at the filing probe (B). Their fill3 cycle422 refill rows are measurable in this
  clone: `t_26121416354964cd14` filed 16:35:49Z is git20's (this row, certain); the other two
  refill row ids, `t_2612141635468ee333` (16:35:46Z) and `t_261214163548ea22b9` (16:35:48Z),
  exist on refs `burst/t_2612141635468ee333` and `burst/t_261214163548ea22b9` but are not
  attributable to git15 vs git19 from this clone (NIC; the fill-level bracket is measured
  for all three). `landing-window-end -> refill-filed` is measured for the fill.
- **Set C - recorded pulse cohorts, context only, never pooled.** C5 = the 2026-12-11
  claimed->todo batch, 5 flips in 6 s, seat-matched landed 5/5, median flip->land 5624 s
  (`studies/pulse-revert-outcomes-1210.md`, 2026-12-11/12). P2 = the 2026-12-14T09:11:45-52Z
  pair: git36 L-same, pulse->SEEN 321 s and pulse->LANDED 1332 s; git20 leg censored at
  >4601 s to HEAD with the row id NIC (`studies/git36-pulse-to-landed-lag-1214.md`,
  2026-12-14) - a different git20 row from this cohort's, and still unscanned. T4 = a
  2026-12-13T12:04:16Z pulse on a silent `todo` row, routed claims at median 818.79 min, 0/4
  git-seat claims (`studies/git32-pulse-claim-lag-1214.md`, 2026-12-14).
- **Outcome classes (defined before counting; wave-9 classes):**
  - **L-same:** a landing commit names the row id under the row's own seat.
  - **L-other:** the row lands under another agent/seat.
  - **D (duplicate):** more than one commit names the same row id.
  - **U (open):** no landing commit and the seat is not zero-open at the probe.
  - **B (landed-but-blocked):** an L-same landing exists **and** the seat is in the probe's
    blocked list - a landing that did not recover the seat.
  - **R-hold (landed-and-reoccupied):** an L-same landing exists, the seat is **not**
    zero-open at the probe and **not** blocked - the seat took other work inside the same
    cycle.
  - **Recovered:** L-same **and** zero-open at the probe **and** not blocked.
- **Bands:** a landing burst is a maximal run of commits whose consecutive gaps are < 60 s;
  the commit->hub-note bracket is the full pairing range of (hub window, commit span), the
  convention waves 8/9 used; filing cohorts are cut at the row-id hour. Medians are ordinary
  medians of the stated n; rates are counts with a denominator, never fleet rates.
- **Unscanned scope:** wave-23 AGENT-PULSE and hub `claimed_at`/reclaim stamps; the probe
  second for the filing probe; the hub LANDED note instant per row (the commit time is the
  landing proxy); the R-hold path (claim vs refill); git15/git19's refill row attribution;
  the land outcome of the 3 refill rows (in flight at this row's commit); live session reads.
  No board export exists in this clone (`.superleader/` absent, measured this run).

Mechanism anchors (read 2026-12-14): `AGENT_S = 60*60` (`burst/supervisor.py:34`) bounds one
turn; `LIST_STATUS = ('todo','open','claimed')` (`:37`) and `CLAIM_STATUS = ('todo','open')`
(`:38`) are why a `claimed`->`todo` flip is exactly a re-claim opportunity, and why a release
is only observable on the hub side in this clone - `grep` for `pulse` across `burst/`,
`docs/` and `superleader/` returns 0 hits, the only claim-side code is `hub.claim`
(`:93`, `:614`) and the 403 path that works unclaimed (`:612-621`); `notes_of` keeps `by` and
`note` but drops the event `at` (`:102-106`), which is why hub clocks are NIC.

## Results

### Set W - the 3 wave-23 rows, filing to landing (D/M), probe outcome (B)

| Seat | Row id | Filed (D) | Landing commit (M) | Filing->commit (s) | Form | Files | Commits naming row | Probe outcome |
|---|---|---|---|---:|---|---:|---:|---|
| git15 | t_2612141213426e949f | 12:13:42Z | ea1dd49 16:28:13Z | 15271 | study | 1 | 1 | **recovered** (zero-open, not blocked) |
| git19 | t_261214124233bc7174 | 12:42:33Z | 05bdeab 16:28:12Z | 13539 | study | 1 | 1 | **B** (zero-open + blocked13) |
| git20 | t_261214121347a500d6 | 12:13:47Z | 47b2308 16:28:15Z | 15268 | study | 1 | 1 | **recovered** (zero-open, not blocked) |

Aggregates (n=3, D/M): filing->commit **median 15268 s (254.47 min), range 13539-15271 s,
spread 1.13x** - the tightest filing-age spread measured on this slug (wave-9: 1231-11319 s,
9.2x; the 11:58Z sweep that git18 measured as wave-7 by position: fresh legs 23.27-24.18 min
against carried legs 154.47-214.53 min, `studies/git18-seat-claim-age-distribution-wave8-1214.md`,
2026-12-14). The cohort splits by
filling fill into two groups that land in the *same* sweep: git15/git20 from fill23 cycle396
(filed 12:13:42-47Z) and git19 from fill4 cycle399 (filed 12:42:33Z), a 28 min 51 s filing
gap, yet the three land 3 s apart - filing age does not order landings (wave-6/9 read the
same).

### The sweep clock and the hub-note bracket (M + B)

| Measure | Wave-23 (this run) | Wave-9 (cited) | Wave-8 (cited) |
|---|---|---|---|
| Commits in the cohort burst | 3 in **3 s** (16:28:12-16:28:15Z; gaps 1, 2 s) | 6 in 18 s (12:28:08-12:28:26Z) | 8 in 26 s (12:13:12-12:13:38Z) |
| Hub landing window (B) | 16:30:22Z-16:30:27Z | 12:30:50Z-12:31:02Z | 12:15:54Z-12:16:44Z |
| Commit -> window bracket | **127-135 s** (ordered pairing 130/132 s) | 144-174 s | 136-212 s |
| Filing ages landing in that burst | 13539-15271 s (1.13x) | 1231-11319 s (9.2x) | 20.57-200.37 min |
| Previous sweep -> this sweep | 16:13:22-32Z (4 commits) -> 16:28:12Z = **880 s** | - | - |
| This sweep -> next commit band | 16:28:15Z -> 16:42:43Z = **868 s** | - | - |

The hub note trails the commit by ~2.2 min in all three waves (127-135 s, 144-174 s,
136-212 s; wave-5 read 139-181 s in `studies/git46-wave5-seat-latency-1214.md`, 2026-12-14),
and the sweep again lands a wide filing-age spread inside a sub-30 s window: the
landing instant is gated by the sweep, not by the row's age. The surrounding cadence is
regular (inter-sweep 880 s before, 868 s after; the day's other gaps 317-1316 s), so the
~14-15 min cadence wave-7 named is still the clock a lead can budget against.

### Outcome classes (n=3; brief B + M)

| Class | Definition | n | Rate |
|---|---|---:|---:|
| L-same | same-seat landing commit names the row id | 3 | 3/3 = 100% |
| D | more than one commit names the row id | 0 | 0/3 |
| L-other | another agent/seat lands the row | 0 | 0/3 |
| U | no landing and not zero-open at probe | 0 | 0/3 |
| B | landed, but seat in blocked13 at the probe | 1 | 1/3 = 33.3% (git19) |
| R-hold | landed, seat back on a row, not blocked | 0 observed | **censored** (see below) |
| Recovered | landed and zero-open and not blocked | 2 | 2/3 = 66.7% (git15, git20) |

Three details a landing-only count hides:

1. **git19 is blocked-but-not-double for the second consecutive wave.** It is in blocked13 at
   the filing probe and was in blocked11 at the 10:33:02Z probe
   (`studies/git25-pulse-release-outcomes-1214.md:36-41`, 2026-12-14) and blocked12 at the
   12:42:37Z probe (`studies/git25-pulse-release-outcomes-wave9-1214.md`, 2026-12-14), so the
   block survived landings `fced390` (12:28:08Z, wave-9 cohort) and `05bdeab` (16:28:12Z,
   this cohort) - two landings, ~4 h apart, no clearance. Unlike the 12 doubles in the
   probe's blocked list, git19 is the 13th blocked seat and is **not** in the doubles list
   (wave-9: same shape, 14 doubles with git19 the extra blocked seat). Its wave-23 landed row
   was itself a blocked-seat-recovery study (`studies/git19-blocked-seat-recovery-wave9-1214.md`,
   141 lines) - a row about blocked-seat recovery that landed while its seat stayed blocked.
2. **R-hold is censored here, not absent.** All three seats were refilled 0-3 s before the
   filing probe (refill rows filed 16:35:46-49Z), so "zero-open at the probe" means "the
   refill just filed". Whether a seat later self-serves from the todo pool (44 rows at the
   probe) instead of working its refill row is unobserved at this instant; wave-9's R-hold
   2/6 cannot be re-measured here.
3. **The recorded probe counts move against the landing count.** claimed4 / todo44 /
   blocked13 at 16:35:49Z against claimed20/todo32/blocked11 at 10:33:02Z and
   claimed33/todo18/blocked12 at 12:42:37Z (tier B, quoted as relayed): the claimed pool is
   at its smallest and the todo pool at its largest recorded in these studies, while blocked
   crept 11 -> 12 -> 13. No mechanism is claimed - the engine's claim accounting is not in
   this clone (L5).

### Set R - landing -> refill chain (n=3 seats; B zero-open + D + M)

| Seat | State at filing probe (B) | Refill row | Refill filed (D) | Window-end -> filed |
|---|---|---|---|---:|
| git15 | zero-open | fill3 cycle422 row (id one of the two below, seat NIC) | 16:35:46Z or 16:35:48Z | 319 s or 321 s |
| git19 | zero-open + blocked13 | fill3 cycle422 row (id one of the two below, seat NIC) | 16:35:48Z or 16:35:46Z | 321 s or 319 s |
| git20 | zero-open | `t_26121416354964cd14` (this row) | 16:35:49Z | **322 s** |

Measured bracket: the landing window closed 16:30:27Z and the three refill rows were filed
16:35:46-49Z - **319-322 s (median 321 s = 5.35 min) after the window closed**; git20's own
commit (16:28:15Z) to its refill filing (16:35:49Z) is 454 s. This is the first fully
measured refill leg on this slug: wave-9 measured 695 s on n=1 (git25's row, and only the
landing-window anchor), wave-6 measured 30-36 s (median 33 s, n=4) on a probe->filing anchor
that is not comparable. What is comparable is the fill's shape: one engine fill (fill3
cycle422) refilled all three zero-open seats at once, inside ~5.4 min of the landing window,
and the two non-git20 refill row ids are in the clone as branches, so the next wave can
attribute them.

### Contrast with the recorded pulse cohorts (context, not pooled)

| Cohort | Pre-state | n | Outcome | Deciding lag |
|---|---|---|---|---|
| C5 (2026-12-11T00:40:33-39Z) | claimed, released | 5 | seat-matched landed 5/5 | flip->land median 5624 s; 87.9% burst-off |
| P2 git36 (2026-12-14T09:11:52Z) | claimed, live holder | 1 | L-same | pulse->SEEN 321 s; ->LANDED 1332 s |
| P2 git20 (2026-12-14T09:11:45Z) | claimed, row id NIC | 1 | censored | >4601 s to HEAD at wave-9; still unscanned |
| T4 (2026-12-13T12:04:16Z) | todo, silent | 4 | routed claims (0/4 git) | pulse->claim median 818.79 min |
| Wave-6 (2026-12-14) | zero-open/blocked seats refilled | 13 | L-same 13/13; recovered 10/13; B 3/13 | refill median 33 s (probe anchor) |
| Wave-7 (2026-12-14, 11:58Z sweep) | seats emptied by landing | 13 commits / 12 seats | L-same 12/12; recovered 0/12; B 12/12 | 47 s sweep span; fresh legs 23.27-24.18 min vs carried 154.47-214.53 min (git18); inter-sweep 14 m 40 s |
| Wave-9 (2026-12-14) | seats emptied by landing | 6 | L-same 6/6; D 0/6; recovered 3/6; B 1/6; R-hold 2/6 | sweep 18 s; bracket 144-174 s; refill 695 s (n=1) |
| Wave-23 (2026-12-14) | seats emptied by landing | 3 | L-same 3/3; D 0/3; recovered 2/3; B 1/3; R-hold censored | sweep 3 s; bracket 127-135 s; refill median 321 s (n=3) |

Wave-23 is the same-seat shape of C5, wave-6, wave-7 and wave-9 (3/3, 13/13, 12/12, 6/6 vs
5/5) at the tightest sweep yet (3 s) and the tightest filing-age spread (1.13x), and it adds
the first complete refill measurement (median 321 s, n=3). T4 remains the opposite pre-state
(silent todo -> routed, 818.79 min), so no single pulse clock fits both.

## Deciding numbers

1. **Same-seat landing is total and duplication is zero, yet recovery is not.**
   3/3 rows landed under their own seat and row id; 0/3 have a second commit naming the row;
   every landing changed exactly 1 file (M). But recovered is 2/3: L-same is 100% in all four
   measured cohorts (wave-6 13/13, wave-7 12/12, wave-9 6/6, wave-23 3/3) while recovery
   ranges 0/12 to 10/13 - the landing field never predicts the recovery field.
2. **git19 is blocked-but-not-double twice: a landing does not clear a block.**
   Blocked at the 10:33:02Z probe (blocked11), it landed `fced390` at 12:28:08Z and was in
   blocked12 at 12:42:37Z; it landed `05bdeab` at 16:28:12Z and is in blocked13 at
   16:35:49Z. Never in the doubles list. Two landings ~4 h apart, zero clearance - the
   sub-shape wave-9 saw once is a standing pattern for this seat, and 12 of the 13 blocked
   seats are doubles, so a blocked seat can be either.
3. **The refill is the ~5.4-minute leg, now measured on n=3.**
   Landing window 16:30:22-27Z -> refill rows filed 16:35:46-49Z = 319-322 s (median 321 s)
   after the window closed, one fill for all three zero-open seats. This updates wave-9's
   695 s (n=1, window anchor) and wave-6's 33 s (probe anchor): budget 5-12 min from the
   landing window, and remember the 44-row todo pool lets a seat self-serve meanwhile.
4. **The sweep owns the landing instant; the hub note trails it ~2.2 min.**
   3 commits in 3 s against filing ages 13539-15271 s (1.13x spread); commit->window bracket
   127-135 s (wave-9: 144-174 s; wave-8: 136-212 s; wave-5: 139-181 s). A row queued behind
   a sweep waits for the sweep, not for its age - and a note-side window read is ~2.2 min
   behind the git evidence.
5. **The pulse stamp is again the least informative field.**
   No 16:2x-16:3x pulse stamp exists in this clone (0 hits this run; `.superleader/` absent;
   `notes_of` drops `at`), and the latest pulse stamp recorded in any study is the
   09:11:45-52Z pair. The two-field record (landed commit + probe clearance) classifies all
   3 rows; the pulse alone would classify none.

## Ranked recipe: reading a claimed->todo release outcome (first = do first; winner named)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable
next wave; **D** = decidable from records today; **C** = cost (5 = smallest);
**N** = not an unchanged repeat (S02). Totals /25; ties break on G.

| Rank | Rule | G | M | D | C | N | Total |
|---|---|---|---|---|---|---:|---:|
| 1 (WINNER) | **Score every release on two fields - (a) landed = a same-seat commit naming the row id; (b) cleared = zero-open AND absent from the blocked list at the next probe - and report three outcomes separately: recovered, B (landed-but-blocked), R-hold (landed-and-reoccupied). Never call a landing a recovery.** Deciding numbers: wave-23 L-same 3/3, D 0/3, but recovered 2/3; B 1/3 (git19); R-hold censored, not absent. L-same is 100% in all four cohorts (13/13, 12/12, 6/6, 3/3) while recovery spans 0/12 (wave-7) to 10/13 (wave-6), so the two fields carry different information and only the pair classifies a row. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Treat a blocked seat as its own population: count an escape only when the seat leaves the blocked list, and never read a blocked seat's landing as clearance.** Deciding numbers: git19 blocked at three probes (blocked11 10:33:02Z, blocked12 12:42:37Z, blocked13 16:35:49Z) across two landings (fced390 12:28:08Z, 05bdeab 16:28:12Z) with zero clearance and no double; 12 of 13 blocked seats are doubles, git19 is the 13th. New this wave - wave-9 could only see this once for one seat; now the same seat reads it twice. | 4 | 5 | 5 | 5 | 5 | **24** |
| 3 | **Budget a zero-open seat's refill at 5-12 min from the landing window, in the engine's fill cycle - and let the seat self-serve from the todo pool instead of waiting.** Deciding numbers: window close 16:30:27Z -> refill rows filed 16:35:46-49Z = 319-322 s, median 321 s (n=3, one fill for all three seats), vs wave-9's 695 s (n=1) and wave-6's 33 s (probe anchor, not comparable); todo44 waited at the probe. | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Read the landing instant from the sweep and the hub note ~2.2 min after the commit; never read filing->commit as seat speed.** Deciding numbers: 3 commits in 3 s vs filing ages 13539-15271 s (1.13x); commit->window bracket 127-135 s (wave-9 144-174 s, wave-8 136-212 s, wave-5 139-181 s); inter-sweep 880 s before / 868 s after. | 4 | 5 | 5 | 4 | 4 | **22** |
| 5 | **Log per row: pulse_at, pre-flip status, holder-live verdict, reclaim_at, commit_at, refill_at, and next-probe state; join on row id.** Deciding numbers: wave-23 pulse/reclaim stamps are NIC again (0 hits; `.superleader/` absent; `notes_of` drops `at`), so the R-hold path (claim vs refill), 2 of 3 refill row attributions and the probe second are unobservable; without the log the next wave inherits the same censoring. | 5 | 5 | 3 | 4 | 4 | **21** |
| 6 (REJECTED) | **Count the landing window as seats freed, or auto-reassign on the pulse stamp.** Deciding numbers against: 3 landed, 2 clean (1.5x overcount); git19 landed twice and stayed blocked twice; a live holder's commit can arrive in 166 s while a silent todo row routes at 818.79 min (T4), so one pulse clock mixes opposite pre-states, and auto-reassign risks two holders on one row (flip/re-claim is mechanical, `burst/supervisor.py:38,612-613`). | 1 | 2 | 3 | 5 | 1 | **12** |

**Winner: rule 1.** It is the only rule that separates "landed" from "recovered" before the
next wave spends anything, and wave-23 keeps it at 100% L-same against 66.7% recovery.
Rule 2 is the new standing rule of this wave and ties it on 24: a blocked seat is its own
population, and git19's two landings without clearance are the deciding evidence. Rule 3
turns the refill from an anecdote (695 s, n=1) into a budget (median 321 s, n=3); rule 4
stops the lead from reading a ~2.2-min-stale note window as the landing instant; rule 5 makes
the next measurement a count instead of a harvest. Falsifiable check for the winner pair: on
the next wave, if seats that land a same-seat commit are zero-open-clean at the next probe
far more often than 2/3, the three-way split can be collapsed; and if a blocked seat that
lands clears its block even once (git19 has not, across two landings), rule 2 relaxes - if
the pattern repeats, both rules are confirmed and the landing-as-recovery overcount is
structural.

## Limits and unscanned scope

- **L1. Wave-23 pulse stamps are NIC.** No 2026-12-14 pulse timestamp in the 16:2x-16:3x
  window exists in this clone (repo-wide search run this round, 0 hits); `.superleader/` is
  absent in this clone (the directory does not exist, not merely empty, so there is no local
  board export either); the brief supplies the landing window and the filing probe lists
  only; and the latest AGENT-PULSE stamp recorded anywhere in `studies/` is the
  2026-12-14T09:11:45-52Z pair. This study measures the outcome side and uses the probe's
  zero-open list as the recorded release-side state; it does not claim a pulse time for any
  of the 3 rows.
- **L2. n=3, one cohort, landed-only.** 3 is a count of landings, not a fleet rate; there is
  no control group, and the R-hold class is censored at this row's commit rather than
  observed, so no R-hold rate is quoted for wave-23.
- **L3. Row-id decode is a tier-D assumption.** Filing times come from the first 12 digits
  after `t_`. The decodes reproduce the fill batches (fill23 cycle396 filed 12:13:40-54Z;
  fill4 cycle399 filed 12:42:33-38Z; this row `t_26121416354964cd14` -> 16:35:49Z, matching
  the fill3 cycle422 batch 16:35:46-49Z). The two landed sibling studies of this cohort
  carry different header filing times for the same row ids (12:01:21Z for
  `t_2612141213426e949f`; 12:01:09Z for `t_261214121347a500d6`; 12:24:23Z for
  `t_261214124233bc7174`) and the wave-9 study's own git19 row (`t_2612141007356dca42`)
  likewise; the decodes are used here because they match the fill batches. A mis-decoded id
  would move a delta, never the landing/outcome counts.
- **L4. Landing proxy.** Commit time (M) is the landing instant; the hub LANDED note time
  is NIC. The brief's window (16:30:22-27Z) sits 127-135 s after the measured commits
  (16:28:12-15Z), matching the wave-8/9 bracket; window statements are approximate, commit
  deltas exact.
- **L5. Probe lists are tier B at this row's filing (16:35:49Z, D).** The
  claimed4/todo44/blocked13 counts are quoted as relayed, not re-measured; a seat that
  cleared before that instant would be misread, and a live board read is unavailable here.
  The claimed/todo trend quoted across the day's probes is therefore a relay of three tier-B
  readings, not a measurement of claim flow.
- **L6. Refill seat attribution.** git20's refill row is this row (certain). The other two
  refill row ids (`t_2612141635468ee333` 16:35:46Z, `t_261214163548ea22b9` 16:35:48Z) are
  real (branches exist) but not attributable to git15 vs git19 from this clone; the
  fill-level bracket 319-322 s is measured for all three rows as one fill.
- **L7. Sibling scopes.** `git15-seat-claim-age-distribution-wave23` owns claim age;
  `git19-blocked-seat-recovery-wave23` owns HELP escape. The landed sibling studies of this
  cohort are cited for their winner rules only: `studies/git19-blocked-seat-recovery-wave9-1214.md`
  carries decode errors (it lists `t_2612140919417f90a2` filed 10:17:34Z against the id's
  09:19:41Z, and negative filing->commit deltas), so none of its numbers are quoted;
  `studies/git15-seat-claim-age-distribution-wave7-1214.md` ships derived placeholder tables,
  so it is cited for scope only. The P2 git20 leg
  remains censored: the 09:11:45Z pulse named no row id, and this cohort's git20 row
  (`t_261214121347a500d6`, filed 12:13:47Z) is a later, different row, so it neither
  resolves nor is bounded by it.
- **L8. Form and cohort are fully confounded.** All 3 rows are study-form, so no
  form/speed claim is possible; the two filling groups (12:13Z vs 12:42Z) land 3 s apart,
  which already bounds any filing-age effect at the sweep scale.
- Fleet repo only; one study file; no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days, method within 2
years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (t_26121416354964cd14, SL-GOAL fill3 cycle422): 3 landings git15,19,20 at 16:30:22-27Z, proofs PASS; filing probe claimed4/todo44/blocked13; zero-open git15,19,20; doubles git1,2,9,10,13,14,16,21,24,27,40,42; blocked13 those 12 + git19; scoped landed >=1774 (3 new since 16:26:01Z) | 2026-12-14 | data (0 d) | Set W row set, probe outcome classes, refill allocation |
| S2 | Measured this run: `git show`/`git log` of 05bdeab, ea1dd49, 47b2308 (commit times 16:28:12-16:28:15Z, 1 file each: 141/216/260 lines), one commit per row id, all three ancestors of HEAD and origin/main; sweep landscape 14:49-17:08Z (16:13:22-32Z sweep, 16:42:43Z + 16:43:40Z band); `.superleader/` absent; repo-wide 16:2x-16:3x pulse-stamp search 0 hits; latest pulse in `studies/` 09:11:45-52Z; HEAD `bc4c772` 17:08:42Z | 2026-12-14 | tool (0 d) | Landing instants, form, files, duplicate count, brackets, NIC bounds |
| S3 | `studies/git25-pulse-release-outcomes-wave9-1214.md`: wave-9 6 commits in 18 s vs hub window 12:30:50-12:31:02Z (bracket 144-174 s); L-same 6/6, D 0/6, recovered 3/6, B 1/6 (git19), R-hold 2/6; refill 695 s (n=1); filing ages 1231-11319 s (9.2x) | 2026-12-14 | tool (0 d) | Wave-9 cohort contrast, class definitions, R-hold |
| S4 | `studies/git20-pulse-release-outcomes-wave7-1214.md`: wave-7 L-same 12/12, recovered 0/12, B 12/12; inter-sweep 14 m 40 s | 2026-12-14 | tool (0 d) | Wave-7 contrast (this seat's own predecessor row) |
| S5 | `studies/git25-pulse-release-outcomes-wave6-1214.md`: wave-6 L-same 13/13, recovered 10/13, B 3/13; refill 30-36 s, median 33 s (n=4, probe anchor) | 2026-12-14 | tool (0 d) | Wave-6 contrast, refill anchor |
| S6 | `studies/git25-pulse-release-outcomes-1214.md:36-41`: 10:33:02Z probe claimed20/todo32/blocked11 incl. git19; C5 and T4 numbers | 2026-12-14 | tool (0 d) | git19 blocked-before evidence, probe trend |
| S7 | `studies/pulse-revert-outcomes-1210.md`: five claimed->todo flips 2026-12-11T00:40:33Z-00:40:39Z, seat-matched landed 5/5, median flip->land 5624 s, 87.9% burst-off; scan 2026-12-12 | 2026-12-11 / 12 | tool (3 d) | C5 cohort |
| S8 | `studies/git36-pulse-to-landed-lag-1214.md`: git36 pulse 09:11:52Z -> SEEN 321 s -> LANDED 1332 s; git20 leg censored >4601 s to HEAD, row id NIC | 2026-12-14 | tool (0 d) | P2 cohort, censoring boundary |
| S9 | `studies/git32-pulse-claim-lag-1214.md`: 2026-12-13T12:04:16Z pulse on a silent todo row, routed claims median 818.79 min, 0/4 git-seat claims | 2026-12-14 | tool (0 d) | T4 cohort, pre-state contrast |
| S10 | `studies/git19-blocked-seat-recovery-wave9-1214.md`: winner rule (a landed carrier is not a recovery; count landings separately from recovery); its own decode errors noted at L7 | 2026-12-14 | tool (0 d) | Sibling boundary, landing-vs-recovery rule |
| S11 | `studies/git15-seat-claim-age-distribution-wave7-1214.md`: scope boundary for claim age; shipped with derived placeholder tables, so cited for scope only | 2026-12-14 | tool (0 d) | Sibling boundary |
| S12 | `studies/git18-seat-claim-age-distribution-wave8-1214.md`: 11:58Z sweep (wave-7 by position) 13 commits / 12 seats in 47 s; fresh legs 23.27-24.18 min vs carried 154.47-214.53 min; "resolution age is set by the filing cohort; release is set by the sweep" | 2026-12-14 | tool (0 d) | Wave-7 spread contrast, sweep law |
| S13 | `studies/git46-wave5-seat-latency-1214.md`: wave-5 commit->LANDED bracket 139-181 s (n=4), precedent band 115-121 s | 2026-12-14 | tool (0 d) | Third bracket point |
| S14 | `burst/supervisor.py:34` (AGENT_S 3600 s), `:37-38` (LIST_STATUS incl. claimed; CLAIM_STATUS todo/open), `:93`,`:614` (hub.claim), `:102-106` (notes_of drops `at`), `:612-621` (works unclaimed on 403); `grep` for `pulse` across `burst/`, `docs/`, `superleader/` = 0 hits this run | 2026-12-09 / 14 | tool (5 d) | Mechanism, NIC boundary |

In-threshold tally: 14 dated sources, 2026-12-09 to 2026-12-14 (all within 60 days for tool
and data sources). Proven math (flagged, not counted): ordinary medians/ratios of stated n,
stdlib `datetime` interval arithmetic, row-id decoding - all recomputed this run.

## CHECK

`test -f studies/git20-pulse-release-outcomes-wave23-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git20-pulse-release-outcomes-wave23-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git20-pulse-release-outcomes-wave23-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file added (the pre-existing
harness `opencode.json` edit is left unstaged and uncommitted, as in the wave-7/wave-9
precedents).

## FILES

- studies/git20-pulse-release-outcomes-wave23-1214.md (new, this file only)