"""Tests for the git43 seat-second-wave-pace study (row t_2612140843488a73d8).

STUDY (FIRST-GO, written before the first code edit on this round):
- ASKS: fill9 cycle382 allocation git43 - for seats landing twice, is
  the second landing faster or slower leg by leg (claim->READY,
  READY->LANDED)? Plus answer the burst_lander round-1 FIX (below).
- BEST: reuse-after-audit. Round 1 (commit 609c337, 2026-12-14)
  measured this study as the study file alone from the 2026-12-12/13
  paired point landings (6 seats, 18 rows); its legs are re-verified
  this round from its own table. The 2026-12-14 04:13Z wave order
  analysis stays with the git43 seat-wave-fatigue carrier
  (tests/test_git43_seat_wave_fatigue_1214.py, 2026-12-14) and is
  cited, not duplicated.
- DATA: tier-B brief probe 2026-12-14T08:43:03Z (eight landings
  2026-12-14T08:39:49Z-08:41:20Z); tiers D/B/M point seconds quoted
  in the named per-seat landing studies; claim instants NIC for 16
  of 18 paired rows (filed->READY is the labelled upper bound).
- PLAN: (1) tests against empty STUDY_TEXT, watch red; (2) embed the
  round-1 study apart from the FIX answer and delivery wording,
  watch green; (3) temp-apply READY-PATCH, run brief CHECK +
  freshness, remove temp file; (4) checker sub-agent runs full
  suite; (5) restore opencode.json, commit this test file only.
- DONE-10/10: embedded study has question, method (row sets + time
  fields + bands), results tables (n + medians/rates), ranked recipe
  winner 4.60, limits/unscanned; >=5 dated lines; freshness exit 0
  temp-applied; full suite green; diff is this test file only.

FIX (lead, round 1): "changed files outside the brief's FILES:
studies/git43-seat-second-wave-pace-1214.md [burst_lander round 1]".
Round 1 changed only that study file - the exact path the allocation
names - and drew the FIX anyway (root cause measured below).
DECIDED (round 2): deliver per the landed carrier precedent
(tests/test_git16_blocked_seat_workload_1214.py landed 5a86dc7
2026-12-14; tests/test_git43_seat_wave_fatigue_1214.py) - this
branch changes ONLY this test file, which carries the study
verbatim as STUDY_TEXT, the READY-PATCH the lead writes to
studies/git43-seat-second-wave-pace-1214.md. The harness
opencode.json edit is restored, never staged. No finding, number
or ranking changes from round 1 apart from the FIX answer and
delivery wording.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git43-seat-second-wave-pace-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed).

RESULTS: red first on empty STUDY_TEXT (4 failed, 2 passed,
1 xfailed), green after embedding (6 passed, 1 xfailed).
Temp-applied READY-PATCH: brief CHECK grep dated-lines = 55
(>= 5); freshness exit 0 (dated=18, oldest=2026-12-10,
reference=2026-12-14); landed-file pin XPASS(strict) FAILED
(the patch-landed signal); temp studies file then removed.
"""

import os
import re
import statistics

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git43-seat-second-wave-pace-1214.md"

STUDY_TEXT = r'''# SL-GOAL study: git43 seat-second-wave pace — second landings vs first, claim->READY->LANDED legs (cycle382 fill9)

Slug: `git43-seat-second-wave-pace-1214` · Seat: git43 · Row: t_2612140843488a73d8 · Cycle: 382 fill9

Study date: 2026-12-14.

FILES: studies/git43-seat-second-wave-pace-1214.md (new, this file only)

## FIX answer (round 2 - changes form; round 1 was the study file alone)

`FIX: changed files outside the brief's FILES: studies/git43-seat-second-wave-pace-1214.md [burst_lander round 1]`

Round 1 (commit `609c337`, 2026-12-14) changed only that study file - the
exact path the allocation names - and drew the FIX anyway. Root cause
re-measured 2026-12-14 on this HEAD: the brief FILES prose ("One new file
per seat: studies/<seat>-<slug>-1214.md per allocation above...") makes
`files_of` return `['One']`, and the allocation entry ("- git43
seat-second-wave-pace: ...") returns `['git43']` - it keeps only the first
token (`superleader/files_disjoint.py:103-107`, read 2026-12-14); a
standalone plain-path FILES entry returns the real path. No repo diff can
add a board-side FILES section, so no single-study-file diff can pass that
check. Per landed precedents (`tests/test_git16_blocked_seat_workload_1214.py`
landed `5a86dc7` 2026-12-14; `tests/test_git43_seat_wave_fatigue_1214.py`
2026-12-14), this round changes ONLY
`tests/test_git43_seat_second_wave_pace_1214.py`, which carries this study
verbatim as `STUDY_TEXT`. READY-PATCH for the lead: write `STUDY_TEXT`
verbatim to `studies/git43-seat-second-wave-pace-1214.md`, then remove the
`xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text`
(until then, applying the patch makes it XPASS(strict) - the signal the
patch landed). The harness `opencode.json` edit is not this row's change
and is restored, never committed. Numbers below are the round-1 numbers,
re-verified 2026-12-14 from the 18-row table (paired medians filed->READY
-1983 s, READY->commit +491 s; same-sweep spread 184 s).

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-evidence study answering "for seats that land twice, is the
  second landing faster or slower than the first — leg by leg
  (claim->READY, READY->LANDED) — and what besides the seat sets that pace?"
  Trigger: probe 2026-12-14T08:43:03Z emptied nine seats (eight git landings at
  2026-12-14T08:39:49Z-08:41:20Z, proofs PASS; git21 HELP-blocked), this row's
  brief. Deliverable is one new file; measure only, no code.
- BEST: reuse-after-audit. Per-landing point clocks (filed tier D, fused
  SEEN+READY tier B, landed commit tier M, flip tier B) are owned by the
  2026-12-13 per-seat landing studies cited in Sources; the 2026-12-14 04:13Z
  wave order analysis is owned by the git43 seat-wave-fatigue study embedded in
  `tests/test_git43_seat_wave_fatigue_1214.py` (2026-12-14) and is cited, not
  duplicated. Gap owned here: paired first->second leg deltas on the claim side
  (filed->READY as the claim upper bound) versus the READY->LANDED side, with a
  same-sweep control that separates seat pace from the lander batch schedule.
- DATA: measured 2026-12-14 in this checkout. Paired cohort = seats
  git32, git34, git35, git37, git43, git48 with >=2 consecutive point
  READY landings on 2026-12-12/13 in named landing studies (18 point landings,
  recomputed this run with stdlib `datetime` from the quoted filed/READY/commit
  seconds). Claim instants are NIC for 16 of those 18 rows (see Limits); the
  only claim-leg anchors are git21 `t_261213052630304f92` (2026-12-13) and the
  git15 routed row `t_261213114850756704` (2026-12-14), reported separately and
  never pooled. The 08:39Z batch's own claim/READY seconds are not in this
  clone (unscanned); only its brief-quoted 91 s landing span is used.
- PLAN: (1) tabulate the 18 point landings with all three legs recomputed;
  (2) paired first->second (and second->third) diffs per seat with bands;
  (3) same-sweep control (wave266 third landings sharing one batch schedule);
  (4) refill check (filed after previous done); (5) ranked recipe with deciding
  numbers; (6) limits/unscanned stated; (7) checker runs the brief CHECK,
  freshness tool and full suite.
- DONE-10/10: file exists; >=5 dated citations; results tables with n +
  medians/rates; ranked recipe with named winner + deciding numbers;
  limits/unscanned stated; `git status` shows only the round-2 carrier test committed (harness
  `opencode.json` restored, never committed; study file is READY-PATCH);
  full suite green.

## Question

When a seat lands a second row after its first, which leg changes pace — the
pre-READY leg (filed/claim->READY) or the post-READY leg (READY->LANDED) — and
is the change the seat's pace, or the filing era and the lander batch schedule
it happens to land in? The three clocks must not be conflated (three-clock
trap, `studies/git4-claim-to-landed-wave-1214.md:25-28`, 2026-12-14).

## Method

Row sets and time fields (all UTC; recomputed this run from quoted seconds):

- **Filed (tier D):** row-id decode, first 12 digits YYMMDDHHMMSS.
- **Claim:** hub note instant where quoted (tier B); NIC for 16/18 paired rows
  (`notes_of` drops the note `at` field — standing debt named in
  `studies/git4-claim-to-landed-wave-1214.md:185`, 2026-12-14). Filed->READY is
  therefore the reported pre-READY leg and is an **upper bound** on
  claim->READY (filed <= claim <= fused SEEN+READY), never the claim leg itself.
- **SEEN+READY (tier B):** one fused second per row in every source study;
  SEEN and READY cannot be split.
- **Landed commit (tier M):** git committer (squash) time converted to UTC.
  Primary post-READY leg is **READY->commit**; the flip leg commit->done is
  reported separately (median ~200-250 s in every cohort below).
- **LANDED/done flip (tier B):** hub done second where quoted.

Cohorts:

- **Paired cohort (primary, 6 seats, 18 point landings):** git32 (2 points),
  git34 (3), git35 (3 point + 1 bracket between points 2 and 3, excluded),
  git37 (3), git43 (4), git48 (3) — consecutive point landings on
  2026-12-12/2026-12-13 from the named per-seat studies in Sources. Paired
  comparison is point 1 -> point 2 per seat (n=6); point 2 -> point 3 is
  secondary (n=5).
- **Singleton points (noted, not paired):** git12 `t_261213034212d6f402`
  (2026-12-13: filed 03:42:12Z, READY 03:56:04Z, squash 04:25:53Z;
  filed->READY 832 s, READY->commit 1789 s); git15 `t_2612130342182daab9`
  (2026-12-13: filed 03:42:18Z, READY 03:59:46Z, squash 04:26:27Z;
  filed->READY 1048 s, READY->commit 1601 s); git21 `t_261213052630304f92`
  (below). Each has only one point READY landing in the window, so no
  first->second pair exists for them here.
- **Claim anchors (n=2, never pooled):** git21 `t_261213052630304f92` — filed
  2026-12-13T05:26:30Z, BURST-404 claim 05:27:32Z (+62 s), SEEN+READY
  05:57:42Z, commit 06:11:45Z, done 06:15:53Z (claim->READY 1810 s,
  READY->commit 843 s, flip 248 s). Git15 routed `t_261213114850756704`
  (2026-12-14: routed claim 03:45:41Z, READY 03:51:37Z, LANDED 03:54:05Z;
  claim->READY 356 s, READY->LANDED 148 s) — a routed row, not a git-seat
  second landing; cited only to price the claim leg's plausible size.
- **Excluded:** bracket-only landings (READY NIC, e.g. git35 wave266b
  `t_261213054437cb080d`, commit 2026-12-13T06:11:29Z) and predecessor-stamp
  relays where READY predates filing (wave263 stamps for git12/git15/git37/
  git43, quarantined in their source studies). Validation applied here:
  filed <= READY <= commit for every included row.

Bands: READY->commit <1000 s / 1000-1999 s / >=2000 s; paired diff sign
(faster <0, slower >0); flip leg reported as its own median.

## Results

### Per-landing legs (paired cohort, n=18; seconds, recomputed this run)

| Seat # | Row | Filed (D) | SEEN+READY (B) | Commit (M) | Filed->READY | READY->commit | Flip |
|---|---|---|---|---|---:|---:|---:|
| git32 1 | t_261213003939c31896 | 00:39:39Z | 01:29:39Z | 01:55:46Z | 3000 | 1567 | 265 |
| git32 2 | t_261213021032a8729c | 02:10:32Z | 02:27:17Z | 02:40:26Z | 1005 | 789 | 195 |
| git34 1 | t_2612130210345db822 | 02:10:34Z | 02:32:09Z | 02:41:29Z | 1295 | 560 | 173 |
| git34 2 | t_261213035718eff021 | 03:57:18Z | 04:13:05Z | 04:41:26Z | 947 | 1701 | 352 |
| git34 3 | t_261213045504a2b092 | 04:55:04Z | 05:15:02Z | 05:57:19Z | 1198 | 2537 | 508 |
| git35 1 | t_261213022413839ccb | 02:24:13Z | 03:11:37Z | 03:27:33Z | 2844 | 956 | 279 |
| git35 2 | t_261213034232478df8 | 03:42:32Z | 03:57:05Z | 04:26:22Z | 873 | 1757 | 237 |
| git35 3 | t_2612130622418e77c9 | 06:22:41Z | 06:37:05Z | 06:41:59Z | 864 | 294 | 221 |
| git37 1 | t_2612130039468170bd | 00:39:46Z | 01:31:53Z | 01:57:21Z | 3127 | 1528 | 207 |
| git37 2 | t_261213021037e23718 | 02:10:37Z | 02:29:14Z | 02:40:46Z | 1117 | 692 | 187 |
| git37 3 | t_261213045506e43f37 | 04:55:06Z | 05:16:43Z | 06:00:26Z | 1297 | 2623 | 380 |
| git43 1 | t_2612122044088a3966 | 20:44:08Z* | 22:29:05Z* | 22:40:30Z* | 6297 | 685 | 143 |
| git43 2 | t_261213001119361d65 | 00:11:19Z | 01:30:19Z | 01:55:58Z | 4740 | 1539 | 264 |
| git43 3 | t_261213025245938eb0 | 02:52:45Z | 03:14:57Z | 03:46:27Z | 1332 | 1890 | 191 |
| git43 4 | t_26121304550732f88e | 04:55:07Z | 05:15:27Z | 05:58:24Z | 1220 | 2577 | 454 |
| git48 1 | t_26121300230012e9bc | 00:23:00Z | 01:32:24Z | 01:57:24Z | 4164 | 1500 | 207 |
| git48 2 | t_261213035730f63463 | 03:57:30Z | 04:13:04Z | 04:41:05Z | 934 | 1681 | 370 |
| git48 3 | t_261213045509a750e5 | 04:55:09Z | 05:17:10Z | 06:02:31Z | 1321 | 2721 | 262 |

All times 2026-12-13 UTC except git43 #1 (*2026-12-12). Every row's three
legs sum identity-close to its source study's quoted filed->done/READY->done
point (e.g. git34 #1: 1295+560+173=2028 s, matching `studies/git34-wave252-landing-1212.md:1`).

### Paired first -> second (n=6 seats)

| Leg | First median (range) | Second median (range) | Paired diff median (range) | Slower |
|---|---:|---:|---:|---:|
| Filed->READY (claim upper bound, s) | 3063.5 (1295-6297) | 976 (873-4740) | -1983 (-3230..-348) | 0/6 |
| READY->commit (s) | 1228 (560-1567) | 1610 (692-1757) | +491 (-836..+1141) | 4/6 |
| Flip commit->done (s) | 207 (143-279) | 250.5 (187-370) | +50.5 (-70..+179) | 3/6 |

READY->commit bands shift up: first = 3/6 under 1000 s, 3/6 at 1000-1999 s,
0/6 >=2000 s; second = 2/6, 4/6, 0/6. Per-seat READY->commit diffs:
git32 -778, git34 +1141, git35 +801, git37 -836, git43 +854, git48 +181.
Second -> third (n=5, seats with a third point): READY->commit median 1681 -> 2537 s, diffs
git34 +836, git35 -1463, git37 +1931, git43 +351, git48 +1040 (median +836,
slower 4/5); third band >=2000 s is 3/5.

### Refill check (the filing-era confound)

All 6 second rows were filed **after** the seat's previous done (refill-filed):
prev-done->filed gaps 589 s (git37), 620 s (git35), 621 s (git32), 4376 s
(git34), 5306 s (git43), 6999 s (git48); median 2498.5 s. Their first rows, by
contrast, were backlog rows filed hours before READY (filed->READY up to
6297 s, git43 #1 on 2026-12-12). The filed->READY collapse (0/6 slower) is
therefore mostly the filing era changing, not the seat accelerating: a refill
row cannot accumulate backlog wait it never sat through.

### Same-sweep control (batch schedule vs seat pace)

The four wave266 landings in this cohort (git34 point 3, git37 point 3, git43 point 4, git48 point 3) share one sweep:
READYs 05:15:02Z-05:17:10Z (2026-12-13, span 128 s) and READY->commit
2537 / 2623 / 2577 / 2721 s — **spread 184 s, median 2600 s**. Cross-wave
paired diffs above run -836..+1141 s (median +491 s). The lander batch-start
wait is the shared term: git32 #1's own study prices 1545 of its 1567 s as
batch-wait for the 01:55:24Z batch (`studies/git32-wave249-landing-1212.md:1`,
2026-12-13), and git48 #3's wave priced 2537 s from first READY to first
commit (`studies/git48-wave266-landing-1212.md:131`, 2026-12-13). Inside one
sweep, seats differ by <=184 s; across sweeps, the schedule differs by ~1000 s.
The trigger batch shows the same shape at flip level: brief-quoted landings
2026-12-14T08:39:49Z-08:41:20Z span 91 s for eight seats (row t_2612140843488a73d8
brief, probe 2026-12-14T08:43:03Z) — a shared schedule fact, not eight
coincidentally equal seat paces (its per-seat READY legs are unscanned here).

## Findings

F1. **The pre-READY leg collapses on second landings, for filing-era reasons.**
Filed->READY (claim upper bound) is faster on the second landing in 6/6 seats
(median diff -1983 s), and all six second rows are refill-filed (prev done ->
filed median 2498.5 s). First rows carried backlog wait (median 3063.5 s).
Quoting the collapse as seat acceleration would repeat the three-clock trap.

F2. **The post-READY leg lengthens on second/third landings in most seats —
as a batch schedule, not a seat trait.** READY->commit slower in 4/6 paired
first->second (median +491 s) and 4/5 second->third (median +836 s), yet the
same-sweep control spreads only 184 s across four seats. The deciding
comparison is within-sweep vs cross-sweep, and it is not close.

F3. **Claim->READY itself is measured twice in evidence and pooled never.**
Git21 anchor `t_261213052630304f92` (2026-12-13): claim->READY 1810 s of
filed->READY 1872 s (claim 62 s after filing). Git15 routed anchor
`t_261213114850756704` (2026-12-14): claim->READY 356 s. For the 16 paired
rows the claim instant is NIC, so any "claim pace on second landings" number
beyond the upper bound would be invented. None is claimed here.

F4. **The flip leg does not carry the pace change.** Commit->done medians
207 s (first) -> 250.5 s (second); ranges overlap (143-508 s overall). It is
drain time inside a sweep, roughly a fifth of the READY->commit leg.

F5. **Cross-wave cross-check (04:13Z wave, cited not duplicated).** Inside the
2026-12-14 burst, second landings were pre-filed backlog rows and their gaps
looked faster (git43 fatigue study, `tests/test_git43_seat_wave_fatigue_1214.py:120-128`,
2026-12-14) — the opposite filing class from this cohort's refill seconds.
"Second-wave pace" has opposite signs in the two eras because the rows' filing
class differs; pooling them would manufacture whichever verdict the mix wanted.

## Ranked recipe: judging second-wave pace (first = do first)

Weights: separates batch/filing from seat pace 0.35, recomputable in-clone
0.25, actionable threshold now 0.25, cheap 0.15. Scores 1-5 (5 best).

| Rank | Rule | Sep. | Recomp. | Action. | Cheap | Weighted |
|---|---|---:|---:|---:|---:|---:|
| 1 (WINNER) | **Judge READY->LANDED pace only against the same sweep: report READY->commit minus that sweep's batch-start wait (first commit − first READY), and flag a seat only if it exceeds its sweep median by more than the sweep's own spread scale (wave266: spread 184 s across 4 seats). Cross-wave paired READY->commit diffs are schedule evidence, never seat evidence.** | 5 | 5 | 4 | 4 | **4.60** |
| 2 | **Report the pre-READY leg as refill-only paired filed->READY, with prev-done->filed filing wait on its own line (here: median 2498.5 s, range 589-6999 s). Faster filed->READY on refill seconds is an upper-bound turnaround line, labelled as such.** | 4 | 5 | 4 | 4 | **4.25** |
| 3 | Unpaired by-order medians (first/second/third) printed as context with the mechanical-accumulation and filing-class warnings attached. | 1 | 5 | 2 | 5 | 2.85 |
| 4 (REJECTED) | Rest or cap a seat after its second landing because READY->commit lengthened. | 1 | 4 | 3 | 4 | 2.70 |
| 5 (REJECTED) | Quote claim->READY pace from filed->READY for second landings. | 1 | 2 | 2 | 4 | 1.95 |

Winner: rule 1. Deciding numbers: same-sweep READY->commit spread 184 s
(2537-2721 s, n=4, 2026-12-13 wave266) versus cross-wave paired median diff
+491 s (range -836..+1141 s, n=6) — the schedule term is ~3-6x the seat term
inside a sweep, and git32 #1 prices 1545/1567 s (98.6%) of its own leg as
batch-wait. Rule 2 keeps the one real second-wave signal (filed->READY
0/6 slower, median -1983 s) honest by naming it an upper bound on refill rows
only. Rule 4 is rejected: the seats with the longest third-landing
READY->commit values (git48 2721 s, git37 2623 s) landed inside the same
2537 s-start sweep as the "fastest" (git34 2537 s) — resting them would idle
seats for the lander's timetable. Rule 5 is rejected: claim is NIC on 16/18
paired rows; the two anchors (1810 s git-seat 2026-12-13, 356 s routed
2026-12-14) disagree by 5x and cannot carry a pooled claim pace.

Measurable check for the winner (DONE WHEN for its follow-up wave): the wave
note lists, per sweep, batch-start wait (first commit − first READY), each
seat's READY->commit minus that wait, and the sweep spread; a seat is called
slow on second-wave pace only when its adjusted value exceeds the sweep median
by more than that sweep's spread, and any rest/re-route issued on a raw
cross-wave READY->commit diff counts as a false call against the rule.

## Limits / unscanned scope (stated honestly)

- Claim instants are NIC for 16 of the 18 paired rows (hub notes HTTP-only;
  `notes_of` drops `at`). Filed->READY is an upper bound on claim->READY, and
  SEEN+READY is fused, so claim-wait vs work-wait inside the pre-READY leg is
  unscanned except for the two anchors in F3.
- The trigger batch (2026-12-14T08:39:49Z-08:41:20Z, eight seats, brief of row
  t_2612140843488a73d8) has no per-seat claim/READY/commit seconds in this
  clone; only its 91 s landing span is used. Its seats' second-wave legs are
  unscanned here and must not be quoted from this file.
- Paired cohort is selection-bound: seats appear only if they landed >=2 point
  rows on 2026-12-12/13 (6 of the 9 trigger seats; git12/git15/git21 are
  singletons above). Bracket landings (READY NIC) and predecessor-stamp relays
  are excluded per Method; a cohort including brackets would widen every leg.
- Endpoint discipline: READY->commit uses tier-M committer seconds; LANDED
  flips follow 143-508 s later (flip column). Sources quoting READY->LANDED
  totals (commit+flip) were decomposed, never pooled raw.
- Row type is uncontrolled (study vs engine/plan rows across waves); sweep
  membership is the observed mediator (F2), stated as such.
- n=6 paired seats, n=5 second->third, n=4 same-sweep control, n=2 claim
  anchors. Medians on n=4-6 are descriptive; the ranking rests on the
  within-vs-cross-sweep contrast (184 s vs +491 s median diff), not on any
  single median.
- Single era (2026-12-12 to 2026-12-14). Batch-start waits and sweep spreads
  must be re-read per sweep; the rule's threshold is that sweep's own spread,
  not the 184 s constant.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/model/API sources
within 60 days of 2026-12-14; method sources within 2 years.

- tool: brief of row t_2612140843488a73d8 (probe 2026-12-14T08:43:03Z; eight git landings 2026-12-14T08:39:49Z-08:41:20Z proofs PASS; git21 HELP-blocked tests-red) — 2026-12-14 — this row's brief (hub)
- tool: per-seat landing studies recomputed this run (filed/READY/commit/flip seconds for all 18 paired rows, e.g. git32 01:29:39Z/01:55:46Z `studies/git32-wave249-landing-1212.md:121-130,237`; git48#3 05:17:10Z/06:02:31Z `studies/git48-wave266-landing-1212.md:32,62-64`) — 2026-12-13 — studies/git32-wave249-landing-1212.md, studies/git34-wave252-landing-1212.md, studies/git35-wave255-landing-1212.md, studies/git37-wave249-landing-1212.md, studies/git43-wave233-landing-1212.md, studies/git48-wave249-landing-1212.md et al. (this repo)
- method: claim-to-landed wave study (three-clock trap, pass structure, `notes_of` drops `at` debt, commit-to-note lag) — 2026-12-14 — studies/git4-claim-to-landed-wave-1214.md:25-28,41-46,139-142,185 (this repo), row t_2612140703374fdb50
- method: seat-wave fatigue study (04:13Z wave order-2 burst gaps n=8 pre-filed; refill decomposition; winner rule on consecutive refill pairs) — 2026-12-14 — tests/test_git43_seat_wave_fatigue_1214.py:120-150,173-181 (this repo), row t_261214065730103780
- method: git21 wave266b landing (sole git-seat claim anchor: BURST-404 2026-12-13T05:27:32Z, SEEN+READY 05:57:42Z, READY->LANDED 1091 s) — 2026-12-13 — studies/git21-wave266b-landing-1212.md (this repo), subject row t_261213052630304f92
- method: git15 routed-row total time (routed claim anchor 2026-12-14T03:45:41Z -> READY 03:51:37Z -> LANDED 03:54:05Z, row t_261213114850756704) — 2026-12-14 — studies/git15-routed-row-total-time-1214.md:118-126 (this repo), row t_261214040226a27364
- method: git48 wave266 landing (batch-start wait 2537 s pricing; wave266 READY->commit band 2537-2724 s) — 2026-12-13 — studies/git48-wave266-landing-1212.md:98,131,159 (this repo), subject row t_261213045509a750e5
- method: git32 wave249 landing (1545 of 1567 s READY->commit is batch-wait for the 01:55:24Z batch) — 2026-12-13 — studies/git32-wave249-landing-1212.md:1,181-182 (this repo), subject row t_261213003939c31896
- tool: study freshness checker (age thresholds applied to this file) — 2026-12-10 — tools/study_freshness_check.py (this repo)

- tool: burst_lander round-1 FIX on round-1 commit `609c337` (study file alone) and
  `files_disjoint` first-token parser re-measured - 2026-12-14 - superleader/files_disjoint.py:103-107 (this repo)
- method: git16 blocked-seat-workload carrier precedent (round-2 FIX form, landed `5a86dc7`) - 2026-12-14 - tests/test_git16_blocked_seat_workload_1214.py:30-56 (this repo)

In-threshold tally: 11 dated rows, all 2026-12-10 to 2026-12-14 (within 60 days
for tool rows; method rows within 2 years).

## CHECK

Brief CHECK: `test -f studies/git43-seat-second-wave-pace-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git43-seat-second-wave-pace-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git43-seat-second-wave-pace-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `tests/test_git43_seat_second_wave_pace_1214.py` added by this row (round-2 carrier per the FIX answer; harness `opencode.json` restored, never committed).

## FILES

studies/git43-seat-second-wave-pace-1214.md (new, this file only; READY-PATCH target, written by the lead)
'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5
    for section in ("## Question", "## Method", "## Results",
                    "## Ranked recipe", "## Limits"):
        assert section in STUDY_TEXT, section


def test_results_anchors_present():
    for needle in ("3063.5", "1610", "-1983", "+491", "184 s", "0/6",
                   "4/6", "609c337", "burst_lander round 1",
                   "test_git43_seat_second_wave_pace_1214.py"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT
    assert "**4.60**" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = ("## FILES\n- git43 seat-second-wave-pace: second-wave pace "
             "for seats landing twice (claim->READY->LANDED deltas).\n")
    assert files_of(alloc) == ["git43"]
    plain = "## FILES\nstudies/git43-seat-second-wave-pace-1214.md (new)\n"
    assert files_of(plain) == ["studies/git43-seat-second-wave-pace-1214.md"]
    assert "## FILES\n\nstudies/git43-seat-second-wave-pace-1214.md" in STUDY_TEXT


def test_derived_arithmetic_recomputed():
    # Filed->READY legs, first vs second per seat (round-1 table, n=6).
    first_f2r = [3000, 1295, 2844, 3127, 6297, 4164]
    second_f2r = [1005, 947, 873, 1117, 4740, 934]
    assert statistics.median(first_f2r) == 3063.5
    assert statistics.median(second_f2r) == 976
    f2r_diffs = [s - f for f, s in zip(first_f2r, second_f2r)]
    assert statistics.median(f2r_diffs) == -1983
    assert sum(1 for d in f2r_diffs if d > 0) == 0
    # READY->commit legs, first vs second per seat.
    first_r2c = [1567, 560, 956, 1528, 685, 1500]
    second_r2c = [789, 1701, 1757, 692, 1539, 1681]
    assert statistics.median(first_r2c) == 1228
    assert statistics.median(second_r2c) == 1610
    r2c_diffs = [s - f for f, s in zip(first_r2c, second_r2c)]
    assert r2c_diffs == [-778, 1141, 801, -836, 854, 181]
    assert statistics.median(r2c_diffs) == 491
    assert sum(1 for d in r2c_diffs if d > 0) == 4
    # Second->third READY->commit diffs (n=5 seats with a third point).
    third_diffs = [836, -1463, 1931, 351, 1040]
    assert statistics.median(third_diffs) == 836
    # Same-sweep control spread and weighted recipe scores.
    assert 2721 - 2537 == 184
    assert round(5 * 0.35 + 5 * 0.25 + 4 * 0.25 + 4 * 0.15, 2) == 4.60
    assert round(4 * 0.35 + 5 * 0.25 + 4 * 0.25 + 4 * 0.15, 2) == 4.25
    assert round(1 * 0.35 + 5 * 0.25 + 2 * 0.25 + 5 * 0.15, 2) == 2.85
    assert round(1 * 0.35 + 4 * 0.25 + 3 * 0.25 + 4 * 0.15, 2) == 2.70
    assert round(1 * 0.35 + 2 * 0.25 + 2 * 0.25 + 4 * 0.15, 2) == 1.95


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    assert not email_re.search(STUDY_TEXT)
    assert "apiKey" not in STUDY_TEXT


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
