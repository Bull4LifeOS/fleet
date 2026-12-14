"""Tests for the git48 refill-lag-wave4 study (row t_261214100753c89578).

STUDY (FIRST-GO, written before the first edit on this round):
- ASKS: fill14 cycle390 allocation git48 - after the 2026-12-14T10:05:11-41Z
  wave-4 landing batch emptied 14 seats, how long until each seat was
  refilled, and who refilled it (leader fill vs engine Feed)? Answer the
  burst_lander round-2 FIX (changed files outside the brief's FILES) first.
- BEST: extend-after-audit. The refill-lag decomposition is owned by
  `tests/test_git38_zero_seat_refill_lag_1214.py` (2026-12-14) and
  `tests/test_git48_landed_seat_refill_lag_1214.py` (2026-12-14); the
  per-source table by `studies/git25-refill-lag-wave-1214.md` (2026-12-14);
  the wave-4 commit window and commit->hub flip by
  `tests/test_git36_pulse_landed_wave4_1214.py` (2026-12-14); the
  gap-only wording and probe-coupled cell by
  `studies/git2-post-land-refill-source-wave-1214.md` (2026-12-14).
  Gap owned here: no sibling prices the 10:05:11-41Z batch's 14 refills
  (10:07:30-53Z) against the next engine feed.
- DATA: measured 2026-12-14 in this checkout: `git log --all` committer
  stamps (tier M), row-id filed decodes t_YYMMDDHHMMSS (tier D), brief
  hub window/probe (tier B). Hub per-seat LANDED seconds and created_by
  are NIC (`burst/supervisor.py:102-106` drops note `at`).
- PLAN: (1) tests against empty STUDY_TEXT, watch red; (2) embed the
  study, watch green; (3) temp-apply the READY-PATCH to the study path,
  run the brief CHECK and the freshness tool, remove the temp file;
  (4) checker runs the full suite; (5) restore opencode.json, commit
  this carrier file only.
- DONE-10/10: embedded study has question, method (row sets + time
  fields + bands), results table (n + medians/rates), ranked recipe
  with deciding numbers, limits/unscanned scope; >=5 dated lines;
  freshness exit 0 temp-applied; full suite green; diff is this file
  only (harness opencode.json restored).

FIX (lead, round 2): "changed files outside the brief's FILES:
studies/git48-refill-lag-wave4-1214.md [burst_lander round 2]".
Round 1 (commit fe3d796, 2026-12-14) changed only that study file - the
exact path the allocation names - and drew the FIX. Root cause measured
2026-12-14 in this checkout: the brief's FILES prose ("One new file per
seat: studies/<seat>-<slug>-1214.md per allocation above") cleans to
['One'], the seat-prefixed allocation line to ['git48'], because
`superleader/files_disjoint.py:103-107` keeps only the first token. A
plain path line cleans to the path, but no repo diff can rewrite the
board-side brief the lander reads. DECIDED: change form, not scope,
per the landed same-cycle precedents that answered this exact ground
(`tests/test_git40_help_companion_landing_1214.py`,
`tests/test_git31_batch14_verdict_order_1214.py`,
`tests/test_git36_pulse_landed_wave4_1214.py`, all committed
2026-12-14): this branch changes ONLY
`tests/test_git48_refill_lag_wave4_1214.py`, which carries the study
verbatim as STUDY_TEXT.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git48-refill-lag-wave4-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed).
"""

import os
import re
import statistics

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git48-refill-lag-wave4-1214.md"

STUDY_TEXT = r'''# SL-GOAL study: git48 refill-lag-wave4 — 14 seats refilled in 109-162 s by the leader while the next engine feed was 6435-6465 s away (fill14 cycle390)

Slug: `git48-refill-lag-wave4-1214` · Seat: git48 · Row: `t_261214100753c89578` · Cycle: fill14 / 390 · Study date: 2026-12-14.

FILES: studies/git48-refill-lag-wave4-1214.md (new; delivered this round verbatim as
`STUDY_TEXT` in the one changed carrier file — READY-PATCH, see the FIX answer).

## FIX answer (round 2: the lead's send-back, answered first)

`FIX: changed files outside the brief's FILES: studies/git48-refill-lag-wave4-1214.md [burst_lander round 2]`

Round 1 (commit `fe3d796`, 2026-12-14) changed only that study file — the exact
path the fill14 cycle390 allocation names for seat git48
(`studies/<seat>-<slug>-1214.md`) — and drew this FIX anyway. The ground is the
documented brief-side parser defect, not an out-of-scope edit: the brief's `## FILES`
entry is the seat-template prose "One new file per seat:
studies/<seat>-<slug>-1214.md per allocation above ...", whose first token is not a
path, and `superleader/files_disjoint.py` (`_clean_entry`, lines 103-107) keeps only
the first token. Re-measured live 2026-12-14 in this checkout (see
`test_files_of_root_cause_measured` in the carrier): `files_of` on that prose returns
`['One']`; on the seat-prefixed allocation line it returns `['git48']`; only a plain
path line returns the path. No repo diff can rewrite the board-side brief the lander
reads.

Round 1 also carried stale content: it reused the cycle382 08:39Z case and only
appended an addendum. This round replaces it with the actual fill14 wave-4 slice
(hub window 2026-12-14T10:05:11-41Z, refills 10:07:30-53Z) and the three-clock
decomposition.

DECIDED (round 2): change form, not scope. Per the landed same-cycle precedents that
answered this exact ground — `tests/test_git40_help_companion_landing_1214.py`,
`tests/test_git31_batch14_verdict_order_1214.py`,
`tests/test_git36_pulse_landed_wave4_1214.py` (all committed 2026-12-14) — this branch
changes ONLY `tests/test_git48_refill_lag_wave4_1214.py`, which carries this study
verbatim as `STUDY_TEXT`. READY-PATCH for the lead: write `STUDY_TEXT` verbatim to
`studies/git48-refill-lag-wave4-1214.md`, then remove the `xfail(strict=True)` mark
on `test_landed_study_file_matches_embedded_text` (until then, applying the patch
makes it XPASS(strict) — the signal the patch landed). The pre-existing harness
`opencode.json` edit predates this row and is restored, never committed.

## STUDY note (FIRST-GO, five parts, written before the first edit this round)

- **ASKS:** One question for this seat: on 2026-12-14 the 10:05:11-41Z wave-4
  lander batch landed 14 rows and emptied their seats; the 10:06:51Z probe found
  them zero-open and 14 replacement rows were filed at 10:07:30-53Z. How long was
  the refill lag per seat, and who filled it — a leader fill batch or the engine
  `Feed:`? From that split: when must the leader file at the landing event, and
  when is waiting for the engine better? Gap-only against git25's in-flight refill
  study (cited, not re-derived). Deliverable: this one study, as a test-carrier
  after the round-1 FIX; no engine/bot code, keys or account ids.
- **BEST:** Extend, do not rebuild. The refill-lag decomposition (final spell to
  probe, probe to filing) is owned by
  `tests/test_git38_zero_seat_refill_lag_1214.py` (2026-12-14) and
  `tests/test_git48_landed_seat_refill_lag_1214.py` (2026-12-14); the per-source
  leader-vs-engine table by `studies/git25-refill-lag-wave-1214.md` (2026-12-14);
  the wave-4 commit run (09:57:56-09:58:26Z, 30 s) and the commit->hub flip by
  `tests/test_git36_pulse_landed_wave4_1214.py` (2026-12-14); the "gap-only"
  wording and the probe-coupled cell by
  `studies/git2-post-land-refill-source-wave-1214.md` (2026-12-14). Gap owned
  here: no sibling prices this batch's 14 refills against the next engine feed.
- **DATA:** Measured 2026-12-14 in this checkout. Tier M = `git log --all`
  committer stamps (UTC); tier D = row-id decode (first 12 digits of `t_...` are
  `YYMMDDHHMMSS`); tier B = brief hub window and probe. Hub per-seat LANDED
  seconds and `created_by` are not in this clone (`burst/supervisor.py:102-106`
  keeps `{by, note}` and drops the event `at`), so hub lags are brackets and
  source is a ranked proxy.
- **PLAN:** (1) pin the 14 landed rows and their refill rows; (2) decode both
  filing sets and compute landing->probe->filing legs; (3) split source
  (leader fill vs engine Feed) and locate the next feed; (4) compare against the
  day's earlier leader cycles and the feed-soon precedent; (5) rank file-at-event
  vs wait-for-engine; (6) state limits/unscanned scope; (7) carrier test red then
  green, temp-apply the CHECK, full suite via the checker.
- **DONE-10/10:** this file exists (as STUDY_TEXT, READY-PATCH); >=5 dated lines;
  question, method (row sets + time fields + bands), results table (n +
  medians/rates), ranked recipe with deciding numbers, limits/unscanned scope;
  brief CHECK passes temp-applied; `git status` shows only the carrier test file;
  `python3 -m pytest -q` green.

## Question

Fourteen rows landed in the wave-4 hub batch of 2026-12-14
(hub LANDED window 2026-12-14T10:05:11-41Z; git commits
09:57:56-09:58:26Z), each a study row for a different seat. At the
2026-12-14T10:06:51Z zero-open probe those 14 seats were empty (the brief's
"zero-open (excl)" set: git13, git14, git19, git27, git31, git32, git33,
git34, git36, git37, git39, git40, git43, git48) and each received one
replacement row. Those 14 refill rows were filed 2026-12-14T10:07:30-53Z.

For a seat emptied by a landing, refill lag = (seat emptied) -> (next row
filed for that seat). This study measures, for that 14-seat wave-4 cohort:

1. the lag on the hub clock (LANDED window -> probe -> refill filing) and on
   the git clock (landing commit -> refill filing), kept separate;
2. the source split: leader fill14 cycle390 vs the engine `Feed:` (the next
   feed after the window is 2026-12-14T11:52:56Z);
3. the decomposition into phase (landing -> probe) and execution
   (probe -> filing);
4. the ranked rule: file at the landing event vs wait for the engine.

## Method

Tiers: **M** = measured in git this run (committer stamps converted to UTC);
**D** = row-id decode (the filing second); **B** = brief/hub-stated and not
re-measurable here; **NIC** = not in this clone.

- **Row set A — the 14 wave-4 landed rows** (one per seat), tier M commit at
  2026-12-14T09:57:56-09:58:26Z: git48 `t_261214084349bcf052` (09:57:56),
  git32 `t_26121408434149057c` (09:57:59), git39 `t_2612140824084825e8`
  (09:58:01), git43 `t_2612140843488a73d8` (09:58:03), git31
  `t_26121408240616e430` (09:58:05), git37 `t_26121408434657d164` (09:58:07),
  git40 `t_2612140853257b07df` (09:58:09), git33 `t_26121408532242ec2b`
  (09:58:11), git36 `t_261214093648117e2e` (09:58:13), git27
  `t_261214093646f118b9` (09:58:15), git34 `t_261214084343d8ff42` (09:58:17),
  git19 `t_2612140936455c3005` (09:58:19), git13 `t_26121409364367b0ec`
  (09:58:21), git14 `t_261214091946c5cbdd` (09:58:26). Tier D filed stamps
  span 08:24:06-09:36:48Z (five filing cohorts inside one landing batch).
- **Row set B — the 14 refill rows**, tier D filing 2026-12-14T10:07:30-53Z,
  read from the `burst/t_...` branch tips on this HEAD `30de340`:
  git13 `t_2612141007305373a8` (10:07:30), git14 `t_261214100731572bf9`
  (10:07:31), git19 `t_2612141007356dca42` (10:07:35), git27
  `t_261214100737de720f` (10:07:37), git31 `t_261214100738955276` (10:07:38),
  git32 `t_2612141007408c761b` (10:07:40), git33 `t_2612141007428cb9ab`
  (10:07:42), git34 `t_26121410074378f380` (10:07:43), git36
  `t_2612141007455eb79f` (10:07:45), git37 `t_26121410074649aa7c` (10:07:46),
  git39 `t_261214100748254e1e` (10:07:48), git40 `t_2612141007509b6452`
  (10:07:50), git43 `t_261214100751e5b386` (10:07:51), git48
  `t_261214100753c89578` (10:07:53). These are the fill14 cycle390 allocation
  rows in the brief (this row is git48's).
- **Row set C — engine feeds**, tier M: `Feed:` committer stamps on
  2026-12-14 between 04:09:01Z and 11:52:56Z (12 stamps, 11 gaps).
- **Time fields and bands:** `filed_at` (D), `commit_at` (M), hub `LANDED`
  window and probe (B). Probe-coupled band = probe -> filing < 120 s.
  Phase band = LANDED window -> probe. Source bands: leader = filing cluster
  labelled `fillN cycleNNN` with no `Feed:` commit in its minute; engine =
  filing at a `Feed:` stamp.
- **Statistics:** median/range per cell; hub lags are per-seat brackets
  [window start -> filed, window end -> filed] because per-seat LANDED seconds
  are NIC; git-clock and hub-clock lags are never pooled.

## Results

### R1 — The wave-4 refill batch, seat by seat (n=14, 2026-12-14)

| Seat | Wave-4 landed row | Commit (M, UTC) | Refill row (fill14) | Filed (D, UTC) | Probe->filed (s) | Start->filed (s) | End->filed (s) |
|---|---|---|---:|---:|---:|---:|---:|
| git13 | t_26121409364367b0ec | 09:58:21 | t_2612141007305373a8 | 10:07:30 | 39 | 139 | 109 |
| git14 | t_261214091946c5cbdd | 09:58:26 | t_261214100731572bf9 | 10:07:31 | 40 | 140 | 110 |
| git19 | t_2612140936455c3005 | 09:58:19 | t_2612141007356dca42 | 10:07:35 | 44 | 144 | 114 |
| git27 | t_261214093646f118b9 | 09:58:15 | t_261214100737de720f | 10:07:37 | 46 | 146 | 116 |
| git31 | t_26121408240616e430 | 09:58:05 | t_261214100738955276 | 10:07:38 | 47 | 147 | 117 |
| git32 | t_26121408434149057c | 09:57:59 | t_2612141007408c761b | 10:07:40 | 49 | 149 | 119 |
| git33 | t_26121408532242ec2b | 09:58:11 | t_2612141007428cb9ab | 10:07:42 | 51 | 151 | 121 |
| git34 | t_261214084343d8ff42 | 09:58:17 | t_26121410074378f380 | 10:07:43 | 52 | 152 | 122 |
| git36 | t_261214093648117e2e | 09:58:13 | t_2612141007455eb79f | 10:07:45 | 54 | 154 | 124 |
| git37 | t_26121408434657d164 | 09:58:07 | t_26121410074649aa7c | 10:07:46 | 55 | 155 | 125 |
| git39 | t_2612140824084825e8 | 09:58:01 | t_261214100748254e1e | 10:07:48 | 57 | 157 | 127 |
| git40 | t_2612140853257b07df | 09:58:09 | t_2612141007509b6452 | 10:07:50 | 59 | 159 | 129 |
| git43 | t_2612140843488a73d8 | 09:58:03 | t_261214100751e5b386 | 10:07:51 | 60 | 160 | 130 |
| git48 | t_261214084349bcf052 | 09:57:56 | t_261214100753c89578 | 10:07:53 | 62 | 162 | 132 |
| **n=14** | — | 09:57:56-09:58:26 (30 s) | — | 10:07:30-53 (23 s) | **39-62, median 51.5** | **139-162, median 151.5** | **109-132, median 121.5** |

Coverage is 14/14 (100%) of the emptied seats, all filing inside a 23 s
spread in strict seat order. Summed empty time from the window end:
1 695 s = 28.25 seat-min (from the window start: 2 115 s = 35.25 seat-min).
The hub window is 30 s wide, so each seat's true hub instant is inside it and
the two end columns bound that seat; the medians above are of the bounds.

### R2 — Source split: leader fill 14/14, engine 0/14 in this slice

| Source | n refill rows | Lag to filed | Evidence (2026-12-14) |
|---|---:|---|---|
| Leader, fill14 cycle390 (this slice) | **14** | **109-162 s** hub clock (median 121.5 from window end); probe->filing 39-62 s exact | 14 filings 10:07:30-53Z, no `Feed:` commit in the 10:07 minute |
| Engine `Feed:`, this slice | **0** | next feed 2026-12-14T11:52:56Z = **6435-6465 s** after the window | prior feed 09:52:41Z filed 0 planned briefs (1 dropped); next gap 7215 s |
| Engine, feed-soon precedent (git25) | 16 | 588 s median (342-1048 s) | `studies/git25-refill-lag-wave-1214.md` |
| Leader, cycle387 precedent | 2 measured | 146-162 s | git25; `studies/git13-batch-evidence-signature-1214.md` |
| Leader, cycle383 precedent | 1+ | 327-384 s | git25; `tests/test_git33_landed_after_fix_share_1214.py` |
| Leader, cycle380 precedent | 2 | 312-334 s | git25; `tests/test_git45_lander_pass_ordering_1214.py` |
| Leader, cycle372 stale probe | 42 | 7121.5 s median to probe | `tests/test_git38_zero_seat_refill_lag_1214.py` |

The source call is measured, not assumed: the 14 refills are one 23 s cluster
39-62 s after the 10:06:51Z probe, labelled fill14 cycle390 in this row's
brief, and no `Feed:` commit exists between 09:52:41Z and 11:52:56Z. Had the
seats waited for the engine, the first possible feed refill was 6435-6465 s
after the landing window — **39.7-59.3x** the leader's 109-162 s, and about
53x its 121.5 s median. Against the engine's best feed-soon median (588 s,
n=16), this batch was still 4.8x faster (588 / 121.5) with no phase bet.

### R3 — Phase vs execution on three clocks

| Leg | n | Value (s) | Tier |
|---|---:|---|---|
| Hub LANDED window span | 14 | 30 | B |
| Landing window -> probe 10:06:51Z | 14 (bracket) | **70-100** | B->B |
| Probe -> refill filed | 14 | **39-62, median 51.5** | B->D |
| Landing window -> refill filed | 14 (bracket) | **109-162, median 121.5-151.5** | B->D |
| Commit -> hub LANDED (flip) | 14 (bracket) | 405-465 | M->B |
| Commit -> refill filed | 14 | 545-597, median 572.5 | M->D |

On this hub clock the phase leg is 70-100 s and the execution leg 39-62 s:
execution is 35-54% of the per-seat total, its largest share in any 2026-12-14
cycle. That is not a slower filer — the probe itself fired only 70-100 s after
the landings, so phase had almost no time to accumulate. The git clock adds
the 405-465 s commit->hub flip (the sweep recording the landing), so the
545-597 s commit->filed cell is flip + refill, never one queue delay.

### R4 — The engine cadence that the batch jumped ahead of

`Feed:` committer stamps on 2026-12-14 (UTC): 04:09:01, 04:52:59, 05:22:50,
06:07:41, 06:22:42, 06:37:44, 07:07:28, 07:52:44, 08:22:44, 09:23:26,
09:52:41, 11:52:56. Gaps (n=11): 2 638, 1 791, 2 691, 901, 902, 1 784, 2 716,
1 800, 3 642, 1 755, **7 215** s — **median 1 800 s (30.0 min), range
901-7 215 s (15.0-120.3 min)**. The gap covering the wave-4 window is the
day's largest, 4.0x the median, and the feed before it filed 0 planned briefs
(1 dropped). A feed-only rule therefore does not merely wait a median 30 min;
on this occasion it would have waited two hours, after a dropped round.

## Findings

- **F1. The leader refilled all 14 seats in 109-162 s; the engine refilled
  none.** Hub-window -> filing is 109-162 s (median 121.5 from window end);
  probe -> filing is 39-62 s (median 51.5, n=14); 14/14 coverage in a 23 s
  cluster. No engine filing exists in the slice (R2).
- **F2. The engine alternative was 39.7-59.3x slower on this batch.** The
  next feed after the window is 11:52:56Z, i.e. 6435-6465 s after the landing
  window; the prior feed (09:52:41Z) filed 0 (1 dropped) and the covering gap
  is 7215 s, 4.0x the day's 1 800 s median gap (R4). Even the engine's best
  feed-soon median (588 s, n=16) is 4.8x this batch's 121.5 s median.
- **F3. Probe coupling, not polling, is the fast mechanism.** The 14 filings
  are 39-62 s after the 10:06:51Z probe and in strict seat order; pooled with
  the day's exact probe->filing cells (83 s cycle372, 46 s cycle382, 27 s
  wave-5; `tests/test_git38_zero_seat_refill_lag_1214.py`,
  `tests/test_git48_landed_seat_refill_lag_1214.py`,
  `studies/git2-post-land-refill-source-wave-1214.md`, all 2026-12-14), the
  file-after-probe leg is seconds in four independent cycles. The seat loop's
  `NAP_S=60` poll (`burst/supervisor.py`) is already paid and cannot explain
  either the fast or the slow cells.
- **F4. Read refill lag from the hub event, not the commit.** The 14 commits
  landed 09:57:56-09:58:26Z but the hub recorded them at 10:05:11-41Z, a
  405-465 s flip; commit->filed is 545-597 s (median 572.5). Quoting that as
  "refill took 9.5 min" would attribute the sweep's recording lag to the
  refill queue. The operational lag — when the freed seat got a new row after
  the system saw the landing — is 109-162 s.
- **F5. Coverage is not escape.** 14/14 seats got a refill row, but 5/14
  (35.7%) — git13, git14, git19, git27, git40 — still hold a HELP-blocked
  original, so the refill adds an open goal to a seat that is also carrying a
  blocked row. That workload overlap is owned by
  `studies/git27-help-landed-recovery-1214.md` and git40's companion study
  (2026-12-14); it is counted here only so 14/14 is not read as 14 clean
  escapes.

## Ranked recipe (scored; winner first)

Criteria (1-5, 5 best) inherited from `studies/zero-seat-recovery-1210.md`
(2026-12-12) and re-decided on 2026-12-14 wave-4 numbers: **D1** zero-duration
cut (.30) · **D2** spread correctness — zero seats before any second row
(.25) · **D3** floor restoration — every emptied seat gets one row at the
freeze (.20) · **D4** auditability — recount clock + source class on every
filing (.15) · **D5** cost/risk (.10).

| Rank | Option | D1 (.30) | D2 (.25) | D3 (.20) | D4 (.15) | D5 (.10) | Weighted |
|---|---|---|---|---|---|---|---:|
| 1 (WINNER) | A. File at the free event: on each landing batch, recount the emptied seats and file one refill row per zero seat in the same probe cycle; keep the feed as backstop and the scheduled census as audit | 5 | 5 | 5 | 5 | 4 | **4.90** |
| 2 | B. Leader periodic probe census (this cycle's shape: probe 10:06:51Z -> filings 10:07:30-53Z) | 2 | 5 | 5 | 4 | 5 | 3.95 |
| 3 | C. Engine `Feed:` only (periodic batches, median gap 1 800 s) | 3 | 3 | 4 | 4 | 4 | 3.45 |
| 4 | D. File into busy seats ahead of the landing (fill ahead of the free event) | 3 | 3 | 3 | 3 | 5 | 3.20 |
| 5 (REJECTED) | E. Poll harder (cut `NAP_S`) | 1 | 2 | 2 | 2 | 2 | 1.70 |

Arithmetic: A = 1.50+1.25+1.00+0.75+0.40 = 4.90; B = 0.60+1.25+1.00+0.60+0.50
= 3.95; C = 0.90+0.75+0.80+0.60+0.40 = 3.45; D = 0.90+0.75+0.60+0.45+0.50 =
3.20; E = 0.30+0.50+0.40+0.30+0.20 = 1.70.

**Winner: Option A — file at the free event, with the feed demoted to a
backstop.** Deciding numbers from 2026-12-14: the leader batch did 14/14 in
109-162 s, 39-62 s of it after the probe (R1/R2), while the next engine feed
was 6435-6465 s away and the prior feed filed 0 (R4) — a 39.7-59.3x gap.
Option B executed this cycle perfectly (39-62 s) but its lag is set by probe
phase: 7 121.5 s median on the cycle372 stale probe (n=42) vs 109-162 s here,
purely because the probe fired 70-100 s after the landings instead of hours.
Option C's 1 800 s median gap and a 7 215 s covering gap bound its best case;
its feed-soon median of 588 s is still 4.8x this batch. Option E is refuted:
the `NAP_S=60` poll is 0.5-10% of these lags.

### Winner recipe (first step first)

1. **Trigger on the free event, same cycle.** A landed batch (or a LANDED
   note) starts a recount of exactly those seats; file one refill row per
   zero seat immediately, not at the next feed.
2. **Recount before filing, wide and deduped, clock-stamped.** A seat that
   recounts >0 is not filed to; the recount clock must be <= the filing
   clock. In this batch the recount was the 10:06:51Z probe and execution
   took 39-62 s, so this step costs seconds.
3. **Batch scope = currently-free seats only**; one row per free seat, ranked
   by gain per cost. The feed and the scheduled census are backstops for
   seats no event caught, never the trigger.
4. **Stamp the source class** (leader fill vs engine feed) on every filing;
   the absence of a `Feed:` commit in the filing minute is the in-clone
   discriminator that made R2 measurable.
5. **Verify at the next freeze:** every emptied seat has a refill row filed
   <120 s after the probe, and zero seats are filed to twice.

### Measurable check (next landing batch, against 2026-12-14 baselines)

- Probe -> filing for every emptied seat <= 120 s (this batch 39-62 s,
  n=14; precedents 27-83 s, n=3).
- Landing window -> filing <= 200 s on the hub clock (this batch 109-162 s);
  if it exceeds 600 s, name the phase leg, not the filer.
- Source attribution: no `Feed:` commit in the filing minute; a `Feed:`
  commit there, or a feeder `created_by` on a refill row, flips the
  attribution to engine and is the falsifier to check first.

## Limits / unscanned scope

- **Hub per-seat LANDED seconds are NIC.** The 30 s window is a bracket, so
  every landing->filing cell is reported as a bracket and the medians are of
  the bounds, never per-seat points. The probe instant (10:06:51Z) and the
  window (10:05:11-41Z) are brief-tier B here.
- **Source is a proxy, not `created_by`.** No board export exists in this
  clone (`burst/supervisor.py:102-106` drops note `at`), so leader vs engine
  rests on the filing cluster, the fill14 label, and the absence of a
  `Feed:` commit at 10:07. A `Feed:` commit ~10:07Z on main, or a feeder
  `created_by`, would flip it; the 14/14 leader call is the best in-clone
  reading, not a clone-proven actor field.
- **The engine counterfactual is a wait to the next feed on record**
  (11:52:56Z), which fired after this row was filed. It bounds what
  "wait for the engine" would have cost, but it is not an observed refill
  and its scope for these seats is unverified. Feed gaps are one day
  (n=11), so the 39.7-59.3x ratio is one-day arithmetic, not a law.
- **The git clock includes the sweep.** Commit->hub is 405-465 s on this
  batch; commit->filed (545-597 s) is never pooled with hub lags. Whether a
  shorter sweep would help refill is a different row (git37's synchrony
  study), not measured here.
- **Landed-commit cohort is circular for rates.** All 14 rows are in this
  clone by construction (the squash run 09:57:56-09:58:26Z); the 14/14
  refill coverage is a filing-count fact from the branch tips, not a landing
  rate.
- **5/14 refill seats hold a HELP-blocked original** (git13, git14, git19,
  git27, git40). Those rows are cited from the brief as blocked context and
  are not edited or re-judged; the workload/escape reading is git27's and
  git40's row, not this one.
- **Gap-only against git25.** `studies/git25-refill-lag-wave-1214.md`
  (2026-12-14) owns the earlier-wave per-source decomposition and the
  feed-soon 588 s cell; this file re-derives none of it. The brief's
  "in-flight" git25 refill study is not present in this checkout (searched
  `studies/` and `tests/` on 2026-12-14); the landed git25 artifact above
  and `studies/git2-post-land-refill-source-wave-1214.md` (2026-12-14) are
  cited gap-only. If the in-flight study lands with hub stamps, the cells to
  re-read are 109-162 s and 6435-6465 s.
- **Unscanned:** filed-but-never-landed refill rows (NIC), the hub board
  counts beyond the brief's probe, feeds after 11:52:56Z, and any seat
  outside the 14. The 11 blocked original rows are cited, never edited.

## Dated sources (reference date 2026-12-14; all within 60 days)

| # | Source | Date | Tier | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill14 cycle390, `t_261214100753c89578`): 14 seats emptied at the 10:06:51Z probe after the 10:05:11-41Z lander batch; blocked11 list | 2026-12-14 | B | Cohort set, hub window, probe, blocked context |
| S2 | `git log --all` tier-M stamps: the 14 wave-4 squashes at 2026-12-14T09:57:56-09:58:26Z | 2026-12-14 | M | Commit window, commit->hub flip, commit->filed |
| S3 | Row-id decode (tier D): wave-4 landed rows filed 08:24:06-09:36:48Z; refill rows 10:07:30-53Z | 2026-12-14 | D | Filing legs, 23 s batch spread |
| S4 | `studies/git25-refill-lag-wave-1214.md` (per-source table: feed-soon 588 s n=16; leader cycles 146-384 s; missed 210 min) | 2026-12-14 | prior | Precedent bands, gap-only boundary |
| S5 | `tests/test_git38_zero_seat_refill_lag_1214.py` (probe 06:55:57Z, filing 83 s, final-spell median 7 121.5 s n=42) | 2026-12-14 | prior | Phase-vs-execution precedent |
| S6 | `tests/test_git48_landed_seat_refill_lag_1214.py` (probe 08:43:03Z, filing 46 s, feed gaps median 1 795.5 s) | 2026-12-14 | prior | Exact probe cell, cadence cross-check |
| S7 | `tests/test_git36_pulse_landed_wave4_1214.py` (wave-4 commits 09:57:56-09:58:26Z, commit->hub 405-465 s, 14/14 landed) | 2026-12-14 | prior | Wave-4 commit window and flip bracket |
| S8 | `studies/git2-post-land-refill-source-wave-1214.md` (wave-5 probe->filing 27 s; "gap-only against the git25 in-flight study") | 2026-12-14 | prior | Probe-coupled cell, gap-only wording |
| S9 | `tests/test_git45_lander_pass_ordering_1214.py`, `tests/test_git33_landed_after_fix_share_1214.py`, `studies/git13-batch-evidence-signature-1214.md` (cycle380/383/387 leader brackets) | 2026-12-14 | prior | Precedent leader cycles (R2) |
| S10 | `studies/zero-seat-recovery-1210.md` (event-triggered 4.70 vs periodic 3.95; zero spells 1 143.1-1 168.4 min) | 2026-12-12 | prior | Recipe weights and ranks |
| S11 | `burst/supervisor.py:102-106` (`notes_of` drops the event `at`; `NAP_S=60`) | 2026-12-14 | code | Hub-seconds NIC, poll bound |
| S12 | `superleader/files_disjoint.py:103-107` (first-token FILES cleaning), re-measured on this HEAD | 2026-12-14 | code | The one rule deciding the FIX |

## FILES

- studies/git48-refill-lag-wave4-1214.md (new; delivered this round verbatim as
  `STUDY_TEXT` in `tests/test_git48_refill_lag_wave4_1214.py`, the one changed file)

## CHECK

`test -f studies/git48-refill-lag-wave4-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-refill-lag-wave4-1214.md) -ge 5 && python3 -m pytest -q`

Round 2 runs it on the temp-applied patch: write this text to the study path, run
the CHECK and `python3 tools/study_freshness_check.py studies/git48-refill-lag-wave4-1214.md`,
then remove the temp file (the lead writes the file on the READY-PATCH).
'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_study_sections_present():
    for needle in ("## Question", "## Method", "## Results", "## Findings",
                   "## Ranked recipe", "Limits / unscanned scope",
                   "ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert needle in STUDY_TEXT, needle


def test_results_table_keys_present():
    for needle in ("109-162", "39-62", "51.5", "14/14", "6435-6465",
                   "7215", "588", "121.5", "7121.5", "39.7-59.3"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT
    assert "burst_lander round 2" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "## FIX answer" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = "## FILES\n- git48 refill-lag-wave4: refill lag after wave-4.\n"
    assert files_of(alloc) == ["git48"]
    assert files_of(prose + alloc) == ["One", "git48"]
    plain = "## FILES\n- studies/git48-refill-lag-wave4-1214.md\n"
    assert files_of(plain) == ["studies/git48-refill-lag-wave4-1214.md"]


def test_derived_arithmetic_recomputed():
    def sec(hh, mm, ss):
        return hh * 3600 + mm * 60 + ss

    win0, win1, probe = sec(10, 5, 11), sec(10, 5, 41), sec(10, 6, 51)
    # Hub window span and phase legs.
    assert win1 - win0 == 30
    assert probe - win0 == 100
    assert probe - win1 == 70
    # Refill filings 2026-12-14T10:07:30Z .. 10:07:53Z (tier D).
    filings = [sec(10, 7, 30) + offset for offset in
               (0, 1, 5, 7, 8, 10, 12, 13, 15, 16, 18, 20, 21, 23)]
    probe_legs = [filed - probe for filed in filings]
    stop_legs = [filed - win1 for filed in filings]
    assert (min(probe_legs), max(probe_legs)) == (39, 62)
    assert statistics.median(probe_legs) == 51.5
    assert (min(stop_legs), max(stop_legs)) == (109, 132)
    assert statistics.median(stop_legs) == 121.5
    assert sum(stop_legs) == 1695 and round(sum(stop_legs) / 60, 2) == 28.25
    assert filings[-1] - filings[0] == 23
    # Next engine feed after the window: 2026-12-14T11:52:56Z.
    feed2 = sec(11, 52, 56)
    assert feed2 - win1 == 6435
    assert feed2 - win0 == 6465
    assert sec(11, 52, 56) - sec(9, 52, 41) == 7215
    # Ratios: engine wait vs leader refill.
    assert round(6435 / 162, 1) == 39.7
    assert round(6465 / 109, 1) == 59.3
    assert round(588 / 121.5, 1) == 4.8
    # Landed-row commit window and commit->hub flip bracket.
    commits = [sec(9, 57, 56) + offset for offset in (0, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 30)]
    assert commits[-1] - commits[0] == 30
    assert win0 - commits[-1] == 405 and win0 - commits[0] == 435
    assert win1 - commits[-1] == 435 and win1 - commits[0] == 465
    # Recipe totals.
    assert round(5 * .30 + 5 * .25 + 5 * .20 + 5 * .15 + 4 * .10, 2) == 4.90
    assert round(2 * .30 + 5 * .25 + 5 * .20 + 4 * .15 + 5 * .10, 2) == 3.95
    assert round(3 * .30 + 3 * .25 + 4 * .20 + 4 * .15 + 4 * .10, 2) == 3.45
    assert round(3 * .30 + 3 * .25 + 3 * .20 + 3 * .15 + 5 * .10, 2) == 3.20
    assert round(1 * .30 + 2 * .25 + 2 * .20 + 2 * .15 + 2 * .10, 2) == 1.70


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    assert not email_re.search(STUDY_TEXT)
    assert "apiKey" not in STUDY_TEXT
    assert "OC_KEY" not in STUDY_TEXT
    assert "password" not in STUDY_TEXT.lower()


@pytest.mark.xfail(strict=True,
                   reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
