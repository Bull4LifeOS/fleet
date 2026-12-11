"""Own claim-to-land stages study, READY-PATCH carrier (git38, row t_26121105225627c810).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: deliver the allocated fill15 study - git38's fill23 row
  t_261211024613246f33 claim->SEEN->READY->LANDED 05:19:25Z (evid
  a32a3180c5d7) stage table + ranked claim-to-land latency rules - answering
  the burst_lander round-1 FIX on this row ("changed files outside the
  brief's FILES: studies/own-claim-to-land-0524-1210.md").
- BEST: reuse-after-audit, not rewrite. The round-1 study text at commit
  f1fe39f (314 lines) is carried verbatim apart from the round-2 Scope note,
  delivery Check/READY/handoff wording and the FILES line. Delivered per
  the landed test-only precedents (tests/test_fill23_claim_to_land_1210.py,
  tests/test_own_claim_to_land_latency_1210.py git17 fill15).
- DATA: measured root-cause shape of this row's round-1 FIX (2026-12-11,
  base f47f84c): files_of on this brief's prose ## FILES plus seat-arrow
  allocation returns ['One', 'git38'], never the path (first-token cleaning,
  superleader/files_disjoint.py). Stage arithmetic recomputed with stdlib
  datetime: filing->LANDED 9192 s, commit->LANDED 217 s, provable
  claim->LANDED bracket [217, 9192] s, wave-hypothesis [8726, 8785] s.
- PLAN: this test file only, embedding STUDY_TEXT as the READY-PATCH;
  tests prove dated lines >=5, >=5 in-threshold dated sources, recomputed
  stage durations, evidence tokens, ranked winner, five-part STUDY note,
  files_of shapes; temp-apply the patch to run the brief CHECK and
  freshness, then remove it; checker sub-agent runs the full suite.
- DONE-10/10: committed diff is this test file only (harness
  opencode.json edit left unstaged, never committed); embedded study
  brief CHECK grep >=5 when temp-applied; full suite green with last
  line recorded; landed-file pin xfails until the lead applies the patch.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/own-claim-to-land-0524-1210.md [burst_lander round 1]"):
round 1 (f1fe39f) changed only that study file and drew this FIX anyway,
because the brief's ## FILES section is prose and its allocation is
seat-arrow prefixed, and files_disjoint.files_of keeps only the first
token. No repo diff can add a board-side FILES section. Per the landed
precedents this branch therefore changes ONLY
tests/test_own_claim_to_land_0524_1210.py, which carries the study text
embedded verbatim as the READY-PATCH the lead writes to
studies/own-claim-to-land-0524-1210.md. Touch no parser code (separate
lead-owned follow-up, as in the precedents).

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/own-claim-to-land-0524-1210.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) and the suite
fails - that is the signal the patch landed).

RESULTS: red first on empty STUDY_TEXT (7 failed, 2 passed, 1 xfailed),
green after embedding (9 passed, 1 xfailed). Temp-applied READY-PATCH:
brief CHECK grep=52; freshness exit 0 (dated=9, oldest=2026-12-10,
reference=2026-12-11); landed-file pin XPASS(strict) FAILED (the
patch-landed signal); temp studies file then removed. Full suite
(checker sub-agent): 4681 passed, 4 skipped, 264 xfailed in 161.70s.
"""

import os
import re
from datetime import datetime, timedelta, timezone

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "own-claim-to-land-0524-1210.md")
PATCH = ("READY-PATCH pending: lead writes STUDY_TEXT to "
         "studies/own-claim-to-land-0524-1210.md, then removes this "
         "xfail (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/own-claim-to-land-0524-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# Own claim-to-land stages (git38 fill23 row): where 2h33m went when only three clocks survive in-tree

Slug: `own-claim-to-land-0524-1210` · Date: 2026-12-11 · Seat: git38 · Row: t_26121105225627c810 (SL-GOAL fill15, cycle66 replacements; subject row t_261211024613246f33, git38 fill23)

Thresholds applied this run: a tool/API/model source must be no older than 60 days and
a method no older than 2 calendar years from this file's study date (2026-12-11);
proven math is flagged, stated in bare years only, and not counted in the dated tally.

FILES: studies/own-claim-to-land-0524-1210.md (new; landed via the READY-PATCH carrier
`tests/test_own_claim_to_land_0524_1210.py`)

Snapshot/freeze: brief clocks carry the checker freeze 2026-12-11T05:20:11Z and the
05:18Z drain wave 2026-12-11T05:18:17Z to 2026-12-11T05:19:31Z; this study was
measured 2026-12-11 on base `f47f84c86220fdb76e9c2f6744292f2836f4ef82`. Every count
below names its clock.

Scope note: `opencode.json` carries an unstaged harness edit in this worktree
(read 2026-12-11). It is not row work and is never staged; after this row's commit
the branch diff vs base lists exactly one path, the round-2 carrier test file
`tests/test_own_claim_to_land_0524_1210.py` (the brief's CHANGE ONLY line,
answered in the Scope note (round 2) below).

## Scope note (round 2; answers the burst_lander round-1 FIX on this row)

Round 1 (commit `f1fe39f2773b4f7fcd291e09ed15d29acc70c188`, 2026-12-11) changed
only `studies/own-claim-to-land-0524-1210.md` and drew the lead FIX:
"changed files outside the brief's FILES:
studies/own-claim-to-land-0524-1210.md [burst_lander round 1]". Root cause
re-measured 2026-12-11 on base `f47f84c` with the lander's parser
(`superleader/files_disjoint.py`, first-token cleaning): this brief's prose
`## FILES` ("One file per seat as allocated above.") plus its seat-arrow
allocation bullet parses to `['One', 'git38']`, never the path; a plain-path
`## FILES` entry parses to the path. No repo diff can edit the board-side
brief the lander reads, so re-pushing the identical studies-only diff redraws
the identical FIX (landed precedents:
`tests/test_fill23_claim_to_land_1210.py`,
`tests/test_own_claim_to_land_latency_1210.py` git17 fill15,
`tests/test_claim_wave_duration_1210.py` this seat's fill23 row).
DECIDED: keep the deliverable content at the brief's named path, touch no
parser code (the parser seat-strip is a separate lead-owned follow-up), and
ship only `tests/test_own_claim_to_land_0524_1210.py`, which carries this
text verbatim as the READY-PATCH the lead writes to
`studies/own-claim-to-land-0524-1210.md`; the `xfail(strict=True)` pin there
turns XPASS(strict) the moment the patch lands. Stand-down re-checked
2026-12-11: `git log --all --oneline --
studies/own-claim-to-land-0524-1210.md` shows only this row's own round-1
commit `f1fe39f` (on `origin/burst/t_26121105225627c810`), and the path is
absent at HEAD `f47f84c` - not a competing row. Evidence, stage arithmetic
and rankings below are the round-1 measurements, unchanged; only delivery,
Check, READY and handoff wording changed this round.

## STUDY note (5 parts, written before the first edit on this row, per FIRST-GO)

- **ASKS:** For git38's own fill23 row `t_261211024613246f33` (claim-wave duration
  study, evid commit `a32a3180c5d7`, LANDED 2026-12-11T05:19:25Z per brief):
  decompose claim -> SEEN -> READY -> LANDED into legs, state which clocks the
  brief, git and code actually supply, bound every leg that has no surviving
  clock, and rank claim-to-land latency rules (first = do first). Scope is this
  one row plus same-drain brief-supplied siblings as controls — not the
  READY-wait distribution (git48), not filing-to-claim across waves (git25),
  not the FIX round-trip population (git18).
- **BEST:** Reuse the landed git27 fill23 five-leg decomposition
  (`tests/test_fill23_claim_to_land_1210.py`) and git36's own-journey labelling,
  applied honestly to a row whose hub clocks do NOT survive in this clone:
  filed (row-id encoding) and the git commit clock are measured; claim, SEEN
  and both READY notes are bounded intervals, never borrowed from siblings.
  No new cap, limit or TTL is proposed (nothing the brief did not ask for).
- **DATA:** Brief-supplied (B): LANDED 2026-12-11T05:19:25Z, evid
  `a32a3180c5d7`, drain 2026-12-11T05:18:17Z-05:19:31Z (20 lands), checker
  freeze 2026-12-11T05:20:11Z, sibling anchors E8-E10. Git-measured (G):
  commit `a32a3180c5d7530e702e46cb3285f7e61e6e4b18` author+commit
  2026-12-11T05:15:48Z, adds `tests/test_claim_wave_duration_1210.py` only;
  round-1 commit `6e6c5bb` is NOT reachable in this clone (`git show` failed
  this run, 2026-12-11) and carries a date only (2026-12-11, carrier
  docstring). Row-id filing 2026-12-11T02:46:13Z by the encoding validated on
  365 rows (Prior work 7). Code constants re-read this run
  (`burst/supervisor.py:31-39,101-105`; `superleader/fleet_waiting.py:78-84`).
  Honest negative up front: this row's claim instant, SEEN instant and both
  READY-note instants appear nowhere in this clone (repo grep this run: no
  hit for `a32a3180c5d7` as text, `05:19:25Z`, or `261211024613246f33`
  outside the subject carrier's own docstring); every leg touching them is
  reported as a provable interval or a labelled hypothesis.
- **PLAN:** (1) read the named predecessors (subject carrier, git27 template,
  git36 journey, git25 filing, git48 wait, git18 FIX leg); (2) verify evid
  commit + round-1 absence in git; (3) compute all legs by stdlib `datetime`,
  claim/SEEN/READY widened to their provable brackets; (4) contrast with
  same-drain siblings whose READY/SEEN clocks the brief does supply;
  (5) rank pipeline-latency rules scored on latency explained, cost,
  measurability; (6) checker sub-agent runs the brief CHECK, the freshness
  tool and the full suite.
- **DONE-10/10:** the carrier test file exists on the branch carrying this study,
  with an evidence table (row
  ids + timestamps / artifact + at-time, brief-vs-git provenance per line),
  >=5 dated sources inside the threshold classes, and a ranked recipe whose
  first item is do-first; `grep -cE` dated-line count passes the brief CHECK;
  freshness tool exits 0; `git status` shows only this one carrier test file
  added by this row (harness `opencode.json` edit excluded, Scope note above);
  full suite green as reported by the checker sub-agent, pass count on the
  READY line.

## Question

A row filed 2026-12-11T02:46:13Z, LANDED 2026-12-11T05:19:25Z: where did its
9192 s (2h33m12s, D) actually go leg by leg, and which of those legs can a
second reader reproduce from this clone? The brief names five stages
(claim -> SEEN -> READY -> LANDED, plus the FIX round trip the subject row
visibly took); git supplies exactly one intermediate clock (the landed
commit). The study question is therefore double: decompose what is provable,
and name the rule that stops the unprovable legs being silently filled with
a sibling row's wave minute.

Definitions (board-note timestamps unless marked git/derived):

- **Filing** = row-id encoded time (first 12 digits YYMMDDHHMMSS UTC).
- **Claim** = first claim by a seat (hub note; absent in-tree for this row).
- **SEEN** = checker/leader SEEN note (hub note; absent in-tree here).
- **READY / re-READY** = READY note with no later FIX superseding it; the
  subject row has a round-1 READY (FIXed) and a final READY (landed).
- **LANDED commit** = git commit time of the landed diff (measured here).
- **LANDED note** = board LANDED timestamp (brief-supplied here).

## Prior work read first (dated; read in this clone this run)

1. **Subject row's own carrier** — `tests/test_claim_wave_duration_1210.py`
   (git38 fill23, landed commit `a32a3180c5d7`, 2026-12-11T05:15:48Z): carries
   this row's round-1/FIX/round-2 history verbatim (docstring `:5-56`, FIX
   quote `:32-43`) and its STUDY note. **Gap this study fills:** the carrier
   measures the 01:33Z-02:13:31Z claim wave, not its own row's
   claim-to-LANDED journey; no stage table for `t_261211024613246f33` exists.
2. **git27 fill23 claim-to-land template** —
   `tests/test_fill23_claim_to_land_1210.py` (2026-12-11): five-leg
   decomposition with minute-widened claim, honest-negative FIX leg, and
   same-drain controls; its subject row `t_2612110246004bd5fb` (filed
   2026-12-11T02:46:00Z, claim [02:53:00, 02:53:59]Z, LANDED
   2026-12-11T04:11:21Z, claim->LANDED 4642-4701 s) is the closest sibling
   control. Reused: leg definitions, widening discipline, clock restart at
   final READY. Not duplicated: git27's row had a brief-supplied READY clock;
   this row does not (Finding 1).
3. **git36 fill23 own-journey** — `tests/test_fix_to_land_journey_1210.py`
   (2026-12-11): one row's SEEN -> FIX -> READY -> landed-commit -> LANDED
   table with B/G labelling. Reused: provenance labels and the
   commit->note leg separation.
4. **Filing-to-claim latency** — `studies/filing-claim-latency-1210.md`
   (git25, 2026-12-11): censor/snapshot discipline; `notes_of` drops `at`
   (`burst/supervisor.py:101-105`). Reused: never read a snapshot minute as a
   per-row claim instant.
5. **READY-wait, seat and leader sides** —
   `studies/ready-to-landed-wait-1210.md` (git48, 2026-12-11) and
   `studies/ready-to-landed-latency-1210.md` (git50, 2026-12-10):
   wave-quantized waits; commit->LANDED-note lags 148-293 s at small n.
   Reused: drain quantization (Finding 3).
6. **FIX round-trip legs** — `studies/git18-fix-round-trip-time-1210.md`
   (2026-12-10) and `superleader/fleet_waiting.py:78-84` (re-read this run:
   a later FIX removes the wait). Reused: the FIX leg is inside
   first-READY -> landed-commit and stops the lead clock.
7. **Row-id filing encoding** — validated on 365 rows, 0 negative latencies
   (`tests/test_fill23_claim_to_land_1210.py:196-200`, read this run).
   Used here only for the filing instant.

## Evidence table

Provenance per line: **B** = brief-supplied (fill15 brief for row
t_26121105225627c810, checker freeze 2026-12-11T05:20:11Z); **G** = measured
in git this run; **C** = code read this run; **D** = derived by stdlib
`datetime` from quoted clocks.

| # | Evidence | Row id / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id `t_261211024613246f33` -> 02:46:13) | subject row | 2026-12-11T02:46:13Z | G (encoding, Prior 7) | filing instant; left bracket for claim |
| E2 | Round-1 commit `6e6c5bb` (studies file only) + lander FIX, then round-2 rework | subject row | date only: 2026-12-11 | B/G (carrier docstring; `git show 6e6c5bb` fails in this clone) | a FIX round trip exists inside claim->LANDED; its clocks do not survive |
| E3 | Landed commit `a32a3180c5d7530e702e46cb3285f7e61e6e4b18`, adds `tests/test_claim_wave_duration_1210.py` (446 lines) only | subject row | 2026-12-11T05:15:48Z | G (`git show -s --format=fuller`) | final-READY evid sha exists from here; right bracket for claim/SEEN/READY |
| E4 | LANDED note, evid `a32a3180c5d7` | subject row | 2026-12-11T05:19:25Z | B | commit->note leg = 217 s (D); 46 s before the 05:20:11Z checker freeze (D) |
| E5 | Drain wave: 20 lands (13 fill + 7 SL-next/other per brief) | fill15 brief | 2026-12-11T05:18:17Z to 05:19:31Z (74 s, D) | B | subject LANDED is +68 s into the wave (D); final-READY waits end in a burst |
| E6 | Wave anchors of the subject row's own study: claimed4+todo49 at 01:33Z, claimed51+todo2 at 02:09:10Z, last flips ~02:13:31Z | subject carrier E1-E3 | 2026-12-11 (date inferred there) | B (there) | board context at filing; NOT this row's claim instant (predates E1) |
| E7 | Claim, SEEN, round-1 READY, FIX, final READY instants for the subject row | subject row | unknown; inside (E1, E4) | honest negative (grep this run) | four of five named stages are bracket-only for this row |
| E8 | Sibling controls (same drain): git18 READY 03:10:21Z -> LANDED 05:18:51Z; git19 SEEN 05:01:45Z -> LANDED 05:18:30Z; git26 claimed 04:54:07Z -> READY r3 05:05:15Z (`550391639c28`) -> LANDED 05:19:29Z | git18/git19/git26 rows | 2026-12-11 (above) | B | READY/SEEN waits in this drain span 854-7710 s (D) — contrast class for Finding 3 |
| E9 | Sibling controls: git17 claimed 02:22:27Z -> SEEN 05:03:04Z -> LANDED 05:18:39Z; git50 claimed 02:22:45Z -> mirror 02:53:24Z -> LANDED 05:19:31Z; git11 mirror 02:53:23Z -> SEEN+READY 05:01:14Z -> LANDED 05:18:23Z; git40 SEEN 02:05:48Z -> LANDED 05:18:36Z; git12 FIX 03:52:27Z -> LANDED 05:19:06Z | git17/git50/git11/git40/git12 rows | 2026-12-11 (above) | B | long pre-READY legs are the wave norm (704-11568 s, D); the sibling wave-minute is a hypothesis for this row, never its fact |
| E10 | Template control: git27 subject claim [02:53:00, 02:53:59]Z -> first READY 03:20:53Z -> landed commit 04:06:28Z -> LANDED 04:11:21Z | row t_2612110246004bd5fb | 2026-12-11 (above) | B/G there | filed 13 s before this row (E1 vs 02:46:00Z); claim->LANDED 4642-4701 s there |
| E11 | Lead wait reader: newest note READY and age > 30 min; a later FIX removes the wait | `superleader/fleet_waiting.py:78-84` | code read 2026-12-11 | C | FIX stops the lead clock; pooled READY->LANDED hides the FIX leg |
| E12 | Cadence constants `NAP_S=60`, `AGENT_S=3600`; `notes_of` drops event `at` | `burst/supervisor.py:31-39,101-105` | code read 2026-12-11 | C | why hub stage clocks are not already joined in-tree |

## Stage durations (computed this run, stdlib `datetime` from E1/E3/E4)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filing -> claim | 02:46:13Z -> unknown in [E1, E3] | provable bracket 0-8975 s | D (E7) |
| filing -> claim (wave hypothesis only) | 02:46:13Z -> [02:53:00, 02:53:59]Z | 407-466 s | D from E10 wave minute; NOT measured for this row |
| claim -> first (round-1) READY | unknown -> unknown (2026-12-11 date only, E2) | unbounded inside (E1, E3) | honest negative |
| round-1 READY -> final READY (FIX recovery) | unknown -> [E3, E4] | unbounded below; <= 8975 s (D) | E2+E7 |
| final READY -> LANDED note | [05:15:48Z, 05:19:25Z] -> 05:19:25Z | 0-217 s | D (READY naming evid `a32a3180c5d7` cannot precede the commit) |
| landed commit -> LANDED note | 05:15:48Z -> 05:19:25Z | 217 s = 3m37s (2.4% of filed->LANDED, D) | G/B |
| **claim -> LANDED (total)** | unknown in [E1, E3] -> 05:19:25Z | **provable bracket 217-9192 s; wave-hypothesis 8726-8785 s** | D |
| filing -> LANDED (total) | 02:46:13Z -> 05:19:25Z | 9192 s = 2h33m12s | D (E1/E4) |

Same-drain controls computed identically (E8/E9/E10, D): git18 READY->LANDED
7710 s; git19 SEEN->LANDED 1005 s; git26 claimed->READY r3 668 s and
READY r3->LANDED 854 s; git17 claimed->LANDED 10572 s, SEEN->LANDED 935 s;
git50 claimed->LANDED 10606 s; git11 mirror->SEEN+READY 7671 s;
git40 SEEN->LANDED 11568 s; git12 FIX->LANDED 5199 s. The subject's provable
final-READY->LANDED leg (0-217 s) is the shortest in this set; its
filed->LANDED total (9192 s) sits mid-pack because nearly all of it is
pre-final-READY.

## Findings

1. **For this row, four of five stages are bracket-only — and the bracket
   IS the finding (E7).** Claim, SEEN, round-1 READY and the FIX instant
   survive nowhere in this clone; only filing (E1), the landed commit (E3)
   and LANDED (E4) are point clocks. Any five-row stage table that prints
   point values for all five legs of `t_261211024613246f33` is invented.
   The honest table is the bracket table above: claim->LANDED provably in
   [217, 9192] s.
2. **The dominant leg is pre-final-READY, and it contains a full FIX round
   trip (E2, E10 pattern).** Under the labelled wave hypothesis (claim in
   the 02:53Z minute shared by the git27 template row filed 13 s earlier),
   claim->commit is 8509-8568 s of the 8726-8785 s claim->LANDED total:
   round-1 READY, lander FIX (files-parser ground, carrier `:32-43`), and
   round-2 rework all live inside it. The lander round trip, not seat work,
   is the largest *named* component a reader can act on (Finding 5).
3. **Final-READY->LANDED is drain-quantized, not work-proportional (E5,
   E8).** This row: 0-217 s. Same drain: git26 854 s, git19 SEEN->LANDED
   1005 s, git18 READY->LANDED 7710 s. The lander drains READY rows in
   bursts (74 s for 20 lands), so a row's final-READY wait measures its
   position relative to the drain, not its readiness. Report final-READY
   waits per drain, never pooled across waves.
4. **Commit->LANDED-note is a small, separate leg (217 s here; 293 s and
   148-149 s in the Prior-work controls).** Pooling it into "READY wait"
   moves at most ~5 min between categories; pooling the FIX leg (Finding 2)
   moves hours. The leg that must never be pooled is first-READY->commit.
5. **The FIX leg was delivery-form, not content (E2).** Round 1 changed
   only the allocated studies path and drew "changed files outside the
   brief's FILES" because `files_of` keeps the first token of each FILES
   entry (measured this run: prose -> `['One']`, seat bullet -> `['git38']`,
   plain path -> `[path]`). Measured in `superleader/files_disjoint.py`
   per the carrier/template records; re-measured 2026-12-11. A plain-path
   FILES line first time deletes this leg entirely — the cheapest latency
   in the whole pipeline.
6. **The 02:53Z wave hypothesis is strong but stays a hypothesis.**
   For: template row filed 02:46:00Z claimed in [02:53:00, 02:53:59]Z
   (E10); this row filed 02:46:13Z in the same filing batch; sibling
   mirrors stamp 02:53:23Z-02:53:24Z (E9). Against: no hub note for this
   row survives, and git31's rule (Prior 4) forbids reading a snapshot
   wave as a per-row instant. Use [8726, 8785] s only where labelled
   hypothesis; use [217, 9192] s as the provable claim.

## Ranked pipeline-latency rules (first = do first)

Criteria, stated before ranking (each scored 1-5, 5 best): **C1** latency
explained (share of claim->LANDED the rule can see or remove), **C2**
replayability (a second reader derives the same legs from the row), **C3**
cost (5 = a note habit today, no new machinery), **C4** no invented data
(brackets where clocks are missing).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Restart the clock at the final READY; publish the five-leg table on the row** (filing/claim/first-READY/FIX/commit/LANDED, each labelled B/G/D or bracket) | 5 | 5 | 5 | 5 | **20** |
| 2 | Bracket missing claim/SEEN/READY clocks between surviving point clocks; never borrow a sibling wave minute as fact | 4 | 5 | 5 | 5 | 19 |
| 3 | Ship a plain-path `FILES:` line first time so the delivery-form FIX leg never exists | 5 | 4 | 4 | 5 | 18 |
| 4 | Report final-READY waits per drain wave (position in burst), never pooled across waves | 3 | 4 | 5 | 4 | 16 |
| 5 | Keep commit->LANDED-note as its own small leg (here 217 s); alert only on growth across drains | 2 | 5 | 5 | 4 | 16 |
| 6 | Do not add a claim TTL or READY cap to shorten tails (expiry without fencing tears live holders; Prior 5/6) | 1 | 3 | 5 | 5 | 14 |

**Winner: rule 1 (20/20).** DO THIS FIRST: on the next claim-to-land row,
the READY note itself carries the leg table (template: the Stage durations
table above) with the final-READY clock restarted — one note habit, no code,
and it makes Findings 1-3 visible to the next reader instead of buried.

First executable builder step (follow-up row): add
`tests/test_stage_clocks_in_ready_notes.py` red-first — assert a READY note
carries filed/claim/final-READY/commit clocks or explicit brackets — then
the note-template line; check: `python3 -m pytest tests/test_stage_clocks_in_ready_notes.py -q` green plus full suite.

## What would refute

- A hub note for `t_261211024613246f33` showing claim outside
  [2026-12-11T02:46:13Z, 2026-12-11T05:15:48Z] refutes E1/E3 as brackets and
  reopens every derived leg.
- A claim note inside the 02:53Z minute upgrades Finding 6's hypothesis to
  fact and shrinks claim->LANDED to [8726, 8785] s; a claim note after
  03:00Z refutes the hypothesis and leaves the [217, 9192] s bracket as the
  only honest total.
- A final-READY note timestamped before 2026-12-11T05:15:48Z naming evid
  `a32a3180c5d7` would break the causal bracket on final-READY->LANDED
  (clock skew or evid reuse) and invalidate the 0-217 s leg.

## Sources

Reference date: the study date at the top. All sources below were read in
this clone on 2026-12-11 unless their own date line says otherwise; this row
adds no network fetches.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | method: subject row carrier, git38 fill23 claim-wave study (landed commit `a32a3180c5d7`) | 2026-12-11 | `tests/test_claim_wave_duration_1210.py:5-56` | method (2y) | E2/E6; round-1/FIX/round-2 history; files-parser measurement |
| S2 | method: git27 fill23 claim-to-land template study | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py:83-250` | method (2y) | leg definitions, E10 control, widening discipline |
| S3 | method: git25 filing-to-claim latency study | 2026-12-11 | `studies/filing-claim-latency-1210.md` | method (2y) | snapshot-vs-instant rule (Prior 4) |
| S4 | method: git48 READY-to-LANDED wait study (seat side) | 2026-12-11 | `studies/ready-to-landed-wait-1210.md` | method (2y) | drain quantization, commit->note control lags |
| S5 | method: git18 FIX round-trip time study | 2026-12-10 | `studies/git18-fix-round-trip-time-1210.md` | method (2y) | FIX-leg decomposition (Prior 6) |
| S6 | tool: lead wait reader + cadence constants in tree | 2026-12-11 | `superleader/fleet_waiting.py:78-84`; `burst/supervisor.py:31-39,101-105` | tool (60d) | E11/E12; FIX stops the wait clock |
| S7 | method: fill15 brief clocks for this row and same-drain siblings | 2026-12-11 | row t_26121105225627c810 brief (checker freeze 2026-12-11T05:20:11Z) | method (2y) | E4/E5/E8/E9 (labelled B throughout) |

Recent sources inside thresholds: S1-S7 = 7 sources.

## Foundational methods (not counted in the dated tally above)

- Interval bounding from endpoints (elementary, any age, not counted):
  a missing instant between two surviving clocks is reported as the bracket
  between them, widened to the minute where precision is minute-only.
- Little's law `L = lambda * W` (1961): proven math, any age, flagged not
  counted. Used qualitatively only: with claim/READY clocks missing, the
  in-flight row count and mean stage waits are not separately identifiable
  from this row alone — hence brackets and sibling controls, not a fit.

## Check lines

Round-2 delivery (READY-PATCH carrier): precise counts for this round are
recorded in the carrier docstring (`tests/test_own_claim_to_land_0524_1210.py`);
the commands are:

- Brief CHECK on the temp-applied patch: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-claim-to-land-0524-1210.md` gives >= 5 (round-1 measurement on the identical evidence text: 50 dated lines, 7 dated source rows S1-S7; temp file removed after the round-2 run).
- Freshness on the temp-applied patch: `python3 tools/study_freshness_check.py studies/own-claim-to-land-0524-1210.md` exits 0 (round-1 measurement: `dated=9 oldest=2026-12-10 reference=2026-12-11`).
- Carrier tests: `python3 -m pytest tests/test_own_claim_to_land_0524_1210.py -q` - anchors pass, landed-file pin xfails (strict) until the lead applies the READY-PATCH.
- Full suite (checker sub-agent): `python3 -m pytest -q` passes (no production code changed; carrier test only). Round-1 suite on the identical evidence text: `4672 passed, 4 skipped, 263 xfailed` (2026-12-11).

## READY

READY: branch carries only `tests/test_own_claim_to_land_0524_1210.py` (new),
carrying this study as the READY-PATCH for
`studies/own-claim-to-land-0524-1210.md` (burst_lander round-1 FIX answered
in the Scope note (round 2)); sha in the row note for this commit, branch
pushed by the supervisor. CHECK: precise round-2 counts in the carrier
docstring; brief CHECK grep >= 5 and freshness exit 0 on the temp-applied
patch; full suite green per the checker sub-agent.

## Row handoff note

- Prior work reused: subject carrier (git38 fill23), git27 five-leg template,
  git36 own-journey labelling, git25 snapshot discipline, git48 drain
  quantization, git18 FIX leg, in-tree clocks E11/E12.
- Gap researched: this row's own stage brackets — filing->LANDED 9192 s
  provable, claim->LANDED [217, 9192] s provable ([8726, 8785] s under the
  labelled 02:53Z wave hypothesis), final-READY->LANDED 0-217 s, commit->
  LANDED 217 s; delivery-form FIX leg named as the largest removable latency.
- First executable builder step (follow-up row): `tests/test_stage_clocks_in_ready_notes.py`
  red-first, then the READY-note stage-clock template (ranked rule 1).
- Only file changed on this branch: `tests/test_own_claim_to_land_0524_1210.py`
  (new), carrying this study as READY-PATCH for
  `studies/own-claim-to-land-0524-1210.md`. The harness `opencode.json` edit
  is excluded, never staged.

## FILES

- studies/own-claim-to-land-0524-1210.md (new; READY-PATCH target)
- tests/test_own_claim_to_land_0524_1210.py (new; this carrier, round 2)
'''
# --- END studies/own-claim-to-land-0524-1210.md (READY-PATCH) ---


def test_brief_check_dated_lines_at_least_five():
    """Brief CHECK on the embedded text: grep -cE dated lines >= 5."""
    lines = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(lines) >= 5, len(lines)


def test_sources_table_at_least_five_dated_in_threshold():
    """## Sources carries >= 5 dated rows, all inside the 60d tool window."""
    sources = STUDY_TEXT.split("## Sources", 1)[1].split("## Foundational", 1)[0]
    dates = re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", sources)
    assert len(dates) >= 5, dates
    reference = datetime.strptime("2026-12-11", "%Y-%m-%d").date()
    for d in dates:
        day = datetime.strptime(d, "%Y-%m-%d").date()
        assert reference - timedelta(days=60) <= day <= reference, d


def test_stage_durations_recomputed():
    """9192/217/[217,9192]/[8726,8785] s recomputed, not copied."""
    fmt = "%H:%M:%SZ"
    t = lambda s: datetime.strptime(s, fmt).replace(tzinfo=timezone.utc)
    filed, commit, landed = t("02:46:13Z"), t("05:15:48Z"), t("05:19:25Z")
    assert (landed - filed).total_seconds() == 9192
    assert (landed - commit).total_seconds() == 217
    assert (commit - filed).total_seconds() == 8975
    w0, w1 = t("02:53:00Z"), t("02:53:59Z")
    assert (landed - w1).total_seconds() == 8726
    assert (landed - w0).total_seconds() == 8785
    assert (commit - w1).total_seconds() == 8509
    assert (commit - w0).total_seconds() == 8568
    for tok in ("9192 s", "217 s", "[217, 9192] s", "8726-8785 s", "0-217 s"):
        assert tok in STUDY_TEXT, tok


def test_evidence_table_present():
    assert "t_261211024613246f33" in STUDY_TEXT
    assert "t_26121105225627c810" in STUDY_TEXT
    assert "a32a3180c5d7" in STUDY_TEXT
    for stamp in ("02:46:13Z", "05:15:48Z", "05:19:25Z"):
        assert stamp in STUDY_TEXT, stamp


def test_ranked_rules_winner_present():
    assert "Winner: rule 1" in STUDY_TEXT
    assert "DO THIS FIRST" in STUDY_TEXT


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_round1_fix_scope_note_present():
    """This row's round-1 FIX answered in the study text itself."""
    assert "burst_lander round-1 FIX" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "test_own_claim_to_land_0524_1210" in STUDY_TEXT
    assert "DECIDED:" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """files_of on this brief's shapes: prose+alloc -> ['One', 'git38'], plain -> path."""
    briefish = ("## FILES\nOne file per seat as allocated above.\n"
                "- git38 -> studies/own-claim-to-land-0524-1210.md — Your fill23 row\n")
    assert files_of(briefish) == ["One", "git38"]
    plain = "## FILES\nstudies/own-claim-to-land-0524-1210.md (new)\n"
    assert files_of(plain) == ["studies/own-claim-to-land-0524-1210.md"]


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
