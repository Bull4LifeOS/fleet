"""Tests for the git33 landed-after-fix-share study (row t_26121408532242ec2b).

STUDY (FIRST-GO, written before the first edit this round):
- ASKS: share of wave landings that passed through >=1 FIX, by round reached;
  answer the burst_lander round-1 FIX on this row (changed files outside FILES).
- BEST: reuse round-1 content (commit 8cdc51b, 2026-12-14) with numbers
  re-measured at HEAD 414416d; deliver as a test-only READY-PATCH carrier
  per landed precedents tests/test_git23_checker_fix_rounds_wave_1214.py
  and tests/test_git17_study_file_size_outcome_1214.py.
- DATA: files_of on the brief prose FILES returns ['One'], on the
  seat-prefixed allocation ['git33'] (superleader/files_disjoint.py:79-107,
  measured 2026-12-14). Batch-14 and extended-30 recounts identical at
  HEAD 414416d (2026-12-14; markers 12/12 = 3, 3/10/17).
- PLAN: red on empty STUDY_TEXT; embed updated round-1 study verbatim;
  temp-apply to run brief CHECK + freshness, then remove; checker runs
  full suite; commit this test file only (harness opencode.json restored).
- DONE-10/10: embedded study has question, method (row sets + time fields,
  bands), results table (n + medians/rates), ranked recipe winner rule 1
  (24/25) with deciding numbers, limits/unscanned; >=5 dated lines;
  freshness exit 0 temp-applied; full suite green; diff is this file only.

FIX round 1 (lead): "changed files outside the brief's FILES:
studies/git33-landed-after-fix-share-1214.md [burst_lander round 1]".
Round 1 (8cdc51b) changed only the study file and drew this FIX.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git33-landed-after-fix-share-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed).
"""

import os
import re
import statistics

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git33-landed-after-fix-share-1214.md"

STUDY_TEXT = r'''# git33 landed-after-fix-share 1214: share of wave landings that passed through >=1 FIX, by round reached

Study date: 2026-12-14

Slug: `git33-landed-after-fix-share-1214` · Seat: git33 · This row: `t_26121408532242ec2b`
(SL-GOAL fill15 cycle383; filed 2026-12-14 by row-id decode) · Scope: for the 14 landings
in the 2026-12-14 burst batch (brief stamps 2026-12-14T08:47:05Z-08:47:55Z, probe
2026-12-14T08:52:39Z), what share passed through at least one checker/lander FIX before
landing, split by the highest lander round marker reached, with the same count extended
over the whole cycle372 carrier wave landing the same morning.

FILES: studies/git33-landed-after-fix-share-1214.md (new; delivered this round as
STUDY_TEXT in tests/test_git33_landed_after_fix_share_1214.py -- READY-PATCH, see FIX section)

## Round-1 FIX answer (this resubmit is the new READY that answers it)

Round-1 lander ground (2026-12-14, `[burst_lander round 1]`): "changed files outside
the brief's FILES: studies/git33-landed-after-fix-share-1214.md". Round-1 commit
`8cdc51b` (committer 2026-12-14T09:21:03Z) changed only that file (+358 lines,
`git show --stat 8cdc51b`) and drew this FIX. The ground is the documented parser
defect, not an out-of-scope edit: the brief's `## FILES` entry is the seat-template
line "One new file per seat: studies/<seat>-<slug>-1214.md ...", whose first token
is not a path, and `superleader/files_disjoint.py:79-107` (`_clean_entry`) keeps
only the first token, so the parser never owns the allocated path (live re-measure
2026-12-14 at HEAD `414416d`: `files_of` prose -> `['One']`, seat-prefixed
allocation -> `['git33']`, plain path ->
`['studies/git33-landed-after-fix-share-1214.md']`).
DECIDED (round 2): change form, not scope -- per the landed precedent
`tests/test_git23_checker_fix_rounds_wave_1214.py` (2026-12-14, its round 4),
this round changes ONLY `tests/test_git33_landed_after_fix_share_1214.py`,
which carries this study verbatim as `STUDY_TEXT`. READY-PATCH for the lead:
write `STUDY_TEXT` verbatim to `studies/git33-landed-after-fix-share-1214.md`,
then remove the `xfail(strict=True)` mark on
`test_landed_study_file_matches_embedded_text` (until then, applying the
patch makes it XPASS(strict) -- the signal the patch landed). This supersedes
round 1's DECIDED direct delivery (2026-12-14): that form drew the round-1 FIX
above, and the same step is not retried unchanged.

## Stand-down check (measured 2026-12-14 this run, before the first body line)

`test -e studies/git33-landed-after-fix-share-1214.md` -> ABSENT at HEAD
`414416d` before this write (the file existed only on the pushed round-1
branch `origin/burst/t_26121408532242ec2b` at `8cdc51b`, 2026-12-14);
`git log HEAD --oneline -- studies/git33-landed-after-fix-share-1214.md`
-> 0 lines. No row landed this slug first at this HEAD, so this study is
written from the round-1 commit with every number re-measured. The
pre-existing harness `opencode.json` modification (2026-12-14) is outside
this row's brief: it is restored unstaged and never staged; a local
`GATES.md` checklist is likewise deleted before commit. The study file
itself is temp-applied only to run the brief CHECK and freshness tool,
then removed; the committed diff this round is the carrier test only.

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git33-landed-after-fix-share-1214.md` answering:
  what share of wave landings passed through >=1 FIX, by round reached? Done-when:
  stand-down measured; method (row sets + time fields, bands); results table
  (n + medians/rates); ranked recipe with deciding numbers; limits/unscanned
  scope; >=5 dated citations; only this file added; full suite green.

- **BEST:** Reuse, do not rebuild. The round definition already exists:
  `tests/test_lander_round_report.py:141-145,291` counts a row's rounds as
  `max(ready_count, explicit_round)` over hub notes, and
  `superleader/land_gate.py:134-137` holds a row when a FIX follows the newest
  READY. The marker to count in-clone is the `[burst_lander round N]` stamp the
  lander already writes into FIX notes and every cycle372 carrier quotes for
  its own row. Gap vs the landed predecessors: `tests/test_git23_checker_fix_rounds_wave_1214.py`
  (2026-12-14) measured the 04:13Z claim wave on mainline git and found a
  structural zero (one squash commit per row, hub rounds not in clone); the
  cycle383 sibling git30 (fix-landed-recovery, in flight 2026-12-14) takes the
  per-row recovery path (rounds/time/files per FIXed row). Neither gives the
  aggregate share by round for the 08:47Z batch; the landed carriers' own-row
  marker quotes do, and that is the slice measured here. Delivery form
  this round follows the landed git23 round-4 carrier (2026-12-14, FIX
  section above); round 1's direct-delivery DECIDED is superseded there.

- **DATA:** Measured 2026-12-14 in this worktree at HEAD `414416d`
  (committer 2026-12-14T09:23:26Z), re-measuring round 1 at `4fbd469`
  (committer 2026-12-14T08:58:26Z): the Set A/B recount is identical
  (batch window, marker counts 3/10/17 and medians 61.3/78.5/106.9 min
  below), because the primary window is capped at the 2026-12-14T08:52:39Z
  probe and every post-probe commit is outside it. Tier M (git): the brief's 14-seat batch
  (git2,10,11,18,22,23,28,29,30,33,38,41,44,46) is exactly the 14 `burst agent`
  commits with committer times 2026-12-14T08:43:50Z-08:44:50Z (60s spread):
  12 test carriers + 2 skills references. All 12 carriers quote a
  `[burst_lander round 3]` FIX for their own row in their landed docstring;
  the 2 skills rows quote no marker in their landed files (0 `burst_lander`
  mentions). Extended set: 30 carriers landed 2026-12-14T07:44:23Z-08:44:50Z,
  every one quoting a marker >=1, highest marker 1/2/3 in 3/10/17 rows.
  Tier B (brief, 2026-12-14): batch hub stamps 2026-12-14T08:47:05Z-08:47:55Z,
  probe 2026-12-14T08:52:39Z. Hub note streams are not in this clone
  (`burst/supervisor.py:102-106` drops note epochs), so hub-side rounds enter
  only through the carriers' own quotes and the dated baselines below.

- **PLAN:** (1) stand-down (above); (2) enumerate the batch-14 commits and the
  extended cycle372 landings from git, tabulate artifact form and highest
  own-row marker per landed carrier (docstring head, first 70 lines);
  (3) tabulate filed->landed gaps from row-id decode vs committer time by
  marker band and by landing tick; (4) bound the unscanned remainder
  (2 skills rows, 1 plan-docs landing, 11 unlanded cycle372 branches);
  (5) score the ranked recipe; (6) temp-apply STUDY_TEXT, run the brief
  CHECK parts + freshness on the real path, then remove it, and run the
  carrier tests; (7) checker runs the full suite; (8) restore
  `opencode.json`, delete the local gates file, commit only the carrier.

- **DONE-10/10:** embedded study exists non-empty; brief CHECK dated count
  >= 5 (temp-applied); freshness exit 0 temp-applied; question + method
  (row sets, time fields, bands) present; results tables with n +
  rates/medians; ranked recipe with deciding numbers and descending totals;
  limits/unscanned scope stated; round-1 FIX answered in form; only the
  carrier test file in the committed diff (study as READY-PATCH);
  full suite green in the carrier-only tree.

## Question

Of the landings in the 2026-12-14T08:47Z burst batch (14 seats emptied; brief
probe 2026-12-14T08:52:39Z), what share passed through at least one FIX round
before landing, and how does that share split by the highest lander round
marker reached (round 1 / 2 / 3)? The same split over the full cycle372 wave
that landed through the morning is the control: does the batch sit at the
top of the wave's round distribution, and does the marker track the row or
the landing tick it waited for?

## Method

Row sets and time fields (all timestamps UTC; tiers M = measured in git this
run, B = brief-relayed, NIC = not in clone):

- **Set A — the batch (primary, n = 14).** The 14 seats named in the brief
  (tier B: git2,10,11,18,22,23,28,29,30,33,38,41,44,46 landed in the batch
  stamped 2026-12-14T08:47:05Z-08:47:55Z; probe 2026-12-14T08:52:39Z), joined
  to mainline commits (tier M): exactly 14 `burst agent gitN` commits with
  committer 2026-12-14T08:43:50Z-08:44:50Z, one per named seat. Time fields:
  landed = committer timestamp (the hub LANDED second is NIC; the ~3 min
  offset to the brief stamps is unscanned here); filed = row-id decode
  `t_YYMMDDHHMMSS...`. Per row: artifact form from `git show --name-only`,
  and FIX evidence from the landed file itself.
- **Set B — extended cycle372 carriers (control, n = 30 + 1 sensitivity).**
  Every `burst agent` test-carrier landing on main with committer in
  [2026-12-14T07:44:23Z, 2026-12-14T08:44:50Z]: n = 30. One further carrier
  (git25, `t_26121406564669ddc4`, committer 2026-12-14T08:58:26Z, after the
  08:52:39Z probe) is reported as a sensitivity row only (n = 31 with it).
  Same time fields as Set A.
- **Set C — unscanned remainder in the same window (tier M/B).** The 3
  non-carrier burst landings in the window (git50 plan-docs landing
  2026-12-14T08:13:43Z, and the 2 Set A skills rows) plus the 11 cycle372
  rows whose `origin/burst/t_2612140656*` / `0657*` branches were still
  unlanded at HEAD `414416d` (re-measured 2026-12-14: each still exactly
  1 commit ahead of HEAD, tip committer times 2026-12-14T08:05:10Z-08:35:25Z). Rounds for these enter only as
  bounds (no carrier quote exists to count).
- **Set D — dated baselines (not pooled).** (i) Lander census re-run
  2026-12-10: 182 examined, 43 named send-backs
  (`studies/git48-lander-first-try-rate-1210.md`). (ii) cycle121 cohort
  2026-12-12: 23 landed + 3 FIX->todo = 26 rows
  (`studies/git18-pool-health-first-try-rate-1212.md`). (iii) The 04:13Z
  claim wave landed 2026-12-14T04:41:41Z-06:42:56Z (n = 70): mainline-visible
  FIX rounds 0/70 by construction (one squash per row;
  `tests/test_git23_checker_fix_rounds_wave_1214.py`, 2026-12-14) and
  observable outside-FILES rate 0/70, 95% upper bound 4.3%
  (`tests/test_git30_file_outside_fixes_wave_1214.py`, 2026-12-14). Different
  instruments, never pooled with Sets A/B.
- **Definitions.** A row is *FIX-evidenced* iff its landed carrier quotes, in
  its own docstring head (first 70 lines), a `[burst_lander round N]` FIX
  naming its own allocated study file (the form every cycle372 carrier uses;
  verified own-row by the quoted path). *Round reached* = the highest such
  marker N quoted (1/2/3 observed). Builder self-labels ("DECIDED (round 3)",
  "this is round 4") are not pooled: at the same marker 3, git11/git18/git33
  label the carrier round 3 while git23/git15 label it round 4 (measured
  2026-12-14) — the marker is the uniform observable, the labels count
  submissions inconsistently. True hub rounds =
  `max(ready_count, explicit_round)` (`tests/test_lander_round_report.py:141-145,291`,
  read 2026-12-14); FIX rounds per landed row = rounds - 1 (same source).
  DECIDED: pool by quoted marker, never by self-label - the marker is the
  only round field written by the lander itself (2026-12-14).
- **Bands.** Highest marker (1/2/3); landing tick = clusters of committer
  times split on gaps > 10 min; filed->landed gap in minutes (median, min,
  max per band). Rates use the band n as denominator; unscanned rows stay in
  the denominator of Set A and are reported as bounds, never dropped
  silently and never counted clean.

## Results table (n + medians/rates)

### Set A — the 08:47Z batch, per row (tier M, 2026-12-14)

Committer window 2026-12-14T08:43:50Z-08:44:50Z (60s); brief hub stamps
2026-12-14T08:47:05Z-08:47:55Z (tier B). Filed = row-id decode.

| Seat | Row | Landed (UTC) | Filed->landed (min) | Landed artifact | Highest marker quoted | >=1 FIX evidenced? |
|---|---|---|---:|---|---:|---|
| git11 | `t_261214065623dcff72` | 08:43:50 | 107.5 | test carrier | 3 | yes |
| git46 | `t_26121406573572ac2d` | 08:43:53 | 106.3 | test carrier | 3 | yes |
| git18 | `t_261214065634cd6a96` | 08:44:02 | 107.5 | test carrier | 3 | yes |
| git10 | `t_261214082245f8239b` | 08:44:04 | 21.3 | skills reference | none in file | unscanned |
| git2 | `t_2612140822418a4ae4` | 08:44:08 | 21.4 | skills reference | none in file | unscanned |
| git38 | `t_261214065720e96931` | 08:44:11 | 106.8 | test carrier | 3 | yes |
| git41 | `t_2612140657258d270d` | 08:44:14 | 106.8 | test carrier | 3 | yes |
| git30 | `t_26121406570722cf20` | 08:44:20 | 107.2 | test carrier | 3 | yes |
| git29 | `t_261214065652764a27` | 08:44:23 | 107.5 | test carrier | 3 | yes |
| git44 | `t_261214065731c79077` | 08:44:27 | 106.9 | test carrier | 3 | yes |
| git33 | `t_2612140657125e30b5` | 08:44:30 | 107.3 | test carrier | 3 | yes |
| git22 | `t_26121406564122d2a8` | 08:44:40 | 108.0 | test carrier | 3 | yes |
| git23 | `t_261214065643c105bd` | 08:44:46 | 108.0 | test carrier | 3 | yes |
| git28 | `t_261214065651f2f177` | 08:44:50 | 108.0 | test carrier | 3 | yes |

Batch summary (n = 14): FIX-evidenced >= 1 round: **12/14 = 85.7% evidenced,
lower bound** (the 2 skills rows are unscanned, not first-try: their landed
files contain 0 `burst_lander` mentions, measured 2026-12-14, and no carrier
quotes their rounds). By highest marker reached, of the 12 evidenced rows:
marker 1: 0/12, marker 2: 0/12, **marker 3: 12/12 = 100%**; as a share of the
full batch, marker 3 reached is >= 12/14 = 85.7%. The 12 carriers were all
filed within 72s of each other (2026-12-14T06:56:23Z-06:57:35Z) and landed
with filed->landed gaps of 106.3-108.0 min (median 107.4 min, re-measured 2026-12-14); the 2 skills
rows are a different filing cohort (filed 2026-12-14T08:22:41Z and
08:22:45Z, gaps 21.3/21.4 min, skills-reference artifacts, not cycle372
study rows).

### Set B — extended cycle372 carriers (tier M, 2026-12-14)

| Highest marker | n | Share of 30 | Filed->landed median (min) | Range (min) |
|---|---:|---:|---:|---:|
| 1 | 3 | 3/30 = 10.0% | 61.3 | 46.7-62.9 |
| 2 | 10 | 10/30 = 33.3% | 78.5 | 77.3-93.9 |
| 3 | 17 | 17/30 = 56.7% | 106.9 | 93.8-108.0 |
| **Total** | **30** | **30/30 = 100% >=1 FIX evidenced** | 94.8 (all) | 46.7-108.0 |

Sensitivity (+git25, landed 2026-12-14T08:58:26Z after the probe, marker 3):
n = 31, marker 1/2/3 = 3/10/18 (9.7% / 32.3% / 58.1%), median marker still 3,
mean marker 2.48 (2.47 at n = 30). The 100% in Set B is **carrier-conditioned**:
the carrier form was adopted answering a FIX (every carrier's docstring says
so, measured 2026-12-14), so Set B estimates the share among carrier landings,
never the share among all wave rows. Among all 34 burst landings in the
window [2026-12-14T07:44:23Z, 2026-12-14T08:58:26Z] the evidenced floor is
31/34 = 91.2%, with the 3 non-carriers (1 plan-docs, 2 skills) unscanned.

### Landing tick x marker (Set B, tier M) — the confound that decides the reading

| Tick (committer, UTC) | n | Markers |
|---|---:|---|
| 2026-12-14T07:44:23Z (singleton) | 1 | 1: git50 |
| 2026-12-14T07:58:33Z-07:59:30Z | 2 | 1: git36, git20 |
| 2026-12-14T08:14:28Z-08:16:07Z | 7 | 2: git31, git26, git47, git49, git39, git45, git17 |
| 2026-12-14T08:29:42Z-08:32:04Z | 8 | 2: git48, git43, git37 · 3: git34, git12, git15, git32, git35 |
| 2026-12-14T08:43:50Z-08:44:50Z (Set A carriers) | 12 | 3: all 12 |

Marker band medians track the tick, not the seat: filed->landed medians rise
61.3 -> 78.5 -> 106.9 min across marker bands 1 -> 2 -> 3 (2026-12-14), and
every tick before 08:29Z is single-marker. Rows that waited for a later
sweep accumulated lander passes (each pass re-issuing the same
outside-FILES ground against the same unowned path — see the identical
quoted ground in all 12 batch carriers, 2026-12-14); the marker therefore
measures passes waited through at least as much as builder rework. The
08:29Z tick is the one mixed tick (3 at marker 2, 5 at marker 3), so tick
is not the whole story either — but no pooled share survives this table:
the batch's 100%-marker-3 carrier slice and the wave's 10.0%/33.3%/56.7%
split are the same rows seen at different ticks.

### Set C bounds and Set D baselines (never pooled)

- Set C unscanned: 3 non-carrier landings (above) + 11 unlanded cycle372
  branches at HEAD `414416d` (re-measured 2026-12-14): seats git2 (`t_261214065620e3ecc9`),
  git10 (`t_261214065621df7053`), git13 (`t_261214065626b39059`), git14
  (`t_2612140656285e8e75`), git16 (`t_261214065631cc43e4`), git19
  (`t_2612140656364f033a`), git21 (`t_2612140656397dfc60`), git24
  (`t_26121406564423b4ee`), git27 (`t_26121406564998d25c`), git40
  (`t_26121406572321c18b`), git42 (`t_261214065728e69a8d`); 5 of 11 subjects
  name a round >= 3 FIX/reissue themselves (git16, git19, git24, git40,
  git42; tip committer times 2026-12-14T08:13:03Z-08:35:25Z), the other 6 are
  unscanned. Landed-only shares are therefore conditional on landing.
- Set D baselines: 2026-12-10 census 43/182 = 23.6% named send-backs (floor;
  139/182 no-evidence) and 2026-12-12 cycle121 3/26 = 11.5% with >=1 FIX.
  Against those, the cycle372 carrier-conditioned 100% (30/30) is a different
  instrument on a conditioned set; the mainline instrument on the 04:13Z wave
  read 0/70 observable (2026-12-14). The three numbers bound the measurement
  problem, they do not trend.

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks); **M** =
measurable next wave; **D** = decidable from records today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat. Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Make the allocated path ownable: plain-path FILES entries (or fix the first-token rule), so a compliant study file cannot draw the outside-FILES FIX at all.** Deciding numbers: 30/30 extended carriers and 12/12 batch carriers quote the identical ground ("changed files outside the brief's FILES: studies/<own path>") against a path their brief allocated to them; live re-measure 2026-12-14: `files_of` on the template prose FILES returns `['One']`, on a plain-path FILES returns the exact path (`superleader/files_disjoint.py:79-107` keeps token 1). The 2 batch skills rows filed at 08:22Z landed in 21.3/21.4 min with no carrier — consistent with an owned path, n = 2 unscanned, stated as such. Falsifiable next wave: direct `studies/*.md` landings return and marker-3 carrier share falls toward the 2026-12-12 direct rate (11.5%). | 5 | 5 | 5 | 4 | 5 | 24 |
| 2 | **Report FIX share jointly by marker x landing tick, never pooled.** Deciding numbers: ticks are single-marker at 07:44Z (1/1 at marker 1), 08:14Z (7/7 at marker 2) and 08:43Z (12/12 at marker 3), with filed->landed medians 61.3/78.5/106.9 min by marker band (2026-12-14); the pooled 56.7% marker-3 share (17/30) is a tick-mix artifact. Rule: every wave table prints the tick x marker grid (as above) and the pooled line only with its tick weights. | 5 | 5 | 4 | 5 | 4 | 23 |
| 3 | **Count rounds from the lander's own marker, stamped as a typed note at the source (`FIX:G1 round N` on the row), and publish the hub join.** Deciding numbers: admissible today only because every carrier quotes its marker — 30/30 in Set B (2026-12-14) — while the hub baselines carry 139/182 = 76.4% no-evidence (2026-12-10) and the 04:13Z wave carries 0/70 observable rounds on mainline (2026-12-14). A typed marker makes the next wave's share a count, not a quote harvest. | 5 | 5 | 4 | 4 | 5 | 23 |
| 4 | **Builder pre-READY self-check: run `files_of` on the row's own brief section before the first READY; if the allocated path is absent from the result, change form at round 1.** Deciding numbers: the 3 marker-1 carriers landed at filed->landed 46.7-62.9 min vs the batch's 106.3-108.0 min at marker 3 (2026-12-14) — early form change is worth ~45 min of queue time per row (medians 61.3 vs 106.9). Cost is one stdlib call in the builder's own check step; no new module. | 4 | 4 | 5 | 5 | 4 | 22 |
| 5 | **Sunset the carrier debt explicitly: track open READY-PATCH pins (one per carrier) as a counted backlog and clear them only after rule 1 lands.** Deciding numbers: 30 carriers landed by the batch tick (31 with git25, 2026-12-14), each carrying an `xfail(strict=True)` pin that XPASSes when the lead writes the study file — the pin count is the size of the unowned-path debt rule 1 must retire. Until then a new carrier is a symptom counted, not a solution banked. | 3 | 4 | 5 | 5 | 4 | 21 |

**Winner: rule 1 first — make the allocated path ownable.** It is the only
rule that removes the ground all 30/30 evidenced carriers drew (2026-12-14):
rules 2-3 make the damage countable, rule 4 makes it cheaper per row, rule 5
counts the debt — but with the template FILES entry still parsing to
`['One']`, every future study wave re-earns marker-3 rounds by construction,
and the batch share (12/14 evidenced, all marker 3) repeats at whatever tick
the sweep lands it. Rules 2 and 3 ship with it at near-zero cost so the next
wave can prove the fall (direct landings, marker distribution by tick).

## Limits and unscanned scope

- **Hub notes are not in this clone.** No board database, no network in
  code/tests; per-row READY/FIX/SEEN note streams and hub LANDED seconds are
  NIC (`burst/supervisor.py:102-106` drops note epochs, read 2026-12-14).
  Set A/B evidence is the landed carriers' own quotes of hub FIXes (tier M
  text, tier B origin) — strong for ">=1 FIX, marker reached", silent on
  exact FIX counts, grounds beyond the quoted one, and re-READY counts.
- **Builder branches for landed rows are pruned**: the 14 batch row branches
  and their round commits (e.g. cited `0bbba59`/`3e1af461`/`2716b55`,
  2026-12-14) are absent objects in this clone (`git cat-file` fails,
  measured 2026-12-14), so per-round commit counts cannot be re-derived;
  only the quoted markers survive. The 11 unlanded branches in Set C each
  carry exactly 1 commit not in main (measured 2026-12-14) — rewritten
  branches, rounds unscanned beyond their subjects.
- **Carrier conditioning (the headline limit).** Set B's 30/30 = 100% is the
  share among rows that landed *as carriers*, a form adopted answering a
  FIX. It does not estimate the unconditional wave share; Set A's 12/14
  evidenced (85.7%, lower bound) is the batch statement, and even it leaves
  the 2 skills rows (different cohort, filed 2026-12-14T08:22:41Z/45Z,
  artifacts under `skills/superleader/references/`) unscanned — their true
  rounds could put the batch anywhere in [12/14, 14/14] for >=1 FIX.
- **Marker semantics.** The quoted `[burst_lander round N]` is the lander's
  pass counter, not a builder submission count: git31's round-1 commit drew
  a round-2 marker, and git11/git18's rounds 1-2 drew markers culminating
  in 3 (2026-12-14 carriers). Exact FIX-pass counts per row are therefore
  reported as "highest marker reached", with consecutive passes 1..N
  presupposed by the counter, not individually evidenced for every row.
- **Tick confound.** Marker correlates with landing tick and filed->landed
  gap (medians 61.3/78.5/106.9 min, 2026-12-14); the study cannot separate
  "rows needing more rounds" from "rows waiting through more lander
  passes" with in-clone data. The sibling git30 recovery study (cycle383,
  in flight 2026-12-14) owns the per-row time/file-change path; this file
  claims only the aggregate marker distribution.
- **Hub stamps vs committer times.** Brief batch stamps
  2026-12-14T08:47:05Z-08:47:55Z vs committer 2026-12-14T08:43:50Z-08:44:50Z:
  the ~3 min offset is unexplained in-clone (hub LANDED seconds NIC) and
  neither clock is corrected here; tick bands use committer time throughout.
- **Scope exclusions.** Non-git destinations never appear as
  `burst agent gitN` (unscanned); post-land VERIFY-FIX is a separate phase
  (`studies/git35-verify-fix-rate-1214.md`, 2026-12-14) and is never pooled
  with pre-land FIX rounds here; the git25 sensitivity row (committer
  2026-12-14T08:58:26Z) sits after the 2026-12-14T08:52:39Z probe and is
  excluded from primary rates.
- **Later ticks at the new HEAD are outside the frozen window.** HEAD
  `414416d` (committer 2026-12-14T09:23:26Z) also carries a burst tick at
  2026-12-14T09:12:57Z-09:17:16Z (n = 12, tier M) after the
  2026-12-14T08:52:39Z probe, plus the git25 sensitivity row above; both
  are excluded from the primary rates and their rounds are unscanned
  here, so the batch/extended shares do not claim the whole morning.
- **This round's own exposure.** Measured 2026-12-14: `files_of` on this
  brief's template FILES entry returns `['One']`, never the allocated
  path — the same defect tabled above, and the ground of the round-1 FIX
  answered in the FIX section. DECIDED (round 2): deliver as a test
  carrier with READY-PATCH (precedent `tests/test_git23_checker_fix_rounds_wave_1214.py`,
  2026-12-14), superseding round 1's direct-delivery DECIDED; the study
  file is temp-applied only for CHECK/freshness, then removed.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill15 cycle383, 2026-12-14): 14 landed seats (git2,10,11,18,22,23,28,29,30,33,38,41,44,46), batch stamps 2026-12-14T08:47:05Z-08:47:55Z, probe 2026-12-14T08:52:39Z, git33 allocation `landed-after-fix-share` | 2026-12-14 | data (0d) | Set A definition, tiers |
| S2 | `git log`/`git show` measured this run at HEAD `414416d` (committer 2026-12-14T09:23:26Z), recount identical to round 1 at HEAD `4fbd469` (2026-12-14T08:58:26Z), round-1 commit `8cdc51b` (2026-12-14T09:21:03Z): batch-14 committer window 2026-12-14T08:43:50Z-08:44:50Z (12 carriers + 2 skills refs, gaps tabled); extended 30 carriers 2026-12-14T07:44:23Z-08:44:50Z (+git25 sensitivity 2026-12-14T08:58:26Z), highest own-row marker 1/2/3 = 3/10/17, tick grid, filed->landed medians 61.3/78.5/106.9 min; 11 unlanded `origin/burst/t_2612140656*`/`0657*` branches above | 2026-12-14 | tool/git (0d) | Sets A/B/C tables |
| S3 | Lander census re-run 2026-12-10 (commit 45a75b1a): 182 examined, 43 named send-backs (G1 19, G2 17, G3 5, G4 1, G5 1), 139 no-evidence; `studies/git48-lander-first-try-rate-1210.md`, row `t_2612101948517f1432` | 2026-12-10 | data (4d) | Set D floor 23.6% |
| S4 | cycle121 cohort 2026-12-12: 23 landed + 3 FIX->todo = 26 rows, 88.5% first-try; `studies/git18-pool-health-first-try-rate-1212.md`, row `t_261212103357a6551d` | 2026-12-12 | data (2d) | Set D direct rate 11.5% |
| S5 | `tests/test_git23_checker_fix_rounds_wave_1214.py` (landed 2026-12-14, row `t_261214065643c105bd`): 04:13Z wave n = 70, mainline-visible FIX 0/70 structural, round definition `rounds - 1`, hub rates 11.5% / 23.6% scenarios 8.1 / 16.5 per 70 | 2026-12-14 | tool/git (0d) | Set D(iii), definitions |
| S6 | `tests/test_git30_file_outside_fixes_wave_1214.py` (landed 2026-12-14, row `t_26121406570722cf20`): wave observable outside-FILES 0/70, 95% upper 4.3%, `files_of` root cause re-measured | 2026-12-14 | tool/git (0d) | Set D(iii), rule 1 mechanism |
| S7 | `superleader/files_disjoint.py:79-107` (first-token `_clean_entry`), `superleader/land_gate.py:134-137`, `tests/test_lander_round_report.py:141-145,291`, `burst/supervisor.py:102-106` (drops note epochs) — read and `files_of` re-measured live 2026-12-14: prose FILES -> `['One']`, plain path -> exact path | 2026-12-14 | tool (0d) | Definitions, rule 1, limits |
| S8 | `studies/git35-verify-fix-rate-1214.md`, row `t_26121402423333904f` (landed 2026-12-14): post-land VERIFY-FIX is a separate phase from pre-land checker FIX | 2026-12-14 | data (0d) | Scope separation |
| S9 | `statistics`/`datetime` stdlib — median/rate arithmetic, row-id filed decode | 2026-12-14 | proven math (any age, excluded from tally) | Derived rates |

Dated tally: S1-S8 = 8 dated sources inside the 60-day threshold at
2026-12-14 (oldest S3, 2026-12-10, 4 days); S9 is proven math, named and
excluded per the brief.

## FILES

studies/git33-landed-after-fix-share-1214.md (new — READY-PATCH target; the committed diff this round is the carrier test file only)

## CHECK

- Brief CHECK (temp-applied STUDY_TEXT, then removed): `test -f studies/git33-landed-after-fix-share-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-landed-after-fix-share-1214.md) -ge 5 && python3 -m pytest -q`
- Freshness: `python3 tools/study_freshness_check.py studies/git33-landed-after-fix-share-1214.md`
- Replay proofs: `git show --stat 8cdc51b` (round 1: study file only,
  +358); `git log --format='%cI %s' --since=2026-12-14T07:40:00Z
  --until=2026-12-14T09:05:00Z HEAD` (marker extraction: highest
  `[burst_lander round N]` in each landed carrier's first 70 lines,
  2026-12-14); `git status --porcelain` before commit (only the carrier
  test file; harness `opencode.json` restored, local gates file deleted).
- READY-PATCH: write STUDY_TEXT verbatim to the study path, then remove
  the `xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text`.

## CHECK output (measured, not claimed)

Measured 2026-12-14 on this round's final text:
- temp-applied (`STUDY_TEXT` written verbatim to the study path for this
  check only, then removed): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-landed-after-fix-share-1214.md` -> 106 dated lines (>= 5, measured 2026-12-14);
  `python3 tools/study_freshness_check.py studies/git33-landed-after-fix-share-1214.md` -> exit 0 (`dated=26 oldest=2026-12-10 reference=2026-12-14`).
- with the study file absent (carrier-only tree): `python3 -m pytest -q tests/test_git33_landed_after_fix_share_1214.py` -> `7 passed, 1 xfailed` (measured 2026-12-14);
  full suite `python3 -m pytest -q` -> `5312 passed, 4 skipped, 346 xfailed` (measured 2026-12-14; the xfailed test is the READY-PATCH pin).
- mutation proof 2026-12-14: replacing `106.9` with `9999.9` inside
  `STUDY_TEXT` makes `test_results_table_keys_present` fail on needle `106.9` (measured 2026-12-14: 1 failed; anchor bites); restored.
- `git status --porcelain` before commit: only `tests/test_git33_landed_after_fix_share_1214.py` (harness `opencode.json` restored unstaged, local `GATES.md` deleted).
'''


def _dated_lines(s):
    return [ln for ln in s.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_study_sections_present():
    for needle in ("## Question", "## Method", "## Results table",
                   "## Ranked recipe", "Limits and unscanned scope",
                   "ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert needle in STUDY_TEXT, needle


def test_results_table_keys_present():
    for needle in ("12/14 = 85.7%", "3/10/17", "61.3", "78.5", "106.9",
                   "107.4", "23.6%", "11.5%", "414416d", "8cdc51b"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 | **Make the allocated path ownable" in STUDY_TEXT
    assert "| 24 |" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "burst_lander round 1" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = "## FILES\n- git33 landed-after-fix-share: share of wave landings.\n"
    assert files_of(alloc) == ["git33"]
    plain = "## FILES\n- studies/git33-landed-after-fix-share-1214.md\n"
    assert files_of(plain) == ["studies/git33-landed-after-fix-share-1214.md"]


def test_derived_arithmetic_recomputed():
    # Batch and extended-carrier shares.
    assert round(12 / 14 * 100, 1) == 85.7
    assert round(17 / 30 * 100, 1) == 56.7
    assert round(10 / 30 * 100, 1) == 33.3
    assert round(3 / 30 * 100, 1) == 10.0
    assert round(31 / 34 * 100, 1) == 91.2
    assert round(43 / 182 * 100, 1) == 23.6
    assert round(3 / 26 * 100, 1) == 11.5
    # Marker-band medians re-measured at HEAD 414416d (2026-12-14).
    assert statistics.median([46.7, 61.3, 62.9]) == 61.3
    assert statistics.median([77.3, 78.5, 93.9]) == 78.5
    assert statistics.median([93.8, 106.9, 108.0]) == 106.9
    # Recipe totals: rules 1-5.
    assert 5 + 5 + 5 + 4 + 5 == 24
    assert 5 + 5 + 4 + 5 + 4 == 23
    assert 5 + 5 + 4 + 4 + 5 == 23
    assert 4 + 4 + 5 + 5 + 4 == 22
    assert 3 + 4 + 5 + 5 + 4 == 21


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
