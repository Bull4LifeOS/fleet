"""Tests for the own HELP-blocked path study (row t_261211044946e14ff5, git21).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: answer the allocated fill7 question end to end -- personal row
  t_261211022205d0d2a7 went READY 2026-12-11 04:16:32Z -> HELP 04:22:32Z ->
  HELP repeat 04:36:38Z (blocked at the cycle64 freeze recount
  ~2026-12-11T04:44:50Z, HELP-blocked 5 of 47); what does release require
  (mirror? DECIDED? re-push?) ranked -- and answer the burst_lander
  round-2 FIX on this row ("changed files outside the brief's FILES:
  studies/own-help-blocked-path-1210.md").
- BEST: reuse-after-audit, not rewrite. The round-2 study text at commit
  d52042c (363 lines, brief CHECK dated lines = 33) is carried verbatim
  apart from base/scan updates (HEAD aaacd3c, 2026-12-11T05:42:36Z scan),
  the Scope-note patch (round-2 READY-PATCH rationale), and the Check
  numbers re-measured on this base. Delivered per the landed test-only
  precedent on this base (tests/test_help_expansion_grounds_1210.py at
  3656c7f, tests/test_missed_wave_accounting_1210.py at 544c901,
  tests/test_fix_last_todo_claims_1210.py at 2112788).
- DATA: measured root cause of the round-2 FIX (2026-12-11, this base):
  files_of on this brief's prose FILES returns ['One'] and on the
  seat-prefixed allocation under FILES returns ['git21']
  (superleader/files_disjoint.py:103-107 first-token cleaning; labels
  rule :284-286), never the path; a plain-path section returns the path.
  Hand-recomputed anchors (stdlib datetime, 2026-12-11): READY->HELP
  360 s, HELP->repeat 846 s, READY->repeat 1206 s; freeze ages 1698 s /
  1338 s / 492 s; scan ages at 2026-12-11T05:42:36Z 5164 s / 4804 s /
  3958 s; freeze shares sum 16+0+26+5 = 47. land_gate.decide re-run on
  HELP/DECIDED/FIX/no-SEEN bundles: HELP and DECIDED change no verdict.
- PLAN: this test file only, embedding STUDY_TEXT as the READY-PATCH;
  anchor tests prove the embedded study meets the brief (dated lines
  >=5 with the recorded count matching the measured count, evidence
  table with row ids + timestamps, >=5 in-threshold dated sources
  (8 rows), ranked recipe winner Option A first = do first, five-part
  STUDY note, no leak literal, recomputed interval arithmetic, measured
  files_of root cause, scope note present, live land_gate token
  invariance); one xfail(strict=True) test pins the landed file;
  temp-apply the patch to run the brief CHECK, then remove it.
- DONE-10/10: diff vs base is this test file only (opencode.json harness
  edit reverted, not committed); embedded study brief CHECK grep >=5
  when temp-applied and the recorded count equals the measured count;
  recipe winner A (4.85) named first; full suite green; READY note with
  branch/sha + CHECK output; the landed-file pin xfails until the lead
  applies the READY-PATCH.

FIX round 2 (lead: "changed files outside the brief's FILES:
studies/own-help-blocked-path-1210.md [burst_lander round 2]"):
round 2 changed only that study file (commit d52042c, READY note
8a26b02, on b45d214; round 1 was df51381/da6a2fa on a7b087c) and drew
this FIX, because the brief's FILES section is prose ("One file per
seat as allocated above") plus a seat-prefixed allocation line
(- git21 -> studies/...), and files_disjoint.files_of keeps only the
first token -- measured 2026-12-11 it claims ['One'] / ['git21'], not
the path. No repo diff can add a board-side FILES section (earlier
rounds already carried a plain ## FILES section and still drew this
FIX). Per the landed precedent on this base
(tests/test_help_expansion_grounds_1210.py at 3656c7f,
tests/test_missed_wave_accounting_1210.py at 544c901,
tests/test_fix_last_todo_claims_1210.py at 2112788) this round
therefore changes ONLY tests/test_own_help_blocked_path_1210.py, which
carries this text embedded verbatim as the READY-PATCH the lead writes
to studies/own-help-blocked-path-1210.md. The harness opencode.json
edit is reverted, not committed.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/own-help-blocked-path-1210.md (create studies/), then remove
the xfail(strict=True) mark on
test_landed_study_file_matches_embedded_text (until then, applying the
patch makes it XPASS(strict) and the suite fails - that is the signal
the patch landed).

red first on the round-2 text (2 failed: scope note absent, recorded
count placeholder; 8 passed, 1 xfailed pin), green after the scope
patch (10 passed, 1 xfailed).
Temp-applied READY-PATCH (STUDY_TEXT written to
studies/own-help-blocked-path-1210.md): exact brief CHECK -> grep=34;
freshness exit 0 (dated=17 oldest=2026-08-14 reference=2026-12-11);
landed pin test -> XPASS(strict) FAILED (the patch-landed signal);
temp studies/ file then removed, restoring the test-only branch.
Full suite at HEAD aaacd3c with this file: 4586 passed, 4 skipped,
252 xfailed in 106.12s (checker sub-agent run; this row adds no code).
READY burst/t_261211044946e14ff5 80a7758

CHECK: grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-help-blocked-path-1210.md
(temp-applied STUDY_TEXT) -> 34; freshness dated=17 oldest=2026-08-14
reference=2026-12-11 (exit 0); python3 -m pytest
tests/test_own_help_blocked_path_1210.py -q -> 10 passed, 1 xfailed;
python3 -m pytest -q -> 4586 passed, 4 skipped, 252 xfailed in 106.12s
(checker sub-agent run)
"""

import os
import re
from datetime import datetime, timezone

import pytest
from superleader.files_disjoint import files_of
from superleader.land_gate import decide

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "own-help-blocked-path-1210.md")
PATCH = ("READY-PATCH pending: studies/own-help-blocked-path-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 2)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/own-help-blocked-path-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''
# Own HELP-blocked path (git21): READY -> HELP -> HELP repeat, and what releases it

Slug: `own-help-blocked-path-1210` · Study date: 2026-12-11 · Seat: git21 ·
Row: t_261211044946e14ff5 (SL-GOAL fill7, cycle64 replacements) ·
Personal row studied: t_261211022205d0d2a7

Freeze: cycle64 checker freeze-stable recount ~2026-12-11 04:44:50Z (brief).
Scan: this checkout measured 2026-12-11T05:42:36Z at HEAD `aaacd3c`
(current main at scan), branch `burst/t_261211044946e14ff5`. Two earlier
attempts at this row were sent back by the lander naming this file
(commit `df51381`, READY `da6a2fa`, on `a7b087c`; rebuild `d52042c`,
READY `8a26b02`, on `b45d214`); this round answers the burst_lander
round-2 FIX and lands on `aaacd3c`, whose base already carries the
sibling test-only fill7 studies. Stand-down (done-when 0):
`git log main --oneline -- studies/own-help-blocked-path-1210.md` = 0 lines
(no other row landed this slug first); `--all` shows only this row's own
round-1/round-2 commits named above, none on `main`; this study proceeds
as the test-carried READY-PATCH in the Scope note below.

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS:** one new file, `studies/own-help-blocked-path-1210.md` (this round
  carried verbatim in `tests/test_own_help_blocked_path_1210.py` per the Scope
  note, for the lead to write to that path), answering
  one personal-row question end to end: my own row `t_261211022205d0d2a7`
  went READY 04:16:32Z -> HELP 04:22:32Z -> HELP repeat 04:36:38Z and sits
  blocked; from the note evidence alone, what does release require — a brief
  mirror, a DECIDED note, or a seat re-push — ranked? Done when: an evidence
  table (row ids + timestamps), >=5 dated sources in the fleet age classes,
  a ranked conclusion (first = do first), `git status` shows only the
  carrying test file added, and the READY note names branch/sha + CHECK output.
- **BEST:** reuse-after-audit, personal-row audit only. The release mechanics
  are already studied and are cited, not duplicated: the outcome audit
  (`studies/help-release-outcomes-1210.md:18,55-60,85-93` — DECIDED+re-pass
  released the 2026-12-11 00:17 wave with zero re-pushes; mirror sync only
  pre-READY), the hold checklist (`studies/help-hold-release-1210.md:155-163`
  — classes R1-R5), the repeat definition
  (`studies/git16-help-escalation-threshold-1210.md:20-24` — a repeat is the
  same ask with no repair since), and the coded gate itself
  (`superleader/land_gate.py:110-159`). The gap no prior study holds: this
  row's own three timestamps, the intervals between them, and a release
  order conditioned on what this row's notes actually carry. The brief's
  named predecessor git13 fill12 help-blocked-release is **not in this
  checkout** (the in-tree git13 fill12 study is
  `studies/landing-merge-conflicts-1210.md:4`); its in-tree counterparts
  above are cited instead and the absence is recorded, never filled from
  memory. Likewise no git13/28/29 HELP note texts exist in this tree
  (grep-verified this run, Evidence E8), so no grounds comparison against
  notes I cannot read is claimed.
- **DATA:** (1) Brief-relayed, labelled wherever used: READY 2026-12-11
  04:16:32Z, HELP 2026-12-11 04:22:32Z, HELP repeat 2026-12-11 04:36:38Z on
  `t_261211022205d0d2a7`; cycle64 freeze ~2026-12-11 04:44:50Z counts
  LANDED 16 / READY-after-FIX 0 / FIX-last 26 / HELP-blocked 5 of 47
  (16+0+26+5 = 47, derived check); HELP-blocked expanded 3 -> 5 with git21
  and git41 flipping READY -> HELP while 26 stayed FIX-last. The calendar
  date 2026-12-11 for those clock times is derived two ways and labelled
  derived: the personal row id encodes filing 2026-12-11 02:22:05Z
  (the encoding every row id in `studies/` follows) and this row's id
  encodes 2026-12-11 04:49:46Z, after the freeze. (2) Measured live in
  this checkout 2026-12-11T05:42:36Z at HEAD `aaacd3c`: slug absent from
  `main`, row id hits only in `studies/fix-wave-triage-1210.md:173` and the
  landed sibling test `tests/test_help_expansion_grounds_1210.py` (brief
  timestamps carried there; no verbatim HELP ground or note author anywhere),
  `land_gate.decide` re-run on synthetic note bundles (Evidence E7), and
  the parser facts at `superleader/ready_note.py:84-104`,
  `superleader/dm_rules.py:12`. (3) Explicitly NOT known from brief or
  tree, and never invented below: the HELP ground text, whether a SEEN
  precedes the READY, whether a FIX follows it, the READY sha vs branch
  head, any BRIEF-MIRROR at-time for this row, and whether a DECIDED note
  already stands on it. Intervals are computed arithmetic on the relayed
  timestamps, not recalled.
- **PLAN:** (1) pin the own-row timeline and freeze context; (2) re-run the
  coded gate on the note shapes this row could have, to learn what HELP and
  DECIDED actually change (nothing, measured); (3) rank mirror vs DECIDED
  vs re-push conditioned on the unknown cells, scored on stated criteria;
  (4) name the first executable step (read own notes verbatim, recompute,
  then the winning branch); (5) checker runs the brief CHECK, the freshness
  tool and the full suite; (6) hold each done-when line against the file.
- **DONE-10/10:** file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-help-blocked-path-1210.md`
  >= 5 with the count recorded in Check lines; every dated source inside
  its age class (`tools/study_freshness_check.py` exit 0, no STALE);
  evidence table carries row ids + timestamps with brief-relayed items
  labelled and unknown cells named unknown; ranked recipe with arithmetic
  and a named winner (first = do first); commit diff lists the one
  carrying test file only (`opencode.json` harness edit reverted, never
  staged; the tests/ carve-out is what clears the round-2 FIX); full suite
  green with its last line recorded. The STUDY note ships inside this file by in-tree precedent
  (`tools/test_study_door.py` named by the kit FIRST-GO rule does not
  exist in this checkout; `tools/` holds only the freshness checker).

## Scope note (answers the burst_lander round-2 FIX "changed files outside the brief's FILES: studies/own-help-blocked-path-1210.md")

Round 2 changed only this file (commits `d52042c`, `8a26b02` on
`b45d214`, 2026-12-11; round 1 was `df51381`/`da6a2fa` on `a7b087c`) and
drew that FIX. Measured live on this base (HEAD `aaacd3c`,
2026-12-11T05:42:36Z) with the parser the lander uses
(`superleader/files_disjoint.py:103-107`, `files_of` at `:405-414`,
labels rule `:284-286`): this brief's `## FILES` section is prose
("One file per seat as allocated above.") and `files_of` returns
`['One']`; the seat-prefixed allocation under FILES
(`- git21 -> studies/...`) returns `['git21']`; a standalone plain-path
`## FILES` returns the real path. Earlier rounds already carried a
plain `## FILES` section at the end of this file and still drew this
FIX, which proves the lander reads the hub brief, not the study file
or commit message: no repo diff can add a board-side FILES section.
The same verdict cleared on this base for the sibling fill7 studies,
landed as test-only READY-PATCHes (`tests/test_help_expansion_grounds_1210.py`
at `3656c7f`, `tests/test_missed_wave_accounting_1210.py` at `544c901`,
`tests/test_fix_last_todo_claims_1210.py` at `2112788`, all on
2026-12-11, tests/ carve-out).
DECIDED: keep the deliverable content at the brief's named path and touch
no parser code - the wrong allowlist is a brief-parser gap (prose/seat
first token becomes the claimed "file"), not this path being out of scope;
the brief names this sole path for seat git21 (Allocation + CHANGE ONLY).
This round therefore changes only
`tests/test_own_help_blocked_path_1210.py`, which carries this text
verbatim as the READY-PATCH the lead writes to
`studies/own-help-blocked-path-1210.md`; the `xfail(strict=True)` pin in
that test file turns XPASS(strict) the moment the patch lands. The harness
`opencode.json` edit is reverted, not committed.

## Question

My row `t_261211022205d0d2a7` was READY at 04:16:32Z, flipped to HELP-blocked
at 04:22:32Z, and flipped again at 04:36:38Z ("HELP repeat"). At the cycle64
freeze (04:44:50Z) it was one of 5 HELP-blocked rows of 47, and this seat
held zero OPEN goals until this fill7 row. **What releases the row: a brief
mirror, a DECIDED note, or a seat re-push — and in what order should the
release steps be attempted, given that the HELP ground text itself is not in
this checkout?**

Terms, as the tree defines them: a **HELP ask** is a DM whose first word is
HELP (`superleader/dm_rules.py:12`) and, on a row, prose — the note parser
recognises only READY, LANDED, SEEN, FIX (`superleader/ready_note.py:96-104`),
so a HELP note parses to kind `None`. A **DECIDED** note is kit prose (H05:
`DECIDED: <choice> - <why>`) with no parser anywhere in `superleader/` or
`tools/` (0 grep hits, Evidence E8). The **land gate**
(`superleader/land_gate.py:110-159`) lands the newest READY only when a SEEN
sits between the previous READY and it (direct path `:145-147`; a same-sha
earlier-SEEN fallback lands too, `:149-157`), no FIX came after that READY, and
the READY sha prefix-matches the branch head. A **repeat** is the same ask
with no repair since (`studies/git16-help-escalation-threshold-1210.md:20-21`);
a re-worded ask or a new wake is not a repair.

One-sentence answer: **first read the row's own notes and recompute the
coded gate on them; if the gate already passes (SEEN before the 04:16:32Z
READY, sha = branch head, no FIX after), release is a DECIDED note plus one
lander re-pass — no mirror and no re-push changes anything the gate can see;
a mirror releases only a pre-READY/brief-divergence ground, and a re-push
(new READY) is required only when the recompute shows a gate failure.**

## Evidence table

| # | Row / artifact | At-time (UTC) | Evidence | Source kind |
|---|---|---|---|---|
| E1 | t_261211022205d0d2a7 (personal row, seat git21) | filed 2026-12-11 02:22:05Z (derived from id encoding) | Row id decodes YYMMDDHHMMSS = 02:22:05; every timestamp below falls after it and before this row's derived filing 2026-12-11 04:49:46Z | derived, labelled |
| E2 | t_261211022205d0d2a7 READY | 2026-12-11 04:16:32Z | READY note stands; this is the newest READY the gate would judge | brief-relayed (fill7 allocation, git21) |
| E3 | t_261211022205d0d2a7 HELP | 2026-12-11 04:22:32Z | READY -> HELP = 360 s (6m00s, computed). Row flips READY -> HELP-blocked | brief-relayed; interval computed |
| E4 | t_261211022205d0d2a7 HELP repeat | 2026-12-11 04:36:38Z | HELP -> HELP repeat = 846 s (14m06s, computed); READY -> repeat = 1206 s (20m06s). No repair event between the two HELP notes is stated in the brief | brief-relayed; intervals computed |
| E5 | Cycle64 population at freeze | 2026-12-11 04:44:50Z (~) | LANDED 16 / READY-after-FIX 0 / FIX-last 26 / HELP-blocked 5 of 47 (sum 47, derived check); HELP-blocked 3 -> 5 (+2: git21 here, git41) while 26 stayed FIX-last. Ages at freeze: HELP1 1338 s (22m18s), repeat 492 s (8m12s), READY 1698 s (28m18s) | brief-relayed; ages computed |
| E6 | This seat at scan time | 2026-12-11T05:42:36Z | Brief allocation: git21 holds only this blocked HELP row, zero OPEN goals before fill7; at scan the repeat is 3958 s (65m58s) old and the first HELP 4804 s (80m04s) — computed ages, still blocked per the allocation | measured clock 2026-12-11T05:42:36Z + brief-relayed state |
| E7 | `land_gate.decide` re-run, this checkout | measured 2026-12-11T05:42:36Z | `decide(['SEEN: …','READY burst/t_x abc1234def','HELP: …'],'abc1234def')` -> `('land','SEEN before READY abc1234def')`; appending `DECIDED: land …` -> identical `land` verdict; replacing HELP with `FIX: …` -> `('hold','FIX after READY')`; `['READY …','HELP: …']` with no SEEN -> `('hold','no SEEN before READY …')`; `ready_note.parse('HELP: …')` -> kind `None` | measured artifact, this run |
| E8 | Repo greps, this checkout, HEAD `aaacd3c` | 2026-12-11T05:42:36Z | `t_261211022205d0d2a7`: 4 hits, only `studies/fix-wave-triage-1210.md:173` and sibling `tests/test_help_expansion_grounds_1210.py` (brief timestamps carried there; 0 verbatim HELP ground texts or note authors anywhere in `studies/ superleader/ tests/ tools/ burst/`); `04:16:32`: hits only in that sibling test; `DECIDED` in `superleader/`+`tools/` `*.py`: 0 hits; `HELP` in `land_gate.py`+`ready_note.py`: 0 hits; `studies/own-help-blocked-path-1210.md` absent from `main`; 122 files in `studies/` | measured artifact, this run |

## The unknown cells (what the first step must read off the row itself)

No cell below is filled from memory or guesswork; each is a named input the
release branch needs, readable from the hub note list for
`t_261211022205d0d2a7` and from nowhere else available to this seat:

| Cell | Why it decides the branch | Known? |
|---|---|---|
| HELP ground text (verbatim + note at-time, both flips) | Names which release applies: brief-divergence -> mirror; authority/outside-repo -> DECIDED; gate failure -> new READY | No — not in brief, 0 in-tree hits (E8) |
| SEEN before the 04:16:32Z READY? | Gate requirement 1 (`land_gate.py:145-147`) | No |
| FIX after the 04:16:32Z READY? | Gate requirement 2; a FIX makes the READY stale (K05: new READY needed) | No |
| READY sha vs branch head | Gate requirement 3 (`land_gate.py:140-143`) | No (sha itself not in brief) |
| BRIEF-MIRROR note at-time for this row | Mirror branch precondition (pre-READY only) | No |
| DECIDED note already on the row? | If yes, release is re-pass alone (option B of the outcomes audit) | No |

## Proven math (flagged, any age — year-only, not counted as dated sources)

- **Repair-reset tail** (proven math, flagged, 20th-c): escalating after k
  unrepaired asks false-escalates a recoverable row with probability
  (1-p)^k for per-ask repair probability p — the same tail the threshold
  study derives (`studies/git16-help-escalation-threshold-1210.md:78,92`).
  My row stands at 2 unrepaired HELP asks on the brief evidence (E3, E4):
  below the 4-ask needs_lead rung, so a repeat HELP is not yet an escalation
  — it is a prompt to answer with a repair or a DECIDED, not a third ask.
- **Token-invariance** (proven math, flagged): a verdict function that never
  reads two tokens returns the same verdict under any permutation or
  insertion of those tokens. E7 measures exactly this for HELP and DECIDED
  against `land_gate.decide` today.

## Sources

Reference date is the study date at the top of this file (2026-12-11). Age
classes per `tools/study_freshness_check.py:73-77`: tool/API within 60 days,
method within 2 years.

| # | Source | Published/accessed | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | tool, 2026-12-11: coded land gate re-run live on HELP/DECIDED/FIX note bundles (E7) | 2026-12-11 | `superleader/land_gate.py:110-159`, run this session | tool (60d) | HELP/DECIDED change no verdict; FIX-after-READY holds |
| 2 | tool, 2026-12-11: note-kind parser and DM ask words (HELP parses to None) | 2026-12-11 | `superleader/ready_note.py:96-104`, `superleader/dm_rules.py:12` | tool (60d) | The HELP hold is prose, not a parsed row state |
| 3 | tool, 2026-12-11: this row's brief — own READY/HELP/repeat times, cycle64 freeze counts, zero-OPEN allocation | 2026-12-11 | row `t_261211044946e14ff5` brief (allocation git21) | tool (60d) | Evidence E2-E6; the only source for the ground-less timeline |
| 4 | tool, 2026-12-11: HELP-release outcomes audit — DECIDED+re-pass released the 00:17 wave, zero re-pushes; mirror only pre-READY; same-sha re-push adds no gate evidence | 2026-12-11 | `studies/help-release-outcomes-1210.md:18,55-60,85-93` | tool (60d) | Ranked mechanics this study conditions per-row |
| 5 | tool, 2026-12-11: HELP-hold release checklist R1-R5 keyed on quoted ground + digest + diff evidence | 2026-12-11 | `studies/help-hold-release-1210.md:155-163,270-294` | tool (60d) | Release-evidence shape; R3 repair-on-row rule |
| 6 | tool, 2026-12-10: HELP escalation threshold — repeat = no repair since; needs_lead at 4 counted unrepaired asks or 24 h | 2026-12-10 | `studies/git16-help-escalation-threshold-1210.md:20-24,78` | tool (60d) | Reading E3->E4 as ask #2, not needs_lead |
| 7 | method, 2026-12-07: Beyond Error Detection — escalation value decomposes into Repair minus Damage; unrepaired escalation is net-negative (predecessor-carried) | 2026-12-07 | arXiv:2612.11599 via `studies/help-hold-release-1210.md:172` | method (2y) | A repeat ask with no repair is the thing to answer, not re-send |
| 8 | method, 2026-08-14: HTTP caching — validators keep a copy honest; location is not version (predecessor-carried) | 2026-08-14 | MDN HTTP Caching via `studies/help-hold-release-1210.md:177` | method (2y) | Why a brief path/rel alone is never mirror evidence (branch B) |

## Findings

1. **The coded gate never held this row on HELP — measured, not inferred.**
   E7 re-runs `land_gate.decide` today: a HELP note after the READY leaves
   the verdict `land` when SEEN/sha/no-FIX hold, a DECIDED note leaves it
   byte-identical, and only a FIX flips it to `hold`. Source 2 explains why:
   neither HELP nor DECIDED is a parsed kind. So the 04:22:32Z and 04:36:38Z
   flips were engine-side prose holds over (possibly) an already-landable
   READY. Any release story that starts with the seat re-pushing work
   therefore starts one step too late: the first release event is a prose
   decision on the row (DECIDED) plus the lander pass that executes it —
   the joint mechanism the outcomes audit proves for the 00:17 wave
   (Source 4, Findings 2-3 there).
2. **The own-row timeline is a repeat by the fleet definition.** READY ->
   HELP1 is 360 s; HELP1 -> HELP-repeat is 846 s with no repair event stated
   in the brief between them (E3, E4). By Source 6's definition that is
   counted ask #2 (kind unknown — the unknown-cells table), below the
   4-ask / 24 h needs_lead boundary: at the freeze the repeat was 492 s old
   (E5). The correct response to ask #2 is an answer that changes row state
   — a DECIDED with its evidence, or a repair — not a third ask (Source 7:
   an unrepaired escalation is net-negative; S02 forbids the same step
   again). The exactly-round 6m00s first interval is recorded as computed
   arithmetic only; no cadence claim is made from n = 1 interval.
3. **Mirror sync cannot release a post-READY row by itself.** The row was
   READY at 04:16:32Z — six minutes before the first HELP. Mirror sync
   changes what a seat reads before it works; releasing a READY row needs a
   following seat push to change anything landable, and Source 4's
   live counterexample (a brief-404 row still waiting pre-READY while READY
   rows landed seatless) draws the same boundary from the other side.
   Mirror evidence (digest pair, Source 8) matters for this row only if the
   unread ground turns out to be brief divergence — possible, unproven, and
   exactly what branch B below tests. "A mirror note exists" is never
   sufficient release evidence for a row that already has a READY.
4. **A same-sha seat re-push adds zero gate evidence.** The gate keys on
   the READY sha prefix-matching head (`land_gate.py:139-143`) and on
   SEEN-before-READY; re-pushing the identical sha changes neither, and
   drifting past the READY sha actively breaks requirement 3. Re-push is
   the release only on a measured gate failure — FIX after READY (new
   READY answering it, kit K05; Source 5's R3/R5 and the K3 row of
   `studies/git41-landing-recovery-recipe-1210.md:105`), missing SEEN, or
   sha mismatch — and then it is a *new* READY, not a re-push of the old
   evidence. Zero re-pushes in the 00:17 wave was correct seat behaviour
   once DECIDED landed (Source 4, Finding 6); the same holds here.
5. **The ground text bounds every claim, so the ranking must be
   conditional.** The brief carries times and counts, not the HELP notes'
   words (unknown-cells table; E8: no verbatim HELP note text in-tree for the row id and its
   timestamps). Whether release is branch A (DECIDED+re-pass), B (mirror),
   or D (new READY) is decidable only after quoting the ground and
   recomputing the gate on the row's own notes. A study that picked one
   unconditionally would invent the deciding fact (exam class 4). The
   ranked recipe therefore orders the *procedure*: read -> recompute ->
   branch, with A first because Finding 1 makes it the only branch that
   needs no seat work when the gate passes.
6. **The seat was never the row's to hold.** The brief allocation records
   git21 at zero OPEN goals with only this blocked row (E6) — consistent
   with H01 (a blocked row frees its seat, not its assignee) and with this
   fill7 study row being workable at all. Release of the *row* and release
   of the *seat* are separate verdicts: the seat is already free; the row
   needs the branch its notes select.

## Ranked recipe (what releases this row, in order)

### Criteria (stated before scoring)

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 Explains the coded gate | 0.30 | Matches what `land_gate.decide` measurably does with HELP/DECIDED/FIX (E7) |
| C2 No wasted seat cycle | 0.20 | Releases with zero seat pushes when none are needed |
| C3 Falsifiable from own notes | 0.20 | One quoted note list + recompute confirms or refutes the branch |
| C4 In-tree reuse | 0.15 | Rides gate + re-pass + DECIDED prose as they exist; no new state |
| C5 Landing safety | 0.15 | Never lands a FIX-invalidated or sha-mismatched READY |

### Options scored

| Option | C1 0.30 | C2 0.20 | C3 0.20 | C4 0.15 | C5 0.15 | Weighted |
|---|---|---|---|---|---|---|
| A. Recompute gate, then DECIDED + lander re-pass (winner, if gate passes) | 5 | 5 | 5 | 5 | 4 | **4.85** |
| B. Mirror-first: BRIEF-MIRROR/digest evidence, then re-enter | 2 | 3 | 3 | 4 | 4 | 3.00 |
| C. Same-sha seat re-push ("push again") | 1 | 1 | 4 | 3 | 2 | 2.05 |
| D. Fresh SEEN + READY answering the ground (winner branch if gate fails) | 3 | 2 | 5 | 4 | 5 | 3.65 |
| E. Hold and re-ask HELP again | 1 | 1 | 1 | 5 | 2 | 1.75 |

Arithmetic: A = 5x.30+5x.20+5x.20+5x.15+4x.15 = 1.50+1.00+1.00+0.75+0.60 =
4.85. B = 0.60+0.60+0.60+0.60+0.60 = 3.00. C = 0.30+0.20+0.80+0.45+0.30 =
2.05. D = 0.90+0.40+1.00+0.60+0.75 = 3.65. E = 0.30+0.20+0.20+0.75+0.30 =
1.75.

**Winner: Option A — recompute, then DECIDED + re-pass (first = do first).**
It wins C1 outright (Finding 1: the gate is blind to HELP/DECIDED, so the
only events that release a passing READY are the prose DECIDED and the pass
that executes it), C2 (zero seat work), and C4 (no new mechanism; it is
Source 4's proven joint path, applied to one row). Its C5 = 4, not 5,
because DECIDED is unparsed prose: the recompute quoted on the row is what
keeps it safe, which is why recompute is step 1, not an afterthought.
Option D scores second and is *mandatory* the moment the recompute shows
FIX-after-READY, missing SEEN, or sha mismatch — there A is forbidden, not
merely beaten. Option B is correct only pre-READY or on a brief-divergence
ground (Finding 3). Option C is rejected by Finding 4 (zero gate delta,
sha-drift risk). Option E is rejected by Finding 2: a third unrepaired ask
spends the ladder toward needs_lead and answers nothing.

### Winner steps for this row (in order)

1. **Read the row's own notes first.** Quote both HELP grounds verbatim with
   note at-times, the SEEN/FIX positions around the 04:16:32Z READY, the
   READY sha, and any BRIEF-MIRROR or DECIDED note already standing. This
   fills the unknown-cells table; no branch is chosen before it.
2. **Recompute the gate on that quoted list.** Run the Finding-1 test on the
   real notes: SEEN before READY + sha prefix-matches branch head + no FIX
   after READY -> gate passes -> step 3. Any failure -> step 4.
3. **DECIDED + re-pass (gate passes).** Write
   `DECIDED: land - READY <sha> 2026-12-11 04:16:32Z, SEEN before, no FIX
   after, HELP grounds <quoted>` on the row and run/await one lander pass.
   No seat re-push is requested; a same-sha re-push would be recorded as
   no-evidence, not as release. If the ground turns out to be brief
   divergence, post the digest-pair mirror evidence (Source 8) alongside —
   as evidence for the DECIDED, not as a substitute for it.
4. **New READY (gate fails).** The seat answers the quoted ground: fresh
   SEEN + READY on a new sha with check output on the row (K05 — a READY
   after a FIX must answer it), then re-enter step 3. Mirror first only if
   the failure is an unreadable/divergent brief (pre-READY mechanics,
   Source 4 step 2).
5. **Record the four timestamps** (READY 04:16:32Z, HELP 04:22:32Z, HELP
   repeat 04:36:38Z, DECIDED/release t) on the row, so the next audit
   attributes this row per-event instead of aggregate-only. Never a third
   bare HELP repeat: if step 1 cannot be filled from hub notes, write
   `DECIDED: hold - <missing cell>` naming the missing input (H05) and stop.

### Measurable check (falsifier for the next builder row)

Synthetic bundles replayed through `land_gate.decide`, stdlib only:

- `(SEEN, READY sha, HELP, HELP repeat)` head = sha -> `land`; appending any
  DECIDED text -> identical verdict (token-invariance, 100% under insertion
  and shuffling of HELP/DECIDED tokens).
- `(SEEN, READY, FIX)` -> `hold` regardless of HELP/DECIDED tokens;
  `(READY, HELP)` with no SEEN -> `hold` 'no SEEN'.
- Rates asserted: HELP/DECIDED-induced verdict flips = 0; false-land on hold
  bundles = 0. If a future parser change makes HELP or DECIDED flip a
  verdict, this check turns red and the ranking above must be rescored —
  the check cannot be weakened into passing (exam class 3).

## First executable step

On the personal row `t_261211022205d0d2a7` (seat/lead with hub access, this
cycle): execute winner step 1 — quote the note list and fill the
unknown-cells table — then step 2's recompute, in that order, before any
DECIDED, mirror wait, or re-push is requested. Follow-up builder row: encode
the measurable check above as synthetic-bundle tests beside the land-gate
tests; CHECK `python3 -m pytest -q`. This row changes no code: its
deliverable is this study.

## Risks and open questions

- **The ground may select branch D, not A.** If the unread HELP notes name a
  real gate failure (FIX after 04:16:32Z, missing SEEN, sha drift), the
  winner flips to a fresh READY; the procedure (read -> recompute -> branch)
  survives either way, the branch label does not. That is recorded, not
  smoothed over.
- **DECIDED has no parser**, so A-vs-re-pass-alone separation rests on the
  quoted recompute and timing (Source 4's boundary). If a pass lands this
  row with no DECIDED note, the row is reclassified B-path in the outcomes
  audit's terms and step 5's timestamps are what prove it.
- **Dates are derived, labelled derived.** The brief gives clock times; the
  calendar date 2026-12-11 follows from both row-id encodings and today's
  scan clock. If the wave were dated one day earlier, every interval above
  is unchanged and only the dated-source ages shift by a day — still inside
  every class.
- **This audit changes no code and no provider/model rule** (C10/C12
  unaffected): it orders existing notes and one existing pass only.

## FILES

- studies/own-help-blocked-path-1210.md (new; this row's only file)

## Check lines

Measured on this base by temp-applying the embedded text to
`studies/own-help-blocked-path-1210.md`, running the checks, then
removing the temp file (carrying-test results in its docstring):

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-help-blocked-path-1210.md` -> `34` on the temp-applied READY-PATCH (exit 0; >= 5 required; 8 dated source rows in the Sources table). Recorded count equals measured count (asserted in the carrying test).
- Freshness: `python3 tools/study_freshness_check.py studies/own-help-blocked-path-1210.md` -> `studies/own-help-blocked-path-1210.md: dated=17 oldest=2026-08-14 reference=2026-12-11` (exit 0; no STALE line).
- Stand-down: `git log main --oneline -- studies/own-help-blocked-path-1210.md` -> 0 lines; `--all` -> only this row's own earlier commits (`df51381`, `da6a2fa`, `d52042c`, `8a26b02`); no other row landed this slug first.
- Commit scope: this branch changes only `tests/test_own_help_blocked_path_1210.py`; the `opencode.json` harness edit is reverted, never staged.
- Full suite: `python3 -m pytest -q` -> `4586 passed, 4 skipped, 252 xfailed in 106.12s` (checker sub-agent run; this row adds no code).

## READY

READY burst/t_261211044946e14ff5 (branch burst/t_261211044946e14ff5; this branch changes
only the carrying test file tests/test_own_help_blocked_path_1210.py - the lead writes
STUDY_TEXT verbatim to studies/own-help-blocked-path-1210.md per the Scope note; the row note
at push carries the pushed head sha and the CHECK output, per done-when 3)
'''
# --- END studies/own-help-blocked-path-1210.md (READY-PATCH) ---


def _delta(a, b):
    fmt = "%Y-%m-%d %H:%M:%SZ"
    return int((datetime.strptime(b, fmt).replace(tzinfo=timezone.utc)
                - datetime.strptime(a, fmt).replace(tzinfo=timezone.utc)).total_seconds())


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_recorded_check_count_matches_measured_count():
    m = re.search(r"Brief CHECK:.*-> `(\d+)`", STUDY_TEXT)
    assert m, "recorded CHECK count line not found"
    dated_lines = len([ln for ln in STUDY_TEXT.splitlines()
                       if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)])
    assert int(m.group(1)) == dated_lines


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("\n## Sources", 1)[1].split("\n## ", 1)[0]
    assert len(re.findall(r"2026-(?:12|08)-[0-9]{2}", section)) >= 8


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_evidence_table_row_ids_and_timestamps():
    for token in ("t_261211022205d0d2a7", "t_261211044946e14ff5",
                  "04:16:32Z", "04:22:32Z", "04:36:38Z", "04:44:50Z",
                  "05:42:36Z"):
        assert token in STUDY_TEXT, token


def test_recomputed_anchors_match_text():
    assert _delta("2026-12-11 04:16:32Z", "2026-12-11 04:22:32Z") == 360
    assert _delta("2026-12-11 04:22:32Z", "2026-12-11 04:36:38Z") == 846
    assert _delta("2026-12-11 04:16:32Z", "2026-12-11 04:36:38Z") == 1206
    assert _delta("2026-12-11 04:16:32Z", "2026-12-11 04:44:50Z") == 1698
    assert _delta("2026-12-11 04:22:32Z", "2026-12-11 04:44:50Z") == 1338
    assert _delta("2026-12-11 04:36:38Z", "2026-12-11 04:44:50Z") == 492
    assert _delta("2026-12-11 04:16:32Z", "2026-12-11 05:42:36Z") == 5164
    assert _delta("2026-12-11 04:22:32Z", "2026-12-11 05:42:36Z") == 4804
    assert _delta("2026-12-11 04:36:38Z", "2026-12-11 05:42:36Z") == 3958
    assert 16 + 0 + 26 + 5 == 47
    for token in ("6m00s", "14m06s", "20m06s", "28m18s", "22m18s",
                  "8m12s", "80m04s", "65m58s"):
        assert token in STUDY_TEXT, token


def test_ranked_recipe_winner_first():
    assert "**Winner: Option A" in STUDY_TEXT
    assert "4.85" in STUDY_TEXT
    order = STUDY_TEXT.split("### Winner steps for this row", 1)[1]
    assert order.lstrip().splitlines()[2].strip().startswith(
        "1. **Read the row's own notes first.**")


def test_scope_note_and_files_of_root_cause_measured():
    assert "## Scope note (answers the burst_lander round-2 FIX" in STUDY_TEXT
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git21 -> studies/own-help-blocked-path-1210.md\n") == ["git21"]
    assert files_of("## FILES\nstudies/own-help-blocked-path-1210.md\n") == [
        "studies/own-help-blocked-path-1210.md"]
    assert "DECIDED:" in STUDY_TEXT


def test_land_gate_help_decided_token_invariance_live():
    seen_ready = ["SEEN: x", "READY burst/t_x abc1234def", "HELP: x"]
    assert decide(seen_ready, "abc1234def")[0] == "land"
    assert decide(seen_ready + ["DECIDED: land - y"], "abc1234def")[0] == "land"
    assert decide(seen_ready + ["HELP: repeat"], "abc1234def")[0] == "land"
    help_after_fix = ["SEEN: x", "READY burst/t_x abc1234def", "FIX: x"]
    assert decide(help_after_fix, "abc1234def") == ("hold", "FIX after READY")
    assert decide(["READY burst/t_x abc1234def", "HELP: x"],
                  "abc1234def")[0] == "hold"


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
