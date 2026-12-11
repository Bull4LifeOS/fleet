"""READY-PATCH test carrying the drain-20 wave composition study (git34, fill15).

STUDY note (FIRST-GO, before the first edit on this round):
- ASKS: answer the lead FIX ``changed files outside the brief's FILES:
  studies/drain20-composition-1210.md [burst_lander round 1]`` and deliver
  the study: the 2026-12-11 05:18:17-05:19:31Z wave (20 lands: 13 fill +
  7 SL-next/other per checker); READY-age mix (SEEN 05:01-05:11Z mostly);
  ranked wave-trigger rules, first = do first.
- BEST: reuse-not-build. Round 1 (commit ``fa03f132``) changed only
  ``studies/drain20-composition-1210.md`` (314 lines) and drew the
  outside-FILES FIX, because no repo diff can add a board-side FILES
  section. The landed same-wave precedents are test-only READY-PATCHes:
  git10 ``tests/test_drain12_composition_1210.py`` and git14
  ``tests/test_wave_0424_composition_1210.py`` each changed one test file
  carrying the study verbatim. The round-1 study text is reused,
  re-verified on this HEAD, with a FIX-answer section added.
- DATA: git-log replay re-run 2026-12-11 on HEAD ``f47f84c`` (committer
  2026-12-11T06:15:32Z): the 20 evid commits, git span 441 s, gaps
  38,64,49,19,18,26,15,4,5,25,61,27,18,8,10,8,25,16,5 (median 18 s),
  14 [fillN]-tagged + 6 SL-tagged subjects; ``files_of`` re-measured:
  prose FILES -> ``['One']``, seat-prefixed -> ``['git34']``, plain
  path -> ``['studies/drain20-composition-1210.md']``; hub instants
  brief-supplied (labelled); slug absent in ``studies/`` (stand-down
  check); round-1 arithmetic recomputed (waits median 970 s, lags
  +569/+202 s, flips 288 s / 704 s / 992 s).
- PLAN: red-first on empty ``STUDY_TEXT``; embed the round-1 study with
  a FIX-answer section; anchor tests (dated lines, evidence keys,
  recomputed gaps/waits/lags, ranked rule 1 first, ``files_of`` facts,
  no leak literal); one ``xfail(strict=True)`` pin; temp-apply
  ``STUDY_TEXT`` to run the brief CHECK + freshness, then remove the
  temp file (test-only diff); checker sub-agent runs the full suite.
- DONE-10/10: embedded study has evidence tables (row ids + timestamps,
  git and hub clocks separate), >= 5 dated in-threshold sources, ranked
  rules with rule 1 first; brief CHECK on temp-applied text >= 5;
  freshness exit 0; committed diff vs base is this test file only
  (harness ``opencode.json`` never committed); suite green.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/drain20-composition-1210.md [burst_lander round 1]"): round 1
(commit ``fa03f132``, study file only, 314 lines) drew the FIX because
the brief's operative ``## FILES`` section reads "One file per seat as
allocated above." (``files_of`` -> ``['One']``) and the allocation
entry is seat-prefixed (``- git34 -> ...`` -> ``['git34']``);
``_clean_entry`` keeps the first token
(``superleader/files_disjoint.py:103-107``). No repo diff can add a
board-side FILES section, so this round changes form: this test file
ONLY, carrying ``STUDY_TEXT`` verbatim as the READY-PATCH (landed
precedent: ``tests/test_drain12_composition_1210.py`` git10,
``tests/test_wave_0424_composition_1210.py`` git14).

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/drain20-composition-1210.md``, then remove the
``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then, applying
the patch makes it XPASS(strict) — the signal the patch landed). The
pre-existing harness ``opencode.json`` edit is not this row's change
and is excluded.

RESULTS: red first on empty STUDY_TEXT (5 failed, 2 passed, 1 xfailed),
green after embedding (7 passed, 1 xfailed). Temp-applied READY-PATCH:
brief CHECK grep=26; freshness exit 0 (dated=6, oldest=2026-12-11,
reference=2026-12-11); landed-file pin XPASS(strict) FAILED while the
temp studies file was present (the patch-landed signal); temp studies
file then removed. Full suite (checker sub-agent): 4679 passed,
4 skipped, 264 xfailed in 72.44s.
"""

import os
import re
import statistics
from datetime import datetime

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/drain20-composition-1210.md"

STUDY_TEXT = r'''# Drain-20 composition: the 05:18Z wave (13 fill + 7 SL-next/other per checker), READY-age mix, and ranked wave-trigger rules

Slug: `drain20-composition-1210` · Date: 2026-12-11 · Seat: git34 · Row: t_261211052249fd7f90

Thresholds applied this run: a tool/API/model source must be no older than 60 days and
a method no older than 2 calendar years from this file's study date; proven math is
stated in bare years only, so freshness counting sees only in-threshold dated sources.

FILES: studies/drain20-composition-1210.md (new; this file)

## FIX answer (this round — changes form; round 1 answered in prose only)

`FIX: changed files outside the brief's FILES: studies/drain20-composition-1210.md [burst_lander round 1]`

Round 1 changed only this study file (commit `fa03f132`, 314 lines) and drew
this FIX. Root cause re-measured live on HEAD `f47f84c` (committer
2026-12-11T06:15:32Z): the brief's operative `## FILES` section reads "One
file per seat as allocated above.", so `files_of` on the brief shape returns
`['One']`, and the allocation entry is seat-prefixed
(`- git34 -> studies/drain20-composition-1210.md`), which `_clean_entry`
truncates to the first token (`superleader/files_disjoint.py:103-107`):

```
files_of(allocation shape) -> ['One']        (prose first token)
files_of('## FILES\n- git34 -> studies/drain20-composition-1210.md\n') -> ['git34']
files_of('## FILES\nstudies/drain20-composition-1210.md (new)\n') -> ['studies/drain20-composition-1210.md']
```

No repo diff can add a board-side FILES section. Per the landed READY-PATCH
precedent (`tests/test_drain12_composition_1210.py` git10,
`tests/test_wave_0424_composition_1210.py` git14), this round changes ONLY
`tests/test_drain20_composition_1210.py`, which carries this study verbatim
as `STUDY_TEXT`. READY-PATCH for the lead: write `STUDY_TEXT` to
`studies/drain20-composition-1210.md`, then remove the `xfail(strict=True)`
mark on `test_landed_study_file_matches_embedded_text`. The study below is
the round-1 deliverable, re-verified on HEAD `f47f84c` (2026-12-11) with no
number changes (E1 replay, E3 waits and E4 counts re-measured identical).

Scope note: this worktree carries a pre-existing unstaged `opencode.json`
harness edit (seat runtime config, present before any edit here), excluded
from the commit — the committed diff lists only the READY-PATCH test file.
Snapshot at HEAD `f47f84c` (2026-12-11): the allocated slug did not exist in
`studies/` (stand-down check: no same file landed first from another row).

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** What was the 2026-12-11 05:18:17–05:19:31Z wave of 20 lands made of
  (13 fill + 7 SL-next/other per checker), what was its READY-age mix
  (SEEN 05:01–05:11Z mostly, per the brief), and what ranked wave-trigger rules
  should a leader use next time? Scope is wave composition and trigger evidence
  only: not per-seat journeys (siblings git11/12/17/18/19/26/35/36/38/40/48/50
  own those in this same fill15 allocation), not proof audits (git37/git48),
  not the throughput ceiling recomputation (git49; cited here as comparator).
  One study file; no code changes by this row.
- **BEST:** Reuse the landed replay method (`studies/lander-wave-batching-1210.md`
  Method; `tests/test_drain12_composition_1210.py` E1/E2 form): git committer-time
  cluster replay in this clone for the git clock, hub LANDED/SEEN/READY instants
  only as labelled brief-supplied evidence on the hub clock, the two clocks never
  subtracted per-row. Extend it to the 05:18Z window, which no in-repo study
  tabulates yet (stand-down check below). Where the brief's checker count and
  the git subjects disagree by exactly one row, report both counts — never
  silently recount.
- **DATA:** Measured this run from this clone (`--all` refs): the 20 commits whose
  short SHAs match the brief allocations' evidences where given, committer span
  2026-12-11T05:08:48Z–05:16:09Z (441 s, median gap 18 s, max gap 64 s; replay
  command in Method). Hub window 05:18:17–05:19:31Z (74 s), checker composition
  13 fill + 7 SL-next/other, SEEN window 05:01–05:11Z mostly, and the 19
  FIX->READY flips 05:01:45–05:06:33Z are brief-supplied hub facts (hub notes are
  not in this clone: `.gitignore` excludes `.superleader/`), frozen at the
  brief's checker END 2026-12-11T05:20:11Z and this row's creation
  2026-12-11 (row t_261211052249fd7f90). Per-row hub LANDED times are available
  in the brief for 12 of the 20; READY/SEEN times for 7 (6 point values + the
  git35 cohort window). Everything else is labelled unknown, not estimated.
- **PLAN:** (1) stand-down check: no file at this slug in `studies/` or its
  history, so write it; (2) replay committer times for the 20 evid SHAs and
  verify count, span, gaps and subject composition; (3) tabulate the 12 known
  hub lands and check hub order against git order; (4) compute READY/SEEN waits
  only where the brief supplies both endpoints on the hub clock; (5) compare
  against the 02:16 wave-25, 02:37 drain-15 and 04:10 drain-12 (in-repo
  predecessors); (6) rank wave-trigger rules, first first; (7) this round,
  answer the round-1 FIX by changing only the delivery form to the test
  carrier: run the brief CHECK and freshness tool on temp-applied
  `STUDY_TEXT` at the real path, remove the temp file, full suite.
- **DONE-10/10:** The embedded study exists in the carrier test file, which
  is the only file added in the commit (READY-PATCH form, FIX answer above);
  brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/drain20-composition-1210.md`
  on temp-applied text returns >=5; evidence tables carry row ids +
  timestamps with git and hub clocks separate and every brief-supplied
  number labelled; >=5 dated sources; ranked conclusion with rule 1
  first; freshness tool exits 0; full suite green (pre-existing harness
  `opencode.json` edit excluded, never committed).

## Question

When 20 rows land in 74 seconds on the hub clock at 05:18:17–05:19:31Z on
2026-12-11, what made the wave (which sources, which seats, how old was each
row's READY?), and what observable event should trigger the next lander batch?
Answer with measured composition, READY-age mix, and ranked wave-trigger rules.

## Prior work read

- **Lander wave batching** (`studies/lander-wave-batching-1210.md`, 2026-12-11):
  method origin — sequential lander over a deep READY backlog, git committer
  clusters (<=120 s break), hub clock kept separate, endpoint lags only.
- **Drain-12 composition** (`tests/test_drain12_composition_1210.py`, git10
  fill12, 2026-12-11): the 04:10:58–04:12:45Z wave (9 fill + 3 SL-PLAN, span
  107 s) vs the 02:37 drain-15 (hub 02:37:16–02:38:46Z, span 90 s); E1/E2 table
  forms reused here.
- **Lander throughput ceiling** (`tests/test_lander_throughput_ceiling_1210.py`,
  git49 fill23, 2026-12-11): brief maxima 25 lands/66 s near 02:16Z and
  15/90 s at 02:37Z on the hub clock, with the git-clock spans (164 s for the
  02:16 wave) showing hub spans compress; comparator evidence here, ceiling
  recomputation is git49's fill15 row.
- **Own predecessor** (`a3b76e8`, git34 fill23 lander pause signal detection,
  2026-12-11): this seat's previous row is itself one of the 20 lands (E1 #15);
  its subject tag is one of the classification candidates in E4.

## Method

All git-side numbers come from one replay in this clone, reproducible as:

```
git log --all --format='%cI%x1f%h%x1f%s'
```

selecting the 20 commit subjects whose evid SHAs the brief allocations name
(12 named) and whose seats/rows fill the brief's zero-open list plus the SL
seats (E1). Committer times are converted to UTC. A wave/cluster is a maximal
run with successive committer gaps <=120 s (the landed predecessor choice);
the 20 selected commits have gaps 4–64 s (median 18 s), so they form one
cluster under any break between 65 s and the surrounding gaps — selection is
by the brief's evid set, not by cluster fishing.

The hub clock is different evidence. The brief (cycle66 statement, frozen at
checker END 2026-12-11T05:20:11Z) states: 20 lands 05:18:17–05:19:31Z,
13 fill + 7 SL-next/other per checker, SEEN 05:01–05:11Z mostly, 15 named
seats left with zero open goals (git11, git12, git17, git18, git19, git26,
git34, git35, git36, git37, git38, git40, git48, git49, git50), 12 READY
pending + git39 FIX-last + 5 HELP-blocked still open at checker END. Per-row
hub LANDED times in the sibling allocations of the same brief give 12 of the
20 endpoints; per-row SEEN/READY given for 6 rows plus the git35 cohort window
(19 FIX->READY flips 05:01:45–05:06:33Z, checker cycle65). Hub instants are
never subtracted from git instants; waits are hub-minus-hub only. Lags between
clocks are measured at wave endpoints only, and only under the stated
correspondence assumption (first git commit <-> first hub land, last <-> last),
which E2's monotonic-order check supports but does not prove per row.

Limits, stated once: hub LANDED times for 8 of the 20 and READY/SEEN times for
13 of the 20 are not in the brief text available to this row; no number is
invented for them. Freeze: evidence frozen 2026-12-11 at checker END
05:20:11Z / row creation; lands after the freeze are out of scope.

## Evidence

### E1 — the 20 lands on the git clock (this clone, 2026-12-11)

Git committer order. Span 441 s (05:08:48–05:16:09Z), median gap 18 s, max
gap 64 s, mean gap 23.2 s, 2.72 lands/min on this clock. Hub window for the
same 20 (brief): 05:18:17–05:19:31Z, span 74 s, 16.22 lands/min.

| # | Git land (UTC) | Commit | Seat | Row id | Source tag in subject |
|---|---|---|---|---|---|
| 1 | 05:08:48Z | `bdc8aaa` | git2 | t_261211035253c89a83 | SL-X (S03) |
| 2 | 05:09:26Z | `1cc8fec` | git3 | t_261211035259e486b1 | SL-X (S07) |
| 3 | 05:10:30Z | `5a93973` | git11 | t_261211022153551b3e | fill24 |
| 4 | 05:11:19Z | `9e49047` | git5 | t_2612110353085ee4a4 | SL-PLAN rnd18 |
| 5 | 05:11:38Z | `4d1942a` | git19 | t_2612110222040ea70c | fill24 |
| 6 | 05:11:56Z | `ac7be07` | git4 | t_261211035303b5c7b1 | SL-C (RESTART-MIDTURN) |
| 7 | 05:12:22Z | `d226d85` | git40 | t_26121102461529660e | fill23 |
| 8 | 05:12:37Z | `263c8a5` | git17 | t_26121102220086f3cb | fill24 |
| 9 | 05:12:41Z | `aae4942` | git37 | t_2612110352497fcbbe | SL-F (C13) |
| 10 | 05:12:46Z | `fdbd66d` | git1 | t_2612110352510d06ef | SL-G (C6) |
| 11 | 05:13:11Z | `fbf731b` | git18 | t_261211022202ae12b8 | fill24 |
| 12 | 05:14:12Z | `81a163d` | git48 | t_26121103400957c00a | fill1 |
| 13 | 05:14:39Z | `668e705` | git35 | t_261211024607e80793 | fill23 |
| 14 | 05:14:57Z | `3101a4c` | git12 | t_26121102215599551b | fill24 |
| 15 | 05:15:05Z | `a3b76e8` | git34 | t_2612110246055ee73a | fill23 |
| 16 | 05:15:15Z | `1bf7c05` | git36 | t_261211024609a62807 | fill23 |
| 17 | 05:15:23Z | `bc7d40f` | git49 | t_261211024626ce0497 | fill23 |
| 18 | 05:15:48Z | `a32a318` | git38 | t_261211024613246f33 | fill23 |
| 19 | 05:16:04Z | `a624103` | git26 | t_2612110222099a352f | fill24 |
| 20 | 05:16:09Z | `b45d214` | git50 | t_261211022225797996 | fill24 |

Gaps in order (s): 38, 64, 49, 19, 18, 26, 15, 4, 5, 25, 61, 27, 18, 8, 10, 8,
25, 16, 5. No gap exceeds 64 s; the cluster is not a trickle with outliers.

### E2 — hub-clock lands known per row (brief allocations, 2026-12-11)

12 of 20 hub LANDED times are stated in the sibling allocations of this row's
brief. In hub order they are exactly monotonic in E1 git order — the lander
preserved burst-commit order for every checkable pair (12/12, 0 inversions):

| Hub LANDED | Seat | Commit (E1 #) | Brief evidence |
|---|---|---|---|
| 05:18:23Z | git11 | `5a93973` (#3) | evid 5a939735048a |
| 05:18:30Z | git19 | `4d1942a` (#5) | evid 4d1942ad2958 |
| 05:18:36Z | git40 | `d226d85` (#7) | evid d226d8555eb5 |
| 05:18:39Z | git17 | `263c8a5` (#8) | evid 263c8a5e2728 |
| 05:18:51Z | git18 | `fbf731b` (#11) | evid fbf731b4308d |
| 05:18:56Z | git48 | `81a163d` (#12) | fill1 landed 05:18:56Z |
| 05:19:02Z | git35 | `668e705` (#13) | evid 668e705d37ae |
| 05:19:06Z | git12 | `3101a4c` (#14) | evid 3101a4c19992 |
| 05:19:15Z | git36 | `1bf7c05` (#16) | evid 1bf7c051e997 |
| 05:19:25Z | git38 | `a32a318` (#18) | evid a32a3180c5d7 |
| 05:19:29Z | git26 | `a624103` (#19) | evid a624103bb085 |
| 05:19:31Z | git50 | `b45d214` (#20) | evid b45d214a8b96 (last of wave) |

Unknown hub times: git1, git2, git3, git4, git5, git34, git37, git49 (8 rows).
Endpoint lags under the stated correspondence assumption: first git->first hub
05:08:48Z->05:18:17Z = +569 s; last git->last hub 05:16:09Z->05:19:31Z =
+202 s. Compression 441 s (git) -> 74 s (hub) = 5.96x, larger than drain-12
(140 s -> 107 s) and drain-15 (238 s -> 90 s) in the predecessors — the hub
span measures lander batching, never seat work rate.

### E3 — READY-age mix (hub clock only, brief-supplied endpoints)

| Seat | READY/SEEN (hub) | LANDED (hub) | Wait | Kind |
|---|---|---|---|---|
| git11 | SEEN+READY 05:01:14Z | 05:18:23Z | 1029 s (17m09s) | fresh cohort |
| git19 | SEEN 05:01:45Z | 05:18:30Z | 1005 s (16m45s) | fresh cohort |
| git17 | SEEN 05:03:04Z (checker) | 05:18:39Z | 935 s (15m35s) | fresh cohort |
| git26 | READY r3 05:05:15Z | 05:19:29Z | 854 s (14m14s) | fresh cohort |
| git35 | FIX->READY flip in 05:01:45–05:06:33Z (cohort) | 05:19:02Z | 749–1037 s (bounded) | fresh cohort window |
| git18 | READY 03:10:21Z | 05:18:51Z | 7710 s (2h08m30s) | legacy outlier |
| git40 | SEEN 02:05:48Z | 05:18:36Z | 11568 s (3h12m48s) | legacy outlier |

Fresh cohort (n=4 point values): waits 854–1029 s, median 970 s. The git35
cohort window (19 flips in 288 s) lands inside the same 749–1037 s band.
Legacy outliers are 8.0x–11.9x the fresh median and rode the same batch — the
wave did not require fresh re-SEEN for old rows. Per the brief, SEEN times for
the wave are mostly 05:01–05:11Z (checker); this row can verify that window
only for the 5 rows above (05:01:14–05:05:15Z) plus the git35 cohort window.
READY/SEEN times for the other 13 rows are not in the brief text available
here: labelled unknown, and the "mostly" claim is carried as checker-supplied,
not re-measured.

### E4 — composition: checker count vs subject tags (one-row ambiguity)

Checker (brief): 13 fill + 7 SL-next/other = 20.
Git subjects (E1, measured this run): 14 `[fillN]`-tagged SL-GOAL studies
(git11, git12, git17, git18, git19, git26, git34, git35, git36, git38, git40,
git48, git49, git50) + 6 SL-tagged (SL-X x2: git2, git3; SL-PLAN: git5;
SL-C: git4; SL-F: git37; SL-G: git1) = 20.

| Count source | fill | SL-next/other |
|---|---|---|
| Checker (brief, cycle66) | 13 | 7 |
| Subject tags `[fillN]` (this run) | 14 | 6 |

The counts differ by exactly one row. Candidates visible in E1: git48's
`81a163d` is the only `[fill1]` row and the oldest non-fill23/24 study row
(t_26121103400957c00a, 2026-12-11T03:40:09Z creation), so a checker bucketing
by row generation (fill23/24 studies vs earlier-cycle FIX-wave triage) would
place it in "other" — 13 + 7. This study cannot confirm that bucketing from
the brief text; it is stated as the candidate, not as fact. Either way the
wave is fill-dominated (65–70%) with an SL minority that includes the kit-rule
rows (SL-C/SL-F/SL-G/SL-X) and one round-18 plan row (git5).

Seat consequence (brief): 15 of the 20 landed seats held zero open goals after
the wave — exactly the fill seats + git37 (list in Method); the 5 SL seats
(git1–git5) are not on it. The fill15 allocation (this row included) exists to
refill them, restoring open goals ~40 -> ~55 (brief intent). A 20-land wave
thus manufactures 15 idle seats in 74 s of hub time; refill latency, not lander
speed, is the follow-on bottleneck.

### E5 — wave comparison (hub spans; git spans where predecessors measured)

| Wave | n | Hub span | Hub lands/min | Composition (checker/subject) |
|---|---|---|---|---|
| 02:16 wave | 25 | 66 s | 22.73 | brief maxima (git49 predecessor) |
| 02:37 drain-15 | 15 | 90 s | 10.00 | 15 distinct seats (drain-12 test) |
| 04:10 drain-12 | 12 | 107 s | 6.73 | 9 fill + 3 SL-PLAN |
| 05:18 drain-20 | 20 | 74 s | 16.22 | 13 fill + 7 other (checker); 14+6 by subject |

Drain-20 is the second-fastest hub wave by lands/min and the largest fill
share since drain-15. Its git-clock span (441 s) is the widest of the set —
again, hub compression, not faster seats (git49's fill15 row recomputes the
ceiling; this study cites its predecessors' numbers only).

## Sources (dated; freeze 2026-12-11)

| # | Source | Date | Kind / threshold |
|---|---|---|---|
| 1 | This row's brief, cycle66 statement (checker: 20 lands 05:18:17–05:19:31Z, 13+7, SEEN window, 19 flips, residue at 05:20:11Z) | 2026-12-11 | tool (hub note), within 60d |
| 2 | `git log --all` committer replay in this clone (E1: 20 commits, spans/gaps re-measured this run) | 2026-12-11 | tool, within 60d |
| 3 | `studies/lander-wave-batching-1210.md` (git2): sequential lander, clock separation, <=120 s cluster method | 2026-12-11 | method, within 2y |
| 4 | `tests/test_drain12_composition_1210.py` (git10 fill12): drain-12 04:10 wave vs drain-15 E1/E2 forms and spans | 2026-12-11 | method/data, within 60d |
| 5 | `tests/test_lander_throughput_ceiling_1210.py` (git49 fill23): 02:16 wave-25 and 02:37 maxima, hub-vs-git compression | 2026-12-11 | data, within 60d |
| 6 | Commit `a3b76e8` (git34 fill23, E1 #15) subject/row in E1 replay | 2026-12-11 | artifact, within 60d |

## Findings: ranked wave-trigger rules (first = do first)

1. **Trigger on a FIX->READY flip cluster, not on queue depth alone.** The wave
   followed 19 FIX->READY flips in 288 s (05:01:45–05:06:33Z, checker cycle65);
   first land came 704 s after the last flip and 992 s after the first. A
   cluster of >=15 flips inside 5 min is the observable trigger this wave
   actually followed; queue depth (12 READY still pending at checker END
   05:20:11Z) is not — the wave stopped at 20 with READY rows remaining.
2. **Land the batch in burst-commit order.** All 12 checkable hub lands are
   monotonic in git order (0 inversions, E2) and the last git commit is the
   last hub land. Keep FIFO by commit order inside the batch; do not re-sort
   by READY age (the oldest rows, git40 SEEN 02:05:48Z and git18 READY
   03:10:21Z, landed mid-batch at 05:18:36Z/05:18:51Z, not first).
3. **Include legacy READY outliers in the same batch; never gate a wave on
   fresh SEEN.** Waits in one wave span 854 s to 11568 s (13.5x). Requiring a
   fresh SEEN would have stranded git18 (7710 s) and git40 (11568 s) while the
   fresh cohort drained.
4. **Treat the wave as a partial drain (batch cap ~20), and refill seats at
   land time.** 12 READY + git39 FIX-last + 5 HELP-blocked remained at
   05:20:11Z, and 15 landed seats held zero open goals. The trigger for the
   next fill allocation is the wave itself (land events), not the next cycle
   poll: idle seats cost more than a slightly early refill.
5. **Measure waves on the hub clock; report the git clock separately.**
   Drain-20 is 74 s hub vs 441 s git (5.96x compression); quoting either span
   on the other clock misstates lander throughput by up to 6x (predecessors:
   164 s git -> 66 s hub at 02:16Z). Endpoint lags only, labelled as
   correspondence-assumed (+569 s / +202 s here).
6. **Report composition from two sources and name any one-row gap.** Checker
   13+7 vs subject-tag 14+6 (E4): bucket by row generation, state the
   candidate row (git48 fill1), and never silently recount. A composition
   claim that cannot name its bucketing rule is not evidence.

Honest negatives: 8 hub LANDED times and 13 READY/SEEN times for this wave are
not in the brief available here, so the SEEN-window "mostly" claim and the
full READY-age distribution rest on the checker's statement plus 6 verified
rows. The 13-vs-14 classification gap is unresolved from this clone. No rule
above is claimed from the 8 unknown hub times.

## First builder step

Next wave, before any composition study: the checker publishes the per-row hub
table (READY/SEEN time + LANDED time for every land, n/n complete) in its cycle
note. Check: the table's row count equals the wave count and every row has
both timestamps — this study's E2/E3 would then be re-measurable 20/20 instead
of 12/20 and 7/20. No lander code change is proposed by this row.

READY-PATCH: this text is carried verbatim in
`tests/test_drain20_composition_1210.py` (`STUDY_TEXT`); the lead writes it to
`studies/drain20-composition-1210.md` and removes the pin's xfail mark.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/drain20-composition-1210.md`
  -> output recorded in the row READY note and commit message (measured on
  temp-applied text this round, then removed — test-only diff).
- Freshness: `python3 tools/study_freshness_check.py studies/drain20-composition-1210.md`
  exits 0 with no STALE line (run on the same temp-applied text).
- Suite: `python3 -m pytest -q` (whole suite; the landed-file pin xfails
  strict until the lead applies the patch).
- FILES parser (FIX answer): `files_of` on the seat-prefixed bullet ->
  `['git34']`; on the prose FILES shape -> `['One']`; on this file's plain
  FILES line -> `['studies/drain20-composition-1210.md']` (measured
  2026-12-11, FIX answer above).
- Stand-down: slug absent from `studies/` at HEAD `f47f84c` before this round
  (verified this run; round-1 commit `fa03f132` is this row's own earlier
  attempt, not another row's landing).
- Diff: the carrier test file only (harness `opencode.json` edit present in
  the worktree before any edit here, excluded from the commit per landed
  precedent).

## FILES

- `studies/drain20-composition-1210.md` (new; this file — the only change)
'''


def _dated_lines(text):
    return [ln for ln in text.splitlines() if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_evidence_table_keys_present():
    for needle in ("05:18:17", "05:19:31", "05:20:11", "bdc8aaa", "b45d214",
                   "5a939735048a", "b45d214a8b96", "t_261211022153551b3e",
                   "t_261211035253c89a83", "1029 s", "970 s",
                   "7710 s", "11568 s", "13 fill + 7"):
        assert needle in STUDY_TEXT, needle


def test_ranked_rules_winner_first():
    assert "ranked wave-trigger rules (first = do first)" in STUDY_TEXT
    assert "1. **Trigger on a FIX->READY flip cluster, not on queue depth alone.**" in STUDY_TEXT
    assert "First builder step" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT


def test_scope_answers_round1_fix():
    assert "burst_lander round 1" in STUDY_TEXT
    assert "fa03f132" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    full_shape = ("## Allocation (seat -> file, question)\n"
                  "- git34 -> studies/drain20-composition-1210.md — Drain-20 composition\n"
                  "## FILES\nOne file per seat as allocated above.\n")
    assert files_of(full_shape) == ["One"]
    seat_shape = "## FILES\n- git34 -> studies/drain20-composition-1210.md\n"
    assert files_of(seat_shape) == ["git34"]
    plain_shape = "## FILES\nstudies/drain20-composition-1210.md (new)\n"
    assert files_of(plain_shape) == ["studies/drain20-composition-1210.md"]


def test_derived_arithmetic_recomputed():
    fmt = "%Y-%m-%dT%H:%M:%SZ"

    def gap(a, b):
        return int((datetime.strptime(b, fmt) - datetime.strptime(a, fmt)).total_seconds())

    gaps = [38, 64, 49, 19, 18, 26, 15, 4, 5, 25, 61, 27, 18, 8, 10, 8, 25, 16, 5]
    assert sum(gaps) == 441 and statistics.median(gaps) == 18
    assert "38, 64, 49, 19, 18, 26, 15, 4, 5, 25, 61, 27, 18, 8, 10, 8," in STUDY_TEXT
    waits = [gap("2026-12-11T05:01:14Z", "2026-12-11T05:18:23Z"),
             gap("2026-12-11T05:01:45Z", "2026-12-11T05:18:30Z"),
             gap("2026-12-11T05:03:04Z", "2026-12-11T05:18:39Z"),
             gap("2026-12-11T05:05:15Z", "2026-12-11T05:19:29Z")]
    assert waits == [1029, 1005, 935, 854]
    assert statistics.median(waits) == 970
    assert gap("2026-12-11T03:10:21Z", "2026-12-11T05:18:51Z") == 7710
    assert gap("2026-12-11T02:05:48Z", "2026-12-11T05:18:36Z") == 11568
    assert gap("2026-12-11T05:18:17Z", "2026-12-11T05:19:31Z") == 74
    assert gap("2026-12-11T05:08:48Z", "2026-12-11T05:18:17Z") == 569
    assert gap("2026-12-11T05:16:09Z", "2026-12-11T05:19:31Z") == 202
    assert gap("2026-12-11T05:01:45Z", "2026-12-11T05:06:33Z") == 288
    assert gap("2026-12-11T05:06:33Z", "2026-12-11T05:18:17Z") == 704
    assert round(20 / 74 * 60, 2) == 16.22 and "16.22" in STUDY_TEXT
    assert round(441 / 74, 2) == 5.96 and "5.96" in STUDY_TEXT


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
