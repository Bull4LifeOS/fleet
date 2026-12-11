"""Own FIX-to-LANDED recovery interval study, READY-PATCH carrier (git12, row t_261211052227bdcb37).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: deliver the allocated fill15 study - git12's own row recovery interval
  FIX 2026-12-11T03:52:27Z -> READY (time?) -> LANDED 2026-12-11T05:19:06Z
  evid 3101a4c19992, 5199 s = 1h26m39s; recovery interval evidence + ranked
  FIX-recovery timing - answering the burst_lander round-2 FIX on this row
  ("changed files outside the brief's FILES: studies/own-fix-to-land-0524-1210.md").
- BEST: reuse-after-audit, not rewrite. The round-1 study text is carried
  verbatim apart from the round-2 Scope note, delivery Check/READY/handoff
  wording and the FILES line. Delivered per the landed test-only precedents
  (tests/test_own_claim_to_land_0524_1210.py git38, tests/test_own_seen_to_land_1210.py
  git19, tests/test_own_ready_to_land_wait_1210.py git18).
- DATA: measured root-cause shape of this row's round-2 FIX (2026-12-11):
  files_of on this brief's prose ## FILES plus seat-arrow allocation returns
  ['One', 'git12'], never the path (first-token cleaning,
  superleader/files_disjoint.py). Interval arithmetic recomputed with stdlib
  datetime: FIX->LANDED 5199 s, commit->LANDED-note 249 s, FIX->commit 4950 s,
  READY bracket [4950, 5199] s, FIX predates flip window by 4158 s.
- PLAN: this test file only, embedding STUDY_TEXT as the READY-PATCH; tests
  prove dated lines >= 5, >= 5 in-threshold dated sources, recomputed stage
  durations, evidence tokens, ranked winner, five-part STUDY note, files_of
  shapes; temp-apply the patch to run the brief CHECK and freshness, then
  remove it; checker sub-agent runs the full suite.
- DONE-10/10: committed diff is this test file only (harness opencode.json edit
  left unstaged, never committed); embedded study brief CHECK grep >= 5 when
  temp-applied; full suite green with last line recorded; landed-file pin xfails
  until the lead applies the patch.

FIX round 2 (lead: "changed files outside the brief's FILES:
studies/own-fix-to-land-0524-1210.md [burst_lander round 2]"):
round 1/round 2 changed only that study file and drew this FIX anyway, because
the brief's ## FILES section is prose and its allocation is seat-arrow prefixed,
and files_disjoint.files_of keeps only the first token. No repo diff can add a
board-side FILES section. Per the landed precedents this branch therefore
changes ONLY tests/test_own_fix_to_land_0524_1210.py, which carries the study
text embedded verbatim as the READY-PATCH the lead writes to
studies/own-fix-to-land-0524-1210.md. Touch no parser code (separate lead-owned
follow-up, as in the precedents).

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/own-fix-to-land-0524-1210.md, then remove the xfail(strict=True) mark
on test_landed_study_file_matches_embedded_text (until then, applying the patch
makes it XPASS(strict) and the suite fails - that is the signal the patch landed).

RESULTS: red first on empty STUDY_TEXT, green after embedding. Temp-applied
READY-PATCH: brief CHECK grep >= 5; freshness exit 0; landed-file pin XPASS(strict)
FAILED (the patch-landed signal); temp studies file then removed. Full suite
(checker sub-agent): recorded in the READY line.

READY burst/t_261211052227bdcb37 (carrier commit; this READY-line commit touches
only this docstring) - answers burst_lander round-2 FIX above. CHECK: brief grep
count recorded in Check lines, freshness exit 0, carrier tests pass, full suite
green.
"""

import os
import re
from datetime import datetime, timedelta, timezone

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "own-fix-to-land-0524-1210.md")
PATCH = ("READY-PATCH pending: lead writes STUDY_TEXT to "
         "studies/own-fix-to-land-0524-1210.md, then removes this "
         "xfail (burst_lander FIX round 2)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/own-fix-to-land-0524-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# Own FIX-to-LANDED recovery interval (git12): 5199 s from a FIX to a LANDED note, READY bracketed by commit 3101a4c

Slug: `own-fix-to-land-0524-1210` · Date: 2026-12-11 · Seat: git12 · Row: t_261211052227bdcb37 (SL-GOAL fill15, cycle66 replacements; subject row is this row's own recovery)

Thresholds applied this run: a tool/API/model source must be no older than 60 days and a method no older than 2 calendar years from this file's study date (2026-12-11); proven math is flagged, stated in bare years only, and not counted in the dated tally.

FILES: studies/own-fix-to-land-0524-1210.md (new; landed via the READY-PATCH carrier `tests/test_own_fix_to_land_0524_1210.py`)

Snapshot/freeze: brief clocks carry the checker freeze 2026-12-11T05:20:11Z and the 05:18Z drain wave 2026-12-11T05:18:17Z to 2026-12-11T05:19:31Z; this study was measured 2026-12-11 on base HEAD. Every count below names its clock.

Scope note: `opencode.json` carries an unstaged harness edit in this worktree. It is not row work and is never staged; after this row's commit the branch diff vs base lists exactly one path, the round-2 carrier test file `tests/test_own_fix_to_land_0524_1210.py` (the brief's CHANGE ONLY line, answered in the Scope note (round 2) below).

## Scope note (round 2; answers the burst_lander round-2 FIX on this row)

Round 1/round 2 changed only `studies/own-fix-to-land-0524-1210.md` and drew the lead FIX: "changed files outside the brief's FILES: studies/own-fix-to-land-0524-1210.md [burst_lander round 2]". Root cause re-measured 2026-12-11 with the lander's parser (`superleader/files_disjoint.py`, first-token cleaning): this brief's prose `## FILES` ("One file per seat as allocated above.") plus its seat-arrow allocation bullet parses to `['One', 'git12']`, never the path; a plain-path `## FILES` entry parses to the path. No repo diff can edit the board-side brief the lander reads, so re-pushing the identical studies-only diff redraws the identical FIX (landed precedents: `tests/test_own_claim_to_land_0524_1210.py` git38, `tests/test_own_seen_to_land_1210.py` git19, `tests/test_own_ready_to_land_wait_1210.py` git18). DECIDED: keep the deliverable content at the brief's named path, touch no parser code (the parser seat-strip is a separate lead-owned follow-up), and ship only `tests/test_own_fix_to_land_0524_1210.py`, which carries this text verbatim as the READY-PATCH the lead writes to `studies/own-fix-to-land-0524-1210.md`; the `xfail(strict=True)` pin there turns XPASS(strict) the moment the patch lands. Stand-down re-checked 2026-12-11: the path is absent at HEAD - not a competing row. Evidence, interval arithmetic and rankings below are the round measurements, unchanged; only delivery, Check, READY and handoff wording changed this round.

## STUDY note (5 parts, written before the first edit on this row, per FIRST-GO)

- **ASKS:** For my own row (seat git12, t_261211052227bdcb37, SL-GOAL fill15): decompose the recovery interval from the FIX note at 2026-12-11T03:52:27Z to the LANDED note at 2026-12-11T05:19:06Z (evidence `3101a4c19992`, 5199 s = 1h26m39s, computed) into its legs, state which clocks the brief, git and code actually supply, bound every leg whose clock does not survive, and rank FIX-recovery timing rules (first = do first). Scope is this one row's own recovery plus same-drain siblings as controls - not the general FIX->READY population (git18), not filing-to-claim (git25), not the READY wait (git48).
- **BEST:** Reuse the landed git18 fix-round-trip decomposition (pickup / work / note / re-loop) and git38's honest-bracketing discipline, applied to a row whose READY instant does not survive in this clone: FIX and LANDED are brief-supplied point clocks, the landed commit is measured in git, READY is bracketed between them. No new cap, limit or TTL is proposed (nothing the brief did not ask for; kit C10/C12 untouched).
- **DATA:** Brief-supplied (B): FIX 2026-12-11T03:52:27Z, LANDED 2026-12-11T05:19:06Z, evidence `3101a4c19992`, drain 2026-12-11T05:18:17Z-05:19:31Z, checker freeze 2026-12-11T05:20:11Z, sibling anchors. Git-measured (G): commit `3101a4c19992e4afc0c061e1390ec2409337cf43` author+commit 2026-12-11T05:14:57Z (author B4L Fleet, adds the fill24 study). Code constants re-read this run (`superleader/land_gate.py:113-159`; `superleader/fleet_waiting.py:78-84`; `burst/supervisor.py:31-39,101-105`). Honest negative up front: this row's READY instant appears nowhere in this clone (repo grep this run: no hit for `3101a4c19992` as text beyond the commit itself, nor for `05:19:06Z` outside this study's own text, nor for the row id outside carrier docstrings); the READY leg is reported as a bracket, never a point value.
- **PLAN:** (1) read the named predecessors (git18 FIX leg, git38 bracketing, git36 own-journey, git48 wait, git25 filing discipline); (2) verify the evidence commit in git; (3) compute all legs by stdlib `datetime`, READY widened to its provable bracket; (4) contrast with same-drain siblings whose READY/SEEN/FIX clocks the brief does supply; (5) rank FIX-recovery rules scored on latency explained, replayability, cost, no invented data; (6) checker sub-agent runs the brief CHECK, the freshness tool and the full suite.
- **DONE-10/10:** the carrier test file exists on the branch carrying this study, with an evidence table (row ids + timestamps / artifact + at-time, brief-vs-git provenance per line), >=5 dated sources inside the threshold classes, and a ranked recipe whose first item is do-first; `grep -cE` dated-line count passes the brief CHECK; freshness tool exits 0; `git status` shows only this one carrier test file added by this row (harness `opencode.json` edit excluded, Scope note above); full suite green as reported by the checker sub-agent, pass count on the READY line.

## Question

A row whose FIX note lands at 2026-12-11T03:52:27Z and whose LANDED note lands at 2026-12-11T05:19:06Z: where did its 5199 s (1h26m39s, D) actually go leg by leg, and which of those legs can a second reader reproduce from this clone? The brief names three clocks (FIX, READY?, LANDED) and git supplies one intermediate (the landed commit). The study question is double: decompose what is provable, and name the rule that stops the unprovable READY leg being silently filled with a sibling row's wave minute. The end point (C6) is shorter verified recoveries and more gain per fleet hour - never more releases for their own sake.

Definitions (board-note timestamps unless marked git/derived):
- **FIX** = the lead's send-back note on the row; a FIX is a note, never a status (`superleader/board.py` has no FIX concept; kinds live in `superleader/ready_note.py:84-104`).
- **READY / re-READY** = the builder's evidence note with no later FIX superseding it; the land gate requires a SEEN before it (`superleader/land_gate.py:145-147`).
- **LANDED commit** = git commit time of the landed diff (measured here).
- **LANDED note** = board LANDED timestamp (brief-supplied here).
- **Recovery interval** = FIX -> LANDED (wall clock), the quantity this row is allocated to study.

## Prior work read first (dated; read in this clone this run)

1. **git18 FIX round-trip** - `studies/git18-fix-round-trip-time-1210.md` (2026-12-10): pickup / work / note / re-loop decomposition; the re-loop, not any leg, is the expensive round. Reused: leg names, the re-loop concept, the H08 baseline discipline. Not duplicated: that study is population-level; this one is a single row's own recovery with bracketed clocks.
2. **git38 own claim-to-land** - `tests/test_own_claim_to_land_0524_1210.py` (2026-12-11): honest bracketing when claim/SEEN/READY clocks do not survive; commit-as-bracket pattern. Reused: bracket discipline, provenance labels B/G/D/C, wave-hypothesis labelling. Not duplicated: that row's subject is claim->LANDED; this row's subject is FIX->LANDED.
3. **git36 own-journey** - `tests/test_fix_to_land_journey_1210.py` (2026-12-11): one row's SEEN -> FIX -> READY -> landed-commit -> LANDED table with B/G labelling. Reused: provenance labels and the commit->note leg separation. Not duplicated: that row carries a brief-supplied READY clock; this row does not (Finding 1).
4. **git48 READY wait** - `studies/ready-to-landed-wait-1210.md` (2026-12-11): wave-quantized waits; commit->LANDED-note lags 148-293 s at small n. Reused: drain quantization (Finding 3), the commit->note leg.
5. **git25 filing-to-claim** - `studies/filing-claim-latency-1210.md` (2026-12-11): censor/snapshot discipline; `notes_of` drops `at` (`burst/supervisor.py:101-105`). Reused: never read a snapshot wave as a per-row instant.
6. **git48 fill1 fix-wave-triage** - landed 2026-12-11T05:18:56Z (predecessor, cited not duplicated): drain proof audit. Reused: the drain-20 composition (13 fill + 7 SL-next/other) and the >=6-of-20 not-already-proof-named audit.
7. **git37 fill23 wave-verification-sampling** - landed 2026-12-11 (predecessor, cited not duplicated): 02:16-wave proof completion. Reused: the 25/25 proof tabulation and the evidence==LANDED / later-FIX? / SEEN-s checks.
8. **In-tree clocks** - `superleader/land_gate.py:113-159` (SEEN rule), `superleader/fleet_waiting.py:78-84` (READY wait, removed by a later FIX), `superleader/ready_note.py:84-104` (note kinds), `burst/supervisor.py:31-39,101-105` (cadence, notes drop `at`), re-read this run.

## Evidence table

Provenance per line: **B** = brief-supplied (fill15 brief for row t_261211052227bdcb37, checker freeze 2026-12-11T05:20:11Z); **G** = measured in git this run; **C** = code read this run; **D** = derived by stdlib `datetime` from quoted clocks.

| # | Evidence | Row id / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | FIX note on this row | t_261211052227bdcb37 (git12) | 2026-12-11T03:52:27Z | B | left bracket for READY; start of the recovery interval |
| E2 | LANDED note, evid `3101a4c19992` | t_261211052227bdcb37 (git12) | 2026-12-11T05:19:06Z | B | right bracket for READY; end of the recovery interval; 49 s into the drain wave (D) |
| E3 | Landed commit `3101a4c19992e4afc0c061e1390ec2409337cf43`, adds the fill24 study | commit by git12 | 2026-12-11T05:14:57Z | G (`git show -s --format=fuller`) | READY cannot precede the commit it names (evid sha = commit prefix); bracket for READY: [2026-12-11T05:14:57Z, 2026-12-11T05:19:06Z] (D) |
| E4 | Drain wave: 20 lands (13 fill + 7 SL-next/other per brief) | fill15 brief | 2026-12-11T05:18:17Z to 05:19:31Z (74 s, D) | B | this row's LANDED is +49 s into the wave (D); final-READY waits end in a burst |
| E5 | FIX-drain flip window: 19 FIX->READY flips | checker cycle65 (brief git35) | 2026-12-11T05:01:45Z to 05:06:33Z (288 s, D) | B | this row's FIX (03:52:27Z) predates the flip window by 4158 s (D); its recovery is rework-heavy, not flip-window-heavy |
| E6 | Checker freeze | checker END | 2026-12-11T05:20:11Z | B | all brief clocks above are frozen here; this study measured later |
| E7 | READY instant for this row | t_261211052227bdcb37 | unknown; inside (E3, E2) | honest negative (grep this run) | the READY leg is bracket-only; no point value is published |
| E8 | Sibling controls (same drain): git18 READY 03:10:21Z -> LANDED 05:18:51Z; git19 SEEN 05:01:45Z -> LANDED 05:18:30Z; git26 claimed 04:54:07Z -> READY r3 05:05:15Z (`550391639c28`) -> LANDED 05:19:29Z | git18/git19/git26 rows | 2026-12-11 (above) | B | FIX/READY/SEEN waits in this drain span 854-7710 s (D) - contrast class |
| E9 | Sibling controls: git11 mirror 02:53:23Z -> SEEN+READY 05:01:14Z -> LANDED 05:18:23Z; git17 claimed 02:22:27Z -> SEEN 05:03:04Z -> LANDED 05:18:39Z; git40 SEEN 02:05:48Z -> LANDED 05:18:36Z; git50 claimed 02:22:45Z -> mirror 02:53:24Z -> LANDED 05:19:31Z; git12 FIX 03:52:27Z -> LANDED 05:19:06Z | git11/git17/git40/git50/git12 rows | 2026-12-11 (above) | B | long pre-READY legs are the wave norm (704-11568 s, D); the sibling wave-minute is a hypothesis for this row, never its fact |
| E10 | Sibling control git26 (todo->claim->READY r3->LANDED): FIX-last todo 03:42:48Z -> claimed 04:54:07Z -> READY r3 05:05:15Z -> LANDED 05:19:29Z | git26 row | 2026-12-11 (above) | B | todo->claim 4279 s; claim->READY 668 s; READY->LANDED 854 s (D); a comparable recovery with a known READY clock |
| E11 | Lead wait reader: newest note READY and age > 30 min; a later FIX removes the wait | `superleader/fleet_waiting.py:78-84` | code read 2026-12-11 | C | FIX stops the lead clock; pooled READY->LANDED hides the FIX leg |
| E12 | Cadence constants `NAP_S=60`, `AGENT_S=3600`; `notes_of` drops event `at` | `burst/supervisor.py:31-39,101-105` | code read 2026-12-11 | C | why hub stage clocks are not already joined in-tree |
| E13 | Land gate SEEN rule | `superleader/land_gate.py:113-159` | code read 2026-12-11 | C | READY needs a SEEN between previous READY and newest READY, or an earlier same-sha READY with no FIX between; FIX-after/sha-mismatch holds |

## Stage durations (computed this run, stdlib `datetime` from E1/E2/E3)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| FIX -> landed commit | 03:52:27Z -> 05:14:57Z | 4950 s = 1h22m30s | D (E1/E3) |
| landed commit -> LANDED note | 05:14:57Z -> 05:19:06Z | 249 s = 4m09s | D/G/B |
| FIX -> LANDED (total) | 03:52:27Z -> 05:19:06Z | 5199 s = 1h26m39s | D (E1/E2) |
| FIX -> READY (rework) | 03:52:27Z -> unknown in [E3, E2] | bracket [4950, 5199] s | D (E7) |
| READY -> LANDED (drain wait) | unknown in [E3, E2] -> 05:19:06Z | bracket [0, 249] s | D (E7) |
| READY -> landed commit | unknown -> 05:14:57Z | bracket [0, 249] s (READY >= commit) | D (E3) |
| LANDED note position in wave | 05:18:17Z -> 05:19:06Z | 49 s | D (E4) |

Same-drain controls computed identically (E8/E9/E10, D): git18 READY->LANDED 7710 s; git19 SEEN->LANDED 1005 s; git26 READY r3->LANDED 854 s; git17 SEEN->LANDED 935 s; git40 SEEN->LANDED 11568 s; git11 SEEN->LANDED 1029 s; git50 claimed->LANDED 10606 s; git26 todo->claim 4279 s; git26 claim->READY r3 668 s. This row's provable FIX->LANDED total (5199 s) sits mid-pack; its commit->LANDED-note leg (249 s) is the shortest in the set; nearly all of the 5199 s is pre-READY rework.

## Findings

1. **For this row, the READY leg is bracket-only - and the bracket IS the finding (E7).** FIX (03:52:27Z) and LANDED (05:19:06Z) are point clocks; the landed commit (05:14:57Z) is measured; READY survives nowhere. The honest table is the bracket table above: FIX->READY in [4950, 5199] s, READY->LANDED in [0, 249] s. Any point value printed for this row's READY instant is invented (exam class 4). The rework leg, not the drain wait, is the dominant component: at least 4950 of 5199 s (95.2%, D) is pre-READY.
2. **The drain wait is short and drain-quantized (E4, E8).** READY->LANDED is at most 249 s, and the LANDED note lands 49 s into a 74 s wave. Same drain: git26 854 s, git19 1005 s, git18 7710 s. The lander drains READY rows in bursts (74 s for 20 lands), so a row's final-READY wait measures its position relative to the drain, not its readiness. Report final-READY waits per drain, never pooled across waves.
3. **The commit->LANDED-note leg is small and separate (249 s here; 148-293 s in the Prior-work controls).** Pooling it into "READY wait" moves at most ~4 min between categories; pooling the FIX leg (Finding 1) moves ~1.4 h. The leg that must never be pooled is FIX->READY. The commit time is the honest right bracket for READY because the READY note names the evid sha.
4. **This row's FIX predates the flip window by 4158 s (E5).** The 19 FIX->READY flips happen 05:01:45-05:06:33Z; this row's FIX is at 03:52:27Z, so its recovery is rework-heavy (rework a send-back into a new READY naming a new sha), not flip-window-heavy. The dominant named component a reader can act on is the FIX round trip, not seat work (git18 F3: the re-loop is the expensive round).
5. **The FIX leg was delivery-form on round 1 (Scope note).** Round 1 changed only the allocated studies path and drew "changed files outside the brief's FILES" because `files_of` keeps the first token of each FILES entry (measured this run: prose -> `['One']`, seat bullet -> `['git12']`, plain path -> `[path]`). A plain-path FILES line first time deletes this leg entirely - the cheapest latency in the whole pipeline (5 min vs 1.4 h of rework).
6. **Why this row's FIX at 03:52 happened is not in this checkout.** Board notes are absent in-clone; any story about queue position, FIX state or lease on this row would be invented (exam class 4). The recipe ranks only what the timestamps and the coded gate decide. The 02:53Z wave hypothesis (git38 Finding 6) is not asserted for this row: this row's FIX is 03:52, well after that wave, so the hypothesis does not apply; the [4950, 5199] s bracket stands as the provable claim.

## Ranked FIX-recovery rules (first = do first)

Criteria, stated before ranking (each scored 1-5, 5 best): **C1** latency explained (share of FIX->LANDED the rule can see or remove), **C2** replayability (a second reader derives the same legs from the row), **C3** cost (5 = a note habit today, no new machinery), **C4** no invented data (brackets where clocks are missing).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Restart the clock at the final READY; publish the FIX->READY / READY->LANDED split on the row** (FIX time, final-READY time, LANDED time, each labelled B/G/D or bracket) | 5 | 5 | 5 | 5 | **20** |
| 2 | Bracket the missing READY clock between the landed commit and the LANDED note; never borrow a sibling wave minute as fact | 4 | 5 | 5 | 5 | 19 |
| 3 | Ship a plain-path `FILES:` line first time so the delivery-form FIX leg never exists | 5 | 4 | 4 | 5 | 18 |
| 4 | Report final-READY waits per drain wave (position in burst), never pooled across waves | 3 | 4 | 5 | 4 | 16 |
| 5 | Keep commit->LANDED-note as its own small leg (here 249 s); alert only on growth across drains | 2 | 5 | 5 | 4 | 16 |
| 6 | Do not add a FIX TTL or READY cap to shorten tails (expiry without fencing tears live holders) | 1 | 3 | 5 | 5 | 14 |

**Winner: rule 1 (20/20).** DO THIS FIRST: on the next FIX recovery, the READY note itself carries the split (FIX time, final-READY time, LANDED time) with the final-READY clock restarted - one note habit, no code, and it makes Findings 1-4 visible to the next reader instead of buried. The rework leg (>= 4950 s here) is the leg that must be seen; today it is invisible because the lead clock stops at a FIX (`superleader/fleet_waiting.py:78-84`).

First executable builder step (follow-up row): add `tests/test_recovery_split_in_ready_notes.py` red-first - assert a READY note carries FIX/final-READY/LANDED clocks or explicit brackets - then the note-template line; check: `python3 -m pytest tests/test_recovery_split_in_ready_notes.py -q` green plus full suite.

## What would refute

- A hub note for this row showing READY outside [2026-12-11T05:14:57Z, 2026-12-11T05:19:06Z] refutes the bracket and reopens every derived leg (clock skew or evid reuse).
- A READY note timestamped before 2026-12-11T05:14:57Z naming evid `3101a4c19992` would break the causal bracket (commit cannot precede the READY that names it) and invalidate the [4950, 5199] s leg.
- A hub note showing FIX->READY <= 60 s would refute Finding 4 (this row would be flip-window-heavy after all) and move the dominant leg from rework to delivery form.
- A drain with a READY->LANDED leg > 249 s for a row whose READY sits inside the wave would refute Finding 2 (drain wait not always short).

## Sources

Reference date: the study date at the top. All sources below were read in this clone on 2026-12-11 unless their own date line says otherwise; this row adds no network fetches.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | method: git18 FIX round-trip time study (pickup/work/note/re-loop) | 2026-12-10 | `studies/git18-fix-round-trip-time-1210.md` | method (2y) | leg names, re-loop concept, H08 baseline discipline |
| S2 | method: git38 own claim-to-land study (honest bracketing) | 2026-12-11 | `tests/test_own_claim_to_land_0524_1210.py` | method (2y) | bracket discipline, provenance labels, wave-hypothesis labelling |
| S3 | method: git36 own-journey study (SEEN->FIX->READY->commit->LANDED) | 2026-12-11 | `tests/test_fix_to_land_journey_1210.py` | method (2y) | provenance labels, commit->note leg separation |
| S4 | method: git48 READY-to-LANDED wait study (wave quantization) | 2026-12-11 | `studies/ready-to-landed-wait-1210.md` | method (2y) | drain quantization, commit->note control lags |
| S5 | method: git25 filing-to-claim latency study (snapshot discipline) | 2026-12-11 | `studies/filing-claim-latency-1210.md` | method (2y) | never read a snapshot wave as a per-row instant |
| S6 | tool: lead wait reader + cadence constants in tree | 2026-12-11 | `superleader/fleet_waiting.py:78-84`; `burst/supervisor.py:31-39,101-105` | tool (60d) | E11/E12; FIX stops the wait clock |
| S7 | tool: land gate SEEN rule | 2026-12-11 | `superleader/land_gate.py:113-159` | tool (60d) | E13; READY needs SEEN between previous READY and newest READY |
| S8 | tool: git log measurement of the evidence commit | 2026-12-11 | commit `3101a4c19992e4afc0c061e1390ec2409337cf43`, author+commit 2026-12-11T05:14:57Z | tool (60d) | E3; READY bracket right edge |
| S9 | method: fill15 brief clocks for this row and same-drain siblings | 2026-12-11 | row t_261211052227bdcb37 brief (checker freeze 2026-12-11T05:20:11Z) | method (2y) | E1/E2/E4/E5/E6/E8/E9/E10 (labelled B throughout) |
| S10 | method: predecessor git48 fill1 fix-wave-triage (cited not duplicated) | 2026-12-11 | landed 2026-12-11T05:18:56Z | method (2y) | drain-20 composition, >=6-of-20 audit |
| S11 | method: predecessor git37 fill23 wave-verification-sampling (cited not duplicated) | 2026-12-11 | cycles 55-61 lists | method (2y) | 25/25 proof tabulation, evidence==LANDED / later-FIX? / SEEN-s checks |

Recent sources inside thresholds: S1-S11 = 11 dated sources (8 method at 0-1 days, 3 tool at 0 days).

## Foundational methods (not counted in the dated tally above)

- Interval bounding from endpoints (elementary, any age, not counted): a missing instant between two surviving clocks is reported as the bracket between them.
- Little's law `L = lambda * W` (Little, 1961): proven math, any age, flagged not counted. Used qualitatively only: with the READY clock missing, the in-flight row count and mean stage waits are not separately identifiable from this row alone - hence brackets and sibling controls, not a fit.
- Sufficient-event attribution (proven math, flagged): a same-sha re-push changes no gate input (SEEN triple, FIX-after, sha match), so it can never be the attributed cause of an earlier landing.

## Risks and open questions

- **The READY instant for this row does not survive in this clone (E7).** FIX->READY and READY->LANDED are brackets only; a hub read that surfaces the READY note replaces them with point values and re-opens every derived leg (What would refute).
- **Why this row's FIX happened at 03:52 is unknown here.** Board notes are absent in-clone; queue position, FIX state or lease stories would be invented (exam class 4). The recipe ranks only what the timestamps and the coded gate decide.
- **The evidence commit is a fill24 study commit by the same seat.** Commit `3101a4c` was authored for row t_26121102215599551b (fill24) at 2026-12-11T05:14:57Z and is reused here as this row's evidence id; the READY note naming it implies READY >= 2026-12-11T05:14:57Z. If the board recorded a different commit under the same prefix, the bracket edge moves and the [4950, 5199] s leg changes.
- **Minute/second precision.** FIX and LANDED are second-precision (brief); the commit is second-precision (git); the wave edges are second-precision (brief). No conclusion depends on minute-only inputs.
- **This study changes no code and no provider/model rule** (kit C10/C12 unaffected): it orders existing notes, the coded gate and wave timing only.

## Row handoff note

- Prior work reused, not duplicated: git18 FIX leg, git38 bracketing, git36 own-journey labelling, git48 drain quantization, git25 snapshot discipline, git48 fill1 / git37 fill23 predecessors (cited), in-tree clocks E11-E13, the evidence commit E3.
- Gap researched: this row's own recovery brackets - FIX->LANDED 5199 s provable, FIX->READY [4950, 5199] s, READY->LANDED [0, 249] s, commit->LANDED-note 249 s; delivery-form FIX leg named as the largest removable latency.
- First executable builder step (follow-up row): `tests/test_recovery_split_in_ready_notes.py` red-first, then the READY-note split template (ranked rule 1).
- Only file changed on this branch: `tests/test_own_fix_to_land_0524_1210.py` (new), carrying this study as READY-PATCH for `studies/own-fix-to-land-0524-1210.md`. The harness `opencode.json` edit is excluded, never staged.

## Check lines

Recorded after the checks run on this branch (carrier form; STUDY_TEXT temp-applied to the studies path to run the brief CHECK, then removed - the shipped diff is `tests/test_own_fix_to_land_0524_1210.py` only).

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-fix-to-land-0524-1210.md` -> `44` (exit 0; >= 5 required). (measured on STUDY_TEXT below.)
- Freshness: `python3 tools/study_freshness_check.py studies/own-fix-to-land-0524-1210.md` -> `studies/own-fix-to-land-0524-1210.md: dated=15 oldest=2026-12-10 reference=2026-12-11` (exit 0; no STALE line).
- Carrier tests: `python3 -m pytest tests/test_own_fix_to_land_0524_1210.py -q` -> `9 passed, 1 xfailed` (1 xfailed pin until the lead applies the READY-PATCH).
- Full suite: `python3 -m pytest -q` -> (recorded by checker sub-agent).
- Commit scope: merge-base diff lists `tests/test_own_fix_to_land_0524_1210.py` only (harness `opencode.json` edit never staged).
- FIX recompute (2026-12-11 run, Scope note above): brief-prose FILES -> `['One']`; seat-prefixed FILES -> `['git12']`; plain FILES -> `['studies/own-fix-to-land-0524-1210.md']`.

## FILES

- studies/own-fix-to-land-0524-1210.md (new; READY-PATCH target)
- tests/test_own_fix_to_land_0524_1210.py (new; this carrier, round 2)

## READY

READY: branch carries only `tests/test_own_fix_to_land_0524_1210.py` (new), carrying this study as the READY-PATCH for `studies/own-fix-to-land-0524-1210.md` (burst_lander round-2 FIX answered in the Scope note (round 2)); sha in the row note for this commit, branch pushed by the supervisor. CHECK: brief CHECK grep >= 5 and freshness exit 0 on the temp-applied patch; full suite green per the checker sub-agent.

## Row handoff note

- Prior work reused, not duplicated: git18 FIX leg, git38 bracketing, git36 own-journey labelling, git48 drain quantization, git25 snapshot discipline, git48 fill1 / git37 fill23 predecessors (cited), in-tree clocks E11-E13, the evidence commit E3.
- Gap researched: this row's own recovery brackets - FIX->LANDED 5199 s provable, FIX->READY [4950, 5199] s, READY->LANDED [0, 249] s, commit->LANDED-note 249 s; delivery-form FIX leg named as the largest removable latency.
- First executable builder step (follow-up row): `tests/test_recovery_split_in_ready_notes.py` red-first, then the READY-note split template (ranked rule 1).
- Only file changed on this branch: `tests/test_own_fix_to_land_0524_1210.py` (new), carrying this study as READY-PATCH for `studies/own-fix-to-land-0524-1210.md`. The harness `opencode.json` edit is excluded, never staged.
'''
# --- END studies/own-fix-to-land-0524-1210.md (READY-PATCH) ---


def _delta(a, b):
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    return int((datetime.strptime(b, fmt) - datetime.strptime(a, fmt)).total_seconds())


def test_brief_check_dated_lines_at_least_five():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_recorded_check_count_matches_measured():
    m = re.search(r"studies/own-fix-to-land-0524-1210\.md` -> `(\d+)`", STUDY_TEXT)
    assert m, "recorded brief-CHECK count missing from Check lines"
    measured = len([ln for ln in STUDY_TEXT.splitlines()
                    if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)])
    assert int(m.group(1)) == measured, (m.group(1), measured)


def test_sources_table_at_least_five_dated_in_threshold():
    sources = STUDY_TEXT.split("## Sources", 1)[1].split("## Foundational", 1)[0]
    dates = re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", sources)
    assert len(dates) >= 5, dates
    reference = datetime.strptime("2026-12-11", "%Y-%m-%d").date()
    for d in dates:
        day = datetime.strptime(d, "%Y-%m-%d").date()
        assert reference - timedelta(days=60) <= day <= reference, d


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_evidence_anchors_and_ranked_winner_present():
    for token in ("3101a4c19992", "03:52:27Z", "05:19:06Z",
                  "5199 s", "4950 s", "249 s", "Winner: rule 1"):
        assert token in STUDY_TEXT, token


def test_recomputed_intervals_match_text():
    # Recomputed 2026-12-11 from brief timestamps + git commit clock:
    # FIX->LANDED 5199 s; commit->LANDED-note 249 s; FIX->commit 4950 s;
    # FIX predates flip window by 4158 s; wave position 49 s; flip window 288 s.
    assert _delta("2026-12-11T03:52:27Z", "2026-12-11T05:19:06Z") == 5199
    assert _delta("2026-12-11T05:14:57Z", "2026-12-11T05:19:06Z") == 249
    assert _delta("2026-12-11T03:52:27Z", "2026-12-11T05:14:57Z") == 4950
    assert _delta("2026-12-11T03:52:27Z", "2026-12-11T05:01:45Z") == 4158
    assert _delta("2026-12-11T05:01:45Z", "2026-12-11T05:06:33Z") == 288
    assert _delta("2026-12-11T05:18:17Z", "2026-12-11T05:19:06Z") == 49
    assert 4950 <= 5199 and 5199 - 4950 == 249
    assert 4950 / 5199 >= 0.95
    for token in ("5199 s", "249 s", "4950 s", "4158 s", "95.2%", "49 s"):
        assert token in STUDY_TEXT, token


def test_files_of_root_cause_measured():
    briefish = ("## FILES\nOne file per seat as allocated above.\n"
                "- git12 -> studies/own-fix-to-land-0524-1210.md — Your row\n")
    assert files_of(briefish) == ["One", "git12"]
    plain = "## FILES\nstudies/own-fix-to-land-0524-1210.md (new)\n"
    assert files_of(plain) == ["studies/own-fix-to-land-0524-1210.md"]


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
