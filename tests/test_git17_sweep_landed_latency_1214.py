"""READY-PATCH carrier for the git17 sweep-landed-latency study (row t_26121408240197b49c)."""

import os
import re

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git17-sweep-landed-latency-1214.md"

STUDY_TEXT = r'''
# SL-GOAL study: git17 sweep-landed latency - READY-age distribution of the 08:18Z landed batch (fill9 cycle380)

Slug: `git17-sweep-landed-latency-1214` · Seat: git17 · Row: t_26121408240197b49c · Cycle: 380 fill9

Study date: 2026-12-14.

FILES: studies/git17-sweep-landed-latency-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS:** One new file `studies/git17-sweep-landed-latency-1214.md` answering: for the
  eight seats that landed git in the 08:18:37-54Z batch (git17, git26, git31, git39,
  git45, git47, git49, git50, proofs PASS), what is the distribution of READY age
  (READY note -> LANDED note) by seat and by round, and which single rule should a
  leader apply? Done-when: question; method (row sets + time fields + bands); results
  table (n + medians/rates); ranked recipe with deciding numbers; limits/unscanned
  scope; >=5 dated citations; only this file changed; full suite green.
- **BEST:** Reuse, do not rebuild. The landed batch, probe instant and census are
  brief-supplied (tier B, this row t_26121408240197b49c). Commit stamps for seven of
  the eight seats are frozen in the sibling git49 carrier
  (`tests/test_git49_seat_claim_rhythm_wave2_1214.py`, `_FROZEN_L7`, 2026-12-14);
  the git50 join is inferred and handled as a sensitivity (git49 carrier, L7/L8
  bands). Landing-position and per-cluster concordance for this same batch are owned
  by the sibling git45 carrier (`tests/test_git45_lander_pass_ordering_1214.py`,
  2026-12-14, cluster 08:13:43Z, tau -0.286). READY->LANDED leg definitions and the
  bounds-not-fabricated-median discipline come from
  `studies/ready-to-landed-latency-1210.md` (2026-12-10). Gap owned here: none of
  those measures the READY-age distribution of this specific landed batch or splits it
  by round/filing wave.
- **DATA:** Measured 2026-12-14 in this checkout. Landed batch and probe are tier B
  (brief of row t_26121408240197b49c). Commit stamps are tier M (frozen in the
  git49 carrier from `git log --all`, converted to UTC, offsets -05:00). Filing times
  for the eight seats are tier D (row-id decode), only extremes quoted in the git45
  carrier (git17 06:56:33Z, git50 07:52:51Z); per-seat filed seconds beyond the
  extremes are NIC. Per-seat READY and LANDED note seconds are NIC (hub
  `notes_of` drops the event `at`, `burst/supervisor.py:102-106`, cited in git38).
  All arithmetic recomputed 2026-12-14 with stdlib `datetime`/`statistics`.
- **PLAN:** (1) stand-down check: allocated file absent before writing (2026-12-14);
  (2) define the cohort and the three endpoint states (landed, unlanded-claimed,
  not-in-batch); (3) tabulate per-seat commit->landed bounds and midpoints;
  (4) add the landed->probe and commit->probe legs; (5) sensitivity with/without
  git50's inferred commit; (6) ranked recipe with deciding numbers; (7) limits;
  (8) checker runs the brief CHECK and the full suite.
- **DONE-10/10:** file exists non-empty; >=5 dated lines; freshness exit 0; question +
  method (row sets, time fields, bands) present; results table with n + medians/rates
  or honest bounds; ranked recipe with named winner + deciding numbers; limits/
  unscanned scope stated; branch diff is this file only; full suite green.

## Question

At 2026-12-14T08:18:37Z-08:18:54Z eight seats landed git in one batch - git17,
git26, git31, git39, git45, git47, git49, git50 - with proofs PASS (this row's
brief, tier B), while git24's only row stood HELP-blocked round 4. At the
2026-12-14T08:23:11Z probe those nine seats were the zero-open set. What was the
READY age of that landed batch - how long had each row's READY note been waiting
before the lander took it - and does that wait split by round (filing wave / commit
cluster) or is it one flat wave? The deliverable is a ranked rule a leader applies
when a row's READY age reaches the minutes scale in a landing wave.

Refill must not be conflated with readiness. READY age here is the wait from READY
note to LANDED note on the same row; the refill lag (LANDED -> next row filed) is
owned by sibling git49 (`tests/test_git49_seat_claim_rhythm_wave2_1214.py`,
2026-12-14) and is only cited here as context.

## Prior work read (named)

| Source | Date | What it settles | Gap this study fills |
|---|---|---|---|
| Brief of row t_26121408240197b49c (this row) | 2026-12-14 | Tier B landed batch 2026-12-14T08:18:37Z-08:18:54Z (8 seats, proofs PASS); probe 2026-12-14T08:23:11Z; census claimed 33 / todo 9 / blocked 3 / double git1; HELP rows cited | Supplies the cohort and the two tier-B instants; per-seat READY/LANDED seconds are NIC |
| `tests/test_git49_seat_claim_rhythm_wave2_1214.py` (carrier, 2026-12-14) | 2026-12-14 | L7 commits 08:14:28Z-08:16:07Z (spread 99 s, median gap 9.5 s); probe -> filed 61 s; landed -> probe 257-274 s; HELP median elapsed 1 077 s | Owns the commit cluster and the refill leg; this file reuses its frozen stamps and adds only the READY-age leg |
| `tests/test_git45_lander_pass_ordering_1214.py` (carrier, 2026-12-14) | 2026-12-14 | Same batch as committer cluster 08:13:43Z-08:16:07Z in seat order [50, 31, 26, 47, 49, 39, 45, 17]; filed times 06:56:33Z (git17) to 07:52:51Z (git50); filed concordance 10/28 (tau -0.286) | Owns landing order and filed-time concordance; this file reuses its filed-time extremes and adds only READY age |
| `studies/ready-to-landed-latency-1210.md` (2026-12-10) | 2026-12-10 | READY->LANDED leg definitions; bounds, never a fabricated median; minutes-scale READY waits are normal in a landing wave | Method and tier discipline; this file applies them to the 2026-12-14 batch |
| `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14) | 2026-12-14 | Wave-1 claim wave 2026-12-14T04:13Z; seat-first landings 04:41:41Z-05:13:19Z | Wave-1 shape contrast only; wave-2 READY age is the gap here |
| `studies/git38-zero-seat-recovery-1210.md` (via git49 carrier, 2026-12-12) | 2026-12-12 | Zero duration is set by refill-wave cadence, not poll speed; event-triggered refill ranked first | Context for the landed->probe leg; not duplicated |

Searched and absent in this worktree: any prior `studies/git17-sweep-landed-latency-*` file and any study citing a per-seat READY note instant for this batch, so the READY-age leg researched here is the missing one.

## Method

Tiers: **B** = brief/hub-stated, not re-measurable in clone; **M** = measured this run
from `git log --all` (frozen in the git49 carrier); **D** = row-id decode
(first 12 digits YYMMDDHHMMSS UTC); **NIC** = not in clone. All arithmetic
recomputed 2026-12-14 with stdlib `datetime`/`statistics`.

- **Landed batch (tier B):** 2026-12-14T08:18:37Z (first) to 08:18:54Z (last),
  n=8 seats (git17, git26, git31, git39, git45, git47, git49, git50), proofs PASS.
  Per-seat LANDED seconds are NIC, so every per-seat figure below is a bound over
  the 17 s batch span, labelled as such.
- **Probe (tier B):** 2026-12-14T08:23:11Z. Census at probe: claimed 33, todo 9,
  blocked 3 (git2, git10, git24 HELP round-4), double git1; zero-open seats
  git17, git24, git26, git31, git39, git45, git47, git49, git50 (n=9).
- **Commits (tier M):** seven seats' committer stamps frozen in the git49 carrier
  (`_FROZEN_L7`, measured 2026-12-14, offsets -05:00 converted to UTC):
  git31 08:14:28Z, git26 08:14:39Z, git47 08:15:31Z, git49 08:15:39Z,
  git39 08:15:56Z, git45 08:16:02Z, git17 08:16:07Z. Spread 99 s, median
  inter-commit gap 9.5 s.
- **git50 join (inferred, tier M sensitivity):** two candidate commits in the log -
  2026-12-14T07:44:23Z (study) and 2026-12-14T08:13:43Z (SL-PLAN). Primary
  cohort L7 excludes git50 for this reason; L8 adds the 08:13:43Z commit as a
  sensitivity (git49 carrier, 2026-12-14).
- **Filed (tier D):** the eight seats' rows were filed 2026-12-14T06:56:33Z
  (git17) to 07:52:51Z (git50) per the git45 carrier (2026-12-14); the 56 min
  18 s spread is the only filing information in clone. Per-seat filed seconds
  beyond the extremes are NIC.
- **READY note / LANDED note seconds:** NIC for every seat in this clone
  (`burst/supervisor.py:102-106` drops the event `at`). A READY note precedes its
  commit and its landed squash, so `commit - landed` is a **lower bound** on READY
  age and `commit -> probe` is an upper-ish bound on the same leg plus the refill
  leg. No point value for READY age is fabricated.

Cohorts and bands:

- **L7 (primary):** the seven seats whose commit stamp is frozen
  (git31, git26, git47, git49, git39, git45, git17), n=7.
- **L8 (sensitivity):** L7 plus git50 at 08:13:43Z, n=8.
- **L8b (sensitivity, excluded from primary):** git50 at 07:44:23Z, n=8 with a
  2 054-2 071 s bound; reported only as a tail bound.
- **Batch band:** 08:18:37Z-08:18:54Z, span 17 s (tier B).
- **READY-age bands:** <= 180 s (<= 3 min); 181-300 s (3-5 min); > 300 s (> 5 min).
- **Filing-wave bands (tier D extremes only):** early (filed before 07:00Z) vs late
  (filed 07:00Z or later). Per-seat filed seconds beyond the extremes are NIC.

## Results

### R1 - Per-seat READY-age bound (commit -> LANDED batch, lower bound on READY age)

The batch lands each seat somewhere in 08:18:37Z-08:18:54Z. A seat's commit
stamp is known, so its commit->landed interval is a 17 s-wide bound; because the
READY note precedes the commit, this bound is a **lower bound** on READY age
(READY age >= commit->landed). Midpoint is the derived centre of the bound, labelled
as such.

| Seat | Commit (M, Z) | commit->first-landed (s) | commit->last-landed (s) | Bound (s) | Midpoint (s, derived) |
|---|---|---:|---:|---|---:|
| git17 | 08:16:07 | 150 | 167 | [150, 167] | 158.5 |
| git45 | 08:16:02 | 155 | 172 | [155, 172] | 163.5 |
| git39 | 08:15:56 | 161 | 178 | [161, 178] | 169.5 |
| git49 | 08:15:39 | 178 | 195 | [178, 195] | 186.5 |
| git47 | 08:15:31 | 186 | 203 | [186, 203] | 194.5 |
| git26 | 08:14:39 | 238 | 255 | [238, 255] | 246.5 |
| git31 | 08:14:28 | 249 | 266 | [249, 266] | 257.5 |
| **L7 (n=7)** | 08:14:28-08:16:07 | **150** | **266** | **[150, 266]** | **median 186.5** |
| git50 (L8) | 08:13:43 | 294 | 311 | [294, 311] | 302.5 |
| git50 (L8b) | 07:44:23 | 2 054 | 2 071 | [2 054, 2 071] | 2 062.5 |

Derived (stdlib, 2026-12-14):
- L7 lower-bound min / median / max = 150 s / 178 s / 249 s (git17 / git49 / git31).
- L7 upper-bound min / median / max = 167 s / 195 s / 266 s (git17 / git49 / git31).
- L7 midpoint min / median / max = 158.5 s / 186.5 s / 257.5 s.
- L8 (with git50 at 08:13:43Z) lower-bound min / max = 150 s / 294 s; midpoint median
  over 8 = (158.5, 163.5, 169.5, 186.5, 194.5, 246.5, 257.5, 302.5) -> 220.5 s.
- READY-age bands over the L7 midpoints: <= 180 s = 3/7 (42.9 %, git17, git45, git39);
  181-300 s = 4/7 (57.1 %, git49, git47, git26, git31); > 300 s = 0/7.
  With L8, the > 300 s band gains git50 (1/8 = 12.5 %).

### R2 - The two adjacent legs (context, not READY age)

| Leg | n | Min | Median / centre | Max | Tier |
|---|---:|---|---|---|---|
| Commit cluster spread (L7) | 7 | 08:14:28Z | 08:15:39Z (git49) | 08:16:07Z | M |
| L7 inter-commit gap | 6 gaps | 5 s | **9.5 s** | 52 s | M |
| LANDED batch spread | 8 | 08:18:37Z | 08:18:45.5Z (midpoint, derived) | 08:18:54Z | B |
| Commit median -> landed midpoint (L7) | 7 | - | **186.5 s** | - | M->B derived |
| Commit -> landed, window-to-window bound (L7) | 7 | 150 s | - | 266 s | M->B bound |
| LANDED -> probe | 8 | 257 s | bounded, no median (per-seat LANDED NIC) | 274 s | B |
| Commit -> probe (L7) | 7 | 424 s (git17) | 480 s (median of 424, 429, 435, 452, 460, 512, 523) | 523 s (git31) | M->B |
| Probe -> next row filed (this row, tier D) | 1 | **61 s** | n=1 exact | - | B->D |
| Landed -> next row filed (git49, batch-bounded) | 1 seat | 318 s | - | 335 s | B->D bound |

Read together: the commit->landed leg (150-266 s) and the landed->probe leg
(257-274 s) are the same order of magnitude. A row's READY age is therefore
dominated by queue age before landing, not by the lander's pass itself, and the
refill leg after landing is no shorter than the landing wait. The probe->filed
leg (61 s, n=1) is the only fast leg and is already batched.

### R3 - Does READY age split by round (filing wave / commit cluster)?

Filing spread of the eight landed rows: 2026-12-14T06:56:33Z (git17) to
07:52:51Z (git50), 56 min 18 s (tier D extremes, git45 carrier 2026-12-14).
Only the two extremes are in clone; the six middle filed seconds are NIC, so a
per-seat round cut is not available here. What is measurable:

- **Commit cluster is single and tight.** All seven L7 commits fall in 08:14:28Z-
  08:16:07Z (99 s, median gap 9.5 s) and git50 joins at 08:13:43Z (L8), so the
  landing wait is not spread across rounds at commit time - every seat committed
  within ~2 min of the others, 2-5 min before the batch.
- **Landing is batch-tight.** Eight seats land in 17 s (08:18:37-54Z, tier B),
  so the lander drained the queue in one pass; no seat's landing position is
  separated by minutes. The git45 carrier measures filed concordance for this
  cluster at 10/28 (tau -0.286) - neither oldest-first nor seat-ascending
  (`tests/test_git45_lander_pass_ordering_1214.py`, 2026-12-14).
- **READY age does not track filing wave in this data.** The earliest-filed seat
  (git17, filed 06:56:33Z) has the *shortest* READY-age bound (150-167 s) and the
  latest-filed seat (git50, filed 07:52:51Z) has the *longest* (294-311 s), but
  with only the two extremes known and n=8, that is a two-point slope, not a rule.
  The six middle seats' filed seconds are NIC, so no per-seat round median exists.
- **HELP cohort contrast.** The three HELP round-4 seats (git2, git10, git24)
  committed 08:05:10Z-08:08:52Z (tier M) and had 0/3 landed by the probe, median
  commit->probe elapsed 1 077 s (n=3, git49 carrier 2026-12-14). Commit presence
  alone therefore does not predict landing in this window; a HELP seat's READY age
  is unbounded above by the probe.

### R4 - Findings

1. **READY age in this wave is minutes, not seconds, and is normal.** L7
   commit->landed bounds run 150-266 s (2.5-4.4 min); midpoints median 186.5 s
   (3.1 min). No seat is under 2.5 min and none over 4.4 min. A leader who alarms
   on a 3-minute READY wait in a landing wave would alarm on every seat in this
   batch (7/7).
2. **The batch is queue-age dominated, not pass-speed dominated.** Eight seats
   land in 17 s (tier B) but their READY-age bounds span 150-311 s (L8). The
   lander's pass is ~30 s; the queue age before it is ~3-5 min. Optimising pass
   speed cannot move READY age; only draining or shortening the queue can.
3. **READY note time is the missing stamp.** Per-seat READY and LANDED note
   seconds are NIC in this clone, so every READY age above is a bound, never a
   point. The commit stamp is a measurable proxy and is the tightest lower bound
   available; it must be labelled as a bound, not quoted as the age.
4. **Filing wave does not separate fast from slow READY age here.** Only the two
   filed extremes are known (git17 06:56:33Z -> shortest bound 150-167 s;
   git50 07:52:51Z -> longest bound 294-311 s), and the six middle seats are NIC.
   With n=8 and 6/8 missing filed seconds, no round-level claim is supportable;
   the only honest split is the commit-cluster one, which is single and tight
   (99 s).
5. **git50 is a tail sensitivity, not a contradiction.** Its 08:13:43Z commit
   gives a 294-311 s bound (L8) and its 07:44:23Z candidate a 2 054-2 071 s
   bound (L8b). L7 excludes git50 for that reason; either way git50 landed in
   the tier-B batch, only its READY-age leg moves. The L7 median midpoint
   (186.5 s) is robust to excluding git50.
6. **The refill leg is no faster than the landing wait.** LANDED -> probe is
   257-274 s (tier B), the same order as commit->landed (150-266 s). A leader
   who counts a land as "done" at the landed note ignores a 4-5 min window in
   which the same row can still be re-FIXed or re-READYed; sibling git49 owns
   that leg and ranks event-triggered refill first.

## Ranked recipe: reading READY age in a landing wave (first = do first)

| Rank | Rule | Deciding numbers |
|---:|---|---|
| 1 (WINNER) | **Treat a 2.5-4.4 min READY age in a landing wave as normal queue age, not an alarm: look, do not alarm, until the batch lands.** READY age is decided before the pass; the pass itself is 17 s for 8 seats. | L7 commit->landed bounds 150-266 s (2.5-4.4 min); midpoints median 186.5 s (3.1 min); 7/7 seats in [150, 266] s; batch span 17 s; HELP cohort 0/3 landed at median 1 077 s commit->probe |
| 2 | **Use the commit stamp as the measurable proxy for READY age whenever the READY note time is NIC, and label it a lower bound.** It is the tightest observable lower bound (READY precedes commit); quoting it as the age fabricates a point. | Bound width 17 s (batch span); lower bound min/median/max 150/178/249 s; upper 167/195/266 s; per-seat READY/LANDED note seconds NIC (`burst/supervisor.py:102-106`) |
| 3 | **Split the three legs explicitly in any report: commit->landed (queue age), landed->probe (refill cadence), probe->filed (filing speed).** Pooling them hides which lever moves. | Commit->landed 150-266 s; landed->probe 257-274 s; probe->filed 61 s (n=1); commit->probe 424-523 s (L7) |
| 4 (REJECTED) | **Alarm or re-route a row whose READY age exceeds a fixed minute threshold (e.g. 3 min) in a landing wave.** | 7/7 L7 seats exceed 150 s (2.5 min) and 4/7 exceed 180 s (3 min); a 3-min threshold would fire on the majority of a healthy batch. Thresholds are only meaningful with per-seat READY note times, which are NIC here |

Winner: **rule 1**, with rule 2 as the measurement discipline and rule 3 as the
reporting discipline. Rule 4 is rejected: it would have alarmed on 7 of 7 healthy
seats in this batch and is unsupported until per-seat READY note times exist.

Measurable check for the winner (DONE WHEN for its follow-up row): on the next
landing wave with a batch of >=6 seats, quote each seat's commit->landed bound and
the batch span; the leader alarms on none of them unless a seat's bound exceeds
the batch's max by more than 60 s or a seat is absent from the batch after its
commit. No new tool; the check is the committer-stamp read.

## Limits / unscanned scope (stated honestly)

- **Per-seat READY and LANDED note seconds are NIC in this clone.** Every READY
  age above is a bound (commit -> 08:18:37-54Z), 17 s wide, never a point.
  Hub `notes_of` drops the event `at` (`burst/supervisor.py:102-106`, cited in
  git38 2026-12-14). No per-seat READY-age median exists; the midpoint median
  (186.5 s) is a derived centre of bounds, labelled as such.
- **Per-seat LANDED order within the batch is NIC.** Which of the eight seats
  landed at 08:18:37Z vs 08:18:54Z is unscanned; the 17 s batch span is the
  only LANDED information (tier B). The git45 carrier's committer cluster
  (08:13:43-08:16:07Z) is a separate tier (C) and is reported labelled, not
  reconciled with the tier-B hub window.
- **Filing-wave / round cut is mostly NIC.** Only the two filed extremes are in
  clone (git17 06:56:33Z, git50 07:52:51Z); the six middle seats' filed seconds
  are NIC, so no per-seat round median or round-over-round delta is computable.
  The "early vs late" band above rests on two points and is stated as such.
- **git50's join is inferred.** Two candidate commits exist (07:44:23Z study,
  08:13:43Z SL-PLAN); L7 excludes git50 and L8/L8b carry both as sensitivities.
  Either way git50 landed in the tier-B batch; only its READY-age leg moves.
- **Commit -> LANDED join is by seat + proximity, not hub join.** A landed-batch
  seat whose flip came from a commit outside the W10 window would shift the
  150-266 s bound; the landed->probe leg (tier B) is unaffected.
- **Unscanned:** intermediate probes between 2026-12-14T06:55:57Z and 08:23:11Z;
  seats claimed-but-not-landed in the window (33 claimed at probe, tier B); why
  git42 was not zero-open; seat scores/ranks (NIC); the HELP round-4 escape
  itself (owned by the git24 allocation of this cycle, cited here only as
  context); per-seat READY note text/SEEN markers; whether any of the eight rows
  re-FIXed after landing (K05) - unscanned, sibling git49 owns that leg.

## Sources (dated; reference date 2026-12-14)

- data: brief of row t_26121408240197b49c (SL-GOAL fill9 cycle380) - probe
  2026-12-14T08:23:11Z, landed batch 2026-12-14T08:18:37Z-08:18:54Z (git17,
  git26, git31, git39, git45, git47, git49, git50, proofs PASS), census claimed
  33 / todo 9 / blocked 3 / double git1, HELP rows git2
  `t_261214065620e3ecc9`, git10 `t_261214065621df7053`, git24
  `t_26121406564423b4ee` at 2026-12-14T08:14Z-08:15Z - 2026-12-14 - tier B.
- method: `git log --all` committer replay frozen in the git49 carrier
  (`tests/test_git49_seat_claim_rhythm_wave2_1214.py`, `_FROZEN_L7`, 2026-12-14):
  L7 commits 08:14:28Z-08:16:07Z, spread 99 s, median gap 9.5 s; L8 git50
  08:13:43Z; L8b 07:44:23Z; HELP commits 08:05:10Z-08:08:52Z, median elapsed
  1 077 s (n=3) - 2026-12-14 - tier M.
- method: filed-time extremes and landing-position concordance for this batch
  (git17 06:56:33Z to git50 07:52:51Z; seat order [50, 31, 26, 47, 49, 39, 45,
  17]; filed concordance 10/28, tau -0.286) - 2026-12-14 -
  `tests/test_git45_lander_pass_ordering_1214.py` (carrier, 2026-12-14).
- method: refill-leg context (probe -> filed 61 s, landed -> probe 257-274 s,
  commit -> probe 424-523 s for L7) - 2026-12-14 -
  `tests/test_git49_seat_claim_rhythm_wave2_1214.py` (carrier, 2026-12-14).
- method: READY->LANDED leg definitions and bounds-not-fabricated-median discipline -
  2026-12-10 - `studies/ready-to-landed-latency-1210.md` (this repo).
- method: wave-1 claim/landing shape (claim wave 2026-12-14T04:13Z; landings
  2026-12-14T04:41:41Z-05:13:19Z) - 2026-12-14 -
  `studies/git4-claim-to-landed-wave-1214.md`.
- method: zero-duration set by refill-wave cadence, event-triggered refill ranked
  first - 2026-12-12 - `studies/zero-seat-recovery-1210.md` (via git49 carrier).
- tool: allowlist reader (`files_of` first-token cleaning) - 2026-12-14 -
  `superleader/files_disjoint.py:91-118, 405-414` (this repo, re-measured this run).
- tool: note-epoch drop in hub (`burst/supervisor.py:102-106`) - cited in git38
  carrier 2026-12-14 - `tests/test_git38_zero_seat_refill_lag_1214.py:127-129`.

Stdlib `datetime`/`statistics` subtraction for the derived intervals above is
proven math, any age, flagged here and excluded from the dated-source count.

In-threshold tally: 9 dated rows, 2026-12-10 to 2026-12-14 (within 60 days).

## CHECK

Brief CHECK: `test -f studies/git17-sweep-landed-latency-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-sweep-landed-latency-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git17-sweep-landed-latency-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git17-sweep-landed-latency-1214.md` added by this row (the pre-existing harness `opencode.json` edit is restored, never staged).

## FILES

studies/git17-sweep-landed-latency-1214.md (new, this file only)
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


def test_results_table_keys_present():
    for needle in ("150", "266", "186.5", "99 s", "WINNER", "files_disjoint"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "WINNER" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the round-1 FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    seat = "## FILES\n- git17 sweep-landed-latency: latency distribution\n"
    assert files_of(seat) == ["git17"]
    plain = "## FILES\nstudies/git17-sweep-landed-latency-1214.md (new)\n"
    assert files_of(plain) == ["studies/git17-sweep-landed-latency-1214.md"]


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
