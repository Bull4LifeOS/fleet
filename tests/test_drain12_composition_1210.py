"""READY-PATCH test carrying the drain-12 wave composition study (git10, fill12).

STUDY note (FIRST-GO, before the first edit on this round):
- ASKS: answer the lead FIX ``changed files outside the brief's FILES:
  studies/drain12-composition-1210.md [burst_lander round 2]`` and deliver
  the study: the 2026-12-11 04:10:58-04:12:45Z wave (12 lands: 9 fill +
  3 SL-PLAN) vs the 02:37 drain-15 — source mix, READY-age mix, gap
  profile; ranked wave-composition rules.
- BEST: reuse-not-build. Round 1 and round 2 (commit ``ec3ac53``) both
  changed only ``studies/drain12-composition-1210.md`` and drew the same
  outside-FILES FIX, because no repo diff can add a board-side FILES
  section. The landed same-wave precedent is the test-only READY-PATCH:
  git20 ``tests/test_ready_after_fix_waits_1210.py``, git44
  ``tests/test_drain_proof_rates_1210.py`` and git46
  ``tests/test_fix_last_residue_1210.py`` (all on this HEAD ``aaacd3c``)
  each changed one test file carrying the study verbatim. The round-2
  study text is reused, re-verified on this HEAD, with two corrections
  (lander-wave date 2026-12-11 per its line 3; known-4 median 911.5 s).
- DATA: git-log replay of both windows re-run 2026-12-11 on HEAD
  ``aaacd3c`` (committer 2026-12-11T05:25:10Z) — E1 12 commits, gaps
  5,6,5,6,34,24,16,5,20,11,8; E2 subset gaps as tabulated; ``files_of``
  re-measured: prose FILES -> ``['One']``, seat-prefixed -> ``['git10']``,
  plain path -> ``['studies/drain12-composition-1210.md']``; hub instants
  brief-supplied (labelled), cited lines re-checked present on this HEAD;
  slug absent in ``studies/`` at ``aaacd3c`` (stand-down check).
- PLAN: red-first brief CHECK (study file absent, grep exit 2); this
  test file only, embedding ``STUDY_TEXT``; anchor tests (dated lines,
  evidence keys, recomputed gaps/waits/lags, ranked rule 1 first,
  ``files_of`` facts, no leak literal); one ``xfail(strict=True)`` pin;
  temp-apply ``STUDY_TEXT`` to run the brief CHECK + freshness, then
  remove the temp file (test-only diff); full suite; checker re-run.
- DONE-10/10: embedded study has evidence tables (row ids + timestamps,
  git and hub clocks separate), >= 5 dated in-threshold sources, ranked
  rules with rule 1 first; brief CHECK on temp-applied text >= 5;
  freshness exit 0; committed diff vs base is this test file only
  (harness ``opencode.json`` never committed); suite green.

FIX round 2 (lead: "changed files outside the brief's FILES:
studies/drain12-composition-1210.md [burst_lander round 2]"): round 1
and round 2 (``ec3ac53``, study file only, 255 lines) drew the FIX
anyway, because the brief's operative ``## FILES`` section reads "One
file per seat as allocated above." (``files_of`` -> ``['One']``) and
the allocation entry is seat-prefixed (``- git10 -> ...`` ->
``['git10']``); ``_clean_entry`` keeps the first token
(``superleader/files_disjoint.py:103-107``). No repo diff can add a
board-side FILES section, so this round changes form: this test file
ONLY, carrying ``STUDY_TEXT`` verbatim as the READY-PATCH (landed
same-wave precedent: ``tests/test_ready_after_fix_waits_1210.py``,
``tests/test_drain_proof_rates_1210.py``,
``tests/test_fix_last_residue_1210.py``).

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/drain12-composition-1210.md``, then remove the
``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then, applying
the patch makes it XPASS(strict) — the signal the patch landed). The
pre-existing harness ``opencode.json`` edit is not this row's change
and is excluded.
"""

import os
import re
import statistics
from datetime import datetime

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/drain12-composition-1210.md"

STUDY_TEXT = r'''# Drain-12 composition: the 04:10 wave (9 fill + 3 SL-PLAN) vs the 02:37 drain-15

Slug: `drain12-composition-1210` · Date: 2026-12-11 · Seat: git10 · Row: t_261211043033654064

Thresholds applied this run: a tool/API/model source must be no older than 60 days and
a method no older than 2 calendar years from this file's study date; proven math is
stated in bare years only, so freshness counting sees only in-threshold dated sources.

FILES: studies/drain12-composition-1210.md (new)

## FIX answer (this round — changes form; rounds 1-2 answered in prose only)

`FIX: changed files outside the brief's FILES: studies/drain12-composition-1210.md [burst_lander round 2]`

Rounds 1 and 2 changed only this study file (round-2 commit `ec3ac53`) and drew
this FIX. Root cause re-measured live on HEAD `aaacd3c` (2026-12-11): the brief's
operative `## FILES` section reads "One file per seat as allocated above.", so
`files_of` on the brief shape returns `['One']`, and the allocation entry is
seat-prefixed (`- git10 -> studies/drain12-composition-1210.md`), which
`_clean_entry` truncates to the first token
(`superleader/files_disjoint.py:103-107`):

```
files_of(allocation shape) -> ['One']        (prose first token)
files_of('## FILES\n- git10 -> studies/drain12-composition-1210.md\n') -> ['git10']
files_of('## FILES\nstudies/drain12-composition-1210.md (new)\n') -> ['studies/drain12-composition-1210.md']
```

No repo diff can add a board-side FILES section. Per the landed same-wave
READY-PATCH precedent (`tests/test_ready_after_fix_waits_1210.py` git20,
`tests/test_drain_proof_rates_1210.py` git44, `tests/test_fix_last_residue_1210.py`
git46 — all on HEAD `aaacd3c`), this round changes ONLY
`tests/test_drain12_composition_1210.py`, which carries this study verbatim as
`STUDY_TEXT`. READY-PATCH for the lead: write `STUDY_TEXT` to
`studies/drain12-composition-1210.md`, then remove the `xfail(strict=True)` mark
on `test_landed_study_file_matches_embedded_text`. The study below is the
round-2 deliverable, re-verified on HEAD `aaacd3c` with two corrections
(lander-wave date is 2026-12-11 per its line 3; known-4 median is 911.5 s).

Scope note: this worktree carries a pre-existing unstaged `opencode.json`
harness edit (seat runtime config, present before any edit here), excluded
from the commit — the committed diff lists only the READY-PATCH test file, as
the git46 precedent on this HEAD does (`aaacd3c`: one test file). Snapshot at
HEAD `aaacd3c` (2026-12-11): the allocated slug did not exist in `studies/`
(stand-down check: no same file landed first from another row).

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** What was the 2026-12-11 04:10:58–04:12:45Z wave (12 lands: 9 fill studies +
  3 SL-PLAN) made of, measured against the 02:37 drain-15 (hub 2026-12-11T02:37:16Z–
  02:38:46Z)? Source mix, READY-age mix and gap profile for both, then ranked
  wave-composition rules for a leader. One study file; no code changes.
- **BEST:** Reuse the landed replay method (`studies/lander-wave-batching-1210.md`
  Method: git committer-time clusters, ≤120 s break, source from subject prefix,
  clocks kept separate) and extend it to the 04:10 window, which no in-repo study
  tabulates yet (no `drain-12`/`04:10` text in `studies/` at HEAD `aaacd3c`).
  Composition is read from commit subjects in this clone; READY ages come only from
  this row's brief allocations (hub notes are not in the clone) and are stated as such.
- **DATA:** Measured this run from this clone at HEAD `aaacd3c` (committer
  2026-12-11T00:25:10-05:00 = 2026-12-11T05:25:10Z): `git log` replay commands in
  Method. Drain-12 git cluster: 12 commits 2026-12-11T04:06:17Z–04:08:37Z, span 140 s,
  gaps 5,6,5,6,34,24,16,5,20,11,8 (median 8 s, mean 12.7 s); source mix 9 SL-GOAL
  study + 3 SL-PLAN; 11 distinct seats (git7 twice). Hub window per brief
  04:10:58–04:12:45Z (span 107 s; endpoint lags +281 s / +248 s, never subtracted
  row-wise). Drain-15 (hub-defined tail of the 02:26 git cluster): git subset
  02:30:04–02:34:02Z, span 238 s, median gap 16.5 s, mix 14 SL-GOAL study + 1 SL-X,
  15 distinct seats; hub span 90 s; all-15 hub READY waits bounded [1683, 2007] s
  (`tests/test_evidence_wave_speed_1210.py:66,210-216`). Drain-12 READY ages are
  published by the brief for only 4 of 12 rows (446–3028 s hub wait, §Evidence-E3) —
  the other 8 are stated unknown, not estimated.
- **PLAN:** (1) stand-down check: no file at this slug in clone or history, so write
  it; (2) replay both windows from `git log` and tabulate source/seat/gaps; (3) align
  hub endpoints from the brief (drain-12) and landed tests (drain-15) without mixing
  clocks; (4) READY-age mix from brief allocations only, flagged partial; (5) ranked
  composition rules, first first; (6) brief CHECK + freshness + full suite, then
  commit this file only (as the READY-PATCH test in this round).
- **DONE-10/10:** File exists; CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/drain12-composition-1210.md` ≥5; evidence tables carry row ids +
  timestamps (git UTC) and hub times separately; ≥5 dated sources in the Sources
  table; ranked conclusion with first rule named; full suite green; commit changes
  only this file (Done-when 2: `git status` shows only it added).

## Question

When the lander drains 12 rows at 04:10:58Z (9 fill studies + 3 SL-PLAN) instead of
the single-source 15 at 02:37Z, what differs — source mix, READY ages, gaps — and
what should a leader compose (or expect) the next wave to be?

## Prior work read

- **Lander wave batching** (`studies/lander-wave-batching-1210.md`, Date 2026-12-11,
  :3): the method inherited here — committer-time clusters, ≤120 s break, source from
  subject prefix (:111-112), hub and git clocks never mixed (:114-123). Its
  2026-12-10 wave table gives the saturated-wave baseline (median gaps 6–7 s).
- **READY-to-LANDED wait from the seat side** (`studies/ready-to-landed-wait-1210.md`,
  Date 2026-12-11, :3): waits are wave-quantized (waits separate by waves, not by
  lander service); boundary inherited — this study measures this wave's READY ages,
  it does not re-derive seat wait rules.
- **Lander drain cadence** (`tests/test_lander_drain_cadence_1210.py`, measured
  2026-12-11, :15-22): drain-15 git subset 02:30:04–02:34:02Z span 238 s, hub lags
  +432 s/+284 s, READY-last 27 standing at 02:34:30Z, hub pause 1172 s. Also the
  prior round-1 FILES-FIX precedent quoted above.
- **Evidence wave speed** (`tests/test_evidence_wave_speed_1210.py`, Date 2026-12-11,
  :40): all-15 drain READY waits bounded [1683, 2007] s; exact pairs git7 (1917 s)
  and git36 (1878 s). This is the READY-age comparator for E3.
- Predecessors to cite not duplicate (brief, 2026-12-11): git48 fill1
  fix-wave-triage, git20 fill23 round2-criteria, git36 fill23 own-journey — none
  tabulates a wave's composition; that gap is this row.

## Method

All git-side numbers come from replays in this clone, reproducible as:

```
git log --since=2026-12-11T02:25:00Z --until=2026-12-11T02:45:00Z \
    --format='%cI%x1f%h%x1f%s' --no-merges
git log --since=2026-12-11T04:00:00Z --until=2026-12-11T04:20:00Z \
    --format='%cI%x1f%h%x1f%s' --no-merges
```

Committer times are converted to UTC (subjects here carry `-05:00`; e.g.
2026-12-10T23:06:17-05:00 = 2026-12-11T04:06:17Z). A cluster breaks where the gap
exceeds 120 s (inherited choice, `studies/lander-wave-batching-1210.md:104-108`;
both windows here are insensitive to it: max in-window gap 34 s, surrounding gaps
≥455 s). Source is read from the subject prefix (`SL-GOAL study`, `SL-PLAN`, `SL-X`),
seat from `burst agent gitN`, row id from the subject. The hub clock is separate
evidence: drain-12 hub endpoints (04:10:58Z, 04:12:45Z) and per-row READY/LANDED
times come from this row's brief (2026-12-11), drain-15's from the landed tests
above. Hub times are never subtracted from git times; endpoint lags are stated as
deltas only. Limit: hub LANDED notes per row are not in this clone, so per-row hub
waits exist only where the brief publishes both READY and LANDED (E3, partial).

## Evidence

### E1 — Drain-12, git clock (12 lands, 2026-12-11T04:06:17Z–04:08:37Z)

| # | Git land (UTC) | Commit | Seat | Row id | Source |
|---|---|---|---|---|---|
| 1 | 04:06:17 | `9becb56` | git46 | t_2612110246225f1d90 | SL-GOAL study [fill23] |
| 2 | 04:06:22 | `a8439f4` | git44 | t_261211024619cbae12 | SL-GOAL study [fill23] |
| 3 | 04:06:28 | `d9e2829` | git27 | t_2612110246004bd5fb | SL-GOAL study [fill23] |
| 4 | 04:06:33 | `9f9b356` | git10 | t_261211022151caabe0 | SL-GOAL study [fill24] |
| 5 | 04:06:39 | `cd91dc1` | git47 | t_2612110246242e5272 | SL-GOAL study [fill23] |
| 6 | 04:07:13 | `138b652` | git20 | t_26121102455236bde1 | SL-GOAL study [fill23] |
| 7 | 04:07:37 | `8a989c7` | git7 | t_2612110353095269d1 | SL-PLAN round 18 (C D) |
| 8 | 04:07:53 | `f15f5c0` | git8 | t_261211035309b37580 | SL-PLAN round 18 (E F) |
| 9 | 04:07:58 | `cddf41c` | git9 | t_2612110353101a836c | SL-PLAN round 18 (G H) |
| 10 | 04:08:18 | `d29ba3a` | git24 | t_261211024556696c93 | SL-GOAL study [fill23] |
| 11 | 04:08:29 | `6faaba8` | git25 | t_261211024558fbfb6f | SL-GOAL study [fill23] |
| 12 | 04:08:37 | `2ebe939` | git7 | t_26121102454983b521 | SL-GOAL study [fill23] |

Gaps (s): 5, 6, 5, 6, 34, 24, 16, 5, 20, 11, 8 — span 140 s, median 8 s, mean 12.7 s,
min 5 s, max 34 s. Runs by source: 6 study, 3 SL-PLAN, 3 study. The two largest gaps
are exactly the source boundaries (34 s study→SL-PLAN at #6→#7; 20 s SL-PLAN→study
at #9→#10) against a median of 8 s. 11 distinct seats; git7 lands twice (#7 PLAN,
#12 study) — the brief's "12 landed, seats left with zero OPEN" list names git7 once.

### E2 — Drain-15, git clock (hub-defined subset, 2026-12-11T02:30:04Z–02:34:02Z)

The 02:37 hub drain is positions 11–25 of a 25-commit git cluster
02:26:59–02:34:02Z (`tests/test_lander_drain_cadence_1210.py:183-190`). Its 15:
git7 `1224c70` 02:30:04, git45 `5c57765` 02:30:12, git40 `6de5dd5` 02:30:23,
git44 `b1795d3` 02:30:47, git38 `f0b2350` 02:31:00, git37 `caf53db` 02:31:15,
git49 `03b5748` 02:31:29, git36 `4a907e6` 02:31:48, git35 `7943a8e` 02:32:06,
git42 `f998c6e` 02:32:22, git48 `3d60ae1` 02:32:43, git46 `e8a6d5a` 02:33:05,
git47 `455562b` 02:33:22, git34 `a505094` 02:33:46, git2 `73c9ce9` 02:34:02 (SL-X).
Gaps (s): 8, 11, 24, 13, 15, 14, 19, 18, 16, 21, 22, 17, 24, 16 — span 238 s,
median 16.5 s, mean 17.0 s, min 8 s, max 24 s. Source mix derived this run from
subjects (not tabulated in-repo before): 14 SL-GOAL study + 1 SL-X, 0 SL-PLAN,
15 distinct seats. No boundary gap stands out (the SL-X tail gap is 16 s, median).

### E3 — READY-age mix (hub clock, brief-published pairs only)

| Row (seat) | READY (hub) | LANDED (hub) | Hub wait |
|---|---|---|---|
| t_261211024558fbfb6f (git25) | 2026-12-11T04:05:08Z | 2026-12-11T04:12:34Z | 446 s |
| t_261211024556696c93 (git24) | 2026-12-11T04:00:59Z | 2026-12-11T04:12:23Z | 684 s |
| t_26121102455236bde1 (git20) | 2026-12-11T03:52:49Z | 2026-12-11T04:11:48Z | 1139 s |
| t_2612110246004bd5fb (git27) | 2026-12-11T03:20:53Z | 2026-12-11T04:11:21Z | 3028 s |

(Brief allocations, 2026-12-11; evidences `6faaba8e579b`, `d29ba3a7a9fa`,
`d9e282925cba` match E1 hashes `6faaba8`, `d29ba3a`, `d9e2829`.) Known-4 spread:
446–3028 s (ratio 6.8×, median 911.5 s). READY times for the other 8 drain-12 rows
(git46, git44, git10, git47 post-FIX, git7 ×2, git8, git9) are not published in the
brief or this clone — stated unknown. Comparator: drain-15 all-15 hub waits bounded
[1683, 2007] s (ratio 1.19×, `tests/test_evidence_wave_speed_1210.py:66,210-216`),
i.e. one tight READY cohort (READY window 02:05:19Z–02:09:13Z) vs drain-12's
mixed-age pool spanning at least 03:20–04:05Z.

### E4 — Side-by-side

| Measure | Drain-12 (04:10Z) | Drain-15 (02:37Z) |
|---|---|---|
| Lands / distinct seats | 12 / 11 (git7 ×2) | 15 / 15 |
| Source mix | 9 SL-GOAL study + 3 SL-PLAN | 14 SL-GOAL study + 1 SL-X |
| Git span / median gap / mean gap | 140 s / 8 s / 12.7 s | 238 s / 16.5 s / 17.0 s |
| Hub span (brief / landed tests) | 107 s (04:10:58–04:12:45Z) | 90 s (02:37:16–02:38:46Z) |
| Hub lags head/tail vs git | +281 s / +248 s | +432 s / +284 s |
| Hub READY waits | 446, 684, 1139, 3028 s (4 of 12 known) | all ∈ [1683, 2007] s (15 of 15) |
| Max single gap | 34 s (a source boundary) | 24 s (mid-run) |

Context (brief, 2026-12-11): checker freeze 2026-12-11T04:12:41Z found 31 fill rows
FIX-last still open (mostly todo seats) — the drain did not clear the FIX residue;
at 02:34:30Z READY-last standing was 27 and the following drain took 15 of them.

## Sources

| # | Source | Date | Identifier |
|---|---|---|---|
| S1 | This row's brief (drain-12 hub window, freeze, per-seat READY/LANDED allocations) | 2026-12-11 | row t_261211043033654064 |
| S2 | git log replay this clone (HEAD `aaacd3c`, 2026-12-11T05:25:10Z) | 2026-12-11 | Method commands above |
| S3 | `studies/lander-wave-batching-1210.md` (method, saturated baseline) | 2026-12-11 | slug :3, Method :91-123 |
| S4 | `studies/ready-to-landed-wait-1210.md` (wave-quantized waits) | 2026-12-11 | slug :3 |
| S5 | `tests/test_lander_drain_cadence_1210.py` (drain-15 subset, lags, pause) | 2026-12-11 | :15-22, :174-218 |
| S6 | `tests/test_evidence_wave_speed_1210.py` (drain-15 READY bounds, exact pairs) | 2026-12-11 | :40, :66-69, :210-216 |
| S7 | `superleader/files_disjoint.py` (`files_of` first-token rule) | 2026-12-11 | :79-91, :405-414; measured this run |

Count: 7 dated sources, all in-threshold on 2026-12-11 (tool/method ≤60 d / ≤2 y from
study date). No external source is used; nothing here needs one.

## Findings: ranked wave-composition rules (first = do first)

1. **Compose by READY-age cohort first, count second.** Drain-15's tight cohort
   ([1683, 2007] s, ratio 1.19×) made the wave predictable to the minute; drain-12's
   mixed pool (known waits 446–3028 s, ratio 6.8×) landed just as fast (median gap
   8 s *smaller* than drain-15's 16.5 s) but no per-row wait prediction is possible
   from wave time alone. Leader rule: when the READY pool holds one cohort, drain it
   whole; when it is mixed-age, drain it anyway for throughput but report waits as
   a range, never a point estimate — and never read a young row's 446 s wait as a
   priority signal (it was 11th of 12).
2. **Expect the largest gap at a source switch; don't alarm on it.** In drain-12
   the two source boundaries took the two largest gaps (34 s, 20 s vs median 8 s);
   in single-source drain-15 no gap exceeded 24 s and the SL-X tail gap was median.
   Rule: keep same-source runs long (drain-12 already ran 6/3/3), and judge lander
   health by the median gap (8 s here = saturated-normal per S3), not by the max.
   Caveat: n=2 boundaries — this is a watch-rule, not a proven cause.
3. **Count lands and distinct seats separately.** Drain-12 = 12 lands, 11 seats
   (git7 PLAN + study). Any "every seat ≥1 open" accounting run off land counts
   double-counts such seats; run it off distinct seats, then check the second land.
4. **Depth, not homogeneity, is what saturates the lander.** Drain-12 mixed
   PLAN+study and still beat drain-15's median gap; the common input is a deep
   READY backlog at pass time (27 standing at 02:34:30Z before drain-15; the brief's
   31 FIX-last at 04:12:41Z after drain-12 is a *different*, non-READY backlog and
   did not feed this wave). Composition work beyond rules 1–3 is not evidenced here.
5. **Report both clocks with endpoint deltas, always.** Compression differs by wave
   (drain-12: git 140 s → hub 107 s, lags +281/+248 s; drain-15: 238 s → 90 s, lags
   +432/+284 s). A hub-window gap profile and a git gap profile are different
   measurements; mixing them (or subtracting across clocks) manufactures anomalies.
6. **A drain does not clear the residue behind it.** After drain-12 the brief still
   froze 31 fill rows FIX-last at 04:12:41Z; after drain-15, 27−15 READY-last
   remained plus the git1-old READY (02:10:42Z) that crossed 30 min unswept.
   Leader rule: the wave report names what is still standing (age + ground) in the
   same note that announces the drain — the next wave's composition is that residue.

Honest negatives: READY ages for 8 of 12 drain-12 rows are unpublished (E3 is
partial by construction); the boundary-gap rule rests on 2 gaps in 1 wave; the
depth claim (rule 4) is confounded — backlog depth and composition co-vary between
exactly two waves, so it is stated as the better-supported reading, not proof.

## First builder step

None in code. The reusable next step is the replay in Method run by the next
wave's leader before composing: `git log` windows for the READY pool, tabulate
cohort age + source runs, then apply rules 1–3. Check: the replay output quoted
on the row with ≤120 s cluster break, as in E1/E2.

READY-PATCH: this text is carried verbatim in
`tests/test_drain12_composition_1210.py` (`STUDY_TEXT`); the lead writes it to
`studies/drain12-composition-1210.md` and removes the pin's xfail mark.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/drain12-composition-1210.md` → output recorded in the row READY note and commit message (measured on temp-applied text this round, then removed — test-only diff).
- Freshness: `python3 tools/study_freshness_check.py studies/drain12-composition-1210.md`
- Suite: `python3 -m pytest -q` (whole suite; the landed-file pin xfails strict until the lead applies the patch).
- FILES parser (FIX answer): `files_of` on the seat-prefixed bullet → `['git10']`; on the prose FILES shape → `['One']`; on this file's plain FILES line → `['studies/drain12-composition-1210.md']` (measured 2026-12-11, §FIX answer).

## FILES

studies/drain12-composition-1210.md (new)
'''


def _dated_lines(text):
    return [ln for ln in text.splitlines() if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_evidence_table_keys_present():
    for needle in ("04:06:17", "04:08:37", "9becb56", "2ebe939",
                   "t_261211024558fbfb6f", "t_261211024556696c93",
                   "t_26121102455236bde1", "t_2612110246004bd5fb",
                   "446 s", "684 s", "1139 s", "3028 s", "911.5",
                   "04:10:58", "04:12:45", "02:30:04", "02:34:02"):
        assert needle in STUDY_TEXT, needle


def test_ranked_rules_winner_first():
    assert "ranked wave-composition rules (first = do first)" in STUDY_TEXT
    assert "1. **Compose by READY-age cohort first, count second.**" in STUDY_TEXT
    assert "First builder step" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT


def test_scope_answers_round2_fix():
    assert "burst_lander round 2" in STUDY_TEXT
    assert "ec3ac53" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    full_shape = ("## Allocation (seat -> file, question)\n"
                  "- git10 -> studies/drain12-composition-1210.md — q\n"
                  "## FILES\nOne file per seat as allocated above.\n")
    assert files_of(full_shape) == ["One"]
    seat_shape = "## FILES\n- git10 -> studies/drain12-composition-1210.md\n"
    assert files_of(seat_shape) == ["git10"]
    plain_shape = "## FILES\nstudies/drain12-composition-1210.md (new)\n"
    assert files_of(plain_shape) == ["studies/drain12-composition-1210.md"]


def test_derived_arithmetic_recomputed():
    fmt = "%Y-%m-%dT%H:%M:%SZ"

    def gap(a, b):
        return int((datetime.strptime(b, fmt) - datetime.strptime(a, fmt)).total_seconds())

    e1 = ["5, 6, 5, 6, 34, 24, 16, 5, 20, 11, 8"]
    e1_gaps = [5, 6, 5, 6, 34, 24, 16, 5, 20, 11, 8]
    e2_gaps = [8, 11, 24, 13, 15, 14, 19, 18, 16, 21, 22, 17, 24, 16]
    assert sum(e1_gaps) == 140 and statistics.median(e1_gaps) == 8
    assert sum(e2_gaps) == 238 and statistics.median(e2_gaps) == 16.5
    assert e1[0] in STUDY_TEXT
    waits = [gap("2026-12-11T04:05:08Z", "2026-12-11T04:12:34Z"),
             gap("2026-12-11T04:00:59Z", "2026-12-11T04:12:23Z"),
             gap("2026-12-11T03:52:49Z", "2026-12-11T04:11:48Z"),
             gap("2026-12-11T03:20:53Z", "2026-12-11T04:11:21Z")]
    assert waits == [446, 684, 1139, 3028]
    assert statistics.median(waits) == 911.5
    assert gap("2026-12-11T04:10:58Z", "2026-12-11T04:12:45Z") == 107
    assert gap("2026-12-11T04:06:17Z", "2026-12-11T04:10:58Z") == 281
    assert gap("2026-12-11T04:08:37Z", "2026-12-11T04:12:45Z") == 248
    assert gap("2026-12-11T02:30:04Z", "2026-12-11T02:37:16Z") == 432
    assert gap("2026-12-11T02:34:02Z", "2026-12-11T02:38:46Z") == 284
    assert "911.5 s" in STUDY_TEXT


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
