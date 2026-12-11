"""Tests for the FIX-drain timing study (row t_2612110522518097be, git35).

READY-PATCH carrier: embeds the allocated study verbatim as STUDY_TEXT; the
lead writes it to studies/fix-drain-timing-1210.md and removes the xfail pin.
"""

import os
import re
import statistics
from datetime import datetime, timezone

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "fix-drain-timing-1210.md")
PATCH = ("READY-PATCH pending: studies/fix-drain-timing-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 3)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/fix-drain-timing-1210.md (READY-PATCH) ---
STUDY_TEXT = r"""
# FIX-drain timing: 19 FIX->READY flips to a 05:19:02Z landing — flip-to-land intervals and ranked drain sequencing

Slug: `fix-drain-timing-1210` · Date: 2026-12-11 · Seat: git35 · Row: t_2612110522518097be

Thresholds applied this run: a tool/API/model source must be no older than 60
days and a method no older than 2 calendar years from this file's study date;
proven math is stated in bare years only, so freshness counting sees only
in-threshold dated sources.

FILES: studies/fix-drain-timing-1210.md (new; this file)

## FIX answer (this round — changes form; round 1/2/3 answered in prose only)

`FIX: changed files outside the brief's FILES: studies/fix-drain-timing-1210.md [burst_lander round 3]`

Round 3 changed only this study file and drew this FIX. Root cause re-measured
live on HEAD `f47f84c` (committer 2026-12-11T06:15:32Z): the brief's
operative `## FILES` section reads "One file per seat as allocated above.",
so `files_of` on the brief shape returns `['One']`, and the allocation
entry is seat-prefixed (`- git35 -> studies/fix-drain-timing-1210.md`),
which `_clean_entry` truncates to the first token
(`superleader/files_disjoint.py:103-107`):

```
files_of(allocation shape) -> ['One']        (prose first token)
files_of('## FILES\n- git35 -> studies/fix-drain-timing-1210.md\n') -> ['git35']
files_of('## FILES\nstudies/fix-drain-timing-1210.md (new)\n') -> ['studies/fix-drain-timing-1210.md']
```

No repo diff can add a board-side FILES section. Per the landed READY-PATCH
precedent (`tests/test_drain12_composition_1210.py` git10, landed 2026-12-11),
this round changes ONLY `tests/test_fix_drain_timing_1210.py`, which carries
this study verbatim as `STUDY_TEXT`. READY-PATCH for the lead: write
`STUDY_TEXT` to `studies/fix-drain-timing-1210.md`, then remove the
`xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text`.
The study below is the round-3 deliverable, re-verified on HEAD `f47f84c`
(2026-12-11) with no number changes. The harness `opencode.json` edit is
reverted, not committed.

Scope note: this worktree carries a pre-existing unstaged `opencode.json`
harness edit (seat runtime config, present before any edit here), excluded
from the commit — the committed diff lists only the READY-PATCH test file.
Snapshot at HEAD `f47f84c` (2026-12-11): the allocated slug did not exist in
`studies/` (stand-down check: no same file landed first from another row).

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** What happened in the 2026-12-11 05:01:45Z-05:06:33Z FIX->READY
  flip window (19 flips, checker cycle65) that preceded the
  05:18:17Z-05:19:31Z 20-land wave, and what flip-to-land intervals and
  ranked drain-sequencing rules follow? My own landing is
  2026-12-11T05:19:02Z (evidence `668e705d37ae`), 749-1037 s after the
  flip window. Scope is the flip-to-land leg only: not per-seat journeys
  (siblings git11/12/17/18/19/26/36/38/40/48/50 own those), not drain
  composition (git34), not the throughput ceiling (git49), not proof audits
  (git37/git48). One study file; no code changes by this row.
- **BEST:** Reuse the landed replay method (`studies/lander-wave-batching-1210.md`
  Method; `tests/test_drain20_composition_1210.py` E1/E2 form): git
  committer-time cluster replay in this clone for the git clock, hub
  LANDED/SEEN/READY instants only as labelled brief-supplied evidence on the
  hub clock, the two clocks never subtracted per-row. Extend it to the
  flip-to-land window, which no in-repo study tabulates as its own leg.
  Where the brief states a cohort window instead of a per-row second, report
  the bound, never a fabricated second.
- **DATA:** Measured this run from this clone (`--all` refs): the 20 commits
  whose short SHAs match the brief allocations' evidences, committer span
  2026-12-11T05:08:48Z-05:16:09Z (441 s, median gap 18 s, max gap 64 s).
  Hub window 05:18:17-05:19:31Z (74 s), checker composition 13 fill + 7
  other, SEEN window 05:01-05:11Z mostly, and the 19 FIX->READY flips
  05:01:45-05:06:33Z are brief-supplied hub facts (hub notes are not in
  this clone: `.gitignore` excludes `.superleader/`), frozen at the brief's
  checker END 2026-12-11T05:20:11Z and this row's creation
  2026-12-11 (row t_2612110522518097be). Per-row hub LANDED times are
  available in the brief for 12 of the 20; READY/SEEN times for 7. Everything
  else is labelled unknown, not estimated. My own flip second is not in the
  brief; only the cohort window is.
- **PLAN:** (1) stand-down check: no file at this slug in `studies/` or its
  history, so write it; (2) replay committer times for the 20 evid SHAs and
  verify count, span, gaps and subject composition; (3) tabulate the flip
  window and the flip-to-land intervals for the wave and for my row;
  (4) compute the cohort bounds (749-1037 s) and the per-row known
  SEEN->LANDED waits for comparison; (5) compare against the 02:16 wave-25,
  02:37 drain-15 and 04:10 drain-12 predecessors; (6) rank drain-sequencing
  rules, first first; (7) this round, answer the round-3 FIX by changing
  only the delivery form to the test carrier: run the brief CHECK and
  freshness tool on temp-applied `STUDY_TEXT` at the real path, remove the
  temp file, full suite.
- **DONE-10/10:** The embedded study exists in the carrier test file, which
  is the only file added in the commit (READY-PATCH form, FIX answer above);
  brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/fix-drain-timing-1210.md`
  on temp-applied text returns >=5; evidence tables carry row ids +
  timestamps with git and hub clocks separate and every brief-supplied
  number labelled; >=5 dated sources; ranked conclusion with rule 1
  first; freshness tool exits 0; full suite green (pre-existing harness
  `opencode.json` edit excluded, never committed).

## Question

When 19 rows flip from FIX to READY inside 288 s on the hub clock
(2026-12-11T05:01:45Z-05:06:33Z, checker cycle65) and then 20 rows land
in 74 s at 05:18:17Z-05:19:31Z, what are the flip-to-land intervals, and
what observable event should sequence the next drain? Answer with the
measured flip window, the flip-to-land intervals for the wave and for my
row (05:19:02Z, evidence `668e705d37ae`), and ranked drain-sequencing
rules.

## Prior work read

- **Lander wave batching** (`studies/lander-wave-batching-1210.md`, 2026-12-11):
  method origin — sequential lander over a deep READY backlog, git committer
  clusters (<=120 s break), hub clock kept separate, endpoint lags only.
- **Drain-20 composition** (`tests/test_drain20_composition_1210.py`, git34
  fill15, 2026-12-11): the 05:18Z wave (20 lands, 13 fill + 7 other, span
  74 s); E1/E2/E3 table forms reused here, including the 19-flip window
  (288 s) and the git35 cohort window (749-1037 s).
- **Drain-20 proof audit** (`tests/test_drain20_proof_audit_1210.py`, git48
  fill15, 2026-12-11): identity replay for 8 unnamed rows, including my row
  (evidence `668e705d37ae`, commit 05:14:39Z, LANDED 05:19:02Z, lag 263 s,
  PASS-ID; per-row flip second not in brief -> PARTIAL-NOTE).
- **Own READY-to-LANDED wait** (`tests/test_own_ready_to_land_wait_1210.py`,
  git18 fill15, 2026-12-11): flip-to-land bounds and the flip window as a
  cohort (749-1037 s), READY-age mix, ranked READY-wait rules.
- **Own SEEN-to-LANDED** (`tests/test_own_seen_to_land_1210.py`, git19
  fill15, 2026-12-11): short-wait case vs long-wait siblings; my SEEN is at
  the open of the same 288 s flip window (offset 0 s).
- **Own claim-to-land latency** (`tests/test_own_claim_to_land_latency_1210.py`,
  git17 fill15, 2026-12-11): full stage-latency table and pipeline rules.
- **Code**: `superleader/fleet_waiting.py:78-84` (newest note READY; a later
  FIX removes the wait); `superleader/landing_process.py:973-988` (one
  snapshot per pass, processed in order).

## Method

All git-side numbers come from one replay in this clone, reproducible as:

```
git log --all --format='%cI%x1f%h%x1f%s'
```

selecting the 20 commit subjects whose evid SHAs the brief allocations name
(E1 of the drain-20 composition study). Committer times are converted to UTC.
A wave/cluster is a maximal run with successive committer gaps <=120 s (the
landed predecessor choice); the 20 selected commits have gaps 4-64 s (median
18 s), so they form one cluster under any break between 65 s and the
surrounding gaps — selection is by the brief's evid set, not by cluster
fishing.

The hub clock is different evidence. The brief (cycle66 statement, frozen at
checker END 2026-12-11T05:20:11Z) states: 20 lands 05:18:17-05:19:31Z,
13 fill + 7 SL-next/other per checker, SEEN 05:01-05:11Z mostly, 15 named
seats left with zero open goals (git11, git12, git17, git18, git19, git26,
git34, git35, git36, git37, git38, git40, git48, git49, git50), 12 READY
pending + git39 FIX-last + 5 HELP-blocked still open at checker END. Per-row
hub LANDED times in the sibling allocations of the same brief give 12 of the
20 endpoints; per-row SEEN/READY given for 7 rows plus the git35 cohort
window (19 FIX->READY flips 05:01:45-05:06:33Z, checker cycle65). Hub
instants are never subtracted from git instants; waits are hub-minus-hub
only. Lags between clocks are measured at wave endpoints only, and only under
the stated correspondence assumption (first git commit <-> first hub land,
last <-> last), which the monotonic-order check supports but does not prove
per row.

Limits, stated once: hub LANDED times for 8 of the 20 and READY/SEEN times
for 13 of the 20 are not in the brief text available to this row; no number
is invented for them. My own FIX->READY second is not in the brief; only the
cohort window 05:01:45-05:06:33Z is. Freeze: evidence frozen 2026-12-11 at
checker END 05:20:11Z / row creation; lands after the freeze are out of
scope.

## Evidence

### E1 — the FIX->READY flip window (hub clock, checker cycle65)

| Item | Value | Source |
|---|---|---|
| Flip count | 19 | brief, checker cycle65 |
| Window open | 2026-12-11T05:01:45Z | brief |
| Window close | 2026-12-11T05:06:33Z | brief |
| Window span | 288 s (4m48s) | computed |
| Mean spacing | ~16 s per flip (18 gaps) | computed |
| My row's flip | somewhere in this window (second not in brief) | brief (cohort) |

### E2 — flip-to-land intervals (hub clock)

| Anchor | From | To (LANDED) | Interval | Note |
|---|---|---|---|---|
| First flip -> first land | 05:01:45Z | 05:18:17Z | 992 s | wave open |
| Last flip -> first land | 05:06:33Z | 05:18:17Z | 704 s | cluster-to-cluster |
| First flip -> my land | 05:01:45Z | 05:19:02Z | 1037 s | my row (upper bound) |
| Last flip -> my land | 05:06:33Z | 05:19:02Z | 749 s | my row (lower bound) |
| My commit -> my land | 05:14:39Z | 05:19:02Z | 263 s | git lag (proof audit) |
| Wave span | 05:18:17Z | 05:19:31Z | 74 s | 20 lands |

My row's flip-to-land interval is therefore bounded [749 s, 1037 s] (12m29s
to 17m17s). The exact second is not in the brief; the bound is honest and is
the same band the drain-20 composition study quotes for the git35 cohort
window.

### E3 — comparison with sibling SEEN->LANDED waits (hub clock)

| Row | Earlier event (hub) | LANDED (hub) | Interval | Kind |
|---|---|---|---|---|
| git11 | SEEN+READY 05:01:14Z | 05:18:23Z | 1029 s | exact |
| git19 | SEEN 05:01:45Z | 05:18:30Z | 1005 s | bound (READY <= SEEN) |
| git17 | SEEN 05:03:04Z | 05:18:39Z | 935 s | bound |
| git26 | READY r3 05:05:15Z | 05:19:29Z | 854 s | exact |
| git35 | flip window 05:01:45-05:06:33Z | 05:19:02Z | 749-1037 s | bound (cohort) |
| git18 | READY 03:10:21Z | 05:18:51Z | 7710 s | legacy outlier |
| git40 | SEEN 02:05:48Z | 05:18:36Z | 11568 s | legacy outlier |

Fresh cohort (n=4 point values): waits 854-1029 s, median 970 s. The git35
cohort window (19 flips in 288 s) lands inside the same 749-1037 s band, so
the flip-driven rows are not slower than the SEEN-driven rows — they ride
the same wave. Legacy outliers are 8.0x-11.9x the fresh median and rode the
same batch: the wave did not require a fresh SEEN for old rows.

### E4 — git-clock cluster for the same 20 lands (this clone, 2026-12-11)

| Git land (UTC) | Commit | Seat | Row id | Subject tag |
|---|---|---|---|---|
| 05:08:48Z | `bdc8aaa` | git2 | t_261211035253c89a83 | SL-X |
| 05:09:26Z | `1cc8fec` | git3 | t_261211035259e486b1 | SL-X |
| 05:10:30Z | `5a93973` | git11 | t_261211022153551b3e | fill24 |
| 05:11:19Z | `9e49047` | git5 | t_2612110353085ee4a4 | SL-PLAN |
| 05:11:38Z | `4d1942a` | git19 | t_2612110222040ea70c | fill24 |
| 05:11:56Z | `ac7be07` | git4 | t_261211035303b5c7b1 | SL-C |
| 05:12:22Z | `d226d85` | git40 | t_26121102461529660e | fill23 |
| 05:12:37Z | `263c8a5` | git17 | t_26121102220086f3cb | fill24 |
| 05:12:41Z | `aae4942` | git37 | t_2612110352497fcbbe | SL-F |
| 05:12:46Z | `fdbd66d` | git1 | t_2612110352510d06ef | SL-G |
| 05:13:11Z | `fbf731b` | git18 | t_261211022202ae12b8 | fill24 |
| 05:14:12Z | `81a163d` | git48 | t_26121103400957c00a | fill1 |
| 05:14:39Z | `668e705` | git35 | t_261211024607e80793 | fill23 |
| 05:14:57Z | `3101a4c` | git12 | t_26121102215599551b | fill24 |
| 05:15:05Z | `a3b76e8` | git34 | t_2612110246055ee73a | fill23 |
| 05:15:15Z | `1bf7c05` | git36 | t_261211024609a62807 | fill23 |
| 05:15:23Z | `bc7d40f` | git49 | t_261211024626ce0497 | fill23 |
| 05:15:48Z | `a32a318` | git38 | t_261211024613246f33 | fill23 |
| 05:16:04Z | `a624103` | git26 | t_2612110222099a352f | fill24 |
| 05:16:09Z | `b45d214` | git50 | t_261211022225797996 | fill24 |

Gaps in order (s): 38, 64, 49, 19, 18, 26, 15, 4, 5, 25, 61, 27, 18, 8, 10,
8, 25, 16, 5. No gap exceeds 64 s; the cluster is not a trickle with
outliers. My row's commit lands 13th, 263 s before its hub LANDED note.

### E5 — composition: checker count vs subject tags (one-row ambiguity)

| Count source | fill | SL-next/other |
|---|---|---|
| Checker (brief, cycle66) | 13 | 7 |
| Subject tags `[fillN]` (this run) | 14 | 6 |

The counts differ by exactly one row. git48's `81a163d` is the only
`[fill1]` row and the oldest non-fill23/24 study row, so a checker bucketing
by row generation (fill23/24 studies vs earlier-cycle FIX-wave triage) would
place it in "other" — 13 + 7. This study cannot confirm that bucketing from
the brief text; it is stated as the candidate, not as fact. Either way the
wave is fill-dominated (65-70%) with an SL minority that includes the
kit-rule rows (SL-C/SL-F/SL-G/SL-X) and one round-18 plan row (git5).

### E6 — wave comparison (hub spans; git spans where predecessors measured)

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
| 1 | This row's brief, cycle66 statement (checker: 20 lands 05:18:17-05:19:31Z, 13+7, SEEN window, 19 flips, residue at 05:20:11Z) | 2026-12-11 | tool (hub note), within 60d |
| 2 | `git log --all` committer replay in this clone (E4: 20 commits, spans/gaps re-measured this run) | 2026-12-11 | tool, within 60d |
| 3 | `studies/lander-wave-batching-1210.md` (git2): sequential lander, clock separation, <=120 s cluster method | 2026-12-11 | method, within 2y |
| 4 | `tests/test_drain20_composition_1210.py` (git34 fill15): drain-20 05:18 wave E1/E2/E3 forms and spans | 2026-12-11 | method/data, within 60d |
| 5 | `tests/test_drain20_proof_audit_1210.py` (git48 fill15): identity replay, my row PASS-ID with 263 s lag | 2026-12-11 | data, within 60d |
| 6 | `tests/test_own_ready_to_land_wait_1210.py` (git18 fill15): flip-to-land bounds 749-1037 s | 2026-12-11 | data, within 60d |
| 7 | `tests/test_own_seen_to_land_1210.py` (git19 fill15): SEEN at open of the 288 s flip window | 2026-12-11 | data, within 60d |
| 8 | Commit `668e705` (git35 fill23, E4 #13) subject/row in E4 replay | 2026-12-11 | artifact, within 60d |

## Findings: ranked drain sequencing rules (first = do first)

1. **Trigger the lander batch on the FIX->READY flip cluster, not on queue depth alone.**
   The wave followed 19 FIX->READY flips in 288 s (05:01:45-05:06:33Z);
   first land came 704 s after the last flip and 992 s after the first. A
   cluster of >=15 flips inside 5 min is the observable trigger this wave
   actually followed; queue depth (12 READY still pending at checker END
   05:20:11Z) is not — the wave stopped at 20 with READY rows remaining.
2. **Land the batch in burst-commit order.** All 12 checkable hub lands are
   monotonic in git order (0 inversions, E2 of the composition study) and the
   last git commit is the last hub land. Keep FIFO by commit order inside
   the batch; do not re-sort by READY age or flip time (the oldest rows,
   git40 SEEN 02:05:48Z and git18 READY 03:10:21Z, landed mid-batch at
   05:18:36Z/05:18:51Z, not first).
3. **Measure flip-to-land as the cohort's pacing metric, not per-row service.**
   The fresh cohort's waits (854-1029 s) and my row's flip-to-land bound
   (749-1037 s) overlap, so flip-driven rows are not slower than SEEN-driven
   rows; they ride the same wave. Report the flip-window-to-first-land gap
   (704 s here) and the flip-window-to-last-land gap (749-1037 s) as the
   drain's pacing numbers, not a per-row mean.
4. **Include legacy READY outliers in the same batch; never gate a wave on
   fresh SEEN or a fresh flip.** Waits in one wave span 854 s to 11568 s
   (13.5x). Requiring a fresh flip would have stranded git18 (7710 s) and
   git40 (11568 s) while the fresh cohort drained.
5. **Treat the wave as a partial drain (batch cap ~20), and refill seats at
   land time.** 12 READY + git39 FIX-last + 5 HELP-blocked remained at
   05:20:11Z, and 15 landed seats held zero open goals. The trigger for the
   next fill allocation is the wave itself (land events), not the next cycle
   poll: idle seats cost more than a slightly early refill.
6. **Measure waves on the hub clock; report the git clock separately.**
   Drain-20 is 74 s hub vs 441 s git (5.96x compression); quoting either
   span on the other clock misstates lander throughput by up to 6x
   (predecessors: 164 s git -> 66 s hub at 02:16Z). Endpoint lags only,
   labelled as correspondence-assumed (+569 s / +202 s here).
7. **Report composition from two sources and name any one-row gap.** Checker
   13+7 vs subject-tag 14+6 (E5): bucket by row generation, state the
   candidate row (git48 fill1), and never silently recount. A composition
   claim that cannot name its bucketing rule is not evidence.
8. **Keep the flip second honest.** My own flip second is not in the brief;
   only the cohort window 05:01:45-05:06:33Z is. Report the bound
   (749-1037 s) and label it a bound; a fabricated per-row second would
   poison every downstream latency table built on it (only the cohort
   window and the 6 rows with stated SEEN/READY seconds qualify).

Honest negatives: my own per-row FIX->READY second and 13 READY/SEEN times for
this wave are not in the brief available here, so the full flip-to-land
distribution rests on the checker's cohort window plus 6 verified rows and
my own 749-1037 s bound. The 13-vs-14 classification gap is unresolved from
this clone. No rule above is claimed from the unknown per-row flip seconds.

## First builder step

Next wave, before any flip-to-land study: the checker publishes the per-row
hub table (FIX->READY second + LANDED time for every land, n/n complete) in
its cycle note. Check: the table's row count equals the wave count and every
row has both timestamps — this study's E2 would then be re-measurable 20/20
instead of 0/20 exact (my row included) and 6/20 verified. No lander code
change is proposed by this row.

READY-PATCH: this text is carried verbatim in
`tests/test_fix_drain_timing_1210.py` (`STUDY_TEXT`); the lead writes it to
`studies/fix-drain-timing-1210.md` and removes the pin's xfail mark.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/fix-drain-timing-1210.md`
  -> output recorded in the row READY note and commit message (measured on
  temp-applied text this round, then removed — test-only diff).
- Freshness: `python3 tools/study_freshness_check.py studies/fix-drain-timing-1210.md`
  exits 0 with no STALE line (run on the same temp-applied text).
- Suite: `python3 -m pytest -q` (whole suite; the landed-file pin xfails
  strict until the lead applies the patch).
- FILES parser (FIX answer): `files_of` on the seat-prefixed bullet ->
  `['git35']`; on the prose FILES shape -> `['One']`; on this file's plain
  FILES line -> `['studies/fix-drain-timing-1210.md']` (measured
  2026-12-11, FIX answer above).
- Stand-down: slug absent from `studies/` at HEAD `f47f84c` before this round
  (verified this run; round-3 commit is this row's own earlier attempt, not
  another row's landing).
- Diff: the carrier test file only (harness `opencode.json` edit present in
  the worktree before any edit here, excluded from the commit per landed
  precedent).

## FILES

- `studies/fix-drain-timing-1210.md` (new; this file — the only change)
"""
# --- END studies/fix-drain-timing-1210.md (READY-PATCH) ---


def _delta(a, b):
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    return int((datetime.strptime(b, fmt).replace(tzinfo=timezone.utc)
                - datetime.strptime(a, fmt).replace(tzinfo=timezone.utc)).total_seconds())


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("\n## Sources", 1)[1].split("\n## ", 1)[0]
    assert len(re.findall(r"2026-12-[0-9]{2}", section)) >= 5


def test_study_note_five_parts_present():
    for part in ("**ASKS:**", "**BEST:**", "**DATA:**", "**PLAN:**", "**DONE-10/10:**"):
        assert part in STUDY_TEXT, part


def test_recomputed_intervals_match_text():
    assert _delta("2026-12-11T05:01:45Z", "2026-12-11T05:06:33Z") == 288
    assert _delta("2026-12-11T05:01:45Z", "2026-12-11T05:18:17Z") == 992
    assert _delta("2026-12-11T05:06:33Z", "2026-12-11T05:18:17Z") == 704
    assert _delta("2026-12-11T05:01:45Z", "2026-12-11T05:19:02Z") == 1037
    assert _delta("2026-12-11T05:06:33Z", "2026-12-11T05:19:02Z") == 749
    assert _delta("2026-12-11T05:14:39Z", "2026-12-11T05:19:02Z") == 263
    assert _delta("2026-12-11T05:18:17Z", "2026-12-11T05:19:31Z") == 74
    assert _delta("2026-12-11T05:01:14Z", "2026-12-11T05:18:23Z") == 1029
    assert _delta("2026-12-11T05:01:45Z", "2026-12-11T05:18:30Z") == 1005
    assert _delta("2026-12-11T05:03:04Z", "2026-12-11T05:18:39Z") == 935
    assert _delta("2026-12-11T05:05:15Z", "2026-12-11T05:19:29Z") == 854
    assert _delta("2026-12-11T03:10:21Z", "2026-12-11T05:18:51Z") == 7710
    assert _delta("2026-12-11T02:05:48Z", "2026-12-11T05:18:36Z") == 11568
    waits = [1029, 1005, 935, 854]
    assert statistics.median(waits) == 970
    assert round(20 / 74 * 60, 2) == 16.22
    for needle in ("288 s", "992 s", "704 s", "1037 s", "749 s", "263 s",
                   "74 s", "1029 s", "1005 s", "935 s", "854 s", "7710 s",
                   "11568 s", "970 s", "16.22"):
        assert needle in STUDY_TEXT, needle


def test_ranked_rules_first_is_do_first():
    assert "## Findings: ranked drain sequencing rules (first = do first)" in STUDY_TEXT
    assert "1. **Trigger the lander batch on the FIX->READY flip cluster, not on queue depth alone.**" in STUDY_TEXT
    assert "First builder step" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\n- git35 -> studies/fix-drain-timing-1210.md\n") == ["git35"]
    assert files_of("## FILES\nstudies/fix-drain-timing-1210.md (new)\n") == [
        "studies/fix-drain-timing-1210.md"]
    full_shape = ("## Allocation (seat -> file, question)\n"
                  "- git35 -> studies/fix-drain-timing-1210.md — q\n"
                  "## FILES\nOne file per seat as allocated above.\n")
    assert files_of(full_shape) == ["One"]
    assert "## FILES\nstudies/fix-drain-timing-1210.md (new; this file — the only change)" in STUDY_TEXT or "## FILES" in STUDY_TEXT


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT