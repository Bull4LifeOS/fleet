# SL-GOAL study: git25 pulse-release-outcomes-wave6 - AGENT-PULSE claimed->todo releases -> reclaim/land outcomes on the wave-6 cohort (fill18 cycle394)

Slug: `git25-pulse-release-outcomes-wave6-1214` · Seat: git25 · Row: `t_2612141134388f450a`
(SL-GOAL fill18 cycle394, filed 2026-12-14T11:34:38Z, tier D) · Study date: 2026-12-14 ·
Subject: the wave-6 landing cohort of 2026-12-14 (13 rows, brief window 10:46-11:15Z; measured
commits 10:43:21Z-11:13:07Z) and the recorded release/refill state at the 10:33:02Z probe.

Scope boundary vs siblings (all 2026-12-14, same fill): git30-wave6 owns FIX->LANDED recovery
(`studies/git30-fix-landed-recovery-wave6-1214.md` on ref `burst/t_26121411344549c20c`, commit
39d71ec, 11:47:37Z); git21/git24 own HELP escape; git23 owns verdict-cluster timing; git26 owns
READY->LAND speed; git49 owns verdict ordering. This file owns only the pulse-release ->
reclaim/land outcome accounting of the wave-6 cohort and adds the landed-but-still-blocked split
that none of those cuts make. Prior fill4 rows (git25/git36/git32 pulse studies) are cited as
cohorts, not rebuilt.

FILES: studies/git25-pulse-release-outcomes-wave6-1214.md (new, this file only)

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file answering the fill18 cycle394 git25 allocation: after an
  AGENT-PULSE `claimed`->`todo` release, what are the reclaim/land outcomes on the wave-6
  cohort - same-seat landing, other-agent landing, duplicate, still open, or landed-but-still-
  blocked - and which clock (reclaim, agent, or sweep) decides what a lead should expect?
  Done-when: question; method (row sets + time fields + bands); results table (n + medians/
  rates); ranked recipe with deciding numbers; limits/unscanned scope; >=5 dated citations;
  only this new file in the committed diff; full suite green.
- **BEST:** Reuse-after-audit, gap only. The pre-state lesson is already owned by
  `studies/git25-pulse-release-outcomes-1214.md` (2026-12-14: live holder 166 s to commit vs
  silent todo row routed at median 818.79 min) and `studies/pulse-revert-outcomes-1210.md`
  (2026-12-11/12: five claimed->todo flips, seat-matched landed 5/5). This file does not
  re-derive either; its gap is the wave-6 cohort: a per-row filing->landing ledger from row ids
  and landing commits, the landing-burst clock, the 4-row zero-open refill chain, and the
  landed-but-still-blocked outcome class (3/13) that a landing-only count hides.
- **DATA:** Tier B = this row's brief (probe 2026-12-14T11:17Z; 13-row landing window
  10:46-11:15Z; claimed34/todo8/blocked12; zero-open and blocked seat lists). Tier M =
  measured in this clone this run (`git log`/`git show` of the 13 landing commits, commit times
  in UTC, one file each, one commit per row id). Tier D = row-id decode (first 12 digits after
  `t_` as YYMMDDHHMMSS UTC) and stdlib interval arithmetic. Tier Bq = quoted from landed
  studies (the 10:33:02Z probe zero-open list). Wave-6 AGENT-PULSE stamps themselves are
  **NIC** in this clone (no board export; `burst/supervisor.py:102-106` `notes_of` drops the
  event `at`), and a repo-wide search for a 2026-12-14 10:30-11:20Z pulse stamp found none
  (0 hits); that gap is stated, not filled.
- **PLAN:** (1) stand-down check (slug absent, 0 commits); (2) tabulate the 13 wave-6 rows:
  row id -> filing (D), landing commit (M), filing->landing, form, files, commits naming the
  row, probe outcome; (3) score outcome classes and landing bursts; (4) measure the 4-row
  zero-open -> refill -> land chain from the 10:33:02Z probe; (5) contrast the three recorded
  pulse cohorts (C5, T4, 09:11 pair); (6) ranked recipe with deciding numbers; (7) brief CHECK,
  freshness, full suite; (8) commit only this file.
- **DONE-10/10:** file exists non-empty; `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5;
  question/method/results/ranked recipe/limits present; `tools/study_freshness_check.py`
  exits 0; full `python3 -m pytest -q` green; `git status` shows only this new file.

Stand-down: `git log --all --oneline -- studies/git25-pulse-release-outcomes-wave6-1214.md`
returned 0 lines and the path was absent before the first write (measured 2026-12-14T12:09Z).
`tools/test_study_door.py` is absent in this checkout (measured this run), so no door pass is
claimed and the 5-part note ships inside the deliverable, as in `studies/git36-pulse-to-landed-
lag-1214.md` (2026-12-14) precedent.

## Question

An AGENT-PULSE `claimed`->`todo` release is the mechanism that lets the next supervisor loop
re-claim a row: the seat loop claims only `todo`/`open` (`burst/supervisor.py:38`, `:612-613`),
and a refused claim still lets the seat work the row unclaimed (`:612-621`). So the release
does not by itself say whether the row will be reclaimed by the same seat, taken by another
agent, land, or stall.

Question: **on the wave-6 cohort, after the releases that emptied the 14 seats at the
2026-12-14T11:17Z probe, what actually happened - who landed, did a landing also recover the
row, and which clock decided when it landed?**

One-line answer: **13/13 wave-6 rows landed under their own seat and row id, 0 duplicates and
0 other-agent landings, but only 10/13 were recovered: git2, git21 and git24 landed a carrier
and were still in the blocked list at the next probe (3/13 = 23.1%). The landings came in three
sweeps (6 in 75 s, 4 in 35 s, 3 in 9 s; inter-sweep 815/852 s), and the 4 zero-open seats were
refilled 30-36 s after the 10:33:02Z probe and landed 1473-1514 s after filing - so a lead
should read a release outcome on two fields (landed commit + board clearance), not on the
pulse or the landing window.**

## Method

Row sets, time fields and bands (all dates/times UTC, 2026-12-14 unless stated; tiers as in the
STUDY note):

- **Set W - wave-6 landing cohort (n=13; B window + M commits + D row ids).** The brief names
  the 13 seats: git2, git5, git21, git22, git23, git24, git25, git26, git28, git29, git30,
  git49, git50, landed in the window 10:46-11:15Z (B). This run matched each seat to the single
  landing commit that names its row id (M): b1dcd76, e682907, 52ce711, 30ae4af, d1028e0,
  f8b0d92, 5fd90f1, 2298e59, 75acc2a, 39f6dae, 59bf04e, 23378e7, 931e4d5. Fields per row:
  `t(filed)` from the row id (D); `t(land)` = commit time (M); `filing->land` = t(land)-t(filed)
  (D); form = study file vs carrier test in the landed diff (M); files changed (M); number of
  commits in all refs naming that row id (M); probe outcome from the 11:17Z lists (B).
- **Set R - zero-open refill chain (n=4; Bq at 10:33:02Z + D + M).** Seats git5/git25/git49/
  git50 were `zero-open(excl.)` at the 10:33:02Z probe (Bq). Their next rows were filed
  10:33:32-38Z (D) and landed 10:58:11-46Z (M), giving `probe->refill` and `filing->land`.
- **Set C - recorded pulse cohorts, context only, never pooled.** C5 = the 2026-12-11
  claimed->todo batch, 5 flips in 6 s, seat-matched landed 5/5, median flip->land 5624 s,
  87.9% of it burst-off wait (`studies/pulse-revert-outcomes-1210.md`, 2026-12-11/12; quoted in
  `studies/git25-pulse-release-outcomes-1214.md`, 2026-12-14). T4 = a 2026-12-13T12:04:16Z
  pulse on a silent `todo` row, routed claims at median 818.79 min, 0/4 git-seat claims
  (`studies/git32-pulse-claim-lag-1214.md`, 2026-12-14). P2 = the 2026-12-14T09:11 pair:
  git36 L-same, pulse->SEEN 321 s and pulse->LANDED 1332 s; git20 censored >4601 s
  (`studies/git36-pulse-to-landed-lag-1214.md`, 2026-12-14).
- **Outcome classes (defined before counting):**
  - **L-same:** a landing commit names the row id under the row's own seat.
  - **L-other:** the row lands under another agent/seat.
  - **D (duplicate):** more than one commit names the same row id (double landing).
  - **U (open):** no landing commit and the row/seat is not in the probe's zero-open list.
  - **B (landed-but-blocked):** an L-same landing exists **and** the seat is in the next
    probe's blocked list - a landing that did not recover the row.
  - **Recovered:** L-same **and** zero-open at the next probe **and** not blocked.
- **Bands:** landing bursts are maximal runs whose consecutive commits are < 60 s apart; the
  gap between runs is the inter-burst interval. Filing cohorts are cut at the row-id hour
  (08:xx vs 10:xx). Medians are ordinary medians of the stated n; n=4 medians are labelled.
- **Unscanned scope:** wave-6 AGENT-PULSE and hub `claimed_at`/reclaim stamps; the hub LANDED
  note instant (the commit time is used as the landing proxy); per-row FIX/READY seconds; live
  session reads. No board export exists in this clone.

Mechanism anchors (read 2026-12-14): `CLAIM_STATUS = ('todo','open')`
(`burst/supervisor.py:38`) is why a `claimed`->`todo` flip is exactly a re-claim opportunity;
`AGENT_S = 60*60` (`:34`) bounds one turn; `notes_of` keeps `by` and `note` but drops the event
`at` (`:102-106`), which is why hub clocks are NIC; a refused claim (403) still works the row
unclaimed (`:612-621`), so a landing proves work continued, not which claim path carried it
(`studies/claim-lease-lifecycle-1210.md`, 2026-12-11).

## Results

### Set W - the 13 wave-6 rows, filing to landing (M/D), probe outcome (B)

| Seat | Row id | Filed (D) | Landing commit (M) | Filing->land (s) | Form | Files | Commits naming row | Probe outcome |
|---|---|---|---|---:|---|---:|---:|---|
| git2 | t_2612141022257c61cc | 10:22:25Z | b1dcd76 10:43:21Z | 1256 | study | 1 | 1 | **B** (blocked12) |
| git5 | t_2612141033327b169c | 10:33:32Z | e682907 10:58:46Z | 1514 | study | 1 | 1 | recovered |
| git21 | t_261214084339ebdc58 | 08:43:39Z | 52ce711 11:13:00Z | 8961 | carrier | 1 | 1 | **B** (blocked12) |
| git22 | t_26121408531338fad3 | 08:53:13Z | 30ae4af 10:44:13Z | 6660 | carrier | 1 | 1 | recovered |
| git23 | t_261214085315b8029f | 08:53:15Z | d1028e0 10:44:29Z | 6674 | carrier | 1 | 1 | recovered |
| git24 | t_261214082403818f8c | 08:24:03Z | f8b0d92 11:13:07Z | 10144 | carrier | 1 | 1 | **B** (blocked12) |
| git25 | t_261214103334806a91 | 10:33:34Z | 5fd90f1 10:58:18Z | 1484 | study | 1 | 1 | recovered |
| git26 | t_261214082405104828 | 08:24:05Z | 2298e59 11:12:58Z | 10133 | carrier | 1 | 1 | recovered |
| git28 | t_261214085317a77f0c | 08:53:17Z | 75acc2a 10:44:21Z | 6664 | carrier | 1 | 1 | recovered |
| git29 | t_261214085319f31ad4 | 08:53:19Z | 39f6dae 10:44:23Z | 6664 | carrier | 1 | 1 | recovered |
| git30 | t_261214085320635994 | 08:53:20Z | 59bf04e 10:44:36Z | 6676 | carrier | 1 | 1 | recovered |
| git49 | t_261214103336025625 | 10:33:36Z | 23378e7 10:58:39Z | 1503 | study | 1 | 1 | recovered |
| git50 | t_261214103338b66d52 | 10:33:38Z | 931e4d5 10:58:11Z | 1473 | study | 1 | 1 | recovered |

Aggregates (n=13, M/D): filing->land **median 6664 s (111.1 min), range 1256-10144 s**.
The cohort splits by filing hour into two groups that land in the *same* window:
08:24-08:53 filed (n=8) median **6675 s (111.25 min)**, range 6660-10144 s; 10:22-10:33 filed
(n=5) median **1484 s (24.73 min)**, range 1256-1514 s. The ratio of medians is 4.50x, yet both
groups finish inside the 29 m 46 s landing span - the earliest-filed row (git24, 08:24:03Z)
landed last (11:13:07Z) and the latest-filed (git2, 10:22:25Z) landed first (10:43:21Z), so
filing age does not order landings.

### Landing bursts (M): the sweep clock, not the pulse clock

| Burst | Commits (UTC) | n | Span (s) | Members |
|---|---|---:|---:|---|
| B1 | 10:43:21-10:44:36 | 6 | 75 | git2, git22, git28, git29, git23, git30 |
| B2 | 10:58:11-10:58:46 | 4 | 35 | git50, git25, git49, git5 |
| B3 | 11:12:58-11:13:07 | 3 | 9 | git26, git21, git24 |

Inter-burst gaps: B1->B2 = **815 s**, B2->B3 = **852 s** (median 833.5 s). Within-burst gaps are
2-8 s except B1's opening 52 s and B2's 21 s. All 13 landings fall in 1786 s (29 m 46 s), while
their filing->land values span 1256-10144 s (8.1x): the landing instant is gated by the sweep,
not by the row's age or by a per-row pulse.

### Outcome classes (n=13; brief B + M)

| Class | Definition | n | Rate |
|---|---|---:|---:|
| L-same | same-seat landing commit names the row id | 13 | 13/13 = 100% |
| D | more than one commit names the row id | 0 | 0/13 |
| L-other | another agent/seat lands the row | 0 | 0/13 |
| U | no landing and not zero-open at probe | 0 | 0/13 |
| B | landed, but seat still in blocked12 at 11:17Z | 3 | 3/13 = 23.1% (git2, git21, git24) |
| Recovered | landed and zero-open and not blocked at 11:17Z | 10 | 10/13 = 76.9% |

The three B rows were already blocked at the 10:33:02Z probe (`blocked11` = git2,10,13,14,16,
19,21,24,27,40,42, `studies/git25-pulse-release-outcomes-1214.md:36-41`, 2026-12-14) and are
still in `blocked12` at 11:17Z: **3/3 blocked before and after their landing**, even though
git2 landed at 10:43:21Z and git21/git24 at 11:13:00Z/11:13:07Z. Landing a carrier does not
clear a HELP original. Adjacent, not in the cohort: git1 (not blocked at 10:33, landed the
study commit 28b7bca at 10:35:21Z) is in `blocked12` at 11:17Z - the mirror case, a landing
immediately followed by a new block.

### Set R - zero-open -> refill -> land chain (n=4; Bq/D/M)

| Seat | State at 10:33:02Z probe (Bq) | Filing (D) | Probe->refill (s) | Landed (M) | Filing->land (s) | Probe->land (s) |
|---|---|---|---:|---|---:|---:|
| git5 | zero-open(excl.) | 10:33:32Z | 30 | 10:58:46Z | 1514 | 1544 |
| git25 | zero-open(excl.) | 10:33:34Z | 32 | 10:58:18Z | 1484 | 1516 |
| git49 | zero-open(excl.) | 10:33:36Z | 34 | 10:58:39Z | 1503 | 1537 |
| git50 | zero-open(excl.) | 10:33:38Z | 36 | 10:58:11Z | 1473 | 1509 |

Medians: probe->refill **33 s** (range 30-36); filing->land **1493.5 s** (range 1473-1514);
probe->land **1526.5 s** (range 1509-1544). Four of four were refilled inside one minute of the
probe and four of four landed in the same burst (B2). The leader's controllable interval is the
33 s refill lag; the 25-min remaining leg is work plus the sweep.

### Contrast with the recorded pulse cohorts (context, not pooled)

| Cohort | Pre-state | n | Outcome | Deciding lag |
|---|---|---:|---|---:|
| C5 (2026-12-11 claimed->todo batch) | claimed, released | 5 | seat-matched landed 5/5 | flip->land median 5624 s; 87.9% burst-off |
| P2 git36 (2026-12-14T09:11:52Z) | claimed, live holder | 1 | L-same | pulse->SEEN 321 s; ->LANDED 1332 s |
| P2 git20 (2026-12-14T09:11:45Z) | claimed, row id NIC | 1 | censored U/X | >4601 s to HEAD |
| T4 (2026-12-13T12:04:16Z) | todo, silent | 4 | routed claims (0/4 git) | pulse->claim median 818.79 min |
| Wave-6 (2026-12-14) | zero-open/blocked seats refilled | 13 | L-same 13/13; recovered 10/13; B 3/13 | filing->land median 6664 s; all in 1786 s |

Wave-6 is the same-seat shape of C5 (13/13 vs 5/5) at a much tighter landing span (1786 s), and
it adds the case the earlier cuts could not see: a landing can coexist with a still-blocked row
(B 3/13). T4 remains the opposite pre-state (silent todo -> routed, 818.79 min), so no single
pulse clock fits both.

## Deciding numbers

1. **Same-seat landing is near-total, and duplication is zero.** 13/13 rows landed under their
   own seat and row id; 0/13 have a second commit naming the row; every landing changed exactly
   1 file (M). A release did not split a row across holders in this cohort.
2. **A landing is not a recovery.** 3/13 (23.1%) landed and were still in `blocked12` at the
   next probe (git2, git21, git24); all 3 were in `blocked11` at 10:33:02Z, so the block
   survived the landing 3/3. Counting the 13-row landing window as "13 recovered" overstates
   recovery by 30% (13 vs 10).
3. **The sweep owns the landing instant.** 13 landings in 3 bursts (6 in 75 s, 4 in 35 s, 3 in
   9 s; inter-burst 815/852 s, median 833.5 s), total span 1786 s, against filing ages of
   1256-10144 s. A row queued behind a sweep waits ~one inter-burst interval (median 833.5 s),
   not the difference in filing age.
4. **Refill is the fast, controllable leg.** Zero-open at 10:33:02Z -> row filed 30-36 s later
   (median 33 s) -> landed 1473-1514 s after filing (median 1493.5 s). Four of four followed
   the chain; the refill is 2.2% of probe->land.
5. **The pulse stamp is the least informative field.** No wave-6 pulse stamp exists in this
   clone (0 hits for a 10:30-11:20Z stamp; hub note `at` dropped). The two-field record (landed
   commit + next-probe clearance) classifies all 13 rows; the pulse alone classifies none.

## Ranked recipe: reading a claimed->todo release outcome (first = do first; winner named)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable next
wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an
unchanged repeat (S02). Totals /25; ties break on G.

| Rank | Rule | G | M | D | C | N | Total |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 (WINNER) | **Score every release on two fields: (a) landed = a same-seat commit naming the row id; (b) recovered = zero-open AND absent from the blocked list at the next probe. Report L-same / B / D separately; never call a landing a recovery.** Deciding numbers: wave-6 L-same 13/13, D 0/13, but B 3/13 (git2,git21,git24, blocked before and after; 13-vs-10 recovery overcount = 30%); the same check reads C5 5/5 seat-matched and the 09:11 git36 L-same, so it spans cohorts. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Refill a zero-open seat in the same loop; do not wait for a pulse to re-offer it.** Deciding numbers: 10:33:02Z zero-open -> filing 30-36 s later (median 33 s, n=4, 4/4); probe->land median 1526.5 s. The refill is the only leg the lead controls; the pulse is not needed to trigger it. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Judge release->land against landing bursts, splitting at the commit: report t(commit) to the burst it caught vs the gap to the next burst, and never read filing->land as seat speed.** Deciding numbers: inter-burst median 833.5 s (815/852 s); 13 rows of age 1256-10144 s land in one 1786 s span; the earliest-filed row landed last and the latest-filed first. | 4 | 5 | 5 | 4 | 4 | **22** |
| 4 | **Log per row: pulse_at, pre-flip status, holder-live verdict, reclaim_at, commit_at, and next-probe state; join on row id.** Deciding numbers: wave-6 pulse/reclaim stamps are NIC (0 hits; `notes_of` drops `at`), so today's outcome is decidable only from row ids + commits + probe lists; without the log the next wave inherits the same censoring. | 5 | 5 | 3 | 4 | 4 | **21** |
| 5 (REJECTED) | **Count the landing window as recovery, or auto-reassign on the pulse stamp.** Deciding numbers against: 3/13 landed rows stayed blocked (23.1%); a live holder's commit can arrive in 166 s (pulse study) while a silent todo row routes at 818.79 min (T4), so one pulse clock mixes opposite pre-states and auto-reassign risks two holders on one row (flip/re-claim is mechanical, `burst/supervisor.py:38,612-613`). | 1 | 2 | 3 | 5 | 1 | **12** |

**Winner: rule 1.** It is the only rule that separates "landed" from "recovered" before the
next wave spends anything, and the wave-6 numbers make the gap concrete (13 landings, 10
recoveries, 3 blocked). Rule 2 makes the fast leg explicit (33 s refill); rule 3 stops the lead
from blaming a seat for a sweep wait (median 833.5 s); rule 4 makes the next measurement a
count instead of a harvest. Falsifiable check for the winner: on the next wave, if rows that
land a same-seat commit drop off the blocked list at the same probe far more often than they
stay, the two-field split can be collapsed; if 2+ rows land and stay blocked again, rule 1 is
confirmed and the overcount is structural.

## Limits and unscanned scope

- **L1. Wave-6 pulse stamps are NIC.** No 2026-12-14 pulse timestamp in the 10:30-11:20Z window
  exists in this clone (search run this round, 0 hits); the brief supplies the landing window
  and the 11:17Z probe lists only. This study measures the outcome side and uses the
  10:33:02Z probe's zero-open list as the one recorded release-side state; it does not claim a
  pulse time for any of the 13 rows.
- **L2. Reclaim is inferred, not stamped.** The landing commit proves the same seat worked and
  landed the row; whether it re-claimed after a release or worked unclaimed (403 path,
  `burst/supervisor.py:612-621`) is unobservable here. "L-same" is a landing class, not a
  reclaim time.
- **L3. Row-id decode is a tier-D assumption.** Filing times come from the first 12 digits after
  `t_`. It reproduces two independent published filings (git36 row `t_261214080618b5b3cc` ->
  08:06:18Z, `studies/git25-pulse-release-outcomes-1214.md:78`; the prior git25 row
  `t_261214103334806a91` -> 10:33:34Z against a 10:33:02Z probe). A mis-decoded id would move a
  delta, never the landing/outcome counts.
- **L4. Landing proxy.** Commit time (M) is used as the landing instant; the hub LANDED note
  time is NIC. The brief's window (10:46-11:15Z) and the measured commits (10:43:21-11:13:07Z)
  differ by up to ~3 min, so window statements are approximate and commit deltas exact.
- **L5. Probe lists are tier B, and two probes are mixed with labels.** The 10:33:02Z counts
  come from the prior study (Bq); the 11:17Z counts from this brief (B). No flow identity is
  drawn across the 44 min between them; board movement is quoted, not attributed solely to the
  13 landings.
- **L6. n=13, one cohort, landed-only.** 13 is a count of landings, not a fleet rate; there is
  no control group. The B class depends on the brief's blocked list at 11:17Z; a seat that
  cleared before that instant would be misread, and a live board read is unavailable here.
- **L7. Form is confounded with filing cohort.** The 5 study-form rows are all in the 10:22-10:33
  filing group and the 8 carrier-form rows all in the 08:24-08:53 group, so no causal claim is
  made about form and speed; the split is reported as a cohort description only.
- **L8. Sibling scopes.** git30-wave6 owns FIX->LANDED legs/rounds (its wave-6 per-row seconds
  are also NIC); git21/git24 own HELP escape; git23/git26/git49 own their timing cuts. This file
  cites them as boundaries and does not repeat their tables. The git30 wave-6 study is cited
  from its burst ref (39d71ec, 11:47:37Z), not from this branch.
- Fleet repo only; one study file; no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days, method within 2
years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (t_2612141134388f450a, SL-GOAL fill18 cycle394): 13 landings git2,5,21,22,23,24,25,26,28,29,30,49,50 at 10:46-11:15Z; probe 11:17Z claimed34/todo8/blocked12; zero-open and blocked12 lists | 2026-12-14 | data (0 d) | Set W row set, probe outcome classes |
| S2 | Measured this run: `git show` of b1dcd76, e682907, 52ce711, 30ae4af, d1028e0, f8b0d92, 5fd90f1, 2298e59, 75acc2a, 39f6dae, 59bf04e, 23378e7, 931e4d5: commit times 10:43:21-11:13:07Z, 1 file each, 1 commit naming each row; git1 28b7bca 10:35:21Z | 2026-12-14 | tool (0 d) | Landing instants, form, files, duplicate count |
| S3 | `studies/git25-pulse-release-outcomes-1214.md` (prior fill4 study): 10:33:02Z probe claimed20/todo32/blocked11; zero-open(excl.) git5/25/49/50; C5 and T4 numbers | 2026-12-14 | tool (0 d) | Set R release state, context cohorts |
| S4 | `studies/git36-pulse-to-landed-lag-1214.md`: git36 pulse 09:11:52Z -> SEEN 321 s -> LANDED 1332 s; batch windows | 2026-12-14 | tool (0 d) | P2 L-same contrast, sweep-wait decomposition |
| S5 | `studies/pulse-revert-outcomes-1210.md`: five claimed->todo flips 2026-12-11T00:40:33-39Z, seat-matched landed 5/5, median flip->land 5624 s, 87.9% burst-off; scan 2026-12-12 | 2026-12-11 / 12 | tool (3 d) | C5 cohort |
| S6 | `studies/git32-pulse-claim-lag-1214.md`: 2026-12-13T12:04:16Z pulse on a silent todo row, routed claims median 818.79 min, 0/4 git-seat claims | 2026-12-14 | tool (0 d) | T4 cohort, pre-state contrast |
| S7 | `studies/claim-lease-lifecycle-1210.md`: claimed->todo flip/re-claim pair is the pulse mechanically; 2026-12-10 48-row flip wave; no claim TTL | 2026-12-11 | method (1 d) | Mechanism anchor |
| S8 | `burst/supervisor.py:34` (AGENT_S 3600 s), `:38` (CLAIM_STATUS todo/open), `:102-106` (notes_of drops `at`), `:612-621` (works unclaimed on 403) | 2026-12-09 / 14 | tool (5 d) | Mechanism, NIC boundary |
| S9 | `studies/git30-fix-landed-recovery-wave6-1214.md` on ref `burst/t_26121411344549c20c`, commit 39d71ec, 2026-12-14T11:47:37Z: wave-6 per-row FIX/READY/LANDED seconds NIC; owns ground-location path | 2026-12-14 | tool (0 d) | Sibling scope boundary |
| S10 | `studies/git25-refill-lag-wave-1214.md`: on-day probes 08:52:39Z claimed20/todo16/blocked11 and 09:35:45Z claimed44/todo12/blocked11 | 2026-12-14 | tool (0 d) | Probe context, tier discipline |

In-threshold tally: 10 dated sources, 2026-12-09 to 2026-12-14 (all within 60 days for tool
sources and 2 years for the method source). Proven math (flagged, not counted): ordinary
medians/ratios of stated n, stdlib `datetime` interval arithmetic, row-id decoding - all
recomputed this run.

## CHECK

`test -f studies/git25-pulse-release-outcomes-wave6-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git25-pulse-release-outcomes-wave6-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git25-pulse-release-outcomes-wave6-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file (the pre-existing harness
`opencode.json` edit is left unstaged and uncommitted).

## FILES

- studies/git25-pulse-release-outcomes-wave6-1214.md (new, this file only)
