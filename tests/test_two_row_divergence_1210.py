"""READY-PATCH test carrying the two-row divergence study (git28, fill5).

STUDY note (FIRST-GO, before the first edit on this round):
- ASKS: answer the lead FIX ``changed files outside the brief's FILES:
  studies/two-row-divergence-1210.md [burst_lander round 1]`` and deliver
  the study: git28 fill12 LANDED 2026-12-11T06:25:29Z vs fill24 HELP r13
  2026-12-11T06:27:38Z - why sibling rows diverge, ranked per-row routing.
- BEST: reuse-not-build. Round 1 (commit ``e36d884``, study file only,
  reset to ``f47f84c``) already carries the verified study text; all five
  06:25 burst siblings landed on this HEAD as single test carriers
  (``a620056``/``576d6db``/``b35bbeb``/``83e1856``/``f47f84c``), and git10
  drain-12 rounds 1-2 drew this same FIX on a studies-only diff before
  its round-3 carrier landed. Reuse round-1 text verbatim except the
  FIX-answer section, three labelled corrections, and carrier Check.
- DATA: ``files_of`` re-measured 2026-12-11T07:16:15Z on HEAD ``f47f84c``:
  brief shape -> ``['One']``, seat-prefixed -> ``['git28']``, plain path
  -> the path. Brief CHECK and freshness measured on temp-applied text
  (then removed): grep 31, freshness dated=16 exit 0. Slug absent in
  ``studies/`` at ``f47f84c`` (stand-down check). Citations re-read.
- PLAN: red-first brief CHECK (study file absent, grep exit 2); this
  test file only, embedding ``STUDY_TEXT``; anchor tests (dated lines,
  evidence keys, recomputed intervals, ranked winner first, ``files_of``
  facts, no leak literal); one ``xfail(strict=True)`` pin; full suite;
  commit this file only (harness ``opencode.json`` excluded).
- DONE-10/10: embedded study has evidence table (row ids + timestamps,
  freeze times stated), >= 5 dated in-threshold sources, ranked recipe
  with winner first; brief CHECK on temp-applied text >= 5; freshness
  exit 0; committed diff vs base is this test file only; suite green.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/two-row-divergence-1210.md [burst_lander round 1]"): round 1
changed only the study file and drew the FIX anyway, because the brief's
operative ``## FILES`` reads "One file per seat as allocated above."
(``files_of`` -> ``['One']``) and the allocation entry is seat-prefixed
(``- git28 -> ...`` -> ``['git28']``); ``_clean_entry`` keeps the first
token (``superleader/files_disjoint.py:103-107``). No repo diff can add a
board-side FILES section, so this round changes form: this test file
ONLY, carrying ``STUDY_TEXT`` as the READY-PATCH (landed precedent:
``tests/test_drain12_composition_1210.py`` and the other four burst
siblings on HEAD ``f47f84c``).

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/two-row-divergence-1210.md``, then remove the
``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then, applying
the patch makes it XPASS(strict) - the signal the patch landed). The
pre-existing harness ``opencode.json`` edit is not this row's change
and is excluded from the commit, not reverted.
"""

import os
import re
from datetime import datetime

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/two-row-divergence-1210.md"

STUDY_TEXT = r'''# Two-row divergence: one seat lands, its sibling row stays HELP-blocked

Slug: `two-row-divergence-1210` · Seat: git28 · Row: t_261211063155555f18

Study date: 2026-12-11.

Age classes (against the study date above): tool sources after
2026-10-12 (60 days); method sources after 2024-12-11 (2 years);
proven standards any age, flagged and excluded from the >=5 count.

## FIX answer (round 2 - changes form; round 1 answered in prose only)

`FIX: changed files outside the brief's FILES: studies/two-row-divergence-1210.md [burst_lander round 1]`

Round 1 changed only this study file (commit `e36d884`, 319 lines) and drew
this FIX; the branch was reset to `f47f84c`. Root cause re-measured live
2026-12-11T07:16:15Z on HEAD `f47f84c`: the brief's operative `## FILES`
section reads "One file per seat as allocated above.", so `files_of` on the
brief shape returns `['One']`, and the allocation entry is seat-prefixed
(`- git28 -> studies/two-row-divergence-1210.md`), which `_clean_entry`
truncates to the first token (`superleader/files_disjoint.py:103-107`):

```
files_of(full brief shape) -> ['One']          (prose first token)
files_of('## FILES\n- git28 -> studies/two-row-divergence-1210.md\n') -> ['git28']
files_of('## FILES\nstudies/two-row-divergence-1210.md (new)\n') -> ['studies/two-row-divergence-1210.md']
```

No repo diff can add a board-side FILES section. Per the landed precedents
on this HEAD - all five 06:25 burst siblings landed as single test carriers
(`a620056` git10 drain-12, `576d6db` git13, `b35bbeb` git28 fill12,
`83e1856` git39, `f47f84c` git41 at HEAD; 1 test file each), and git10's
drain-12 rounds 1-2 drew this same FIX on a studies-only diff before its
round-3 test carrier landed (`tests/test_drain12_composition_1210.py:38-50`)
- this round changes ONLY `tests/test_two_row_divergence_1210.py`, which
carries this study verbatim as `STUDY_TEXT`. READY-PATCH for the lead: write
`STUDY_TEXT` to `studies/two-row-divergence-1210.md`, then remove the
`xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text`
(until then, applying the patch makes it XPASS(strict) - the signal the
patch landed).

Scope note: this worktree carries a pre-existing unstaged `opencode.json`
harness edit (seat runtime config, present before any edit here). DECIDED:
exclude it from the commit and do not revert it mid-seat (the landed git24
precedent, `studies/git24-median-task-time-audit-1210.md:15-26`); the
committed diff lists only the carrier test file. Stand-down check: the
allocated slug did not exist in `studies/` at HEAD `f47f84c` (checked
2026-12-11) - no same file landed first from another row.

Corrections to the round-1 text below (reused otherwise verbatim and
re-verified on this HEAD 2026-12-11: `land_gate.py` decide, `ready_note.py`
kinds, kit lines, `test_help_blocked_release_1210.py` freeze all re-read):
the round-1 scope note called this a "plain-path brief" - wrong, corrected
below; the round-1 Check section is rewritten carrier-style; the round-1
`opencode.json` disposition ("reverted before commit") is corrected to
excluded-not-reverted above.

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Why did this seat's two rows diverge on the morning of
  2026-12-11 - fill12 LANDED 06:25:29Z while the sibling fill24 row
  was HELP-blocked at round 13, re-posted 06:27:38Z - and what
  ranked per-row routing rules follow? Cite row ids and note
  timestamps, state freeze times, never invent numbers. One new
  file, no code changed.
- **BEST:** Reuse the coded gate and the landed precedents instead
  of seat-level inference: `superleader/land_gate.py:110-159`
  (newest READY + SEEN-before + no FIX after + sha prefix decides,
  per row), `superleader/ready_note.py:84-115` (parsed kinds are
  READY/LANDED/SEEN/FIX only; HELP is prose),
  `studies/help-release-outcomes-1210.md` (the 00:17 DECIDED wave),
  `tests/test_help_blocked_release_1210.py:129,135` (git13/git28/
  git29 fill24 blocked at the 04:12:41Z freeze while 12 seats
  landed 04:10:58-04:12:45Z), and `studies/tests-red-triage-1210.md`
  (classify a FIX note before editing). Research only the gap:
  the 06:25 burst pattern across the three mixed seats in the
  brief, and per-row routing that never reads one row's verdict
  onto its sibling.
- **DATA:** This row's brief, read 2026-12-11 (fill12 LANDED
  06:25:29Z; fill24 HELP r13 06:27:38Z; burst siblings git10/13/39/
  41 landed 06:25:10-06:25:35Z; Fill47 freeze 06:31:01Z with
  39 landed / 0 READY / 0 FIX / 8 HELP-blocked, recomputed
  39+0+0+8=47); measured 2026-12-11T06:55:22Z in this worktree at
  HEAD `f47f84c` (slug absent from `studies/`, 122 files present;
  grep for `06:25:29`/`06:27:38`/`06:31:01`/`two-row-divergence`
  in `studies/ tests/ burst/ superleader/` = 0 hits, so every
  06:25 burst fact below is brief-supplied and labelled as such;
  board notes themselves are not stored in this clone, so no
  HELP ground is quoted from memory). Intervals between brief
  instants are derived here and labelled derived.
- **PLAN:** This file only: evidence boundary with freeze times,
  evidence table (row ids + timestamps + source kind), dated
  Sources (>=5 in-threshold), findings, scored options, ranked
  per-row recipe with a named winner and a first executable
  step, honest negatives, and the CHECK section. No code, no
  other file.
- **DONE-10/10:** File exists and is non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/two-row-divergence-1210.md`
  returns >=5; evidence table carries row ids + timestamps with
  freeze times stated; >=5 dated in-threshold sources; ranked
  recipe, first item = do this first; full suite
  `python3 -m pytest -q` green; `git status` shows only this
  file added (harness `opencode.json` edit reverted before
  commit, as in sibling studies).

Scope note: `tools/test_study_door.py` does not exist in this
clone (`tools/` holds only `study_freshness_check.py`, checked
2026-12-11), so the 5-part STUDY note lives in this file, per
the precedent at `studies/tests-red-triage-1210.md:57-61`. This
brief's operative `## FILES` section reads "One file per seat as
allocated above." and the allocation entry for this seat is
seat-prefixed (`- git28 -> studies/two-row-divergence-1210.md`);
`files_of` therefore returns `['One']` / `['git28']`, not the
path (see FIX answer). Round 1 mislabelled this a plain-path
brief; corrected here.

```
FILES: studies/two-row-divergence-1210.md (new)
```

## Question

On 2026-12-11 at 06:25:29Z this seat's fill12 row LANDED, and
129 s later (derived) at 06:27:38Z its fill24 sibling row was
re-posted HELP-blocked at round 13. Same seat, same morning, two
opposite verdicts. Is that a contradiction, a seat-level state
misread, or the normal consequence of a per-row gate - and when
a lead sees one row of a seat land while a sibling stays blocked,
what should it do to the blocked row, in what order? The brief
asks for the FILES grounds per row from the notes; the clone
holds no board notes (measured grep above, 2026-12-11), so this
study classifies each row by the gate evidence the brief does
carry and states plainly where the ground text is absent.

Answer in one sentence: **the gate judges rows, not seats -
fill12 in evidence had the landable sequence and landed in the
burst, fill24 in evidence has HELP as its newest decisive note
(round 13) and no landable READY in the brief, so the same
lander passes one row and holds the other; the divergence is
per-row evidence, not seat favour, and the blocked row is
routed by its own notes alone.**

## Evidence boundary (read before the tables)

- **Brief-supplied (labelled wherever used):** every 06:25 burst
  instant on 2026-12-11 (git28 fill12 LANDED 06:25:29Z; fill24
  HELP r13 06:27:38Z; git10 fill12 LANDED 06:25:10Z evid
  `a62005674f6b`, SEEN 227 s at 05:44:56Z; git13 fill12 LANDED
  06:25:23Z, fill24 HELP r13 re-post 06:26:49Z; git39 fill24
  READY 05:45:17Z -> LANDED 06:25:19Z evid `83e1856f4a2b`;
  git41 fill7 LANDED 06:25:35Z evid `f47f84c86220`, SEEN 296 s,
  fill24 HELP r12 06:27:58Z), the burst span 06:25:10-06:25:35Z
  (5 landed in 25 s), and the Fill47 freeze census at 06:31:01Z
  (39 landed / 0 READY / 0 FIX / 8 HELP-blocked; git4 flipped
  READY -> HELP 06:25:39Z on tests-red ground). None of these is
  recomputable from this clone (grep measured 2026-12-11T06:55:22Z:
  0 hits); they are row evidence relayed by the brief, in the
  same labelled way as the precedents below.
- **In-tree, measured 2026-12-11:** `superleader/land_gate.py:110-159`
  (read at HEAD `f47f84c`); `superleader/ready_note.py:84-115`
  (parsed note kinds); `studies/help-release-outcomes-1210.md`
  (00:17 wave, DECIDED precedent); `tests/test_help_blocked_release_1210.py:129,135`
  (04:12:41Z freeze: git13/git28/git29 fill24 blocked while 12
  landed 04:10:58-04:12:45Z); `studies/tests-red-triage-1210.md`
  (note-alone signal table); kit rules at `burst/KIT_PREAMBLE.txt`
  (K05 `:23`, L03 `:26`, S05 `:36`, H01 `:13`).
- **Freeze times for this row:** burst window 06:25:10-06:25:35Z
  (brief); Fill47 checker freeze 06:31:01Z (brief) - 332 s after
  this seat's fill12 landing and 203 s after its fill24 HELP
  re-post (both derived); this study's live reads
  2026-12-11T06:55:22Z at HEAD `f47f84c`. The brief's other-open
  evidence (Fill15/fill17 SEEN still 0 at reader freeze
  06:13:40-06:29:59Z, claimed 13/5) is context only and is not
  used as divergence evidence below.

## Evidence table

| # | Row / artifact | At-time (UTC, 2026-12-11) | Evidence | Source kind |
|---|---|---|---|---|
| E1 | git28 fill12 (this seat, landed row) | 06:25:29Z | LANDED in the 5-in-25 s burst (06:25:10-06:25:35Z); commit `b35bbeb` in-tree subject "burst census ON instrument trust [fill12]" (2026-12-11T01:15:07-05:00, row `t_261211043043a4234b`) - the landed verdict attaches to this row's own sequence, not to the seat | Brief-supplied instant; commit identity in-tree |
| E2 | git28 fill24 (this seat, blocked sibling) | HELP r13 re-post 06:27:38Z | Newest decisive note in the brief is HELP round 13, 129 s after E1 landed (derived); no landable READY for fill24 is quoted in the brief or the clone, and no HELP ground text is stored in-tree to quote | Brief-supplied; absence measured 2026-12-11T06:55:22Z |
| E3 | git13 fill12 / fill24 (control seat) | LANDED 06:25:23Z; HELP r13 re-post 06:26:49Z | Same divergence shape as E1/E2: landed row, then HELP re-post 86 s later (derived). Commit `576d6db` subject "HELP-blocked row release path [fill12]" (row `t_2612110430348766b3`) | Brief-supplied; commit in-tree |
| E4 | git41 fill7 / fill24 (control seat) | LANDED 06:25:35Z evid `f47f84c86220`, SEEN 296 s; HELP r12 06:27:58Z | Same shape a third time: landed row, HELP re-post 143 s later (derived). Commit `f47f84c` subject "own HELP grounds release needs [fill7]" | Brief-supplied; commit in-tree |
| E5 | git10 fill12 / git39 fill24 (burst siblings, no blocked sibling in brief) | LANDED 06:25:10Z evid `a62005674f6b` SEEN 227 s 05:44:56Z / LANDED 06:25:19Z evid `83e1856f4a2b` after READY 05:45:17Z (2402 s, 40m02s derived) | The burst's other two landings carry no HELP sibling in the brief evidence; this study claims nothing about rows the brief does not name | Brief-supplied |
| E6 | git4 same-wave flip (contrast) | READY 05:47:15Z -> HELP 06:25:39Z (2304 s, 38m24s derived) | A READY that flipped to HELP on tests-red ground 4 s after the burst window opened (derived from 06:25:39Z minus 06:25:35Z) - unlike git39's READY, which landed. Per-row grounds decide, even at equal READY age | Brief-supplied |
| E7 | Fill47 census at freeze | 06:31:01Z | 39 landed / 0 READY / 0 FIX / 8 HELP-blocked (39+0+0+8=47, recomputed); this seat's pair (E1/E2) is one landed of the 39 and one blocked of the 8 - blocked rows do not count as OPEN, so the seat held zero OPEN after E1 despite E2 existing | Brief-supplied census; arithmetic derived here |
| E8 | Coded gate, this checkout | read 2026-12-11, HEAD `f47f84c` | `land_gate.decide` (`superleader/land_gate.py:110-159`): newest READY + SEEN-before + no FIX after + sha prefix = land; HELP and DECIDED are not consulted. Note kinds READY/LANDED/SEEN/FIX only (`superleader/ready_note.py:84-115`) | In-tree |
| E9 | Earlier same-shape precedent | freeze 04:12:41Z, 2026-12-11 | git13/git28/git29 fill24 rows were blocked HELP at that freeze while 12 rows landed 04:10:58-04:12:45Z (`tests/test_help_blocked_release_1210.py:129,135`); git36's 00:17 wave released HELP-decisive rows only via DECIDED + re-pass (`studies/help-release-outcomes-1210.md:26,55-56`) | In-tree precedent, earlier freeze - not a substitute for E1/E2 |

## Findings

1. **The lander is per-row by construction, so same-seat
   divergence is the expected output, not an anomaly.** The gate
   consults only the row's own newest READY, SEEN-before, FIX-
   after and sha (`superleader/land_gate.py:110-159`, E8); HELP
   is not a parsed kind (`superleader/ready_note.py:84-115`) and
   therefore neither passes nor holds a row by itself. A seat
   whose fill12 sequence satisfies the gate and whose fill24
   sequence does not will produce exactly E1+E2: one LANDED note
   in the burst and one HELP re-post 129 s later (derived). Kit
   S05 (`burst/KIT_PREAMBLE.txt:36`) states the same shape for
   READY branches: hold back only the one that breaks, land the
   others.
2. **The pattern repeats on three seats in one burst, which
   rules out a one-off seat judgement.** git28 (129 s), git13
   (86 s) and git41 (143 s) all show landed row -> HELP re-post
   on the sibling within about two and a half minutes (E1-E4,
   derived intervals). Three independent seats exhibiting the
   same ordering in the same 25 s landing window is a
   structural signature: the burst drained every landable row,
   then the HELP re-posts landed on the rows that were never
   landable. Reading any one seat's pair as favour or error
   would need per-row evidence the brief does not carry.
3. **READY age does not decide either - the ground does.** In
   the same wave, git39's READY aged 2402 s (40m02s derived) and
   landed, while git4's READY aged 2304 s (38m24s derived) and
   flipped to HELP on tests-red ground (E5/E6). Two READYs of
   near-equal age, opposite outcomes, separated only by their
   own row grounds - the exact per-row discrimination the gate
   and the tests-red signal table (`studies/tests-red-triage-1210.md:156-174`)
   exist to make. Age-based seat rules would misroute both.
4. **The earlier freezes show the same mechanism, not a new
   one.** At 04:12:41Z this seat's fill24 was already one of
   three blocked HELP rows while 12 other rows landed
   04:10:58-04:12:45Z (E9). The 06:25 burst is the second
   documented instance of a landed wave passing this seat's
   fill24 by; what changed between the freezes is only that
   fill12 became landable and landed. The blocked row's state
   is unchanged across both waves, which is itself evidence
   that its release depends on an event on its own row.
5. **Blocked is not OPEN, and that accounting is what makes the
   seat refillable.** At the 06:31:01Z freeze this seat
   contributed 1 to the 39 landed and 1 to the 8 HELP-blocked
   (E7); H01 (`burst/KIT_PREAMBLE.txt:13`) holds that a READY or
   blocked row frees its seat, not its assignee. The in-tree
   precedent is E9's companion: git13 held zero OPEN at the
   04:12:41Z freeze yet claimed the next study row
   (`tests/test_help_blocked_release_1210.py:139`). Counting E2
   as an open goal for this seat would double-park it.
6. **Honest negatives.** (a) No HELP ground text for git28
   fill24 exists in this clone (grep 2026-12-11T06:55:22Z: 0
   hits for its instants), so this study does not quote or
   reconstruct one; the FILES ground for the divergence is the
   gate class per row (E8), not a fabricated note. (b) The
   brief does not state whether fill24 ever held a READY, so
   this study does not claim a missing-READY class over a
   FIX-after-READY class for E2 - rule 1 below exists to settle
   exactly that from the row's own notes before any mechanism
   is chosen. (c) git10/git39 sibling states beyond the burst
   are not in the brief (E5) and are not claimed.

## Sources

| # | Name | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | tool: this row's brief - git28 fill12 LANDED 06:25:29Z, fill24 HELP r13 06:27:38Z, burst siblings, Fill47 freeze 06:31:01Z census 39/0/0/8 | 2026-12-11 | brief for row `t_261211063155555f18` (brief-supplied, labelled in E1-E7) | Tool, within 60d |
| 2 | tool: land gate decide - newest READY + SEEN-before + no FIX after + sha prefix; HELP/DECIDED not consulted | 2026-12-11 | `superleader/land_gate.py:110-159` (read 2026-12-11, HEAD `f47f84c`) | Tool, within 60d |
| 3 | tool: parsed note kinds READY/LANDED/SEEN/FIX only; HELP is prose, not a gate kind | 2026-12-11 | `superleader/ready_note.py:84-115` (read 2026-12-11) | Tool, within 60d |
| 4 | tool: blocked HELP x3 at 04:12:41Z freeze while 12 landed 04:10:58-04:12:45Z (git13/git28/git29 fill24) | 2026-12-11 | `tests/test_help_blocked_release_1210.py:129,135` (read 2026-12-11) | Tool, within 60d |
| 5 | method: 00:17 wave - HELP-decisive rows released by DECIDED override then lander re-pass, zero seat re-pushes | 2026-12-11 | `studies/help-release-outcomes-1210.md:26,55-56` (read 2026-12-11) | Method, within 2y |
| 6 | method: tests-red note triage - classify content-red / runner-red / stale-base from the note plus one probe before any edit | 2026-12-11 | `studies/tests-red-triage-1210.md:156-174,195-205` (read 2026-12-11) | Method, within 2y |
| 7 | tool: kit rules K05 (FIX after READY blocks until a new READY), L03 (recovery row for the failed part only), S05 (hold one branch, land the rest), H01 (blocked frees the seat) | 2026-12-11 | `burst/KIT_PREAMBLE.txt:13,23,26,36` (read 2026-12-11) | Tool, within 60d |
| 8 | tool: study dating discipline - tool/model/API 60d, method 2y, at-threshold fresh | 2026-12-11 | `tools/study_freshness_check.py:4-8,30,73-77` (read 2026-12-11) | Tool, within 60d |

In-threshold dated sources: 8 (rows 1-8). Row 1 is brief-supplied
hub evidence, labelled wherever used; the remaining rows are
in-tree and were read 2026-12-11 at HEAD `f47f84c`.

## Ranked recipe (per-row routing for mixed seats; criteria stated before scoring)

Criteria (weights reused from the landed precedents, judgement
scored 1-5): gate-correct 0.30 (never lands a row the coded gate
holds, never holds a row it passes), per-row evidence 0.25
(uses the blocked row's own notes, not its sibling's verdict),
matches precedents 0.20 (00:17 DECIDED wave; 04:12:41Z freeze
shape), low risk 0.15 (no sha drift, no landing a FIX-invalidated
READY), speed 0.10.

| Option | Gate-correct .30 | Per-row evidence .25 | Precedents .20 | Low risk .15 | Speed .10 | Weighted |
|---|---|---|---|---|---|---|
| A. Classify per row first, then route by that row's gate class | 5 | 5 | 5 | 4 | 4 | 4.75 |
| B. Seat-level inference (sibling landed => push/release the blocked row the same way) | 1 | 1 | 2 | 2 | 5 | 1.75 |
| C. DECIDED-land every HELP row immediately, sight unseen | 2 | 3 | 3 | 1 | 4 | 2.50 |
| D. Same-sha re-push the blocked row, or wait for the next wake | 1 | 2 | 1 | 2 | 2 | 1.50 |

**Winner: Option A (4.75). First = do first: read the blocked
row's own newest notes and classify it by the coded gate before
any mechanism is chosen.** B fails gate-correctness outright:
it would push E2 as if E1's verdict transferred, contradicting
E8 and the three-seat repetition (Finding 2). C fails whenever
the blocked row has no landable READY (DECIDED writes nothing
the gate can land) or a FIX stands after its READY (K05). D adds
no gate evidence (same-sha re-push changes neither SEEN-before
nor FIX-after; `superleader/land_gate.py:139-143`) and, repeated
without new evidence, is the S02 retry loop.

### Winner checklist (do in this order, per blocked row - git28 fill24 first for this seat)

1. **Read the row's own newest notes; quote, don't paraphrase.**
   Record HELP round + ground verbatim with its at-time, and the
   newest READY/SEEN/FIX sequence with shas. For E2 that record
   starts from HELP r13 at 06:27:38Z (brief) - the ground text
   itself is not in this clone (Finding 6a), so it must be read
   on the row, never reconstructed here.
2. **Classify by the coded gate** (`superleader/land_gate.py:110-159`):
   (a) no READY, or brief unreadable -> mirror path, step 3;
   (b) newest READY + SEEN-before + no FIX after + sha matches
   head -> DECIDED path, step 4; (c) FIX after newest READY ->
   K05 seat path, step 5; (d) sha mismatch -> seat reconciles
   head to the READY sha, then re-enter step 2.
3. **Mirror path (pre-READY only).** Wait for BRIEF-MIRROR /
   `brief_rel` change; a seat with no readable brief cannot
   produce a READY. Never DECIDED-land a row with nothing to
   land (the brief's own KEEP rule for unreadable claimed rows).
4. **DECIDED + re-pass (landable READY - the 00:17 path).**
   Write `DECIDED: land - <READY sha> + SEEN, no FIX after` on
   the row; the next lander pass lands it. No seat re-push.
5. **Seat path (gate failures only).** FIX after READY -> the
   seat answers with a new READY (K05); a tests-red FIX is first
   classified content-red / runner-red / stale-base by the
   signal table (`studies/tests-red-triage-1210.md:156-174`)
   before any payload edit. L03 (`burst/KIT_PREAMBLE.txt:26`):
   the recovery row covers the failed part only; passed parts
   keep their evidence.
6. **Refill the seat in parallel, never through the blocked
   row.** Per H01 and E7, E2 does not count as OPEN: assign the
   seat its next row while fill24's own path runs. S05
   (`burst/KIT_PREAMBLE.txt:36`): holding E2 never delays the
   next landable row, exactly as E2 never delayed E1.

### Falsifiable prediction

For the next release of git28 fill24 after 2026-12-11T06:31:01Z,
record: HELP t + ground quote, gate class (2a-2d), any
DECIDED/repair t, last-push t, release t. Option A predicts a
row-local release event (DECIDED on a landable READY, a new
READY answering a FIX, or a `brief_rel` change) strictly before
the release, with no landable evidence inherited from fill12.
A release with none of those events, or a seat refill delayed
until fill24 releases, refutes A.

## Limits

- All 06:25 burst instants and the 06:31:01Z census are
  brief-supplied (Evidence boundary); if the brief's times were
  wrong, the intervals (129 s, 86 s, 143 s, 25 s span) shift but
  the per-row gate mechanism (E8) and the routing rules do not.
- The fill24 HELP ground text is absent from this clone
  (Finding 6a); gate class 2a vs 2c for E2 is therefore left to
  step 1 of the checklist, deliberately not guessed.
- n=3 mixed seats in one burst (E1-E4) plus the 04:12:41Z
  precedent (E9); no claim is made about seats the brief does
  not name (Finding 6c).

READY-PATCH: this text is carried verbatim in
`tests/test_two_row_divergence_1210.py` (`STUDY_TEXT`); the lead writes it to
`studies/two-row-divergence-1210.md` and removes the pin's xfail mark.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/two-row-divergence-1210.md` -> output recorded in the row READY note and commit message (measured on temp-applied text this round, then removed - test-only diff).
- Freshness: `python3 tools/study_freshness_check.py studies/two-row-divergence-1210.md` -> exit 0, no STALE (measured on temp-applied text this round).
- Full suite: `python3 -m pytest -q` -> whole suite with this carrier; the landed-file pin xfails strict until the lead applies the patch.
- Diff hygiene: committed diff vs `f47f84c` lists only `tests/test_two_row_divergence_1210.py`; the harness `opencode.json` edit is excluded, not committed (FIX answer).

## READY (row t_261211063155555f18)

READY burst/t_261211063155555f18 - READY-PATCH carrier `tests/test_two_row_divergence_1210.py`;
sha and CHECK output in the row note for this commit; branch pushed by the supervisor.
'''


def _dated_lines(text):
    return [ln for ln in text.splitlines() if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_evidence_table_keys_present():
    for needle in ("06:25:29Z", "06:27:38Z", "06:31:01Z", "06:25:10Z",
                   "06:25:35Z", "04:12:41Z", "t_261211063155555f18",
                   "a62005674f6b", "83e1856f4a2b", "f47f84c86220",
                   "39 landed / 0 READY / 0 FIX / 8 HELP-blocked",
                   "129 s", "86 s", "143 s"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_first():
    assert "**Winner: Option A (4.75)" in STUDY_TEXT
    assert "First = do first" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT


def test_scope_answers_round1_fix():
    assert "burst_lander round 1" in STUDY_TEXT
    assert "e36d884" in STUDY_TEXT
    assert "['One']" in STUDY_TEXT
    assert "['git28']" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    full_shape = ("## Allocation (seat -> file, question)\n"
                  "- git28 -> studies/two-row-divergence-1210.md - q\n"
                  "## FILES\nOne file per seat as allocated above.\n")
    assert files_of(full_shape) == ["One"]
    seat_shape = "## FILES\n- git28 -> studies/two-row-divergence-1210.md\n"
    assert files_of(seat_shape) == ["git28"]
    plain_shape = "## FILES\nstudies/two-row-divergence-1210.md (new)\n"
    assert files_of(plain_shape) == ["studies/two-row-divergence-1210.md"]


def test_derived_arithmetic_recomputed():
    fmt = "%Y-%m-%dT%H:%M:%SZ"

    def gap(a, b):
        return int((datetime.strptime(b, fmt) - datetime.strptime(a, fmt)).total_seconds())

    d = "2026-12-11T"
    assert gap(d + "06:25:29Z", d + "06:27:38Z") == 129
    assert gap(d + "06:25:23Z", d + "06:26:49Z") == 86
    assert gap(d + "06:25:35Z", d + "06:27:58Z") == 143
    assert gap(d + "05:45:17Z", d + "06:25:19Z") == 2402
    assert gap(d + "05:47:15Z", d + "06:25:39Z") == 2304
    assert gap(d + "06:25:29Z", d + "06:31:01Z") == 332
    assert gap(d + "06:27:38Z", d + "06:31:01Z") == 203
    assert gap(d + "06:25:10Z", d + "06:25:35Z") == 25
    assert 39 + 0 + 0 + 8 == 47
    for needle in ("2402 s", "2304 s", "332 s", "203 s"):
        assert needle in STUDY_TEXT, needle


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
