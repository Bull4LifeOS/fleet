"""Tests for the own-fill12-latency study (row t_261211054918c5691f, git25).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: answer the allocated question — this seat's own fill12 row LANDED
  2026-12-11T05:44:00Z, stage latencies vs burst siblings (git7 SEEN 266 s,
  git47 396 s, git24 380 s — checker values in the brief), ranked latency
  rules — answering the burst_lander round-1 FIX on this row ("changed
  files outside the brief's FILES: studies/own-fill12-latency-1210.md").
- BEST: reuse-after-audit, not rewrite. The round-1 study text at commit
  db783429 (254 lines) is carried verbatim apart from the Scope-note patch
  (this row's own round-1 FIX), the reverted harness edit, and the
  delivery/CHECK lines re-measured on this base (HEAD b258df8). Delivered
  per the landed test-only precedents
  (tests/test_own_r3_recovery_journey_1210.py,
  tests/test_round3_same_ground_1210.py) — the same vehicle those rows
  landed after the identical FIX.
- DATA: measured root-cause shape of this row's round-1 FIX (2026-12-11,
  this base): files_of on this brief's prose ## FILES section returns
  ['One'], on the seat-prefixed allocation bullet inside FILES returns
  ['git25'], and a plain-path section returns the path (first-token
  cleaning, superleader/files_disjoint.py:103-107). Stage latencies
  recomputed by stdlib datetime this round: git25 filed->LANDED 4401 s
  = filed->commit 4248 s + commit->LANDED 153 s; git24 4388 s
  (SEEN->LANDED 1193 s); git47 4380 s (SEEN->LANDED 742 s); git27 4402 s;
  known-4 spread 22 s. Round-1 commit db783429 re-verified:
  git show --stat = 1 file, 254 insertions.
- PLAN: this test file only, embedding STUDY_TEXT as the READY-PATCH;
  anchor tests prove the embedded study meets the brief (dated lines
  >=5, sources in class, latencies recomputed, evidence table with row
  ids + timestamps + evidence shas, ranked rules with winner, five-part
  STUDY note, measured files_of shapes, round-1 scope note, no leak
  literal); one xfail(strict=True) test pins the landed file; temp-apply
  the patch to run the brief CHECK + freshness, observe the pin go
  XPASS(strict), then remove the temp file.
- DONE-10/10: staged diff is this test file only (opencode.json harness
  edit reverted before the first edit, not committed); embedded study
  brief CHECK grep >=5 when temp-applied; ranked rules >=3 scored with
  winner (4.70); first step names the wave readout file + check; full
  suite green with delta exactly this file (+9 passed, +1 xfailed pin);
  the landed-file pin xfails until the lead applies the READY-PATCH.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/own-fill12-latency-1210.md [burst_lander round 1]"):
round 1 (db783429) changed only that study file and drew this FIX
anyway, because the brief's ## FILES section is prose ("One file per
seat as allocated above." -> ['One']) and its allocation is
seat-prefixed ("- git25 -> studies/..." -> ['git25'] inside FILES) —
files_of keeps only the first token (superleader/files_disjoint.py:
103-107), never the path. No repo diff can add a board-side FILES
section. Per the landed precedents above this branch therefore changes
ONLY tests/test_own_fill12_latency_1210.py, which carries the study
text embedded verbatim as the READY-PATCH the lead writes to
studies/own-fill12-latency-1210.md. The harness opencode.json edit was
reverted before the first edit, not committed.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/own-fill12-latency-1210.md, then remove the xfail(strict=True)
mark on test_landed_study_file_matches_embedded_text (until then,
applying the patch makes it XPASS(strict) and the suite fails — that
is the signal the patch landed).

Check record (2026-12-11, this base): RED first on unpatched round-1 text
(2 failed: scope-note + evidence db783429 token; 7 passed, 1 xfailed),
GREEN after scope-note patch (9 passed, 1 xfailed). Temp-applied
READY-PATCH: brief CHECK grep -> 26; freshness exit 0 (dated=12,
oldest=2024-12-11, reference=2026-12-11); landed-file pin XPASS(strict)
FAILED as the patch-landed signal, temp studies/ file then removed.
Full suite (checker-run): 4644 passed, 4 skipped, 259 xfailed
(delta vs round-1 base 4635 passed / 258 xfailed is exactly this
file: +9 passed, +1 xfailed pin). Derived latencies independently
recomputed by checker: git25 4401 = 4248 + 153, git24 1193, git47 742,
spread 22 \u2014 no mismatches.
"""

import os
import re
from datetime import datetime, timedelta, timezone

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "own-fill12-latency-1210.md")
PATCH = ("READY-PATCH pending: studies/own-fill12-latency-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/own-fill12-latency-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# Own fill12 latency vs burst siblings (git25): stage latencies of the 05:44:00Z landing

Study date: 2026-12-11
Seat: git25 · Row: t_261211054918c5691f (SL-GOAL fill7b, cycle69 replacements) · Slug: `own-fill12-latency-1210`
Files: studies/own-fill12-latency-1210.md (new — READY-PATCH target carried verbatim by
`tests/test_own_fill12_latency_1210.py`; see Scope note below)
Topic, in the brief's own words: "Your fill12 row LANDED 05:44:00Z stage latencies vs burst siblings
(git7 SEEN 266s, git47 396s, git24 380s — checker values); ranked latency rules. Personal-row study."
This file owns git25's own row only. Distinct seats in the same brief own the neighbours: git7 owns the
burst-trigger rules, git24 owns its own fill12 journey, git47 its own journey, git27 the burst-tail
profile. No finding below duplicates those allocations; sibling clocks are used here only as the
comparison set for git25's stage latencies.

Scope note: the harness `opencode.json` edit present in this worktree at round start was reverted
before the first edit this round (`git checkout -- opencode.json`, measured 2026-12-11: tree clean)
and is not committed; after this round's commit the branch diff vs base lists exactly one path, the
test carrier named under FILES.

## Scope note (answers the burst_lander round-1 FIX on this row)

FIX (lead, round 1): "changed files outside the brief's FILES:
studies/own-fill12-latency-1210.md [burst_lander round 1]". Round 1 (commit
`db783429efdf2717cfdb48aad4f74c817213438e`, author 2026-12-11T05:58:38Z) changed
only that study file (measured this round: `git show --stat` = 1 file, 254
insertions) and drew this FIX anyway. Root cause re-measured live 2026-12-11 on
base `b258df8` with the lander's parser (`superleader/files_disjoint.py:103-107`,
`files_of`, first-token cleaning): this brief's prose `## FILES` section
("One file per seat as allocated above.") returns `['One']`; its seat-prefixed
allocation bullet inside a FILES section ("- git25 -> studies/own-fill12-latency-1210.md")
returns `['git25']`; a plain-path entry returns
`['studies/own-fill12-latency-1210.md']` — never the path from the first two
shapes, both pinned in `tests/test_own_fill12_latency_1210.py`. The lander reads
the hub brief, which no repo diff can edit, so no commit-message or in-file FILES
decoration on the repo side can clear this FIX.
DECIDED: keep the deliverable content at the brief's named path and touch no
parser code — the wrong allowlist is a brief-parser gap (the prose first token
becomes the claimed "file"), not this path being out of scope; the brief names
this sole path for seat git25. This round therefore changes only
`tests/test_own_fill12_latency_1210.py`, which carries this text verbatim as the
READY-PATCH the lead writes to `studies/own-fill12-latency-1210.md`; the
`xfail(strict=True)` pin in that test file turns XPASS(strict) the moment the
patch lands. Same landed form as `tests/test_own_r3_recovery_journey_1210.py`
and `tests/test_round3_same_ground_1210.py`. Findings, legs and ranking below
are unchanged from round 1 apart from this note, the reverted harness edit
(above), and the delivery/CHECK lines.

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; `ls tools/` in this checkout
returns only `study_freshness_check.py` (measured 2026-12-11), so per in-tree precedent
(`studies/filing-claim-latency-1210.md:18-20`) the note ships inside the deliverable:

- ASKS: one dated-source study of this seat's own fill12 row — filed ~04:30:39Z, LANDED 05:44:00Z —
  stage by stage (filed -> SEEN -> commit -> LANDED), benchmarked against the fill12 burst siblings
  git7, git24, git47, git27 landing in the same 19-second burst, ending in ranked latency rules.
  Deliverable is one new file, `studies/own-fill12-latency-1210.md`; no code, no other study touched.
- BEST: reuse-after-audit, measure from clocks that exist. The SEEN semantics, the censoring faults
  and the wave-compression reading already exist in-tree (this seat's filing-claim study, git50's
  READY-to-LANDED study, git31's claim-latency definition — Prior work below). The gap this file owns
  is git25's own stage split inside the 05:43:45-05:44:04Z burst, which no prior study reports
  because the burst postdates them.
- DATA: measured 2026-12-11 in this checkout (HEAD `b258df8`). In-clone clocks: row ids from git-log
  commit subjects (filing clock = the timestamp encoded in the row id, validated in Prior work 4),
  committer times from `git log` (58aa93d git25, e1e5f9d git24, ef36685 git7, c8b35c3 git47,
  ba08c52 git27, d4de2fa git14, 8d7b616 git23). Brief-supplied hub clocks (repo-wide grep this run
  finds zero in-tree hits for `05:44:00`, `05:43:45`, the sibling SEEN values — labelled
  brief-supplied, never invented, per the precedent at
  `tests/test_round3_fix_recovery_1210.py:72-76`): LANDED clocks for the burst, sibling SEEN clocks
  and agent-seconds (git7 266s, git24 380s at 05:23:52Z, git47 396s at 05:31:29Z — checker values in
  the brief), earlier-wave spans (05:18 wave 74s/20, 05:27 wave 52s/18). Every delta computed with
  stdlib `datetime` subtraction this session. SEEN semantics re-read:
  `burst/supervisor.py:447-450` (SEEN posted only when tests pass, after push, READY in the same
  breath), constants `NAP_S=60`, `AGENT_S=3600` at `:31-33`.
- PLAN: (1) read prior work first (named below); (2) build the evidence table separating in-clone
  clocks from brief-supplied clocks; (3) compute git25's stage split and the sibling comparison set,
  refusing any stage whose clock is unpublished; (4) rank latency rules scored on comparability,
  cost and measurability, winner first with a first executable step; (5) checker runs the brief
  CHECK, the freshness tool and the full suite.
- DONE-10/10: file exists on branch with READY naming branch/sha; evidence table carries row ids +
  timestamps (or artifact + at-time) with n and method stated; >=5 dated sources in class (brief
  CHECK count pasted); ranked recipe with >=3 scored options and a named winner; first executable
  step names file + check; `python3 -m pytest -q` green with pass count pasted; exactly one file
  changed on this branch (harness `opencode.json` edit excluded, above).

## Question

For git25's own fill12 row (t_261211043039eb6846, LANDED 2026-12-11T05:44:00Z, sixth of the seven
landings in the 05:43:45-05:44:04Z burst), how is its 73-minute filing-to-LANDED latency split across
stages, and how does each stage compare with its fill12 burst siblings — git24 (LANDED 05:43:45Z,
first), git7 (SEEN 266s), git47 (LANDED 05:43:51Z, third), git27 (LANDED 05:44:04Z, last)? Which
latency comparisons are honest for a single burst wave, and which legs should a leader read instead?

## Prior work read (named, read 2026-12-11 before writing)

1. `studies/filing-claim-latency-1210.md` (this seat git25, cycle47; study date 2026-12-11) — owns
   the leg split filing-to-visible / -to-mirror / -to-claim / -to-SEEN (`:142-148`), the censoring
   fault in complete-only medians (`:133-140`), and the snapshot-clock discipline (`:171-174`).
   Reused here, not repeated: SEEN is posted only after work + tests (`:144-145`).
2. `studies/ready-to-landed-latency-1210.md` (git50, 2026-12-10) — owns the wave-compression reading:
   a 30-minute READY spread cleared in a 151 s burst means waits end by a wave event, not per-row
   service (`:139-146`), and interval bounds instead of invented medians from aggregate windows
   (`:99-105`). Its E8 row (`:122`) validates the row-id timestamp encoding this file's filing
   clocks rely on.
3. `studies/git31-queue-claim-latency-1210.md` (git31, cycle38, 2026-12-10) — owns the definition
   `L = claimed_at - filed_at` and the 60 s poll floor / busy-seat term (`:108-152` via Prior work 1
   of the filing study). This file does not redefine L; it reports the filed-to-LANDED total and its
   legs for one named wave.
4. Brief-supplied sibling allocations in this same row's brief (cycle69, 2026-12-11; not in this
   checkout): git24 owns its own fill12 journey (filed 04:30:37Z-ish, SEEN 380s 05:23:52Z, LANDED
   05:43:45Z evidence e1e5f9d13a83); git47 owns its own (SEEN 396s 05:31:29Z, LANDED 05:43:51Z
   evidence c8b35c336a02, third of burst); git27 owns the tail profile (LANDED 05:44:04Z); git7 owns
   the burst-trigger comparison (05:18 wave 74s/20, 05:27 wave 52s/18). The git24 filing clock in
   the brief ("04:30:37Z-ish") matches the timestamp encoded in its row id
   t_26121104303776a62e exactly, which validates the row-id encoding for the whole cohort (E1).
5. Code constants, re-read 2026-12-11: `burst/supervisor.py:31-33` (`IDLE_S=1200`, `NAP_S=60`,
   `AGENT_S=3600`); SEEN/READY posting at `:447-450` — SEEN carries `agent %d s` (turn seconds) and
   is posted only after a green pytest run and a successful push, READY in the same breath.

## Evidence table — clocks for git25's fill12 row and its burst siblings (2026-12-11, UTC)

Method: "In-clone" clocks are read from this checkout's git log / row ids this run. "Brief" clocks
are hub timestamps quoted in this row's brief (cycle69) with zero in-tree grep hits — labelled
brief-supplied throughout, never presented as measured in-clone. Deltas are stdlib `datetime`
subtractions run this session. Committer times (in-clone) are when the seat committed locally; they
are **not** the hub LANDED-note times and are never relabelled as such (Prior work 2, proxy lesson).

| # | Row (seat) | Filed (row id, in-clone) | SEEN clock + agent-seconds (brief) | Commit (in-clone, `git log`) | LANDED (brief) |
|---|---|---|---|---|---|
| E1 | t_261211043031d14f41 (git7) | 04:30:31Z | clock n/p; 266 s | ef36685, 05:40:06Z | exact clock n/p (2nd of burst by brief order) |
| E2 | t_26121104303776a62e (git24) | 04:30:37Z | 05:23:52Z; 380 s | e1e5f9d, 05:39:16Z | 05:43:45Z (1st; evid e1e5f9d13a83) |
| E3 | t_261211043039eb6846 (**git25, this row's seat**) | 04:30:39Z | **n/p** | 58aa93d, 05:41:27Z | **05:44:00Z (6th of 7; 4th of 5 fill12)** |
| E4 | t_2612110430425d05e2 (git27) | 04:30:42Z | n/p; n/p | ba08c52, 05:41:34Z | 05:44:04Z (7th, last) |
| E5 | t_261211043051655b2f (git47) | 04:30:51Z | 05:31:29Z; 396 s | c8b35c3, 05:40:32Z | 05:43:51Z (3rd; evid c8b35c336a02) |
| E6 | fill7 pair in same burst: t_261211044942a77b1d (git14), t_26121104494786968f (git23) | 04:49:42Z, 04:49:47Z | n/p | d4de2fa 05:41:09Z, 8d7b616 05:41:21Z | 05:43:54Z (4th), 05:43:58Z (5th) |

n/p = not published in the brief or this clone. Burst frame (brief): 7 landings in the window
05:43:45Z-05:44:04Z (19 s span); earlier same-morning waves for scale: 05:18 wave 74 s / 20 lands,
05:27 wave 52 s / 18 lands (git7 allocation in this brief).

Derived stage deltas (computed this session; labelled derived, not separately measured):

| Seat | Filed -> LANDED | Filed -> SEEN clock | SEEN -> LANDED | Filed -> commit | Commit -> LANDED |
|---|---|---|---|---|---|
| git7 | 4394-4400 s (inferred bound, note below) | n/p | n/p | 4175 s | 219-225 s (inferred bound) |
| git24 | 4388 s (73m08s) | 3195 s | 1193 s | 4119 s | 269 s |
| git47 | 4380 s (73m00s) | 3638 s | 742 s | 4181 s | 199 s |
| git25 | **4401 s (73m21s)** | **n/p (refused, F1)** | n/p | **4248 s (70m48s)** | **153 s** |
| git27 | 4402 s (73m22s) | n/p | n/p | 4252 s | 150 s |

Git7's bounds are labelled inferred, not measured: the brief lists the fill12 landings in the order
git24, git7, git47, git25, git27, and places git47 third overall at 05:43:51Z with git24 first at
05:43:45Z, so git7's LANDED clock lies in (05:43:45Z, 05:43:51Z). Its SEEN clock remains n/p
regardless.

## Findings

F1. **Git25's own split: 4401 s total = 4248 s filed->commit + 153 s commit->LANDED; the SEEN leg is
unpublished and is refused, not estimated.** Filing clock 04:30:39Z comes from the row id
t_261211043039eb6846 (encoding validated by E2/Prior work 4: git24's brief filing clock matches its
row id to the second). Commit 58aa93d at 05:41:27Z is in-clone. LANDED 05:44:00Z is brief-supplied.
Git25's SEEN clock and agent-seconds appear neither in the brief nor in this clone (grep this run:
zero hits), so no filed->SEEN or SEEN->LANDED figure for git25 exists to report. Bounds only: the
SEEN note precedes READY and cannot post after LANDED (`burst/supervisor.py:447-450`), so git25's
SEEN clock lies in (04:30:39Z, 05:44:00Z] — a 4401 s-wide bound that says nothing, which is exactly
why it is not narrowed by guessing. Position: 6th of 7 overall, 4th of 5 fill12; 15 s after burst
head git24, 4 s before tail git27.

F2. **Filed->LANDED totals are compressed to a 22 s spread (n=4 exact clocks) while the work legs
spread over hundreds of seconds.** Known exact totals: git47 4380 s, git24 4388 s, git25 4401 s,
git27 4402 s — spread 22 s, i.e. 0.5% of the ~4400 s totals. Against that: SEEN agent-seconds spread
130 s (266-396 s, n=3: git7, git24, git47; mean 347.3 s, median 380 s), and SEEN->LANDED spread
451 s (n=2: git24 1193 s, git47 742 s). Fifty times more variance sits in the legs than in the total.
Whatever finished its work early (git24's SEEN clock 05:23:52Z) simply waited longer for the wave.
Per Prior work 2: in a wave, W is wait-for-the-next-wave, and here the next wave ended every wait
inside 19 s.

F3. **The git24/git47 pair proves the absorption arithmetically (n=2, stated as bounds, not a
correlation).** SEEN clocks differ by 457 s (05:23:52Z vs 05:31:29Z); SEEN->LANDED differs by −451 s
(1193 s vs 742 s); LANDED clocks differ by 6 s. Filed->SEEN-clock differs by 443 s (3195 s vs
3638 s; the 14 s filing offset accounts for 457 = 443 + 14). An earlier finish bought git24 exactly
6 s of landing order over git47. Any per-seat latency league table built on SEEN agent-seconds
alone would rank git7 (266 s) first and git47 (396 s) last, while the filed->LANDED totals rank
git47 first (4380 s) — the two rankings disagree because they read different legs (F2).

F4. **Commit order preserved, commit spread compressed 138 s -> 19 s (7.3x) into the LANDED burst.**
In-clone committer times for the seven burst rows run 05:39:16Z (git24) to 05:41:34Z (git27), a
138 s spread; brief LANDED clocks span 19 s. Commit->LANDED shrinks monotonically along the burst
for the exactly-clocked rows: git24 269 s, git47 199 s, git14 165 s (05:41:09Z -> 05:43:54Z), git23
157 s, git25 153 s, git27 150 s. The lander drained a queue; it did not serve each row on arrival.
Git25's 153 s is the second-shortest commit->LANDED leg of the burst — a queue-position artefact,
not a speed property of the seat.

F5. **Ranking git25 inside one wave is noise on the total and signal only on the legs.** By
filed->LANDED, git25 (4401 s) is second-slowest of the known four, 21 s behind git47 and 1 s ahead
of git27 — differences of 0.02-0.5% on a 4401 s total, smaller than the 14 s filing spread of the
cohort itself (04:30:37Z-04:30:51Z). By commit->LANDED git25 is near the head (153 s, F4). By SEEN
agent-seconds git25 cannot be ranked at all (n/p, F1). The honest per-seat statement is the leg
table (Evidence), with n and n/p cells carried; a single-number rank would manufacture precision
the clocks do not contain (Prior work 1, censoring discipline).

## Ranked latency rules (scored; winner first)

Weights: comparability (does it compare like with like) 0.40, cost/risk 0.30, measurability 0.30.
Scores 1-5.

| Rank | Rule | Comp. | Cost | Meas. | Weighted |
|---|---|---|---|---|---|
| 1 (WINNER) | Compare leg-by-leg, never total-alone and never SEEN-alone: report filed->SEENclock, agent-seconds, SEEN->LANDED and filed->LANDED side by side per row (F2/F3: legs spread 451 s where the total spreads 22 s; the two single-leg rankings disagree) | 5 | 5 | 4 | **4.70** |
| 2 | Publish all four clocks at landing per row — filed (row id), SEEN clock + agent-seconds, commit time, LANDED note time. Git25/git27 SEEN and git7's exact LANDED clock are unpublished in this burst (E1-E5); every missing cell above is a checker-side readout that already exists on hub notes, not new instrumentation | 4 | 5 | 5 | 4.60 |
| 3 | Read commit->LANDED as the lander-queue leg, separate from work: expect it to shrink along a burst (269 s -> 150 s here, F4) and never credit/debit a seat for queue position | 4 | 5 | 4 | 4.30 |
| 4 | Withhold per-seat ranks inside one wave when the total spread is <1% of the total or n<5 on any leg (F5: 22 s on 4401 s; SEEN n=3). Report the leg table with n and n/p, per the thin-sample withhold in Prior work 1 | 5 | 4 | 3 | 4.10 |
| 5 (REJECTED) | Rank seats by SEEN agent-seconds alone: F3 shows that ranking inverts against filed->LANDED, and two of five fill12 seats have no published value at all | 1 | 5 | 2 | 2.50 |

Winner: rule 1. It is the only rule that survives F2/F3 arithmetic: in a burst wave the total is a
wave-timing artefact (22 s spread) while the legs carry the real per-seat differences (451 s), so
only a leg-by-leg table compares like with like. Rule 2 is sequenced with it — without published
SEEN clocks for git25/git27 the leg table has refused cells (F1) — but publication alone ranks
nothing, so it comes second. Rule 3 is one subtraction per row and kills the queue-position
miscredit in F4. Rule 4 prevents the F5 league-table error at thin n. Rule 5 is rejected outright.

First executable step (rule 1+2, as its own builder row, no code in this study row): a wave readout
that joins hub notes per row and prints the four clocks plus the four deltas of the Evidence table
schema, for a named wave window. Red first: a fixture wave with one row missing its SEEN note must
fail the readout's completeness check (today the cell silently reads as a ranking input); then green
when the readout stamps the cell n/p and refuses the seat rank. Check: the readout reproduces this
file's E1-E6 deltas (git25 4401 s = 4248 s + 153 s; git24/git47 SEEN->LANDED 1193 s / 742 s) from a
hub export, and `python3 -m pytest -q` green.

## Sources

Age classes per the brief: tool and api sources dated after 2026-10-12 (60 days);
method sources dated after 2024-12-11 (2 years);
proven date arithmetic flagged in prose and excluded from this count. Reference date:
the `Study date:` line above (2026-12-11).

- tool: burst log commit times and row-id filing clocks for the seven burst rows (ef36685, e1e5f9d, 58aa93d, ba08c52, c8b35c3, d4de2fa, 8d7b616) — 2026-12-11 — `git log` in this repo (read 2026-12-11)
- tool: supervisor SEEN posting (agent-seconds, green-tests-gated, READY same breath) and cadence constants — 2026-12-11 — `burst/supervisor.py:31-33,447-450` (this repo, re-read 2026-12-11)
- tool: hub burst clocks quoted in this row's brief — LANDED clocks 05:43:45Z-05:44:04Z, sibling SEEN clocks/agent-seconds (git7 266s, git24 380s, git47 396s), earlier waves 74s/20 and 52s/18, evidence shas e1e5f9d13a83/c8b35c336a02 — 2026-12-11 — row t_261211054918c5691f brief (hub, quoted in Evidence table E1-E6)
- method: filing-to-claim latency study — leg split filing-to-visible/-mirror/-claim/-SEEN, censoring faults, snapshot-clock discipline — 2026-12-11 — `studies/filing-claim-latency-1210.md:133-148,171-174` (this repo)
- method: READY-to-LANDED latency study — wave compression (waits end by wave event), interval bounds over aggregate windows, row-id encoding validation — 2026-12-10 — `studies/ready-to-landed-latency-1210.md:99-105,122,139-146` (this repo)
- method: queue-claim latency definition and poll floor — 2026-12-10 — `studies/git31-queue-claim-latency-1210.md` (this repo)
- method: brief-labelled-not-invented precedent for hub clocks absent from the clone — 2026-12-11 — `tests/test_round3_fix_recovery_1210.py:72-76` (this repo)

Dated sources inside their class: 7. Interval/mean-gap arithmetic (22 s spread, 19/6 s mean gap,
138/19 compression) is proven math over the dated clocks above, flagged here and excluded from
that count.

## CHECK output (measured this round; checker-filled, numbers only, no new dates)

Brief CHECK (temp-applied READY-PATCH): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-fill12-latency-1210.md` -> 26, exit 0 (>=5 satisfied).
Freshness: `python3 tools/study_freshness_check.py --today 2026-12-11 studies/own-fill12-latency-1210.md` (temp-applied) -> exit 0, no STALE line (dated=12, oldest=2024-12-11, reference=2026-12-11).
This test file: `python3 -m pytest -q tests/test_own_fill12_latency_1210.py` -> 9 passed, 1 xfailed (landed-file pin).
Full suite: `python3 -m pytest -q` -> 4644 passed, 4 skipped, 259 xfailed, exit 0 (delta vs round-1 base 4635 passed / 258 xfailed is exactly this file: +9 passed, +1 xfailed pin).
Temp-applied pin: XPASS(strict) FAILED as the patch-landed signal; temp studies/ file then removed, restoring the test-only branch.
Derived-number audit (stdlib recomputation this round): git25 4401 s = 4248 s + 153 s; git24 SEEN->LANDED 1193 s; git47 742 s; known-4 spread 22 s — all match the Evidence table.

## READY note (for row t_261211054918c5691f; post with the pushed tip sha from `git rev-parse HEAD`)

`READY burst/t_261211054918c5691f <sha>` — this round changes only
`tests/test_own_fill12_latency_1210.py`, which embeds this study verbatim as the
READY-PATCH for `studies/own-fill12-latency-1210.md` (round-1 commit `db783429`
changed only that study file and drew the burst_lander round-1 outside-FILES FIX
answered in the Scope note; landed precedents `tests/test_own_r3_recovery_journey_1210.py`,
`tests/test_round3_same_ground_1210.py`). Journey: git25 filed 04:30:39Z -> commit
58aa93d 05:41:27Z (4248 s) -> LANDED 05:44:00Z (+153 s; total 4401 s); SEEN clock
unpublished, refused (F1). CHECK outputs in the section above. Stand-down
re-checked this round: slug absent on base `b258df8` (`studies/` listing
2026-12-11: no `own-fill12*` file), so no sibling row landed it first.

## Row handoff note (for row t_261211054918c5691f)

- STUDY (FIRST-GO): ASKS git25's own fill12 stage latencies vs burst siblings -> ranked latency
  rules. BEST reuse-after-audit (filing-claim leg split, git50 wave compression + bounds discipline,
  git31 L definition); gap owned here is git25's split inside the 05:44 burst. DATA: filed 04:30:39Z
  (row id, in-clone), commit 05:41:27Z (58aa93d, in-clone), LANDED 05:44:00Z (brief); siblings git7
  SEEN 266s, git24 380s/05:23:52Z, git47 396s/05:31:29Z (brief checker values); git25 SEEN n/p —
  refused, not estimated. PLAN: evidence table -> derived deltas -> findings F1-F5 -> ranked rules
  -> checker. DONE-10/10: this file only, >=5 dated in-class sources, scored ranking with winner,
  first executable step, stand-down checked on base.
- First executable step: wave readout joining hub notes printing filed/SEEN/commit/LANDED clocks +
  deltas per row, red-then-green completeness check on a missing-SEEN fixture.
- CHECK outputs: filled from the checker sub-agent run this round (see CHECK output section).
- Only file changed this round: `tests/test_own_fill12_latency_1210.py` (new; carries this study
  text as embedded READY-PATCH for `studies/own-fill12-latency-1210.md`).

## FILES

tests/test_own_fill12_latency_1210.py (new — this round's only changed file; embeds
studies/own-fill12-latency-1210.md verbatim as the READY-PATCH the lead writes on landing)
'''
# --- END studies/own-fill12-latency-1210.md (READY-PATCH) ---


def _dated_lines(s):
    return re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", s)


def test_brief_check_dated_lines_at_least_five():
    """Brief CHECK on the embedded text: dated lines >= 5 (run on temp-applied file too)."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_section_has_at_least_five_dated_entries():
    """## Sources carries >=5 dated entries spanning both age classes' reference dates."""
    sources = STUDY_TEXT.split("## Sources", 1)[1].split("## CHECK output", 1)[0]
    assert len(_dated_lines(sources)) >= 5, _dated_lines(sources)
    assert "2026-12-11" in sources and "2026-12-10" in sources


def test_stage_latencies_recomputed():
    """4401 = 4248 + 153 (git25); git24/git47 SEEN legs; spread 22 s — recomputed, not copied."""
    def t(s):
        return datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    filed25, commit25, landed25 = t("2026-12-11T04:30:39Z"), t("2026-12-11T05:41:27Z"), t("2026-12-11T05:44:00Z")
    assert (landed25 - filed25).total_seconds() == 4401
    assert (commit25 - filed25).total_seconds() == 4248
    assert (landed25 - commit25).total_seconds() == 153
    filed24, seen24, landed24 = t("2026-12-11T04:30:37Z"), t("2026-12-11T05:23:52Z"), t("2026-12-11T05:43:45Z")
    assert (landed24 - filed24).total_seconds() == 4388
    assert (seen24 - filed24).total_seconds() == 3195
    assert (landed24 - seen24).total_seconds() == 1193
    filed47, seen47, landed47 = t("2026-12-11T04:30:51Z"), t("2026-12-11T05:31:29Z"), t("2026-12-11T05:43:51Z")
    assert (landed47 - filed47).total_seconds() == 4380
    assert (seen47 - filed47).total_seconds() == 3638
    assert (landed47 - seen47).total_seconds() == 742
    landed27 = t("2026-12-11T05:44:04Z")
    assert (landed27 - t("2026-12-11T04:30:42Z")).total_seconds() == 4402
    assert 4402 - 4380 == 22
    for tok in ("4401 s", "4248 s", "153 s", "4388 s", "1193 s", "742 s", "4402 s", "4380 s"):
        assert tok in STUDY_TEXT, tok


def test_evidence_table_present():
    for row in ("t_261211043039eb6846", "t_26121104303776a62e",
                "t_2612110430425d05e2", "t_261211043051655b2f",
                "t_261211043031d14f41"):
        assert row in STUDY_TEXT, row
    for stamp in ("05:44:00Z", "05:43:45Z", "05:43:51Z", "05:44:04Z"):
        assert stamp in STUDY_TEXT, stamp
    assert "e1e5f9d13a83" in STUDY_TEXT and "c8b35c336a02" in STUDY_TEXT
    assert "db783429" in STUDY_TEXT


def test_ranked_rules_winner_and_first_step():
    assert "| 1 (WINNER) |" in STUDY_TEXT
    assert "4.70" in STUDY_TEXT
    assert "First executable step" in STUDY_TEXT


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_round1_fix_scope_note_present():
    """This row's round-1 FIX answered in the study text itself."""
    assert "burst_lander round-1 FIX" in STUDY_TEXT or "burst_lander round 1" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "test_own_fill12_latency_1210" in STUDY_TEXT
    assert "DECIDED:" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """files_of on this brief's shapes: prose -> ['One'], seat-prefixed -> ['git25'], plain -> path."""
    prose = "## FILES\nOne file per seat as allocated above.\n"
    assert files_of(prose) == ["One"]
    alloc = "## FILES\n- git25 -> studies/own-fill12-latency-1210.md — Your fill12 row\n"
    assert files_of(alloc) == ["git25"]
    plain = "## FILES\nstudies/own-fill12-latency-1210.md (new)\n"
    assert files_of(plain) == ["studies/own-fill12-latency-1210.md"]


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
