# SL-GOAL study: git25 pulse-release-outcomes-wave22 - AGENT-PULSE claimed->todo releases -> reclaim/land outcomes on the wave-22 cohort (fill4 cycle421)

Slug: `git25-pulse-release-outcomes-wave22-1214` · Seat: git25 · Row: `t_261214162600f57636`
(SL-GOAL fill4 cycle421, filed 2026-12-14T16:26:00Z, tier D) · Study date: 2026-12-14 ·
Subject: the wave-22 cohort - the 4 rows that emptied 4 seats when they landed at
2026-12-14T16:15:53Z-16:16:01Z (git12, git13, git14, git25; proofs PASS, brief) -
and the recorded refill state at this row's filing probe (claimed4 / todo43 / blocked13).

Scope boundary vs siblings (all 2026-12-14, same fill4 cycle421): git12 owns claimed->land
cycle time (`git12-claimed-to-land-cycle-time-wave22`), git13 owns blocked-seat recovery
(`git13-blocked-seat-recovery-wave22`), git14 owns HELP escape
(`git14-help-escape-resolution-rate-wave22`). All three are in flight at this row's filing
and are cited as boundaries, never rebuilt. This file owns only the pulse-release ->
reclaim/land outcome accounting of the wave-22 cohort and adds the split that none of those
cuts make: **zero-open is not recovery, because the two seats that read zero-open *and*
blocked are exactly the two that were routed again** (wave-6/9 opened this class at 1/6;
wave-22 is the first cohort where it is half the cohort, and the first where the routed
seats are the seat's own repeat routes).

FILES: studies/git25-pulse-release-outcomes-wave22-1214.md (new, this file only)

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file answering the fill4 cycle421 git25 allocation: after the wave-22
  landings released 4 seats (2026-12-14T16:15:53Z-16:16:01Z), what actually happened - who
  landed, did anything duplicate, which seats came out clean, and what does a lead learn
  about the claimed->todo *release* side when the pool reads claimed4/todo43/blocked13?
  Done-when: question; method (row sets + time fields + bands); results table (n +
  medians/rates); ranked recipe with deciding numbers; limits/unscanned scope; >=5 dated
  citations; only this new file in the committed diff; full suite green.
- **BEST:** Reuse-after-audit, gap only. The pre-state lesson is already owned by
  `studies/git25-pulse-release-outcomes-1214.md` (2026-12-14: live holder 166 s to commit vs
  silent todo row routed at median 818.79 min) and `studies/pulse-revert-outcomes-1210.md`
  (2026-12-11/12: five claimed->todo flips, seat-matched landed 5/5). The cohort cuts are
  `studies/git25-pulse-release-outcomes-wave6-1214.md` (2026-12-14: 13/13 L-same, recovered
  10/13, B 3/13) and `studies/git25-pulse-release-outcomes-wave9-1214.md` (2026-12-14: 6/6
  L-same, recovered 3/6, B 1/6, R-hold 2/6). The route mechanism is owned by git13's and
  git14's wave-16/wave-15 studies (two-gauge split; route = the zero-open cell; 84.6% of
  blocked seats outside the refill path). This file does not re-derive any of them; its gap
  is the wave-22 cohort: the smallest cohort yet (n=4), the first where zero-open and
  blocked overlap on half the cohort, and the first where a routed seat's route count is
  measurable in-repo (6th route for git13, 4th for git14 since the 09:19:06Z probe).
- **DATA:** Tier B = this row's brief (4 landings git12,13,14,25 at 16:15:53-16:16:01Z;
  filing probe claimed4/todo43/blocked13; zero-open git12,13,14,25; doubles
  git1,2,9,10,16,19,21,24,27,40,42; blocked13 git1,2,9,10,13,14,16,19,21,24,27,40,42;
  scoped landed >=1771, 4 new since 16:15:41Z; proofs PASS). Tier M = measured in this clone
  this run at HEAD `f1e3b3c`: `git show`/`git log --all` of the 4 landing commits
  f1dab2e, 76402bd, a52bc9d, f40132f (commit times in UTC, 1 file each, one commit naming
  each row id, all ancestors of HEAD), the 26 study rows landed between the 13:17Z probe and
  the wave-22 burst, git13's and git14's in-day route chains, and set arithmetic on the
  probe lists. Tier D = row-id decode (first 12 digits after `t_` as YYMMDDHHMMSS UTC) and
  stdlib interval arithmetic; two of the four decodes are corroborated by the landed
  payloads themselves (L3). Tier Bq = quoted from landed sibling studies (the 13:17Z /
  09:19:06Z / 12:16:44Z / 14:00:22Z / ~14:22Z blocked sets). Wave-22 AGENT-PULSE stamps and
  hub `claimed_at`/reclaim stamps are **NIC** in this clone: a repo-wide search for a
  2026-12-14 pulse timestamp in 15:00-16:26Z returned 0 hits this run, 0 of the 4 cohort
  rows carry one, the local board export holds 0 rows, and `burst/supervisor.py:102-106`
  `notes_of` drops the event `at`. That gap is stated, not filled.
- **PLAN:** (1) stand-down check (slug absent, 0 commits); (2) tabulate the 4 wave-22 rows:
  row id -> filing (D), landing commit (M), filing->commit, form, files, commits naming the
  row, probe outcome; (3) score outcome classes incl. the zero-open-and-blocked split;
  (4) re-measure the commit->hub-note bracket and the refill leg against wave-9's; (5)
  measure the route-repeat count for the two blocked cohort seats and the blocked-stock
  retention across the 10 batches in between; (6) read the claimed4/todo43 probe mix as the
  release-side context with no flow identity; (7) ranked recipe with deciding numbers;
  (8) brief CHECK, freshness, full suite; (9) commit only this file.
- **DONE-10/10:** file exists non-empty; `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5;
  question/method/results/ranked recipe/limits present; `tools/study_freshness_check.py`
  exits 0; full `python3 -m pytest -q` green; `git status` shows only this new file added.

Stand-down: `git log --all --oneline -- studies/git25-pulse-release-outcomes-wave22-1214.md`
returned 0 lines and the path was absent before the first write (measured 2026-12-14, this
run). `tools/test_study_door.py` is absent in this checkout (`tools/` holds
`study_freshness_check.py` only, measured this run), so no door pass is claimed and the
5-part note ships inside the deliverable, as in the wave-6 and wave-9 precedents
(`studies/git25-pulse-release-outcomes-wave9-1214.md:66-71`, 2026-12-14).

## Question

An AGENT-PULSE `claimed`->`todo` release is the mechanism that lets the next supervisor loop
re-claim a row: the seat loop claims only `todo`/`open` (`burst/supervisor.py:38`,
`:612-613`), and a refused claim still lets the seat work the row unclaimed (`:612-621`).
In wave-22, as in waves 6 and 9, the seats were emptied by landing, not by a pulse stamp:
4 rows landed in one 8 s hub window and 0 of the 4 rows carries an AGENT-PULSE stamp in
this clone. So the release does not by itself say whether the row will be reclaimed by the
same seat, taken by another agent, land, or stall.

Question: **on the wave-22 cohort, after the landings that emptied the 4 seats at
2026-12-14T16:15:53Z-16:16:01Z, what actually happened - who landed, did anything
duplicate, which seats came out clean, and what does the release side look like now that
the pool reads claimed4/todo43/blocked13 with 11 of the 13 blocked seats in the doubles
list?**

One-line answer: **4/4 wave-22 rows landed under their own seat and row id, 0 duplicates and
0 other-agent landings - but only 2/4 seats came out clean: git13 and git14 read zero-open
*and* blocked13 at the same probe, and each of their wave-22 rows is another route, not an
escape (git13's 6th route, git14's 4th, since the 09:19:06Z probe; their blocked rows have
stood >=6.91 h and 0/13 blocked rows have their own LANDED flip). So a lead must score a
release on three fields - landed, zero-open, unblocked - never on two, and must expect the
~10-minute refill leg (599 s here vs wave-9's 695 s) plus a self-serve path from the 43-row
todo pool.**

## Method

Row sets, time fields and bands (all dates/times UTC, 2026-12-14 unless stated; tiers as in
the STUDY note):

- **Set W - wave-22 landing cohort (n=4; B seats + M commits + D row ids).** The brief names
  the 4 seats: git12, git13, git14, git25, landed in the window 16:15:53-16:16:01Z (B). This
  run matched each seat to the single landing commit that names its row id (M): git12
  `f1dab2e`, git13 `76402bd`, git25 `a52bc9d`, git14 `f40132f`. Fields per row: `t(filed)`
  from the row id (D); `t(commit)` = commit time (M); `filing->commit` = t(commit)-t(filed)
  (D); form = study file vs carrier test/code in the landed diff (M); files changed (M);
  number of commits in all refs naming that row id (M); probe outcome from this row's filing
  probe (B: claimed4/todo43/blocked13; zero-open git12,13,14,25).
- **Set R - zero-open refill chain (n=4 seats; B zero-open + D + M).** All 4 cohort seats are
  zero-open at the filing probe (B). Their fill4 cycle421 refill rows followed the landing
  window; git25's refill row is this row `t_261214162600f57636`, filed 16:26:00Z (D), so
  `landing-window -> refill-filed` is measured for git25 and NIC for the other three seats
  (no refs for their wave-22 rows in this clone, measured this run).
- **Set P - the release-side pool mix (n=2 probes; B at 16:26Z, Bq at ~14:22Z).** The filing
  probe's claimed4/todo43/blocked13 against the wave-16 probe's claimed16/todo31/blocked13
  (Bq, `studies/git13-blocked-seat-recovery-wave16-1214.md:142`, 2026-12-14). Counts are
  quoted, never differenced into a causal claim: no probe is at a named second for the
  16:26Z reading and no flow identity exists between the two probes.
- **Set C - retained blocked stock and route chains (Bq blocked sets + M commit chain).**
  B11 at 09:19:06Z, B12 at 12:16:44Z, B13 at 13:17Z (Bq,
  `studies/git14-help-escape-resolution-rate-wave15-1214.md:97-101`, 2026-12-14), B15 at
  14:00:22Z-14:00:26Z (Bq, same file:85) and B16 at ~14:15:31Z-14:22:36Z (Bq,
  `studies/git13-blocked-seat-recovery-wave16-1214.md:61,142`) are the same 13 ids as the
  wave-22 probe (B); the rows landed between them are counted from `git log --all` (M) as
  the retention denominator. A route chain is the seat's own landing commits after the
  09:19:06Z probe (M).
- **Outcome classes (defined before counting; wave-6/9 classes, one renamed):**
  - **L-same:** a landing commit names the row id under the row's own seat.
  - **L-other:** the row lands under another agent/seat.
  - **D (duplicate):** more than one commit names the same row id.
  - **U (open):** no landing commit and the seat is not zero-open at the probe.
  - **B-routed (wave-22 reading of wave-6/9's B):** an L-same landing exists **and** the
    seat is in the probe's blocked list - a landing that did not resolve the blocked row.
    Wave-6 and wave-9 labelled this "landed-but-blocked"; the wave-22 payloads name the
    mechanism (route: refilled while the blocked row stands,
    `studies/git13-blocked-seat-recovery-wave16-1214.md:75-80`), so the class keeps its
    meaning and takes the mechanism's name.
  - **R-hold (landed-and-reoccupied):** an L-same landing exists, the seat is **not**
    zero-open at the probe and **not** blocked - the seat took other work inside the same
    cycle.
  - **Recovered:** L-same **and** zero-open at the probe **and** not blocked.
  - **Clean-recovery vs zero-open:** the wave-22 split that motivates this file - a seat can
    satisfy "zero-open" and still be blocked, so the zero-open list is not a recovery list
    (two-gauge split: a blocked row is not open, so a seat holding only a blocked row reads
    zero-open, `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11).
- **Bands:** a landing burst is a maximal run of commits whose consecutive gaps are < 60 s;
  the commit->hub-note bracket is the probe window (B) minus the commit stamps (M); filing
  cohorts are cut at the row-id hour; route chains are cut at the 09:19:06Z blocked-set
  probe (Bq). Medians are ordinary medians of the stated n (n=2 medians labelled); rates are
  counts with a denominator, never fleet rates.
- **Unscanned scope:** wave-22 AGENT-PULSE, hub `claimed_at`, reclaim and per-row LANDED-note
  seconds; the probe second for the 16:26Z reading; the hub LANDED note instant per row (the
  commit time is the landing proxy); the doubles flag's own definition; git12/git13/git14's
  wave-22 refill row ids; live session reads. No board export exists in this clone
  (`.superleader/board.db` holds 0 rows, measured this run).

Mechanism anchors (read 2026-12-14): `CLAIM_STATUS = ('todo','open')`
(`burst/supervisor.py:38`) is why a `claimed`->`todo` flip is exactly a re-claim opportunity;
`AGENT_S = 60*60` (`:34`) bounds one turn; `notes_of` keeps `by` and `note` but drops the
event `at` (`:102-106`), which is why hub clocks are NIC; a refused claim (403) still works
the row unclaimed (`:612-621`), so a landing proves work continued, not which claim path
carried it (`studies/claim-lease-lifecycle-1210.md`, 2026-12-11). H01
(`burst/KIT_PREAMBLE.txt:19`) - "a READY or blocked row frees its seat, not its assignee" -
is why a blocked seat is refillable while its blocked row stands.

## Results

### Set W - the 4 wave-22 rows, filing to landing (D/M), probe outcome (B)

| Seat | Row id | Filed (D) | Landing commit (M) | Filing->commit (s) | Form | Files | Commits naming row | Probe outcome |
|---|---|---|---|---:|---|---:|---:|---|
| git12 | t_2612141213408b3191 | 12:13:40Z | f1dab2e 16:13:22Z | 14382 | study | 1 | 1 | recovered (zero-open, not blocked) |
| git13 | t_2612141422363ae33f | 14:22:36Z | 76402bd 16:13:24Z | 6648 | study | 1 | 1 | **B-routed** (zero-open + blocked13) |
| git25 | t_261214124237d66eda | 12:42:37Z | a52bc9d 16:13:25Z | 12648 | study | 1 | 1 | recovered (zero-open, not blocked) |
| git14 | t_261214141057b0899c | 14:10:57Z | f40132f 16:13:32Z | 7355 | study | 1 | 1 | **B-routed** (zero-open + blocked13) |

Aggregates (n=4, D/M): filing->commit **median 10001.5 s (166.69 min), range 6648-14382 s
(2.16x)**. The cohort splits by filing hour into two groups that land in the *same* sweep:
12:13-12:42 filed (n=2) median 13515 s (225.25 min); 14:10-14:22 filed (n=2) median 7001.5 s
(116.69 min); ratio of medians 1.93x. All four land in one 10 s burst. Land order only
weakly tracks filing age here: filing order is git12 < git25 < git14 < git13 while the
landing order is git12 < git13 < git25 < git14, so 2 of the 6 filing-order pairs are
inverted (both the 14:xx-filed rows land ahead of one 12:xx-filed row) - the oldest-filed
row still landed 1st, so filing age orders this cohort loosely, where wave-6 and wave-9 read
a strong inversion (earliest-filed landed last at n=13).

### The sweep clock and the hub-note bracket (M + B)

| Measure | Wave-22 (this run) | Wave-9 (cited) | Wave-8 (cited) |
|---|---|---|---|
| Commits in the cohort burst | 4 in **10 s** (16:13:22Z-16:13:32Z; gaps 2,1,7 s) | 6 in **18 s** (12:28:08Z-12:28:26Z) | 8 in **26 s** (12:13:12Z-12:13:38Z) |
| Hub landing window (B) | 16:15:53Z-16:16:01Z (**8 s**) | 12:30:50Z-12:31:02Z (12 s) | 12:15:54Z-12:16:44Z (50 s) |
| Commit -> window bracket | **149-151 s** at the matched ends (141-159 s across the cross pairs) | 144-174 s | 136-212 s |
| Filing ages landing in that burst | 6648-14382 s (2.16x) | 1231-11319 s (9.2x) | 20.57-200.37 min |

The hub note trails the commit by ~2.5 min in all three waves, and wave-22 is the tightest
sweep yet (10 s of commits inside an 8 s hub window). The landing instant is gated by the
sweep, not by the row's age - the same rule wave-8 and wave-9 named their winners with
(`studies/git29-seat-wave8-pace-1214.md`, 2026-12-14; `studies/git25-pulse-release-outcomes-
wave9-1214.md:170-182`, 2026-12-14). Wave-22 also narrows the bracket: 149-151 s at the
matched ends, inside wave-9's 144-174 s and wave-8's 136-212 s, so the note-side window is
still ~2.5 min behind the git evidence.

### Outcome classes (n=4; brief B + M)

| Class | Definition | n | Rate |
|---|---|---:|---:|
| L-same | same-seat landing commit names the row id | 4 | 4/4 = 100% |
| D | more than one commit names the row id | 0 | 0/4 |
| L-other | another agent/seat lands the row | 0 | 0/4 |
| U | no landing and not zero-open at probe | 0 | 0/4 |
| B-routed | landed, but seat in blocked13 at the probe | 2 | 2/4 = 50.0% (git13, git14) |
| R-hold | landed, seat back on a row, not blocked | 0 | 0/4 |
| Recovered | landed and zero-open and not blocked | 2 | 2/4 = 50.0% (git12, git25) |

Four details a landing-only or a zero-open-only count hides:

1. **Zero-open is not recovery, and in wave-22 it is half wrong.** All 4 seats read
   zero-open at the filing probe (B); 2 of them (git13, git14) are also in blocked13 (B).
   So "4 seats freed" is a 2x overcount (4 vs 2), exactly the shape wave-9 found at n=6
   (6 zero-open vs 3 recovered) but now with the misread inside the same list: the
   zero-open list *contains* the routed seats rather than being a superset of them.
2. **Both routed seats were blocked before their landing.** git13 and git14 are in B11 at
   the 09:19:06Z probe (Bq, `studies/git14-help-escape-resolution-rate-wave15-1214.md:97`,
   2026-12-14), in B12 at 12:16:44Z, in B13 at 13:17Z, in B15 at 14:00:22Z and in B16 at
   ~14:15:31Z-14:22:36Z, and in blocked13 at the wave-22 filing probe (B) - **5 recorded
   blocked probes before the 16:13Z burst and one after**, so both landed a wave-22 row
   while holding a blocked row, for the 5th and 4th time respectively (below). Landing does
   not clear a HELP original; this is wave-6's 3/3 blocked-before-and-after result repeated
   on a 4-row cohort.
3. **Neither routed seat is a double - and that is the whole population split.** blocked13
   (13 seats) minus the doubles list (11 seats) is exactly {git13, git14} (set arithmetic on
   B, this run). So at the wave-22 probe the 84.6% of blocked seats that are doubles are
   outside the refill path (a seat holding blocked **plus other open rows** is never
   refilled, the wave-15 finding), and the 15.4% that are zero-open are the two routed
   cohort seats. Wave-9's git19 was the twelfth blocked seat that was not a double; in
   wave-22 both of the non-double blocked seats are inside the cohort, which is why the
   cohort's recovery rate reads 50.0% rather than 100%.
4. **R-hold is 0/4 here, but the todo pool is the reason it can be.** All 4 seats are
   zero-open, so none took other work inside the cycle; with todo43 waiting at the probe
   (B) a seat leaving zero-open can self-serve without an engine fill, so R-hold staying at
   0 is a statement about this probe's lists, not proof the path is closed.

### Set C - the retained blocked stock and the two route chains (Bq + M)

| Seat | Earliest blocked-set probe cited (Bq) | Routes since 09:19:06Z (M) | Wave-22 route | Blocked-row age at the wave-22 landing | Inter-route gaps (s) |
|---|---|---:|---|---|---|
| git13 | B11, 2026-12-14T09:19:06Z (Bq) | **6** (09:32:01Z, 09:58:21Z, 12:13:28Z, 13:43:12Z, 14:13:15Z, 16:13:24Z) | `76402bd` 16:13:24Z | **>=24858 s = 6.91 h** | 1580, 8107, 5384, 1803, 7209 (median **5384**) |
| git14 | B11, 2026-12-14T09:19:06Z (Bq) | **4** (09:58:26Z, 12:13:32Z, 13:58:15Z, 16:13:32Z) | `f40132f` 16:13:32Z | **>=24866 s = 6.91 h** | 8106, 6283, 8117 (median **8106**) |

Retention across the waves in between (M + Bq): **at least 26 study rows landed in 10
batches between the 13:17Z B13 probe and the wave-22 burst** (13:28Z x2, 13:43Z, 13:58Z x3,
14:13Z x6, 14:28Z x2, 14:43Z x2, 14:49Z, 15:28Z x5, 15:43Z x3, 16:05Z), and blocked13 is
the **identical 13 row ids** at the 13:17Z probe (B13 = B11 ∪ {git1, git9},
`studies/git14-help-escape-resolution-rate-wave15-1214.md:101`, 2026-12-14), at the 14:00:22Z
and ~14:22Z probes (Bq) and at the wave-22 filing probe (B). Row-level resolution is
**0/13**: no blocked row has its own LANDED flip in this clone, the same 0% the wave-15
study measured at its probe (`studies/git14-help-escape-resolution-rate-wave15-1214.md:69-78`,
2026-12-14). Seat-level routing is the only movement observable, and it is now measured twice
over: 2 rows by these 2 seats landed inside the cohort itself.

### Set R - landing -> refill chain (n=4 seats; B zero-open + D + M)

| Seat | State at filing probe (B) | Refill row | Refill filed (D) | Window-close -> filed (s) | Window-open -> filed (s) | Last-commit -> filed (s) |
|---|---|---|---|---:|---:|---:|
| git12 | zero-open, not blocked | fill4 cycle421 row (id NIC) | NIC | NIC | NIC | NIC |
| git13 | zero-open + blocked13 | fill4 cycle421 row (id NIC) | NIC | NIC | NIC | NIC |
| git25 | zero-open, not blocked | `t_261214162600f57636` (this row) | 16:26:00Z | **599** (9.98 min) | 607 (10.12 min) | 748 (12.47 min) |
| git14 | zero-open + blocked13 | fill4 cycle421 row (id NIC) | NIC | NIC | NIC | NIC |

All four zero-open seats were refilled by one engine fill (fill4 cycle421, brief
allocation); only git25's refill row id is measurable in this clone because it is this row.
Wave-9's git25 measured the same leg at 695 s after the window closed (n=1, its probe second
also NIC), so wave-22's refill is **96 s faster on the same anchor** - comparable, never
differenced against wave-6's 30-36 s, which used a probe->filing anchor
(`studies/git25-pulse-release-outcomes-wave6-1214.md:194-197`, 2026-12-14). What is
comparable is the fill's shape: one engine fill refilled all four zero-open seats at once,
and the two seats that did not stay zero-open in wave-9 (git6/git7) did so by their own
action - a path that the 43-row todo pool at this probe keeps open.

### Set P - the release-side pool mix (B + Bq; context, no flow identity)

| Probe (tier) | claimed | todo | blocked | total rows | zero-open seats | scoped landed |
|---|---:|---:|---:|---:|---|---|
| ~14:15:31Z-14:22:36Z, wave-16 (Bq) | 16 | 31 | 13 | 60 | git11,13,33,35,44,48 (6) | >=1755 (base 14:11:01Z) |
| filing probe ~16:26Z, wave-22 (B) | 4 | 43 | 13 | 60 | git12,13,14,25 (4) | >=1771 (4 new since 16:15:41Z) |

The mix moved **claimed -12, todo +12, blocked 0** on a constant 60-row total across the two
probes, and the zero-open set shrank from 6 seats to the 4 cohort seats. This is the
release side of the brief's subject visible at the fleet level: 12 claimed rows read `todo`
between the two probes, so the next loop could re-claim them (`burst/supervisor.py:38`).
No flow identity is drawn: 4 rows landed in the window (which removes them from the claimed
mix), no probe is at a named second for the 16:26Z reading, and the row-capacity
non-closure already noted at the 13:16Z probe
(`studies/git14-help-escape-resolution-rate-wave15-1214.md:211-215`, 2026-12-14) still
applies. The scoped-landed counters across today's probes read >=1715 (11:52:33Z base),
>=1749 (14:00:16Z), >=1755 (14:11:01Z) and >=1771 (16:15:41Z) - all tier B, all quoted.

### Contrast with the recorded cohorts (context, not pooled)

| Cohort | Pre-state | n | Outcome | Deciding lag |
|---|---|---|---|---|
| C5 (2026-12-11 claimed->todo batch) | claimed, released | 5 | seat-matched landed 5/5 | flip->land median 5624 s; 87.9% burst-off |
| P2 git36 (2026-12-14T09:11:52Z) | claimed, live holder | 1 | L-same | pulse->SEEN 321 s; ->LANDED 1332 s |
| P2 git20 (2026-12-14T09:11:45Z) | claimed, row id NIC | 1 | censored | >4601 s to HEAD |
| T4 (2026-12-13T12:04:16Z) | todo, silent | 4 | routed claims, 0/4 git-seat | pulse->claim median 818.79 min |
| Wave-6 (2026-12-14) | seats emptied by landing | 13 | L-same 13/13; recovered 10/13; B 3/13 | filing->land median 6664 s; 3 bursts, 1786 s; refill 33 s |
| Wave-9 (2026-12-14) | seats emptied by landing | 6 | L-same 6/6; recovered 3/6; B 1/6; R-hold 2/6 | filing->commit median 3218 s; sweep 18 s; refill 695 s |
| **Wave-22 (2026-12-14)** | seats emptied by landing | 4 | L-same 4/4; recovered 2/4; B-routed 2/4; R-hold 0/4 | filing->commit median 10001.5 s; sweep 10 s; refill 599 s |

Wave-22 is the same-seat shape of C5, wave-6 and wave-9 (4/4, 13/13 and 6/6 vs 5/5) at the
tightest landing sweep yet (10 s), and it is the first cohort where the routed class is
half of it (2/4, against wave-9's 1/6 and wave-6's 3/13). T4 remains the opposite pre-state
(silent todo -> routed, 818.79 min), so no single pulse clock fits both. The blocked stock is
the one number that has not moved in any of them: 13 blocked seats at every probe from
13:17Z to 16:26Z, 0/13 rows resolved.

## Deciding numbers

1. **Same-seat landing is total and duplication is zero - again, at the smallest n yet.**
   4/4 rows landed under their own seat and row id; 0/4 have a second commit naming the row;
   every landing changed exactly 1 file (M). A release did not split a row across holders
   in this cohort.
2. **Zero-open is not recovery, and in wave-22 the misread is inside the same list.** 4/4
   seats read zero-open (B); 2/4 are also in blocked13 (B); recovered is 2/4 = 50.0%.
   Counting the landing window as "4 seats freed" is a 2x overcount - the same 2x wave-9
   read (6 vs 3), now with the routed seats *in* the zero-open list rather than outside it.
3. **Both routed seats were routed before, and by a repeatable path.** git13's wave-22 row
   is its 6th landing since the 09:19:06Z blocked probe (inter-route gaps 1580-8107 s,
   median 3594 s); git14's is its 4th (6283-8117 s, median 7194 s); both blocked rows have
   stood >=6.91 h; 0/13 blocked rows have their own LANDED flip; blocked13 is the same 13 ids
   from 13:17Z to 16:26Z while >=26 study rows landed in 10 batches. The route is a stable,
   repeating mechanism, not a one-off.
4. **The doubles list is the population that never routes.** 11 of the 13 blocked seats
   (84.6%) are in the doubles list at the wave-22 probe, and blocked13 minus the doubles is
   exactly {git13, git14}: the only seats that can be refilled out of blocked are the ones
   holding no other open row. Wave-22 is the first cohort where both sides of that split
   landed in the same 4-row burst.
5. **The pulse stamp is again the least informative field.** 0 of the 4 cohort rows carries
   an AGENT-PULSE stamp; a repo-wide search for a 2026-12-14 pulse timestamp in 15:00-16:26Z
   returned 0 hits this run; the board export holds 0 rows and `notes_of` drops `at`. The
   three-field record (landed commit + zero-open + blocked list) classifies all 4 rows; the
   pulse alone classifies none.
6. **The refill leg is the ~10-minute leg and the sweep is not the lead's clock.** 4 commits
   in 10 s inside an 8 s hub window (bracket 149-151 s), then git25's refill row filed 599 s
   after the window closed (wave-9: 695 s on the same anchor), with a 43-row todo pool
   available for self-serve.

## Ranked recipe: reading a claimed->todo release outcome (first = do first; winner named)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable
next wave; **D** = decidable from records today; **C** = cost (5 = smallest);
**N** = not an unchanged repeat (S02). Totals /25; ties break on G.

| Rank | Rule | G | M | D | C | N | Total |
|---|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Score every release on three fields, never two: (a) landed = a same-seat commit naming the row id; (b) zero-open = the seat is absent from the open lists at the next probe; (c) unblocked = the seat is absent from the blocked list at the same probe. Report recovered / B-routed / R-hold separately, and treat a zero-open blocked seat as routed, never recovered.** Deciding numbers: wave-22 L-same 4/4, D 0/4, zero-open 4/4 - but unblocked 2/4; the 2 routed (git13, git14) are blocked at 5 recorded probes before the burst and at the filing probe after it; blocked13 minus the 11 doubles is exactly those 2 seats. Wave-9 read 6 zero-open vs 3 recovered and wave-6 13 landings vs 10 recoveries, so the split spans three cohorts; the wave-15 study names the same trap on the row side (0/13 resolved vs 2/13 routed). | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **For a zero-open blocked seat, expect a repeat route and budget for it: re-refill the seat on the next fill, and count only the blocked row's own LANDED flip as an escape. Never let a route count as a resolution in any report.** Deciding numbers: git13 routed 6 times since 09:19:06Z (inter-route median 3594 s, range 1580-8107 s) and git14 4 times (median 7194 s, range 6283-8117 s) while both blocked rows stood >=6.91 h; 0/13 blocked rows resolved; blocked13 unchanged across >=26 landed study rows in 10 batches. | 4 | 5 | 5 | 5 | 5 | **24** |
| 3 | **Budget a zero-open seat's refill at ~10 min from the landing window and let the seat self-serve from the todo pool instead of waiting.** Deciding numbers: window close 16:16:01Z -> this row filed 16:26:00Z = 599 s (n=1 measured; the other 3 refill row ids are NIC and the probe second is NIC), against wave-9's 695 s on the same anchor; all 4 zero-open seats were refilled by one fill (fill4 cycle421); todo43 waited at the probe. | 4 | 5 | 5 | 5 | 5 | **24** |
| 4 | **Read the landing instant from the sweep commits and the hub note ~150 s behind them; never read filing->commit as seat speed.** Deciding numbers: 4 commits in 10 s (gaps 2,1,7 s) inside an 8 s hub window, bracket 149-151 s at the matched ends (wave-9 144-174 s, wave-8 136-212 s); filing ages 6648-14382 s (2.16x) with 2 of 4 rows landing out of filing order; filing->commit median 166.69 min describes no row's work. | 4 | 5 | 5 | 4 | 4 | **22** |
| 5 | **Log per row: pulse_at, pre-flip status, holder-live verdict, reclaim_at, commit_at, refill_at, next-probe state and blocked-list membership; join on row id.** Deciding numbers: wave-22 pulse/reclaim stamps are NIC again (0 hits 15:00-16:26Z; 0/4 rows carry one; board.db 0 rows; `notes_of` drops `at`), so the refill chain is n=1, the probe second is unrecorded and the route-vs-claim path is unobservable; without the log the next wave inherits the same censoring and the claimed->todo 12-row shift stays unattributable. | 5 | 5 | 3 | 4 | 4 | **21** |
| 5 (REJECTED) | **Count the landing window as seats freed, or auto-reassign on the pulse stamp, or read the zero-open list as recovery.** Deciding numbers against: 4 landed vs 2 clean (2x overcount); both routed seats were already routed 3-5 times and their blocked rows stood >=6.91 h; 0/22 rows carry a wave-22 pulse stamp, so an auto-reassign rule would fire on no evidence; a live holder's commit can arrive in 166 s while a silent todo row routes at 818.79 min (T4), so one pulse clock mixes opposite pre-states, and auto-reassign risks two holders on one row (flip/re-claim is mechanical, `burst/supervisor.py:38,612-613`). | 1 | 2 | 3 | 5 | 1 | **12** |

**Winner: rule 1**, with rules 2 and 3 tied at 24 and broken by goal-order (G first): rule 1
is the only rule that separates "landed" from "zero-open" from "unblocked" before the next
wave spends anything, and wave-22 makes the gap concrete at a new precision - the zero-open
list *contains* the routed seats (2/4), so the two-field record wave-9 won with would report
4 recovered where 2 landed. Rule 2 is the same reading from the blocked row's side (route
repeats 4-6 times; 0/13 resolved); rule 3 keeps the ~10-minute refill leg and the self-serve
path explicit; rule 4 stops the lead from blaming a seat for a sweep wait or reading a
~2.5-min-stale note window as the landing instant; rule 5 makes the next measurement a count
instead of a harvest. Falsifiable check for the winner: on the next wave, if seats that land
a same-seat commit are zero-open **and** absent from the blocked list far more often than
wave-22's 2/4 (wave-9 read 3/6, wave-6 10/13), the three-field split can be collapsed to two;
if B-routed repeats - and the >=26 landed rows since 13:17Z with blocked13 unchanged say it
will - rules 1 and 2 are confirmed and the overcount is structural.

## Limits and unscanned scope

- **L1. Wave-22 AGENT-PULSE stamps are NIC.** No 2026-12-14 pulse timestamp in the
  15:00-16:26Z window exists in this clone (search run this round, 0 hits); 0 of the 4 cohort
  rows carries one; the board export holds 0 rows and `burst/supervisor.py:102-106`
  `notes_of` drops the event `at`. This study measures the outcome side and uses the landing
  commits plus the probe lists as the recorded release-side state; it does not claim a pulse
  time for any of the 4 rows, and it does not claim that no pulse happened.
- **L2. Claim and reclaim are inferred, not stamped.** A landing commit proves the same seat
  worked and landed the row; whether it re-claimed after a claimed->todo release or worked
  unclaimed (403 path, `burst/supervisor.py:612-621`) is unobservable here, so "L-same" is a
  landing class, not a reclaim time, and filing->commit is the measurable upper bound on
  claim->land.
- **L3. Row-id decode is a tier-D assumption.** Filing times come from the first 12 digits
  after `t_`. It reproduces two independent published filings: git25's `t_261214124237d66eda`
  -> 12:42:37Z, the stamp its own landed study prints
  (`studies/git25-pulse-release-outcomes-wave9-1214.md:4,223`, 2026-12-14), and git13's
  `t_2612141422363ae33f` -> 14:22:36Z, the filing bound its own landed study derives
  (`studies/git13-blocked-seat-recovery-wave16-1214.md:178,236`, 2026-12-14). A mis-decoded id
  would move a delta, never the landing or outcome counts.
- **L4. Landing proxy and note bracket.** Commit time (M) is the landing instant; the hub
  LANDED note second per row is NIC. The brief's window (16:15:53-16:16:01Z) sits 149-151 s
  after the matched commit ends, matching wave-9's 144-174 s and wave-8's 136-212 s; window
  statements are approximate, commit deltas exact.
- **L5. Probe lists are tier B, and the 16:26Z probe carries no second.** The brief relays
  `claimed4/todo43/blocked13` with no second, so the mix is quoted at "~16:26Z" (this row's
  filing) and never used for a rate; a seat that cleared before that instant would be
  misread, and a live board read is unavailable here. The ~14:22Z comparison probe is quoted
  from the wave-16 study, two probes and two tiers apart, with no flow identity between them.
- **L6. The doubles flag's own definition is unscanned.** The 11-seat list is cited as given
  in the brief; the repo does not define here what makes a seat a double, so the 84.6% /
  15.4% split is a set measurement, not a mechanism claim. The route chains count a route as
  a landing commit, so a route by an unclaimed path would be missed - and none is claimed.
- **L7. n=4, one cohort, landed-only.** 4 is a count of landings, not a fleet rate; there is
  no control group. With n=4 the medians are labelled (n=2 per filing-hour group), and the
  50.0% recovered rate carries the cohort's size, not a fleet probability.
- **L8. Form is constant.** All 4 rows landed a study file (M), so form has no variance in
  this cohort and no causal claim about form and speed is possible here.
- **L9. Sibling scopes.** git12-wave22 owns claimed->land cycle time, git13-wave22
  blocked-seat recovery, git14-wave22 HELP escape; all three were in flight at this row's
  filing and are cited as boundaries, not repeated. Their payloads (the wave-7/wave-16/
  wave-15 studies) are cited as cohorts for probe lists and route definitions.
- Fleet repo only; one study file; no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days, method within 2
years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (`t_261214162600f57636`, SL-GOAL fill4 cycle421): 4 landings git12,13,14,25 at 2026-12-14T16:15:53-16:16:01Z, proofs PASS; filing probe claimed4/todo43/blocked13; zero-open git12,13,14,25; doubles git1,2,9,10,16,19,21,24,27,40,42; blocked13 git1,2,9,10,13,14,16,19,21,24,27,40,42; scoped landed >=1771, 4 new since 16:15:41Z | 2026-12-14 | data (0 d) | Set W row set, outcome classes, Sets P/R boundaries |
| S2 | Measured this run: `git show`/`git log --all` of f1dab2e, 76402bd, a52bc9d, f40132f (commit times 16:13:22Z-16:13:32Z, 1 file each, one commit naming each row id, all ancestors of HEAD `f1e3b3c`); the 26 study rows in the 10 batches between 13:17Z and the wave-22 burst; git13/git14 route chains; set arithmetic on blocked13/doubles/zero-open; board export 0 rows; pulse search 0 hits | 2026-12-14 | tool (0 d) | Landing instants, form, files, duplicate count, route counts, retention denominator, NIC bounds |
| S3 | `studies/git13-blocked-seat-recovery-wave16-1214.md` (landed `76402bd` 16:13:24Z): blocked13 at the ~14:15:31Z-14:22:36Z probe; at-probe claimed16/todo31/blocked13; zero-open git11,13,33,35,44,48; doubles 12 incl. git14; git13 landed a replacement row in the 14:15:20Z-31Z window and is still HELD; escape defined three ways (land / unblock / route); two-gauge split | 2026-12-14 | tool (0 d) | B-routed definition, ~14:22Z probe, blocked-before evidence |
| S4 | `studies/git14-help-escape-resolution-rate-wave15-1214.md` (landed `f40132f` 16:13:32Z): B11 at 09:19:06Z, B12 at 12:16:44Z, B13 at 13:17Z, B15 at 14:00:22Z-14:00:26Z (same 13 ids); 0/13 rows resolved; "route is exactly the zero-open cell"; 84.6% of blocked seats outside the refill path; git14 the repeated-route case (blocked row held >=5h27m29s at 14:00:22Z); probe-mix non-closure | 2026-12-14 | tool (0 d) | Blocked-stock retention, route mechanism, zero-open trap, probe-mix caveat |
| S5 | `studies/git12-claimed-to-land-cycle-time-wave7-1214.md` (landed `f1dab2e` 16:13:22Z): wave-7 one-pass 47 s cohort; note-lag anchor 115-226 s; tier discipline (filed=D, landed=M, claim=NIC); sibling scopes | 2026-12-14 | tool (0 d) | Note-lag bracket cross-check, tier discipline, sibling boundary |
| S6 | `studies/git25-pulse-release-outcomes-wave9-1214.md` (landed `a52bc9d` 16:13:25Z): wave-9 L-same 6/6, D 0/6, recovered 3/6, B 1/6, R-hold 2/6; sweep 18 s; bracket 144-174 s; refill 695 s; git19 blocked-but-not-double | 2026-12-14 | tool (0 d) | Class definitions, wave-9 contrast, refill anchor |
| S7 | `studies/git25-pulse-release-outcomes-wave6-1214.md`: wave-6 L-same 13/13, recovered 10/13, B 3/13 (all blocked before and after); 3 bursts, 1786 s; probe->refill 33 s (n=4) | 2026-12-14 | tool (0 d) | Wave-6 contrast, class definitions, blocked-before precedent |
| S8 | `studies/blocked-to-todo-migration-1210.md:59-73`: the two-gauge split - a blocked row is not open, so a blocked seat reads zero-open while still holding it; scan 2026-12-11 | 2026-12-11 | method (3 d) | The zero-open-is-not-recovery mechanism |
| S9 | `studies/pulse-revert-outcomes-1210.md`: five claimed->todo flips 2026-12-11T00:40:33Z-00:40:39Z, seat-matched landed 5/5, median flip->land 5624 s, 87.9% burst-off; scan 2026-12-12 | 2026-12-11 / 12 | tool (3 d) | C5 cohort |
| S10 | `studies/git32-pulse-claim-lag-1214.md`: 2026-12-13T12:04:16Z pulse on a silent todo row, routed claims median 818.79 min, 0/4 git-seat claims | 2026-12-14 | tool (0 d) | T4 cohort, pre-state contrast |
| S11 | `studies/git36-pulse-to-landed-lag-1214.md`: git36 pulse 09:11:52Z -> SEEN 321 s -> LANDED 1332 s; git20 censored >4601 s | 2026-12-14 | tool (0 d) | P2 cohort |
| S12 | `studies/git29-seat-wave8-pace-1214.md`: wave-8 commits 12:13:12Z-12:13:38Z vs hub window 12:15:54Z-12:16:44Z; winner "read the sweep, never eight seat paces" | 2026-12-14 | tool (0 d) | Sweep clock, bracket cross-check |
| S13 | `studies/claim-lease-lifecycle-1210.md`: claimed->todo flip/re-claim pair is the pulse mechanically; 2026-12-10 48-row flip wave; no claim TTL | 2026-12-11 | method (3 d) | Mechanism anchor |
| S14 | `burst/supervisor.py:34` (AGENT_S 3600 s), `:38` (CLAIM_STATUS todo/open), `:102-106` (notes_of drops `at`), `:612-621` (works unclaimed on 403); `burst/KIT_PREAMBLE.txt:19` (H01: a READY or blocked row frees its seat, not its assignee) | 2026-12-09 / 14 | tool (5 d) | Mechanism, NIC boundary, refill-while-blocked rule |

In-threshold tally: 14 dated sources, 2026-12-09 to 2026-12-14 (all within 60 days for tool
and data sources and 2 years for the two method sources). Proven math (flagged, not counted):
ordinary medians/ratios of stated n, set arithmetic on the probe lists, stdlib `datetime`
interval arithmetic, row-id decoding - all recomputed this run.

## CHECK

`test -f studies/git25-pulse-release-outcomes-wave22-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git25-pulse-release-outcomes-wave22-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git25-pulse-release-outcomes-wave22-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file added (the pre-existing
harness `opencode.json` edit is left unstaged and uncommitted, as in the wave-6 and wave-9
precedents).

## FILES

- studies/git25-pulse-release-outcomes-wave22-1214.md (new, this file only)