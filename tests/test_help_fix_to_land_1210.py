"""Tests for the HELP->FIX->LANDED chain study (row t_261211043051655b2f, git47).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: answer the allocated question - git47 fill23 row
  t_2612110246242e5272 as a per-stage HELP?->FIX->READY->LANDED chain with
  per-stage evidence and ranked stage-transition rules - while answering
  the burst_lander round-1 FIX on this row ("changed files outside the
  brief's FILES: studies/help-to-fix-to-land-1210.md").
- BEST: reuse-after-audit, not rewrite. The round-1 study text at commit
  71318ca (261 lines, parent a7b087c) is carried apart from the Scope-note
  patch (round-2 READY-PATCH rationale), the snapshot/git19/E4/E6/Source
  re-measurements at b45d214, and the Check numbers re-measured on this
  base. Delivered per the landed test-only precedent
  (tests/test_push_retry_after_pulse_1210.py at 870f7ae,
  tests/test_wave_verification_sampling_1210.py at 54ea73c).
- DATA: measured root cause of the round-1 FIX (2026-12-11, HEAD b45d214):
  files_of on prose FILES -> ['One'], allocation alone -> [], prose+alloc
  -> ['One', 'git47'], plain path -> the path (superleader/files_disjoint.py
  :103-107, :405). Hand-recomputed anchors (stdlib datetime, 2026-12-11):
  git->hub LANDED offsets 300/293/275/245/245 s; FIX-wave bounds 3551 s /
  2220 s; precedent legs 645/613 s (git36) and 3021/397 s (git24).
- PLAN: this test file only, embedding STUDY_TEXT as the READY-PATCH;
  anchor tests prove the embedded study meets the brief (dated lines >=5,
  >=5 dated source rows, evidence table with row ids + timestamps, ranked
  recipe winner A, five-part STUDY note, measured files_of root cause,
  recomputed intervals, no leak literal); one xfail(strict=True) test pins
  the landed file; temp-apply the patch to run brief CHECK + freshness,
  confirm the pin goes XPASS(strict) red, then remove it.
- DONE-10/10: diff vs origin/main is this test file only (opencode.json
  harness edit reverted, GATES.md removed, neither committed); embedded
  study brief CHECK grep >=5 when temp-applied; recipe 5 scored options
  with winner A (23/25); first step names the stamped ledger; full suite
  green; the landed-file pin xfails until the lead applies the READY-PATCH.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/help-to-fix-to-land-1210.md [burst_lander round 1]"):
round 1 changed only that study file (commit 71318ca, parent a7b087c) and
drew this FIX anyway, because the brief's FILES entry is prose ("One file
per seat as allocated above.") and the allocation lines are seat-prefixed
("- git47 -> studies/..."), and files_disjoint.files_of keeps only the
first token - measured 2026-12-11 it claims ['One'] on the prose and []
on the allocation, never the path. No repo diff can add a board-side FILES
section. Per the landed precedent this branch therefore changes ONLY
tests/test_help_fix_to_land_1210.py, which carries this text embedded
verbatim as the READY-PATCH the lead writes to the path above. The harness
opencode.json edit is reverted, not committed.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/help-to-fix-to-land-1210.md, then remove the xfail(strict=True)
mark on test_landed_study_file_matches_embedded_text (until then, applying
the patch makes it XPASS(strict) and the suite fails - that is the signal
the patch landed).

suite on this base: recorded in the embedded study's CHECK section and
re-run by the checker before the READY note.
"""

import os
import re
from datetime import datetime, timezone

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "help-to-fix-to-land-1210.md")
PATCH = ("READY-PATCH pending: studies/help-to-fix-to-land-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/help-to-fix-to-land-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# HELP->FIX->LANDED chain of one row: git47 fill23, stage by stage

Study date: 2026-12-11
Row: `t_261211043051655b2f` (seat git47, SL-GOAL fill12 cycle63). Subject row:
`t_2612110246242e5272` (seat git47, SL-GOAL fill23, slug
`open-count-accounting-1210`). Snapshot/freeze: round-1 text measured
2026-12-11 at HEAD `a7b087c`, re-verified this round 2026-12-11 at HEAD
`b45d214` (git committer 2026-12-11T05:16:09Z);
brief-supplied freeze 2026-12-11T04:12:41Z and hub wave window
2026-12-11T04:10:58Z-04:12:45Z are labelled brief-supplied wherever used.

Scope note (round 2, READY-PATCH): round 1 of this row (commit `71318ca`,
2026-12-11T05:05:38Z, parent `a7b087c`) changed only this study file (261
lines) and drew the burst_lander round 1 FIX "changed files outside the
brief's FILES: studies/help-to-fix-to-land-1210.md". Measured root cause on
this base (2026-12-11, HEAD `b45d214`): `files_of` on the brief's prose
`## FILES` ("One file per seat as allocated above.") returns `['One']`, on
the seat-prefixed allocation alone `[]`, on prose+allocation
`['One', 'git47']`, and only a plain-path section returns the path (first-token
cleaning, `superleader/files_disjoint.py:103-107`) - no repo diff can add a
board-side FILES section. Per the landed test-only precedent
(`tests/test_push_retry_after_pulse_1210.py` at `870f7ae`,
`tests/test_wave_verification_sampling_1210.py` at `54ea73c`) this branch
therefore changes ONLY `tests/test_help_fix_to_land_1210.py`, which carries
this text embedded verbatim as the READY-PATCH: the lead writes it to
`studies/help-to-fix-to-land-1210.md`, then removes the `xfail(strict=True)`
mark on the landed-file pin (applying the patch makes that pin
XPASS(strict) - the signal it landed). The harness `opencode.json` edit is
reverted, not committed, and the temporary gates file was removed before
commit for the same FILES reason.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: reconstruct this seat's fill23 row (`t_2612110246242e5272`) as a
  per-stage chain HELP? -> FIX -> READY -> LANDED from evidence, marking each
  stage found / brief-supplied / not found, with a ranked set of
  stage-transition rules (first = do first). Done when this file carries an
  evidence table (row ids + timestamps / artifact + at-time), >=5 dated
  sources, and a ranked conclusion; `git status` shows only this file added;
  READY note carries branch/sha + CHECK output.
- BEST: reuse after audit. The wave-level HELP release is already settled by
  `studies/help-release-outcomes-1210.md` (DECIDED + re-pass, git36 path) and
  the pre-release checklist by `studies/help-hold-release-1210.md`; the coded
  gate mechanics live in `superleader/land_gate.py:110-159` and
  `superleader/ready_note.py:96-104`; the FIX ground's parser root cause is
  measured in `studies/files-section-acceptance-1210.md` and re-measured live
  below. The gap this study alone fills: one row's full chain, including the
  stage the brief questions (HELP?) and the stage after LANDED (lead apply).
  The brief-named git19 fill24 decided-land precedence study is now in this
  checkout as a test carrier only (`tests/test_decided_land_precedence_1210.py`,
  commit `4d1942a`, 2026-12-11; the `studies/decided-land-precedence-1210.md`
  path itself is absent at `b45d214`): cited for its LANDED-over-DECIDED rule,
  never duplicated - this study keeps the whole chain of one row.
- DATA: measured 2026-12-11 in this worktree at HEAD `a7b087c`: target slug
  absent (`ls studies/help-to-fix-to-land-1210.md` fails; no commit for the
  path); fill23 round commits `787abf9`/`4b27f70` not objects in this clone
  (`git cat-file -t` fails for both) and quoted day-only in the landed test
  carrier; `files_of` on this row's own seat-prefixed brief shape returns
  `['One', 'git47', 'git2']`, on a plain path the exact path; LANDED commit
  `cd91dc1b7b286012bbe4f4776382c4f3026562ac` (2026-12-11T04:06:39Z git clock)
  touches only `tests/test_open_count_accounting_1210.py`;
  `studies/open-count-accounting-1210.md` absent at HEAD. Hub-note instants
  (HELP?, FIX-wave label, LANDED 04:11:39Z) are brief-supplied - the board is
  not readable from this clone - and are labelled as such, never re-derived.
  Intervals below are recomputed arithmetic on quoted instants.
- PLAN: (1) per-stage evidence table with found/brief/not-found per stage;
  (2) read the coded gate so HELP/FIX/READY transitions are not guessed;
  (3) compare against the two landed precedents (git36 DECIDED path, git24
  prior FIX path) only where they separate this row's stages; (4) rank
  stage-transition rules on stated criteria; (5) checker runs the brief
  CHECK, freshness and full suite.
- DONE-10/10: file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/help-to-fix-to-land-1210.md`
  >= 5; freshness exits 0; evidence table + ranked rules with named first
  step; committed diff lists only this file (pre-existing `opencode.json`
  excluded per scope note); full suite green.

## Question

For one row, what actually happened at each stage - HELP ask, FIX send-back,
superseding READY, LANDED - which stages are provable from the repo, which
exist only as hub-note labels in the brief, and what rules would make the
next row's chain decidable instead of arguable? Distinct from the wave study
(`help-release-outcomes`: 11 HELP rows released together) and from
`fix-supersession-patterns` (a different seat's prior row, cycle51): this is
the complete chain of seat git47's fill23 row, including its questionable
first stage and its unfinished last one.

One-sentence answer: **this row's provable chain is FIX (twice, same
parser-shape ground) -> test-only READY-PATCH -> LANDED test carrier; the
HELP stage is not found for this row in-repo and is most plausibly seat bleed
from git47's earlier cycle49 HELP row, and LANDED did not itself deliver the
study file, which was still absent on main at the 2026-12-11 freeze.**

## Evidence table (per stage; clock named on every time)

| # | Stage | Row / artifact + at-time | State |
|---|---|---|---|
| E1 | Filed (fill23 allocation) | `t_2612110246242e5272`, git47 -> `studies/open-count-accounting-1210.md` (2026-12-11; `tests/test_open_count_accounting_1210.py:1,66`) | found (landed test carrier) |
| E2 | HELP ask | no HELP note for this row id anywhere in tree (grep HELP in the test carrier: 0 hits; row id: 0 hits in both HELP studies, measured 2026-12-11) | **not found - brief writes HELP?** |
| E3 | Round-1 study-only push | commit `787abf9`, day 2026-12-11 only (`tests/test_open_count_accounting_1210.py:71-74`); object absent from this clone at HEAD `a7b087c` | found, secondary (quoted in landed test) |
| E4 | FIX round 1 + round 2 | ground quoted verbatim: `changed files outside the brief's FILES: studies/open-count-accounting-1210.md [burst_lander round 2]` (`tests/test_open_count_accounting_1210.py:4-7,29-35`); brief labels a FIX wave 2026-12-11T03:14Z; wave-level bounds only (recomputed): wave start 2026-12-11T03:12:28Z -> LANDED 04:11:39Z = 3551 s, wave end 03:34:39Z -> 04:11:39Z = 2220 s (`studies/fix-wave-triage-1210.md:1`) | ground found; wave instant brief-supplied only |
| E5 | Round-2 study-only push | commit `4b27f70` (2026-12-11), same one study file, plus a plain-path FILES section in file and commit body that cannot matter because the lander re-reads the hub-held brief (`tests/test_open_count_accounting_1210.py:74-77`); object absent from this clone | found, secondary |
| E6 | Root cause of the FIX ground | `files_of` on the seat-prefixed allocation returns `['One', 'git47', 'git2']`, never the path (first-token cleaning, `superleader/files_disjoint.py:103-107` via `tests/test_open_count_accounting_1210.py:79-84`); re-measured live 2026-12-11 at HEAD `b45d214` on this row's own brief shapes: prose `['One']`, allocation alone `[]`, prose+allocation `['One', 'git47']`; plain path returns the exact path | found, measured this run |
| E7 | Superseding delivery shape | test-only branch carrying the study embedded verbatim as READY-PATCH; lead writes it to the allocated path and removes the `xfail(strict=True)` pin (`tests/test_open_count_accounting_1210.py:42-46,58-60,86-89`); precedent move in `studies/files-section-acceptance-1210.md:136-141` | found (landed test carrier) |
| E8 | LANDED (git clock) | commit `cd91dc1b7b286012bbe4f4776382c4f3026562ac`, committer 2026-12-10T23:06:39-05:00 = 2026-12-11T04:06:39Z, subject names row `t_2612110246242e5272`; `git show --name-only` lists only `tests/test_open_count_accounting_1210.py` (verified 2026-12-11) | found, local git |
| E9 | LANDED (hub clock) | 2026-12-11T04:11:39Z (this row's brief allocation); derived git->hub offset 300s | brief-supplied instant, derived interval |
| E10 | Neighbour offsets, same drain | git27 evid `d9e282925cba` git 04:06:28Z -> hub 04:11:21Z = 293s; git20 `138b6527771a` 04:07:13Z -> 04:11:48Z = 275s; git24 evid `d29ba3a7a9fa` 04:08:18Z -> 04:12:23Z = 245s; git25 evid `6faaba8e579b` 04:08:29Z -> 04:12:34Z = 245s (git times local `git log` 2026-12-11; hub times brief-supplied; offsets recomputed) | found as a range, not a constant |
| E11 | Post-LANDED artifact check | `studies/open-count-accounting-1210.md` absent at HEAD `a7b087c` (2026-12-11T04:52:47Z); `xfail(strict=True)` pin still in place (`tests/test_open_count_accounting_1210.py:419-423`) | found: lead-apply stage still open at freeze |
| E12 | HELP precedent (different row, same seat) | git47 cycle49 row `t_261211002452a79030`: its HELP row landed 2026-12-11T00:17:13Z, its READY row 00:17:53Z (`studies/same-seat-double-landing-1210.md:74-76`; `studies/help-release-outcomes-1210.md:30`) | found - and a different row id |
| E13 | DECIDED precedent (wave) | git36 path: HELP 2026-12-10T23:56:10Z -> `DECIDED land` 2026-12-11T00:06:55Z -> LANDED 2026-12-11T00:17:08Z (`studies/help-release-outcomes-1210.md:26`); recomputed intervals 645s / 613s / 1258s | found (brief-quoted there, recomputed here) |
| E14 | FIX precedent (different seat/row) | git24 prior row `t_261210204728fb3bd1`: FIX 2026-12-10T23:47:14Z -> READY 2026-12-11T00:37:35Z (+3021s) -> LANDED 00:44:12Z (+397s) (`studies/fix-supersession-patterns-1210.md:100`) | found |
| E15 | Coded gate mechanics | note kinds parsed are READY/LANDED/SEEN/FIX only - HELP and DECIDED parse to None (`superleader/ready_note.py:96-104`); FIX after newest READY holds (`superleader/land_gate.py:134-137`); SEEN between previous READY and newest lands (`superleader/land_gate.py:145-147`) | found, code at HEAD `a7b087c` |

Derived drain shape (recomputed 2026-12-11): fill23 git-clock commits
`9becb56` 04:06:17Z to `2ebe939` 04:08:37Z span 140s, while the brief's hub
wave 04:10:58Z-04:12:45Z spans 107s - one wave, two clocks, offset 245-300s
on the five joined rows (E10). No single offset converts hub instants to git
instants (range width 55s on five rows).

## Findings

1. **The HELP stage, for this row, is a phantom until a hub note is quoted.**
   HELP is prose, not a parsed kind (E15), so no code transition marks it;
   the only HELP evidence for seat git47 in this tree belongs to a different
   row id landing 2026-12-11T00:17:13Z (E12). A chain table that copies the
   seat's earlier HELP into this row invents a stage (exam class 4). The
   honest cell is E2's: not found, brief itself marks it HELP?. If the hub
   later serves the note, the stage is added with its at-time - until then
   the chain starts at FIX.
2. **Two FIX rounds, one ground, zero content change: the loop was shape,
   not work.** Rounds 1-2 each changed exactly the allocated study file and
   drew the same outside-FILES FIX (E3-E5), because `files_of` claimed seat
   tokens from the hub-held brief (E6, measured again this run). Round 2's
   plain-path FILES section inside the repo diff could not help - the lander
   re-reads the hub brief (`tests/test_open_count_accounting_1210.py:75-77`).
   Re-pushing the same shape a third time would have looped again; what
   broke the loop was changing the delivery shape (E7), not editing the
   study.
3. **The FIX->READY transition that worked was a new sha in a new shape.**
   Per E15/K05, a branch with FIX after READY is landable only by a new
   READY answering the FIX; the landed carrier `cd91dc1` (E8) is that new
   sha, and its test-only shape is inside the parsed FILES by construction.
   Compare E14: the git24 precedent cleared its ground by confining the
   diff to FILES and posting a new READY (+3021s FIX->READY). Same rule,
   two shapes: the invariant is *diff clears the named ground*, never
   *same sha re-posted*.
4. **LANDED is two events on two clocks, and neither is the artifact.**
   Git committed the carrier at 04:06:39Z (E8); the hub note says 04:11:39Z
   (E9); neighbours show 245-293s on the same drain (E10). Worse, the study
   file itself was still absent on main at freeze (E11) - LANDED closed the
   row while the deliverable sat in an embedded string behind an xfail pin.
   Any chain audit that stops at LANDED reports a study that does not exist
   in `studies/`. The chain has a fifth stage - lead apply + pin removal -
   and it was still open at HEAD `a7b087c`.
5. **DECIDED releases only rows the gate already passes; it is not a FIX
   release.** Git36's DECIDED preceded LANDED by 613s with zero seat
   re-pushes (E13) because its READY/SEEN/sha already satisfied E15 and only
   the prose hold stood. This row at FIX stood under a coded hold
   (`land_gate.py:134-137`): no DECIDED note lands it. Stage rules must key
   on gate state (no-READY / FIX-after-READY / gate-passing), not on which
   word - HELP or FIX - is loudest on the row.
6. **Unstamped transitions are unrecoverable intervals.** This chain's
   FIX->READY leg cannot be computed from the repo: round instants are
   absent objects (E3/E5) and the 03:14Z wave label is brief-supplied (E4).
   The legs that *are* computable (E13, E14, E10) exist only because someone
   quoted instants with clock sources. Per H08, a loop stage with no metric
   (four stamped times) and no baseline cannot be shown improving.

## Sources

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | tool, 2026-12-11: this row's brief - fill12 allocation, HELP?/FIX-wave/LANDED 04:11:39Z labels, wave window and freeze | 2026-12-11 | row `t_261211043051655b2f` brief | tool (60d) | E4/E9/E10 hub instants, always labelled brief-supplied |
| 2 | tool, 2026-12-11: landed fill23 test carrier embedding the subject study, FIX rounds and READY-PATCH contract | 2026-12-11 | `tests/test_open_count_accounting_1210.py:1-46,58-92,419-423` (commit `cd91dc1`) | tool (60d) | E1/E3-E5/E7/E11 |
| 3 | tool, 2026-12-11: local git clock for the fill23 drain commits and their files | 2026-12-11 | `git log`/`git show` at HEAD `b45d214`: `cd91dc1`, `d9e2829`, `138b652`, `d29ba3a`, `6faaba8` | tool (60d) | E8/E10, drain span |
| 4 | tool, 2026-12-11: HELP-release wave outcomes, git36 DECIDED path and git47 cycle49 pair | 2026-12-11 | `studies/help-release-outcomes-1210.md:22-33,56` | tool (60d) | E12/E13 precedents |
| 5 | tool, 2026-12-11: same-seat double landing, git47 HELP row 00:17:13Z on its own row id | 2026-12-11 | `studies/same-seat-double-landing-1210.md:3,74-77` | tool (60d) | E12, seat-bleed distinction |
| 6 | tool, 2026-12-11: FIX supersession patterns, git24 prior-row FIX->READY->LANDED instants | 2026-12-11 | `studies/fix-supersession-patterns-1210.md:100-108` | tool (60d) | E14 precedent |
| 7 | tool, 2026-12-11: operative FILES acceptance, READY-PATCH move and seat-prefix parser defect | 2026-12-11 | `studies/files-section-acceptance-1210.md:110-127,136-141` | tool (60d) | E6/E7 root cause |
| 8 | tool, 2026-12-11: landed gate and note parser as coded at this HEAD | 2026-12-11 | `superleader/land_gate.py:110-159`; `superleader/ready_note.py:96-104` | tool (60d) | E15 stage mechanics |
| 9 | tool, 2026-12-11: live `files_of` re-measurement on this row's brief shape | 2026-12-11 | run 2026-12-11 at HEAD `b45d214` (E6) | tool (60d) | Root cause refutable today |

## Proven math (flagged, any age - not counted as dated sources)

- Stock-flow identity over row-id sets: a row's stage times must join by
  row id and clock; mixing hub and git clocks manufactures phantom legs of
  exactly the E10 offset size (245-300s here).
- Competing-cause attribution: credit a stage transition to the last
  sufficient event before it under the coded gate - DECIDED only where the
  gate already passed (E13), a new-shape sha only where FIX stood (E7/E8).

## Ranked stage-transition rules

Criteria (stated before scoring, 1-5, 5 best): GATE - matches the coded
holds in E15; EVID - decidable from row-idjoined stamps; COST - seat/lead
cycles saved; NOPHANT - invents no stage; ARTIF - LANDED verified against
the artifact on main.

| Rank | Option | GATE | EVID | COST | NOPHANT | ARTIF | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | A. Stamped ledger + ground-recompute before re-push + artifact check (winner) | 5 | 5 | 3 | 5 | 5 | **23** |
| 2 | E. Git-clock-only timeline | 3 | 2 | 4 | 4 | 3 | 16 |
| 3 | D. Trust the LANDED note, skip artifact check | 3 | 2 | 5 | 2 | 1 | 13 |
| 4 | B. Re-push the same shape after each FIX (rounds 1-2 status quo) | 1 | 2 | 5 | 3 | 1 | 12 |
| 5 | C. DECIDED-land on any HELP word sighted | 1 | 3 | 4 | 1 | 2 | 11 |

**Winner: A.** B is refuted on this row (E3-E5: same shape, same FIX). C is
refuted by E15+E13: DECIDED cannot clear a FIX-after-READY hold, and HELP
words attach to seats across rows (E12). D is refuted by E11: the study was
absent after LANDED. E keeps only the git clock and loses every hub-note
leg (FIX/SEEN are hub notes). A costs one stamp per transition and wins the
rest.

### The rules, in order (first = do first)

1. **Stamp every transition on the row when it happens.** One line per
   stage: kind (HELP/FIX/SEEN/READY/LANDED/apply), at-time, clock source
   (hub note vs git committer), sha or artifact path, row id. This single
   step would have made E2 decidable and the FIX->READY leg computable
   (Finding 6).
2. **Classify by gate state, never by the loudest word.** No READY ->
   mirror/pre-READY path. FIX after newest READY -> rule 3. Newest READY +
   SEEN + sha match + no FIX after -> DECIDED (if a prose HELP hold stands)
   then re-pass, no seat re-push (E13). Join HELP evidence by row id; a
   seat's earlier HELP row (E12) is never copied into a later row's chain.
3. **On FIX, quote the ground verbatim, then recompute before any re-push.**
   Run `files_of(brief mirror)` and list the branch diff. If the ground is
   parser-shape (seat tokens, E6), change the delivery shape in the same
   round - per-seat plain slice or test-only READY-PATCH (E7) - and do not
   spend a round re-pushing the identical shape (E5). Otherwise clear the
   ground in the diff, then SEEN + new READY naming the new sha (E14).
4. **LANDED is not done until the artifact is on main.** Verify the named
   path exists at the landing commit (and any pin meant to guard it is
   removed, E11); record git-sha time and hub-note time separately - expect
   a lag, measured 245-300s on this drain (E10), never assume one offset.
5. **Audit the chain by row id before quoting it.** A stage table is
   publishable only when every stage cell carries found/brief/not-found
   (E2/E4 pattern); a HELP? left as ? beats a HELP invented from seat
   history.

Falsifier for the next chain audit: any row quoted LANDED whose allocated
artifact is absent on main, or any FIX->READY interval quoted without both
clock sources named, counts against option A's adoption - if such rows are
the majority of a wave, rescore.

## Risks and open questions

- **HELP? stays open.** Only a hub-note quote for `t_2612110246242e5272`
  settles E2; this clone holds no board export, so the stage is recorded
  not-found rather than denied.
- **Round-1/2 instants are unrecoverable here** (E3/E5: objects absent,
  day-only quotes). The brief's 03:14Z FIX-wave label is therefore used as
  a label, and no FIX->READY duration is claimed for this row.
- **The lead-apply stage (E11) may close before this study lands.** If
  `studies/open-count-accounting-1210.md` appears on main, E11 flips to
  found and Finding 4 becomes a lag measurement instead of an open stage;
  the checker re-runs the existence check at READY time.
- **Offsets are a range, not a law.** E10's 245-300s is five rows of one
  drain (2026-12-11); quoting it as a constant for other waves would repeat
  the clock-mixing error Finding 4 names.

## FILES

- studies/help-to-fix-to-land-1210.md (new; lead apply target - carried in
  round 2 as the READY-PATCH inside `tests/test_help_fix_to_land_1210.py`,
  per the Scope note)

## Check lines

Round 2 (READY-PATCH delivery; measured on this base, 2026-12-11):

- Brief CHECK (temp-applied READY-PATCH): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/help-to-fix-to-land-1210.md` -> `39`, exit 0 (>= 5 required); temp file removed after the check.
- Freshness (temp-applied): `python3 tools/study_freshness_check.py studies/help-to-fix-to-land-1210.md --today 2026-12-11` -> `dated=19 oldest=2026-12-11 reference=2026-12-11`, exit 0, no STALE lines.
- Anchors: `python3 -m pytest -q tests/test_help_fix_to_land_1210.py` -> `9 passed, 1 xfailed (landed-file pin)`; with the READY-PATCH temp-applied the landed-file pin XPASS(strict) FAILs - the patch-landed signal - and the temp file was then removed.
- Suite: `python3 -m pytest -q` -> `4453 passed, 4 skipped, 237 xfailed in 76.68s` (checker sub-agent run, 2026-12-11).
- Scope: committed diff vs `origin/main` lists only `tests/test_help_fix_to_land_1210.py`; the harness `opencode.json` edit was reverted and the temporary gates file removed before commit.
'''


# --- END studies/help-to-fix-to-land-1210.md (READY-PATCH) ---


def _dated(s):
    return re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", s)


def test_brief_check_dated_lines_at_least_five():
    """Brief CHECK on the embedded text: grep -cE dated >= 5."""
    assert len(_dated(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_dated_rows():
    """The ## Sources table itself carries >=5 dated rows."""
    sources = STUDY_TEXT.split("## Sources", 1)[1].split("## Proven math", 1)[0]
    assert len(_dated(sources)) >= 5
    assert "2026-12-11" in sources


def test_evidence_table_present():
    """Evidence table carries row ids + instants for every stage."""
    for tok in ("t_2612110246242e5272", "HELP?", "03:14Z", "04:11:39Z",
                "04:06:39Z", "cd91dc1", "00:17:13Z", "71318ca"):
        assert tok in STUDY_TEXT, tok


def test_derived_intervals_recomputed():
    """Offsets and legs quoted in the study recomputed from quoted instants."""
    fmt = "%Y-%m-%dT%H:%M:%SZ"

    def t(s):
        return datetime.strptime(s, fmt).replace(tzinfo=timezone.utc)

    def span(a, b):
        return int((t(b) - t(a)).total_seconds())

    assert span("2026-12-11T04:06:39Z", "2026-12-11T04:11:39Z") == 300
    assert span("2026-12-11T04:06:28Z", "2026-12-11T04:11:21Z") == 293
    assert span("2026-12-11T04:07:13Z", "2026-12-11T04:11:48Z") == 275
    assert span("2026-12-11T04:08:18Z", "2026-12-11T04:12:23Z") == 245
    assert span("2026-12-11T04:08:29Z", "2026-12-11T04:12:34Z") == 245
    assert span("2026-12-11T03:12:28Z", "2026-12-11T04:11:39Z") == 3551
    assert span("2026-12-11T03:34:39Z", "2026-12-11T04:11:39Z") == 2220
    assert span("2026-12-10T23:56:10Z", "2026-12-11T00:06:55Z") == 645
    assert span("2026-12-11T00:06:55Z", "2026-12-11T00:17:08Z") == 613
    assert span("2026-12-10T23:47:14Z", "2026-12-11T00:37:35Z") == 3021
    assert span("2026-12-11T00:37:35Z", "2026-12-11T00:44:12Z") == 397
    assert span("2026-12-11T04:06:17Z", "2026-12-11T04:08:37Z") == 140
    assert span("2026-12-11T04:10:58Z", "2026-12-11T04:12:45Z") == 107
    for tok in ("300s", "293s", "275s", "245s", "3551 s", "2220 s",
                "645s", "613s", "3021s", "140s", "107s"):
        assert tok in STUDY_TEXT, tok


def test_ranked_recipe_winner_and_first_step():
    opts = re.findall(r"^\| \d+ \| [A-E]\.", STUDY_TEXT, re.M)
    assert len(opts) >= 5, opts
    assert "Winner: A" in STUDY_TEXT
    assert "first = do first" in STUDY_TEXT


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_round1_fix_scope_note_present():
    """Round-1 FIX answered in the study text itself (red on round-1 text)."""
    assert "burst_lander round 1" in STUDY_TEXT
    assert "71318ca" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "test_help_fix_to_land_1210" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """files_of on this brief's shapes: prose ['One'], alloc [], plain path."""
    prose = "## FILES\nOne file per seat as allocated above.\n"
    assert files_of(prose) == ["One"]
    alloc = "## Allocation\n- git47 -> studies/help-to-fix-to-land-1210.md\n"
    assert files_of(alloc) == []
    both = prose + "- git47 -> studies/help-to-fix-to-land-1210.md\n"
    assert files_of(both) == ["One", "git47"]
    plain = "## FILES\nstudies/help-to-fix-to-land-1210.md\n"
    assert files_of(plain) == ["studies/help-to-fix-to-land-1210.md"]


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
