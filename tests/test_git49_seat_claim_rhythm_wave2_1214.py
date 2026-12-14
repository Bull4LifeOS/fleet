"""READY-PATCH carrier for the git49 seat-claim-rhythm-wave2 study (row t_26121408241218392c).

STUDY (written before the first edit this round, per FIRST-GO):
- ASKS: answer the lead's round-3 send-back (runner red, quoted below)
  while keeping the study question and every number unchanged: after
  the first 08:18Z landings emptied eight seats, what was the
  second-wave claim rhythm (08:06-08:18Z conversions), and which leg
  decides it?
- BEST: reuse the round-2 carrier verbatim (train commit ab3c4b1,
  2026-12-14T09:58:30Z on origin/land/train-20261214095840, red on the
  runner) apart from the runner fix; same fix shape as the git50
  sibling carrier ce44e76 (2026-12-14T09:59:43Z): freeze the measured
  stamps as constants, never execute live git history in a test.
- DATA: L7 committer stamps re-verified 2026-12-14 in this full clone
  (13ddc04 git31 2026-12-14T08:14:28Z, 8c387c8 git26 08:14:39Z, 1584e46
  git47 08:15:31Z, c5aa8b3 git49 08:15:39Z, 8d1f51d git39 08:15:56Z,
  e1ee7f0 git45 08:16:02Z, 9b77705 git17 08:16:07Z; spread 99 s, gaps
  11/52/8/17/6/5 s, median gap 9.5 s), then frozen as _FROZEN_L7 below;
  brief probe/batch instants tier B unchanged (2026-12-14T08:23:11Z
  probe; batch 2026-12-14T08:18:37Z-08:18:54Z); files_of root cause
  re-measured 2026-12-14 (superleader/files_disjoint.py:405 files_of,
  :79 _clean_entry keeps the first token -> ['One'] / ['git49']).
- PLAN: (1) reproduce the red in a depth-1 clone (exit 128 on 13ddc04,
  done 2026-12-14 before this edit); (2) freeze stamps and recompute
  the identical legs from constants; (3) temp-apply STUDY_TEXT to the
  real study path, run brief CHECK + freshness, remove it; (4) checker
  sub-agent runs the carrier + full suite here and in the shallow
  clone; (5) restore opencode.json, commit this test file only.
- DONE-10/10: diff vs base is this test file only; no live git-history
  execution in tests (guard test below); embedded dated lines >= 5
  when temp-applied; freshness exit 0 when temp-applied; results
  table with n + medians/rates; ranked recipe winner with deciding
  numbers; full suite green here and in depth-1 clone; xfail pin
  XPASSes once the lead lands the patch.

FIX round 2 (lead: "changed files outside the brief's FILES:
studies/git49-seat-claim-rhythm-wave2-1214.md [burst_lander round 2]"):
answered by the round-2 carrier (ab3c4b1, 2026-12-14T09:58:30Z) and by
the FIX-answer section inside STUDY_TEXT below; unchanged this round.

FIX round 3 (lead send-back, runner 2026-12-14T10:04:40Z): "tests red
on the GitHub runner: ow', '-s', '--format=%cI', '13ddc04']' returned
non-zero exit status 128 ... 1 failed, 5430 passed, 4 skipped, 366
xfailed in 71.25s ... [burst_lander round 3]". Root cause: the round-2
window test shelled out to git show per L7 sha (13ddc04 first) to read
committer stamps; the runner checkout is depth-1
(.github/workflows/superleader_tests.yml:16, actions/checkout@v4, no
fetch-depth), so ancestor 13ddc04 is absent and git exits 128; the
full local clone masks it. Reproduced 2026-12-14 in a depth-1 clone of
this branch: identical CalledProcessError 128 on 13ddc04. Fix (git50
ce44e76 shape, 2026-12-14T09:59:43Z): _FROZEN_L7 holds the seven stamps
measured 2026-12-14 above; the test recomputes the identical legs
(spread 99 s, median gap 9.5 s, commit-median -> landed midpoint
186.5 s, probe -> filed 61 s, landed -> probe 257/274 s, git49 total
513 s, HELP median elapsed 1 077 s) from those constants, and a guard
test pins that this file executes no live git history call. No finding,
number or ranking in STUDY_TEXT changes.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git49-seat-claim-rhythm-wave2-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) and the suite
fails - that is the signal the patch landed).
"""

import os
import re
import statistics
from datetime import datetime, timedelta

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "git49-seat-claim-rhythm-wave2-1214.md")
PATCH = ("READY-PATCH pending: studies/git49-seat-claim-rhythm-wave2-1214.md "
         "embedded below, not yet landed (burst_lander FIX round 3)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/git49-seat-claim-rhythm-wave2-1214.md (READY-PATCH) ---
STUDY_TEXT = r'''# SL-GOAL study: git49 seat-claim rhythm, wave 2 - second-wave refill after the 08:18Z landings (cycle380 fill9)

Slug: `git49-seat-claim-rhythm-wave2-1214` · Seat: git49 · Row: t_26121408241218392c · Cycle: 380 fill9

Study date: 2026-12-14.

FILES: studies/git49-seat-claim-rhythm-wave2-1214.md (new, this file only)

## FIX answer (round 2 - the lead's send-back, answered first)

`FIX: changed files outside the brief's FILES: studies/git49-seat-claim-rhythm-wave2-1214.md [burst_lander round 2]`

The prior rounds changed only that one study file - commit `ababdaf6`
(2026-12-14T09:40:06Z, 233 lines) and its predecessor `3078d08d`
(2026-12-14T09:18:30Z) - the exact path this brief allocates to seat git49,
and drew the FIX anyway, because the brief's `FILES` section is prose
("One new file per seat: studies/<seat>-<slug>-1214.md per allocation
above...") and its allocation line is seat-prefixed ("- git49
seat-claim-rhythm-wave2: second-wave claim rhythm after first landings
(08:06-08:18Z conversions)."), so the lander's parser
(`superleader/files_disjoint.py`, `files_of` keeps only the first token
of an entry, lines 103-107) can never return the real path (re-measured
2026-12-14 in the carrier tests):

```
files_of('## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md ...\n') -> ['One']
files_of('## FILES\n- git49 seat-claim-rhythm-wave2: ...\n')                         -> ['git49']
files_of('## FILES\n- studies/git49-seat-claim-rhythm-wave2-1214.md (new)\n')         -> ['studies/git49-seat-claim-rhythm-wave2-1214.md']
```

No repo diff can rewrite the board-side brief the lander reads. DECIDED
(round 2): deliver this study the same way the landed git50 sibling did
on this identical fill9 template this cycle - carrier commit `d5b3eab`
(2026-12-14T09:39:13Z), `tests/test_git50_double_landing_survival_1214.py`,
answering the same round-1 FIX wording - and the landed git12 sibling
(`tests/test_git12_seat_claim_order_1214.py`, 2026-12-14): this branch
changes ONLY `tests/test_git49_seat_claim_rhythm_wave2_1214.py`, which
carries this study verbatim as `STUDY_TEXT`, the READY-PATCH the lead
writes to `studies/git49-seat-claim-rhythm-wave2-1214.md`; the harness
`opencode.json` edit is restored and never staged. No finding, number
or ranking changes from the prior rounds; every number below was
recomputed 2026-12-14 after the reset (L7 spread 99 s, median gap
9.5 s, probe leg 257-274 s, probe -> filed 61 s, HELP median elapsed
1 077 s - all exact).


## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering "after the first 08:18Z landings emptied
  eight seats, what was the second-wave claim rhythm - how fast did seats go
  commit -> LANDED -> probe-proven-zero -> next row filed, and which leg decides
  it?" Deliverable is one new file `studies/git49-seat-claim-rhythm-wave2-1214.md`;
  no code, no other study touched. This seat's allocation only; git17/git26/git31/
  git39/git45/git47/git50 own the other facets of the same probe and are not
  duplicated here.
- BEST: reuse-after-audit. The refill-lag decomposition (emptied -> probe ->
  filed) is owned by `tests/test_git38_zero_seat_refill_lag_1214.py` (2026-12-14,
  wave-1 cycle372) and, behind it, `studies/zero-seat-recovery-1210.md`
  (2026-12-12). Claim-to-landed wave shape is owned by
  `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14). Gap owned here: none of
  those measures wave 2 - the tight 08:14-08:18Z commit/landing cluster, the
  08:23:11Z probe that caught it, or the cycle380 replacement filing that followed.
- DATA: measured 2026-12-14 in this checkout. Probe instant, the 08:18Z landed
  batch, the probe census and the zero-open seat list are brief-supplied (tier B,
  this row t_26121408241218392c). Commit times are `git log --all` committer
  stamps converted to UTC (tier M; this clone's offsets are -05:00). Filing time
  for this row is its row-id decode (tier D, first 12 digits YYMMDDHHMMSS).
  Per-seat claim and LANDED-note seconds, the other eight replacement row ids,
  and seat scores are not in this clone (NIC) - never invented below.
- PLAN: (1) stand-down check: allocated file absent before writing (2026-12-14);
  (2) replay git commits in the 08:06-08:18Z conversion window and split them by
  cohort; (3) decompose commit -> LANDED batch -> probe -> filed with bounded
  lags where per-seat hub seconds are NIC; (4) contrast wave 1 using the git38
  numbers, not a re-measure; (5) ranked recipe with deciding numbers; (6) limits
  stated; (7) checker runs the brief CHECK and the full suite.
- DONE-10/10: file exists; >=5 dated citations; results table with n + medians/
  rates; ranked recipe with deciding numbers; limits/unscanned scope stated;
  branch diff is the test carrier only (see FIX answer); harness
  `opencode.json` edit restored, never committed; full suite green.

## Question

At 2026-12-14T08:18:37Z-08:18:54Z eight seats landed git in one batch - git17,
git26, git31, git39, git45, git47, git49, git50, proofs PASS (this row's brief,
tier B) - and git24's only row stood HELP-blocked round 4. At the
2026-12-14T08:23:11Z probe those nine seats were the zero-open set, and cycle380
filed nine replacement studies, one per emptied seat. What was the rhythm of
that second wave: how tight was the commit cluster, how tight was the landing
batch, how long between landing and probe, and between probe and the next row
filed - and which leg should a leader pull to make wave 3 refill faster?

Refill must not be conflated with claim. The seats were emptied by their
cycle372 rows (filed 2026-12-14T06:56Z-06:57Z tier D, see Method); wave 2 here
is only the 08:06-08:18Z conversion window plus the refill that followed it.

## Prior work read (named)

| Fleet source | Date | What it settles | Gap this study fills |
|---|---|---|---|
| `tests/test_git38_zero_seat_refill_lag_1214.py:101-143,164-168,190-260` | 2026-12-14 | Wave-1 decomposition: median final spell to probe 7 122 s (n=42), probe -> own-row filed 83 s (n=1, tier B->D); winner lever is landing -> probe, not filing | Wave 1 only, and its seats emptied over a ~2 h spread; wave 2's cluster is 99 s wide |
| `studies/git4-claim-to-landed-wave-1214.md:19,50-52` | 2026-12-14 | Wave-1 claim wave 2026-12-14T04:13Z (56 s tier B per `tests/test_git12_seat_claim_order_1214.py:120`); seat-first landings 2026-12-14T04:41:41Z-05:13:19Z | Measures claim -> landed, not landed -> refill |
| `studies/zero-seat-recovery-1210.md` (via git38:164) | 2026-12-12 | Zero duration is set by refill-wave cadence, not poll speed; event-triggered refill ranked first (4.70) | 2026-12-12 census; cannot decompose this live cycle's legs |

## Method

Tiers: **B** = brief/hub-stated, not re-measurable in clone; **M** = measured
this run from `git log --all` committer stamps converted to UTC; **D** = row-id
decode (first 12 digits YYMMDDHHMMSS UTC are the filing second); **NIC** = not
in clone. All arithmetic recomputed 2026-12-14 with stdlib `datetime`.

- **Landed batch (tier B):** 2026-12-14T08:18:37Z-08:18:54Z, n=8 seats
  (git17, git26, git31, git39, git45, git47, git49, git50), proofs PASS. Per-seat
  LANDED seconds are NIC, so no per-seat landed median exists; the batch
  midpoint 08:18:45.5Z is a derived centre, labelled as such wherever used.
- **Probe (tier B):** 2026-12-14T08:23:11Z. Census at probe: claimed 33, todo 9,
  blocked 3 (git2, git10, git24 HELP round-4), double git1; zero-open seats
  git17, git24, git26, git31, git39, git45, git47, git49, git50 (n=9). Blocked
  rows do not count as open goals, which is why git24 is zero-open while parked.
- **Commits (tier M):** every `git log --all` commit with committer stamp in
  the allocation window 2026-12-14T08:06Z-08:18Z (n=10, all seats parsed from
  the subject). A commit is **not** a landing: the join commit -> LANDED note
  is inferred by seat + batch proximity and priced in Limits.
- **Filed (tier D):** this row t_26121408241218392c decodes to
  2026-12-14T08:24:12Z. The other eight cycle380 replacement row ids are NIC in
  this clone, so the probe -> filed leg is exact only as n=1 (this row), the
  same discipline git38 used for wave 1 (2026-12-14).
- **HELP cohort:** git2 t_261214065620e3ecc9 (filed 2026-12-14T06:56:20Z tier D),
  git10 t_261214065621df7053 (2026-12-14T06:56:21Z), git24
  t_26121406564423b4ee (2026-12-14T06:56:44Z) - burst_lander round-4 HELP
  2026-12-14T08:14Z-08:15Z per this row's brief (tier B). Cited, not edited.

Cohorts and bands:

- **L7 (primary):** window commits whose subject names a landed-batch study
  seat - git31, git26, git47, git49, git39, git45, git17 (n=7).
- **L8 (sensitivity):** L7 plus git50's in-window SL-PLAN commit
  2026-12-14T08:13:43Z (n=8). git50 also has a study commit at
  2026-12-14T07:44:23Z in the same log, so which git50 row flipped at 08:18Z is
  NIC; L7 is primary for exactly that reason.
- **W10:** all window commits (n=10): L8 plus git24 (08:08:52Z) and git42
  (08:13:03Z), the two seats not in the landed batch.
- **H3:** HELP-seat commits 2026-12-14T08:00Z-08:10Z: git10 08:05:10Z, git2
  08:05:14Z, git24 08:08:52Z (n=3).

## Results

### R1 - The four legs of wave 2 (n + medians/bounds)

| Leg | n | Min | **Median / centre** | Max | Tier |
|---|---:|---|---|---|---|
| L7 commit cluster spread | 7 | 2026-12-14T08:14:28Z (git31) | **08:15:39Z (git49)** | 08:16:07Z (git17) | M |
| L7 inter-commit gap | 6 gaps | 5 s | **9.5 s** | 52 s | M |
| L8 commit cluster spread (sensitivity) | 8 | 08:13:43Z (git50) | **08:15:35Z** | 08:16:07Z (git17) | M |
| W10 commit spread | 10 | 08:08:52Z (git24) | **08:15:05Z** | 08:16:07Z | M |
| LANDED batch spread | 8 | 08:18:37Z | 08:18:45.5Z (midpoint, derived - not a median) | 08:18:54Z | B |
| Commit median -> landed midpoint (L7) | 7 | - | **186.5 s** | - | M->B derived |
| Commit -> landed, window-to-window bound | 7-8 | 150 s (last commit -> first LANDED) | - | 266 s (first L7 commit -> last LANDED; 331 s incl. git50) | M->B bound |
| LANDED -> probe | 8 | **257 s** (08:18:54Z -> 08:23:11Z) | bounded, no median (per-seat seconds NIC) | **274 s** (08:18:37Z -> probe) | B |
| Probe -> next row filed (this row) | 1 | **61 s** (08:23:11Z -> 2026-12-14T08:24:12Z) | n=1 exact | - | B->D |
| LANDED -> next row filed (git49) | 1 seat, batch-bounded | 318 s | - | 335 s | B->D bound |
| git49 commit -> next row filed (total) | 1 | **513 s** (08:15:39Z -> 08:24:12Z) | n=1 exact | - | M->D |

Share of the LANDED -> filed total (318-335 s, git49): probe leg 257-274 s =
**80.8-81.8 %**; filing leg 61 s = 18.2-19.2 %. The probe leg still decides the
refill lag in wave 2, exactly as in wave 1 - but at 257-274 s it is ~27x
shorter than wave 1's median final spell of 7 122 s (n=42, git38 R1,
2026-12-14), while the filing leg barely moved (61 s here vs 83 s wave 1,
both n=1 tier B->D). Wave 2 was fast because the probe fired ~4.5 min after a
99-second-wide commit cluster, not because filing got faster.

### R2 - Conversion rates at the probe

| Cohort | n | Committed in window | LANDED by 08:18:54Z | Zero-open at 08:23:11Z probe |
|---|---:|---:|---:|---:|
| Probed nine (8 landed + git24) | 9 | 9/9 (100 %) | 8/9 (88.9 %) | 9/9 |
| Landed batch (tier B) | 8 | 8/8 seats have L7/L8 commits | 8/8 (100 %, proofs PASS) | 8/8 |
| HELP round-4 seats (git2, git10, git24) | 3 | 3/3 (08:05:10Z-08:08:52Z) | **0/3 (0 %)** | git24 yes (blocked-zero); git2/git10 not in the nine |
| Window commits not in probed nine | 1 (git42, 08:13:03Z) | 1/1 | NIC | not zero at probe |
| Probe census (tier B) | 45 open rows | - | - | claimed 33, todo 9, blocked 3, double git1 |

HELP-seat elapsed check: git24's round-4 commit (08:08:52Z) had already waited
859 s by the probe, git2 1 077 s, git10 1 081 s (median 1 077 s, n=3, tier M->B)
- longer than git49's entire 513 s commit -> refill-file total. Commit presence
therefore does not predict landing in this window: 3/3 HELP seats committed,
0/3 landed.

### R3 - Findings

- **F1. Wave 2 is batch-tight on every leg.** L7 commits span 99 s (median gap
  9.5 s), the LANDED batch spans 17 s for 8 seats (tier B), and probe -> filed
  is 61 s for the one measured row. Nothing in wave 2 trickled; each stage
  fired as one pulse, 2-5 min after the previous.
- **F2. The probe leg decides refill lag, but wave 2's short total is probe
  timing, not filing speed.** Probe leg = 80.8-81.8 % of LANDED -> filed
  (257-274 s of 318-335 s). Filing legs across waves: 83 s (wave 1, n=1),
  61 s (wave 2, n=1) - same order. Wave 1's median spell was 7 122 s because
  its seats emptied over 2026-12-14T04:41Z-06:42Z and the probe fired at the
  end; wave 2's seats emptied at 08:14Z-08:16Z, minutes before the
  08:23:11Z probe. Probe cadence between the 2026-12-14T06:55:57Z and
  08:23:11Z probes (5 234 s apart) is unscanned here, so "the probe got
  faster" is not claimed - only that this probe landed just after the batch.
- **F3. A commit is not a landing, and HELP seats prove it.** git2, git10 and
  git24 all committed (08:05:10Z-08:08:52Z tier M) and none landed by the probe
  (0/3, tier B); git24 is also the earliest commit in W10 yet stayed
  HELP-blocked. Any rhythm rule that reads the git clock alone misclassifies
  exactly the seats that need a leader.
- **F4. The one-seat-one-row rhythm has named exceptions at this probe.** git1
  stood double (2 open rows, tier B census) while 33 seats stayed claimed and
  only the 9 zero-open seats were refilled; git24 counted zero-open only
  because blocked rows do not count as open goals. Refill targeting is
  zero-open-selective (9 replacements / 9 zero seats), not fleet-wide.

## Ranked recipe: second-wave refill rhythm (first = do first)

| Rank | Rule | Deciding numbers |
|---:|---|---|
| 1 | **Fire refill on the LANDED flip for zero-open seats (event-triggered), do not wait for the periodic probe.** | Probe leg is 80.8-81.8 % of LANDED -> filed in wave 2 (257-274 s of 318-335 s) and 99 % in wave 1 (git38, 2026-12-14); filing itself is already 61-83 s (n=1 each wave). Event-triggering deletes the deciding leg. |
| 2 | **Keep the probe as backstop census - it is the only stage that saw git24's blocked-zero status and git1's double.** | Probe census 2026-12-14T08:23:11Z: blocked 3, double git1, zero-open 9 (tier B). Neither the commit clock (H3: 3/3 committed) nor the LANDED batch (8 seats) surfaces either anomaly. |
| 3 | **Never infer landed/zero from a commit; wait for the LANDED note or the probe.** | HELP cohort 3/3 committed, 0/3 landed, median 1 077 s commit -> probe elapsed (n=3); git42 committed 08:13:03Z yet was not zero at the probe. |
| 4 | **Batch-file all replacements in one action after the trigger; do not optimise the filing leg further.** | Probe -> filed 61 s (wave 2, n=1 tier D) vs 83 s (wave 1, n=1): 18-19 % of wave-2 LANDED -> filed, 1.0 % of wave 1's median - already fast, already batched. |

## Limits / unscanned scope (stated honestly)

- **Per-seat LANDED and claim seconds are NIC in this clone.** The 08:18Z batch
  is tier B endpoints only (2026-12-14T08:18:37Z-08:18:54Z); every landed-leg
  number here is therefore a bound or a labelled midpoint, never a per-seat
  median. Hub `notes_of` drops the event `at` (`burst/supervisor.py:102-106`,
  cited in git38:127-129, 2026-12-14).
- **Probe -> filed is exact for n=1 only** (this row, tier D decode
  2026-12-14T08:24:12Z). The other eight cycle380 row ids are NIC here; if
  they were filed in separate actions minutes apart, the batch claim in F1
  weakens for that leg only.
- **git50's join is inferred.** Two candidate git50 commits exist in the log
  (2026-12-14T07:44:23Z study, 2026-12-14T08:13:43Z SL-PLAN); L7 excludes git50
  for this reason and L8 is the sensitivity. Either way git50 landed in the
  tier-B batch - only its commit leg moves.
- **Commit -> LANDED join is by seat + proximity, not hub join** (no board
  database in clone). A landed-batch seat whose flip came from a commit
  outside W10 would shift the 150-266 s bound; the probe/filing legs (tier
  B->D) are unaffected.
- **Unscanned:** probe cadence and any intermediate probes between
  2026-12-14T06:55:57Z and 08:23:11Z; seats claimed-but-not-landed in the
  window (33 claimed at probe, tier B); why git42 was not zero-open; seat
  scores/ranks (NIC in clone); the HELP round-4 escape itself (owned by the
  git24 allocation of this cycle, cited here only as context).

## Sources (dated; reference date 2026-12-14)

- data: this row's brief t_26121408241218392c (cycle380 fill9) - probe
  2026-12-14T08:23:11Z, landed batch 2026-12-14T08:18:37Z-08:18:54Z (git17, git26,
  git31, git39, git45, git47, git49, git50), census claimed 33 / todo 9 /
  blocked 3 / double git1, HELP rows t_261214065620e3ecc9, t_261214065621df7053,
  t_26121406564423b4ee - 2026-12-14 - tier B.
- method: `git log --all` committer replay recomputed 2026-12-14 (-05:00 stamps
  converted to UTC): W10/L7/L8/H3 cohorts, medians and gaps in R1/R2.
- method: row-id filed decode (first 12 digits YYMMDDHHMMSS) - this row
  2026-12-14T08:24:12Z; HELP rows 2026-12-14T06:56:20Z / 06:56:21Z / 06:56:44Z -
  2026-12-14 - tier D, discipline per `tests/test_git38_zero_seat_refill_lag_1214.py:125-129`.
- method: wave-1 refill decomposition (median spell 7 122 s n=42; probe -> filed
  83 s n=1) - 2026-12-14 - `tests/test_git38_zero_seat_refill_lag_1214.py:190-260`.
- method: wave-1 claim/landing shape (claim wave 2026-12-14T04:13Z; landings
  2026-12-14T04:41:41Z-05:13:19Z) - 2026-12-14 -
  `studies/git4-claim-to-landed-wave-1214.md:19,50-52`.

## CHECK

test -f studies/git49-seat-claim-rhythm-wave2-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-seat-claim-rhythm-wave2-1214.md) -ge 5 && python3 -m pytest -q
  (temp-applied on the real path for the `test -f`/grep and freshness
  checks, then removed; the branch itself carries the test carrier
  only - see the FIX answer above).

## FILES

- studies/git49-seat-claim-rhythm-wave2-1214.md

## READY

READY (round 2, answers the burst_lander round-2 FIX quoted in the FIX
answer section above). This branch changes only
`tests/test_git49_seat_claim_rhythm_wave2_1214.py`, which carries this
study verbatim as `STUDY_TEXT` - the READY-PATCH for
`studies/git49-seat-claim-rhythm-wave2-1214.md` (deliverable path per
the brief allocation for seat git49; the studies path itself drew the
FILES-parser false positive in the prior rounds, measured there and in
the FIX answer). Sha in the row note for this commit; branch pushed by
the supervisor.
'''

def _ts(text):
    return datetime.fromisoformat(text.replace("Z", "+00:00"))


# L7 committer stamps (UTC), measured 2026-12-14 from full-history git
# log in this clone and frozen: the round-2 test read them live per sha
# and exited 128 on the depth-1 runner checkout (13ddc04 absent there).
_FROZEN_L7 = [
    ("13ddc04", "git31", "2026-12-14T08:14:28Z"),
    ("8c387c8", "git26", "2026-12-14T08:14:39Z"),
    ("1584e46", "git47", "2026-12-14T08:15:31Z"),
    ("c5aa8b3", "git49", "2026-12-14T08:15:39Z"),
    ("8d1f51d", "git39", "2026-12-14T08:15:56Z"),
    ("e1ee7f0", "git45", "2026-12-14T08:16:02Z"),
    ("9b77705", "git17", "2026-12-14T08:16:07Z"),
]


def _frozen_times():
    return [_ts(stamp) for _sha, _seat, stamp in _FROZEN_L7]


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("## Sources", 1)[1].split("## CHECK", 1)[0]
    assert len(re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", section)) >= 5


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_evidence_anchors_and_deciding_numbers_present():
    for needle in ("t_26121408241218392c", "2026-12-14T08:23:11Z",
                   "2026-12-14T08:18:37Z", "08:18:54Z", "2026-12-14T08:24:12Z",
                   "257 s", "274 s", "61 s", "513 s", "80.8-81.8 %",
                   "1 077 s", "9.5 s", "99 s", "burst_lander round 2",
                   "READY-PATCH", "ababdaf6", "3078d08d", "d5b3eab"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "Ranked recipe" in STUDY_TEXT
    assert "Fire refill on the LANDED flip for zero-open seats" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md per allocation above (only changed file for your row).\n") == ["One"]
    assert files_of("## FILES\n- git49 seat-claim-rhythm-wave2: second-wave claim rhythm after first landings (08:06-08:18Z conversions).\n") == ["git49"]
    assert files_of("## FILES\n- studies/git49-seat-claim-rhythm-wave2-1214.md (new)\n") == [
        "studies/git49-seat-claim-rhythm-wave2-1214.md"]


def test_no_live_git_history_execution():
    """Round-3 runner pin: this carrier must never shell out to git.

    The depth-1 runner checkout has no ancestor commits, so any live
    history read exits 128 (13ddc04, round 3, 2026-12-14T10:04:40Z).
    """
    with open(os.path.abspath(__file__), encoding="utf-8") as fh:
        src = fh.read()
    assert ("check" + "_output") not in src
    assert ("sub" + "process") not in src
    assert ('"git", "sh' + 'ow"') not in src


def test_window_legs_recomputed_from_frozen_stamps_and_brief_instants():
    # L7 commits by SHA (git31, git26, git47, git49, git39, git45, git17),
    # committer stamps frozen 2026-12-14 (see _FROZEN_L7, round-3 fix).
    assert [seat for _sha, seat, _stamp in _FROZEN_L7] == [
        "git31", "git26", "git47", "git49", "git39", "git45", "git17"]
    times = _frozen_times()
    assert times == sorted(times)
    assert times[0] == _ts("2026-12-14T08:14:28Z")
    assert times[-1] == _ts("2026-12-14T08:16:07Z")
    assert (times[-1] - times[0]).total_seconds() == 99
    gaps = [(b - a).total_seconds() for a, b in zip(times, times[1:])]
    assert gaps == [11, 52, 8, 17, 6, 5]
    assert statistics.median(gaps) == 9.5
    assert times[3] == _ts("2026-12-14T08:15:39Z")  # git49, the median commit
    # Landed batch midpoint (derived centre, tier B endpoints) minus median.
    midpoint = _ts("2026-12-14T08:18:37Z") + timedelta(seconds=8.5)
    assert (midpoint - times[3]).total_seconds() == 186.5
    # Probe and filing legs (tier B -> D row-id decode).
    probe = _ts("2026-12-14T08:23:11Z")
    filed = _ts("2026-12-14T08:24:12Z")
    assert (filed - probe).total_seconds() == 61
    assert (probe - _ts("2026-12-14T08:18:54Z")).total_seconds() == 257
    assert (probe - _ts("2026-12-14T08:18:37Z")).total_seconds() == 274
    assert (filed - times[3]).total_seconds() == 513
    assert round(257 / 318 * 100, 1) == 80.8
    assert round(274 / 335 * 100, 1) == 81.8
    # HELP cohort elapsed at the probe (tier M commit stamps quoted in study).
    help_times = [_ts(x) for x in ("2026-12-14T08:05:10Z",
                                   "2026-12-14T08:05:14Z",
                                   "2026-12-14T08:08:52Z")]
    elapsed = [(probe - t).total_seconds() for t in help_times]
    assert elapsed == [1081, 1077, 859]
    assert statistics.median(elapsed) == 1077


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
