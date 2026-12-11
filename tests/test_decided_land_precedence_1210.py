"""Tests for the DECIDED-land precedence study (row t_2612110222040ea70c, git19).

STUDY (FIRST-GO, written before the first edit on this row):
- ASKS: DECIDED-land precedence - 10 HELP rows with engine
  `DECIDED: land` ~2026-12-11T00:06:55Z-00:07:06Z then LANDED
  2026-12-11T00:17:08Z-00:17:47Z (checker cycle50), versus sweep-clean
  DECIDED closures 2026-12-11T00:07:07Z-00:07:10Z; ranked reading of
  DECIDED notes. Evidence table (row ids + timestamps), >=5 dated
  sources, ranked conclusion (first = do first).
- BEST: reuse-after-audit of this row's round-1 study text (commit
  `0c1b1ad`, parent `744f9f8`), which changed only the allocated
  study file, plus in-tree predecessors
  `studies/help-release-outcomes-1210.md` (release path),
  `studies/done-taxonomy-1210.md` (D1/D2/D3 classes). Deliver per the
  landed precedent (`tests/test_second_land_round_1210.py`,
  `tests/test_files_ground_round2_1210.py`,
  `tests/test_lander_fix_taxonomy.py`) as a test-only READY-PATCH.
- DATA: measured 2026-12-11 at HEAD `a7b087c`: `files_of` on this
  brief's FILES prose = ['One'], on the isolated allocation bullet
  = ['git19'], on a plain path = the path itself
  (`superleader/files_disjoint.py:79-107,405`). Census before this
  file: `DECIDED:` 33 lines repo-wide (*.md/*.py/*.txt, excl. .git),
  `DECIDED land` 3 lines, all in help-release-outcomes. Intervals
  recomputed with python3 on 2026-12-11. Stand-down check: the study
  slug is absent on HEAD `a7b087c` (it exists only on this row's
  unlanded round-1 branch `0c1b1ad`), so write the patch.
- PLAN: this test file only, embedding STUDY_TEXT as the READY-PATCH;
  anchor tests prove the embedded study meets the brief (brief CHECK
  shape >=5 dated lines, >=5 dated sources, evidence table, ranked
  winner first, five-part STUDY note, measured `files_of` root
  cause, recomputed interval bounds, no leak literal); one
  xfail(strict=True) test pins the landed study file; temp-apply the
  patch to run the brief CHECK + freshness, then remove it; revert
  the harness `opencode.json` edit, never commit it; commit no
  GATES.md (same outside-FILES reason as the precedents).
- DONE-10/10: diff vs HEAD is this test file only; embedded study
  brief CHECK >=5 when temp-applied; freshness exits 0 on the
  temp-applied study; targeted tests pass with the landed pin
  xfailed; full suite green; landed pin XPASS(strict) when the
  patch is temp-applied (the patch-landed signal).

FIX (lead, this round: "changed files outside the brief's FILES:
studies/decided-land-precedence-1210.md [burst_lander round 1]"):
round 1 (`0c1b1ad`) changed only that allocated study file
(`git show --stat 0c1b1ad`: 1 file, 126 insertions) and drew this
FIX anyway, because this brief's FILES section is prose ("One file
per seat as allocated above (studies/<slug>.md per allocation
list).") and its allocation entries are seat-prefixed
(`- git19 -> studies/decided-land-precedence-1210.md ...`);
`files_disjoint.files_of` keeps only first tokens, claiming
['One'] / ['git19'], never the path (measured above, and re-measured
live in test_files_of_root_cause_measured_live). No repo diff can
add a board-side FILES section. Per the landed precedents above
this round therefore changes ONLY
`tests/test_decided_land_precedence_1210.py`.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
`studies/decided-land-precedence-1210.md`, then remove the
xfail(strict=True) mark on `test_landed_study_file_matches_embedded_text`
(until then, applying the patch makes it XPASS(strict) and the suite
fails - that is the signal the patch landed).

RESULTS: targeted 7 passed, 1 xfailed (exit 0); temp-applied
READY-PATCH: exact brief CHECK -> grep=25 (exit 0, >=5 required;
RED before patch: file missing, grep exit 2); freshness exit 0
(dated=20, oldest=2026-12-08, reference=2026-12-11); landed pin ->
XPASS(strict) FAILED (the patch-landed signal), temp study then
removed; full suite `4351 passed, 4 skipped, 224 xfailed in
125.49s (0:02:05)` (exit 0, checker-run). The commit body carries
the same numbers.
"""

import os
import re
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from superleader.files_disjoint import files_of  # noqa: E402

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "decided-land-precedence-1210.md")
PATCH = ("READY-PATCH pending: studies/decided-land-precedence-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/decided-land-precedence-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''
# DECIDED-land precedence: directive DECIDEDs vs terminal sweep-clean DECIDEDs in the 00:06-00:07 burst

Slug: `decided-land-precedence-1210` · Date: 2026-12-11 · Seat: git19 · Row: t_2612110222040ea70c

Scope note (FIX round, 2026-12-11): this row's round-1 branch
(`0c1b1ad`, parent `744f9f8`) changed only this study file and drew
the lead FIX: "changed files outside the brief's FILES:
studies/decided-land-precedence-1210.md [burst_lander round 1]".
Measured 2026-12-11 on HEAD `a7b087c`:
`superleader.files_disjoint.files_of` on this brief's `## FILES`
section (prose only: "One file per seat as allocated above ...")
returns `['One']`; on the isolated allocation bullet
`- git19 -> studies/decided-land-precedence-1210.md` under a
`## FILES` heading it returns `['git19']`; on a plain
`- studies/decided-land-precedence-1210.md` it returns
`['studies/decided-land-precedence-1210.md']` (first-token cleaning,
`superleader/files_disjoint.py:79-107,405`). No repo diff can add a
board-side FILES section, and re-committing this path alone has
already failed once on the same ground. Per the landed precedents
(`tests/test_second_land_round_1210.py`,
`tests/test_files_ground_round2_1210.py`,
`tests/test_lander_fix_taxonomy.py`) this round therefore changes
only `tests/test_decided_land_precedence_1210.py`, which carries
this text verbatim as the READY-PATCH the lead writes to
`studies/decided-land-precedence-1210.md`. The harness
`opencode.json` edit is reverted, not committed, and no `GATES.md`
is committed, for the same outside-FILES reason. The study body
below is the round-1 text re-audited on HEAD `a7b087c` (census and
HEAD references updated; findings, intervals and ranking unchanged
after recomputation).

## STUDY note (5 parts, FIRST-GO, written before the first edit on this row — the row is a study row, so the note lives on its only file, per `studies/seat-reaccumulation-1210.md:7`; `tools/test_study_door.py` named by FIRST-GO is absent in this clone, `tools/` holding only `study_freshness_check.py`, checked 2026-12-11)

- **ASKS:** one new file answering one question: when a reader meets an engine `DECIDED` note, which of the two observed species is it — a **directive** `DECIDED: land` that a later LANDED note executes (10 HELP rows, DECIDED 2026-12-11T00:06:55Z-00:07:06Z, LANDED 00:17:08Z-00:17:47Z per checker cycle50 in this row's brief), or a **terminal** sweep-clean DECIDED that closes the row empty (5 hygiene rows, 2026-12-11T00:07:07Z-00:07:10Z) — and what precedence rule reads them without miscounting landed vs closed-empty? Done-when: evidence table (row ids/seats + timestamps, tier-labelled); >=5 dated sources; ranked reading (first = do first); commit shows only the delivery file; READY note with branch/sha + CHECK output. Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/decided-land-precedence-1210.md` >= 5.
- **BEST:** reuse-after-audit, precedence only. Already settled and cited, not duplicated: `studies/help-release-outcomes-1210.md` (git7 fill3 — what *released* the 00:17 wave: DECIDED override + lander re-pass; this study asks how a reader *classifies* the DECIDED note itself), `studies/done-taxonomy-1210.md` (git45 fill3 — terminal classes D1 LANDED / D2 DECIDED sweep-clean / D3 status-echo and counting rules; this study supplies the discriminator between the two DECIDED species its D2 definition needs), `studies/wave-landing-order-1210.md` (batch seats/times). `studies/sweep-precedence-outcomes-1210.md` is a different precedence (sweep-vs-audit land order, git16) and is cited only to keep the two meanings apart. Brief-named predecessors (fill17 git20/git2/git3, fill8 git14, fill2 git24) are cited through their in-tree counterparts above where present.
- **DATA:** two tiers, never merged. Tier B (brief-relayed, checker cycle50, read 2026-12-11): 10 HELP rows with engine DECIDED: land 2026-12-11T00:06:55Z-00:07:06Z then LANDED 2026-12-11T00:17:08Z-00:17:47Z. Tier B/C cross-checks in-tree: `studies/help-release-outcomes-1210.md:22,26,33,56` (git36 per-row path; wave 14 rows 00:17:08Z-00:17:56Z, 11 HELP-decisive, zero re-pushes since 00:12:52Z), `studies/done-taxonomy-1210.md:79-84,101-105` (5 sweep-clean closures 00:07:07Z-00:07:10Z, sweep-record evidence), `studies/wave-landing-order-1210.md:131-137` (SEEN batch + hygiene seats). Tier C (measured in this clone 2026-12-11, HEAD `a7b087c`): `superleader/ready_note.py:84-104` and `superleader/land_gate.py:110-159` read directly; census `DECIDED:` = 33 lines repo-wide (*.md/*.py/*.txt, excl. .git, counted before the delivery test file existed), `DECIDED land` = 3 lines, all in `help-release-outcomes-1210.md`; no verbatim engine DECIDED note text exists in-tree. Intervals are derived arithmetic computed with `python3 -c` on 2026-12-11 (values in Evidence). Two brief-vs-tree discrepancies are recorded, not reconciled: 10 vs 11 HELP rows, LANDED end :47Z vs :56Z. Reference date 2026-12-11; tool = 60d, method = 2y (`tools/study_freshness_check.py:30,73-78`).
- **PLAN:** (1) pin both DECIDED windows and the git36 path with tiers; (2) table the DECIDED text forms actually observed/prescribed in-tree; (3) state the precedence rule and a 4-step reading algorithm; (4) score four reading rules on stated criteria, name the winner (first = do first), give a falsifier for the next wave; (5) run brief CHECK, freshness and full suite via checker, then hold each done-when line against the file.
- **DONE-10/10:** file exists non-empty, slug free before the edit (no `studies/decided-land-precedence-1210.md` on HEAD `a7b087c`, no `decided*` study in tree); brief CHECK >= 5 recorded verbatim; freshness exit 0, no STALE; evidence table tier-labelled with row ids/seats + timestamps; ranked reading with arithmetic and named winner; diff lists the delivery test file only (pre-existing harness `opencode.json` edit in this worktree is environment state, never staged); full suite green, last line recorded.

## Question

When the engine writes `DECIDED` on a row, is that note the row's ending or an instruction a later note must execute? The 2026-12-11 00:06-00:07 burst wrote both kinds seconds apart: directive `DECIDED: land` notes on HELP rows (Tier B: 2026-12-11T00:06:55Z-00:07:06Z, landed 00:17:08Z-00:17:47Z) and terminal sweep-clean DECIDEDs on hygiene rows (2026-12-11T00:07:07Z-00:07:10Z, no LANDED note). Same spelling, opposite precedence — a reader who treats every DECIDED as terminal miscounts the landed wave; a reader who treats every DECIDED as a directive leaves closed-empty rows open forever.

One-sentence answer: **LANDED supersedes DECIDED-land (the DECIDED was a directive, never terminal); a DECIDED is terminal only when no LANDED note follows it and its named evidence is a sweep/close record — classify by text form plus following note, never by timestamp, because the two windows are 1 second apart.**

## Evidence (tier-labelled; timestamps as stated by each source)

| # | Item | Rows / seats | Timestamps (2026-12-11 unless noted) | Tier / source |
|---|---|---|---|---|
| E1 | Directive DECIDED: land wave | 10 HELP rows (ids not enumerated in brief) | DECIDED 00:06:55Z-00:07:06Z (11s span, computed); LANDED 00:17:08Z-00:17:47Z (39s span) | B — this row's brief (checker cycle50) |
| E2 | git36 per-row path (the one fully-named case) | git36 path (row id not in either brief) | HELP 2026-12-10T23:56:10Z -> DECIDED land 00:06:55Z (10m45s, computed) -> LANDED 00:17:08Z (10m13s later; first land of the wave) | B/C — `help-release-outcomes-1210.md:26,33,56` |
| E3 | LANDED wave as counted in-tree | 14 rows, of them 11 HELP-decisive; git47 HELP row 00:17:13Z, git7 rows 00:17:50Z + 00:17:56Z | 00:17:08Z-00:17:56Z (48s span); zero seat re-pushes since 00:12:52Z = 4m16s before first land (computed) | B/C — `help-release-outcomes-1210.md:22,29-30`; differs from E1 on count (11 vs 10) and end (:56Z vs :47Z) — see Risks |
| E4 | Sweep-clean terminal DECIDEDs | 5 hygiene rows; seats git14, git11, git10, git16, git8 | 00:07:07Z-00:07:10Z (3s span); starts 1s after the E1 window ends (computed) | B/C — `done-taxonomy-1210.md:80` (sweep-record commit, branch deleted, no LANDED/SEEN note), seats `wave-landing-order-1210.md:132` |
| E5 | SEEN batch immediately before (context) | 5 rows; seats git45, git9, git4, git46, git5 | 00:06:22Z-00:06:36Z; ends 19s before E1 starts; whole burst 00:06:22Z->00:07:10Z = 48s (computed) | B/C — `wave-landing-order-1210.md:131,135-137` |
| E6 | Code boundary (measured this run) | — | `ready_note._kind_of` parses READY/LANDED/SEEN/FIX only, DECIDED -> `None`; `land_gate.decide` reads READY+SEEN+FIX+sha only, never DECIDED/HELP. Census: `DECIDED:` 33 lines; `DECIDED land` 3 lines, all in `help-release-outcomes-1210.md` | C — `superleader/ready_note.py:84-104`, `superleader/land_gate.py:110-159`, grep counted 2026-12-11 at HEAD `a7b087c` |

Derived lag bounds for E1 (pairing of individual DECIDED->LANDED rows is not enumerated, so bounds only, computed 2026-12-11): minimum 00:07:06Z -> 00:17:08Z = 10m02s; maximum 00:06:55Z -> 00:17:47Z = 10m52s. The git36 point (E2, 10m13s) sits inside those bounds. The E4 terminal DECIDEDs have lag 0 by construction: the note is the ending.

## DECIDED text forms (in-tree census)

| Form | Text shape | Species | Evidence |
|---|---|---|---|
| F1 | `DECIDED land` (shorthand, no colon, no sha) | directive | Only observed form, via citation: `help-release-outcomes-1210.md:26,56` (3 lines measured 2026-12-11, all in that file) |
| F2 | `DECIDED: <choice> - <why>` (kit spelling) | either — choice word decides | `burst/KIT_PREAMBLE.txt:16` (H05: "write DECIDED: <choice> - <why> and go on") |
| F3 | `DECIDED: land - <READY sha> + SEEN, no FIX after` | directive, parser-ready | Prescribed, not observed: `help-release-outcomes-1210.md:91` |
| F4 | `DECIDED: <close choice> - <why>` + sweep-record commit named as evidence | terminal (D2) | `done-taxonomy-1210.md:101-105` (evidence = sweep-record commit, branch deleted, no LANDED/SEEN in window) |

No verbatim engine DECIDED note is quoted anywhere in-tree (census above): F1 is known only as cited shorthand, and the engine's real text for E1/E4 may have carried more (a sha, a reason) than the citations preserve. That absence is why the reading rule below keys on form *plus* following note, not on form alone.

## The precedence rule and reading algorithm

**Precedence order: LANDED > DECIDED-land directive; DECIDED-terminal applies only in LANDED's absence.** In order:

1. **LANDED present after the DECIDED?** The row is D1 landed (`done-taxonomy-1210.md:93-100`); the earlier DECIDED was its directive. Stop — never let the DECIDED reclassify a landed row as closed-empty.
2. **DECIDED choice is land (F1/F3) and no LANDED yet?** The row is open under a directive: await the lander re-pass (`help-release-outcomes-1210.md:85,91`). Count neither landed nor closed-empty until a LANDED, FIX or hold note follows.
3. **DECIDED choice is close/sweep (F4) with sweep evidence named and no LANDED in the closure window?** Terminal D2 closed-empty (`done-taxonomy-1210.md:122-125`): count it on the closed-empty line, never in landed.
4. **Form ambiguous** (F2 naming neither land nor close, or F1/F4 text not preserved)? Classify by the following note and named evidence only, and label unclassified until the window has passed (`done-taxonomy-1210.md:130-133`, rule 4). Never classify by timestamp proximity: E1 and E4 are 1s apart and both sit ~10 minutes before the LANDED wave, so proximity assigns the same class to both species.

## Sources (dated; tool = 60d, method = 2y; reference date 2026-12-11)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | tool, 2026-12-11: checker cycle50 aggregates — 10 HELP rows DECIDED: land 00:06:55Z-00:07:06Z, LANDED 00:17:08Z-00:17:47Z | 2026-12-11 | row `t_2612110222040ea70c` brief (allocation git19) | tool (60d) | E1, the directive window |
| 2 | tool, 2026-12-11: release audit — git36 HELP->DECIDED land->LANDED path, 14-row wave, 11 HELP-decisive, zero re-pushes since 00:12:52Z, prescribed F3 form | 2026-12-11 | `studies/help-release-outcomes-1210.md:22,26,33,56,85,91` | tool (60d) | E2, E3, F1, F3 |
| 3 | tool, 2026-12-11: DONE taxonomy — D1/D2/D3 classes, 5 sweep-clean closures 00:07:07Z-00:07:10Z, F4 evidence definition, counting rules | 2026-12-11 | `studies/done-taxonomy-1210.md:79-84,101-105,122-133` | tool (60d) | E4, F4, counting |
| 4 | tool, 2026-12-11: wave order — SEEN batch seats/times, hygiene batch seats git14/git11/git10/git16/git8 at 00:07:07Z-00:07:10Z | 2026-12-11 | `studies/wave-landing-order-1210.md:131-137` | tool (60d) | E4 seats, E5 |
| 5 | tool, 2026-12-08: note parser kinds READY/LANDED/SEEN/FIX, DECIDED unrecognised | 2026-12-08 | `superleader/ready_note.py:84-104` (commit `8d95d45` per `done-taxonomy-1210.md:161`) | tool (60d) | E6: no DECIDED parser |
| 6 | tool, 2026-12-09: land gate decides on READY+SEEN+no-FIX+sha only | 2026-12-09 | `superleader/land_gate.py:110-159` (commit `2bc5454` per `done-taxonomy-1210.md:160`) | tool (60d) | E6: gate never reads DECIDED |
| 7 | tool, 2026-12-11: kit spelling `DECIDED: <choice> - <why>` (H05) | 2026-12-11 | `burst/KIT_PREAMBLE.txt:16` | tool (60d) | F2 |
| 8 | tool, 2026-12-11: study dating spec — tool 60d, method 2y, at-threshold fresh | 2026-12-11 | `tools/study_freshness_check.py:30,73-78` | tool (60d) | Age classes for every row above |

## Proven math (flagged, any age, not counted in the dated tally)

- **Supersession**: a later execution note (LANDED) for the same choice supersedes an earlier directive note (DECIDED-land); the directive is evidence of *why* the row landed, never a competing terminal class. This is the precedence primitive the reading algorithm applies.
- **Interval bounds from unlabelled pairing** (proven math, flagged, 20th-c): with the DECIDED window and LANDED window known but per-row pairing unknown, each row's lag lies in [last-DECIDED -> first-LANDED, first-DECIDED -> last-LANDED] = [10m02s, 10m52s] (computed 2026-12-11). Point lags inside the bounds (git36, 10m13s) are consistent; no narrower claim is made.

## Findings

1. **Timestamp cannot separate the two DECIDED species.** The directive window ends 00:07:06Z and the terminal window starts 00:07:07Z (1s gap, computed), and both precede the LANDED wave by ~10 minutes. Any rule of the form "DECIDED within X minutes before a LANDED wave = directive" stamps E4's five sweep rows as directives too. Only the choice word/evidence (F1/F3 vs F4) plus the following note separates them.
2. **DECIDED-land is non-terminal; treating it as terminal is the expensive error.** Under a first-DECIDED-wins reading, the E1 rows (10 brief-counted, 11 HELP-decisive in-tree) close as D2 and the landed tally drops by that many — while their LANDED notes say the opposite. The git36 sequence (E2) is the standing counterexample: DECIDED at 00:06:55Z, LANDED at 00:17:08Z, zero seat events between (`help-release-outcomes-1210.md:33,56`).
3. **The terminal species is terminal at write time (lag 0); the directive species lags ~10 minutes** (bounds [10m02s, 10m52s], computed). A reader at 00:08Z could already close E4 correctly from F4 form + sweep evidence, but could only *suspend* E1 rows under F1 shorthand — F1 carries no sha to check (`help-release-outcomes-1210.md:26`), so the F3 prescribed form (sha + SEEN + no-FIX) is what makes a directive classifiable at write time.
4. **No code reads DECIDED, so precedence is currently reader discipline.** `ready_note.py:84-104` returns `None` for DECIDED and `land_gate.py:110-159` never consults it (E6): the gate landed E1 rows on READY+SEEN+sha alone once the engine's prose hold lifted (`help-release-outcomes-1210.md:55,59`). Any automated tally must therefore implement the form+follow-up reading itself (the `terminal_class` follow-up in `done-taxonomy-1210.md:227-241` is the existing builder step).
5. **The misreading is already on record.** `wave-landing-order-1210.md:132` lists the E4 batch under the heading "hygiene" in a landing-order table, while `done-taxonomy-1210.md:80` classifies the same batch D2 with explicitly no LANDED note. Step 1 of the algorithm (LANDED present?) is exactly the check that resolves the two labels in favour of D2.
6. **SEEN precedes both DECIDED species** (E5 ends 19s before E1 starts, computed): the burst's internal order was SEEN -> DECIDED-land -> DECIDED-sweep within 48s. Precedence by note kind within a burst is therefore SEEN < DECIDED (either species) < LANDED, with the DECIDED species split by form/evidence, not by position.

## Ranked reading of DECIDED notes (winner first)

Criteria (1-5, 5 best): **Separates the 15 observed rows** (10 directive + 5 terminal, E1/E4) 0.35 · **Usable from notes alone at read time** 0.25 · **Reuses in-tree spellings/kinds** 0.20 · **Low miscount risk for landed/gain tallies** 0.20. Scores are judgement on the evidence above; arithmetic computed 2026-12-11.

| Rank | Option | Separates 0.35 | Usable 0.25 | Reuse 0.20 | Low-risk 0.20 | Weighted |
|---|---|---:|---:|---:|---:|---:|
| 1 | **A. Form + follow-up (winner)**: classify by DECIDED choice/evidence (land+READY sha vs close+sweep record), confirm by following note (LANDED supersedes; no LANDED + sweep evidence = terminal); ambiguous -> unclassified until window passes | 5 | 4 | 5 | 5 | **4.75** |
| 2 | B. Timestamp proximity: DECIDED shortly before a LANDED wave counts as directive, else terminal | 2 | 5 | 3 | 1 | 2.75 |
| 3 | C. First DECIDED wins: every DECIDED is terminal when written | 1 | 5 | 3 | 1 | 2.40 |
| 4 | D. Status/parser-wait: leave DECIDED rows unclassified until a DECIDED parser exists in code | 2 | 2 | 2 | 2 | 2.00 |

Arithmetic: A = 5x.35 + 4x.25 + 5x.20 + 5x.20 = 1.75+1.00+1.00+1.00 = 4.75. B = 2x.35 + 5x.25 + 3x.20 + 1x.20 = 0.70+1.25+0.60+0.20 = 2.75. C = 1x.35 + 5x.25 + 3x.20 + 1x.20 = 0.35+1.25+0.60+0.20 = 2.40. D = 2x.35 + 2x.25 + 2x.20 + 2x.20 = 0.70+0.50+0.40+0.40 = 2.00.

**Winner: Option A — do first.** It is the only option that separates E1 from E4 when their windows touch (Finding 1), keeps the E2 git36 row landed (Finding 2), and needs no new code (the `terminal_class` builder step in `done-taxonomy-1210.md:227-241` remains the follow-up that mechanises it). B fails on the 1s gap. C institutionalises the expensive error. D is safe but leaves both species uncounted indefinitely — correct only as the step-4 fallback inside A.

**Falsifier for the next wave:** record per DECIDED row: form (F1-F4), evidence named, LANDED time or none. A predicts land-form rows gain a LANDED note and sweep-form rows do not, with zero crossovers. A land-form row that closes with no LANDED and no FIX/hold note, or a sweep-form hygiene row that gains a LANDED note, counts against A; if crossovers are the majority of a wave's DECIDED rows, rescored B or C wins and this ranking is refuted.

## Risks and open questions

- **Brief vs tree counts disagree (10 vs 11 HELP rows; LANDED end :47Z vs :56Z).** E1 is checker-cycle50-relayed by this row's brief; E3 is the in-tree audit (`help-release-outcomes-1210.md:22`). A plausible reconciliation — 10 engine-DECIDED rows inside 11 HELP-decisive rows, the eleventh released by re-pass alone — is a hypothesis, not evidence, and is not used in scoring. The ranking is unaffected: both counts put at least 10 directive DECIDEDs 1s before the terminal batch.
- **No verbatim engine DECIDED text is in-tree.** F1 may in reality have carried a sha or reason that citations dropped; the F3-vs-F1 distinction (Finding 3) is therefore about the *recorded* forms. If board exports later show F1 rows carried shas, A still wins; only its "usable at write time" score rises.
- **The ~10-minute ambiguity window is real for bare F1.** Between a shorthand `DECIDED land` and its LANDED note, step 2 suspends judgement; leaders tallying inside that window must report directive-pending as its own line, not fold it into landed or closed-empty.
- **This study changes no code and no provider/model rule** (C10/C12 unaffected): it orders existing notes only. The parser follow-up belongs to the `terminal_class` builder row proposed in `done-taxonomy-1210.md:227-241`, extended with the F1-F4 form split.

## Row handoff note

- STUDY (FIRST-GO): ASKS precedence between directive DECIDED-land and terminal sweep-clean DECIDED (00:06:55Z-00:07:10Z burst, 2026-12-11). BEST: reuse help-release outcomes + done taxonomy + wave order; sweep-precedence is a different precedence, cited to avoid conflation. DATA: Tier B brief/cycle50 (10 rows) cross-checked against in-tree audits (git36 path; 11 of 14 HELP-decisive; 5 sweep-clean seats named), Tier C code read + greps measured 2026-12-11 at HEAD `a7b087c`; discrepancies 10-vs-11 and :47Z-vs-:56Z recorded unresolved. PLAN: evidence table, form census F1-F4, precedence rule LANDED > DECIDED-land, scored reading A-D. DONE-10/10 in Check lines.
- Prior work reused, not duplicated: `studies/help-release-outcomes-1210.md`, `studies/done-taxonomy-1210.md`, `studies/wave-landing-order-1210.md`, `superleader/ready_note.py`, `superleader/land_gate.py`, `burst/KIT_PREAMBLE.txt`.
- First builder step (follow-up row): in the `terminal_class` work (`done-taxonomy-1210.md:227-241`), add the F1-F4 DECIDED form split — land-form DECIDED without LANDED must read directive-pending, never closed-empty — red tests first.
- **File:** `studies/decided-land-precedence-1210.md` (new, this row only, delivered as READY-PATCH in `tests/test_decided_land_precedence_1210.py`)
- **Check:** `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/decided-land-precedence-1210.md`; `python3 tools/study_freshness_check.py studies/decided-land-precedence-1210.md`; `python3 -m pytest -q`

## Check lines

Recorded after the checks run on this branch; outputs quoted verbatim in the READY note for this row.

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/decided-land-precedence-1210.md` -> `25` (exit 0; >= 5 required; 8 dated source rows in the Sources table).
- Freshness: `python3 tools/study_freshness_check.py studies/decided-land-precedence-1210.md` -> `studies/decided-land-precedence-1210.md: dated=20 oldest=2026-12-08 reference=2026-12-11` (exit 0; no STALE line).
- Full suite: `python3 -m pytest -q` -> `4351 passed, 4 skipped, 224 xfailed in 125.49s (0:02:05)` (exit 0; this row adds no production code).
- Tree state: commit diff vs base lists only `tests/test_decided_land_precedence_1210.py` (the READY-PATCH delivery file); the pre-existing harness `opencode.json` edit in this worktree is environment state and is never staged, and no `GATES.md` is committed.

## FILES

- studies/decided-land-precedence-1210.md (new)

## READY (row t_2612110222040ea70c)

READY burst/t_2612110222040ea70c - sha and CHECK output in the row note for this commit; branch pushed by the supervisor.
'''
# --- END studies/decided-land-precedence-1210.md (READY-PATCH) ---


def test_embedded_study_passes_brief_check_shape():
    """Brief CHECK shape: >=5 lines carrying a YYYY-MM-DD date."""
    hits = [ln for ln in STUDY_TEXT.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(hits) >= 5


def test_sources_table_has_at_least_five_dated_rows():
    """Sources table carries >=5 dated rows (8 claimed)."""
    section = STUDY_TEXT.split("## Sources", 1)[1].split("## Proven math", 1)[0]
    rows = [ln for ln in section.splitlines()
            if re.search(r"2026-12-11|2026-12-10|2026-12-09|2026-12-08", ln)]
    assert len(rows) >= 8


def test_interval_bounds_recomputed():
    """Lag bounds recomputed from the stated windows (bounds only)."""
    from datetime import datetime

    fmt = "%Y-%m-%d %H:%M:%SZ"

    def span(a, b):
        return (datetime.strptime(b, fmt) - datetime.strptime(a, fmt)).total_seconds()

    # git36: HELP -> DECIDED -> LANDED point lags inside the E1 bounds.
    assert span("2026-12-10 23:56:10Z", "2026-12-11 00:06:55Z") == 645
    assert span("2026-12-11 00:06:55Z", "2026-12-11 00:17:08Z") == 613
    # E1 unlabelled-pairing bounds: min 602 s, max 652 s.
    assert span("2026-12-11 00:07:06Z", "2026-12-11 00:17:08Z") == 602
    assert span("2026-12-11 00:06:55Z", "2026-12-11 00:17:47Z") == 652
    # E1/E4 windows are 1 s apart; E4 span is 3 s.
    assert span("2026-12-11 00:07:06Z", "2026-12-11 00:07:07Z") == 1
    assert span("2026-12-11 00:07:07Z", "2026-12-11 00:07:10Z") == 3
    assert "10m02s" in STUDY_TEXT and "10m52s" in STUDY_TEXT


def test_recipe_totals_and_winner_first():
    """Ranking arithmetic recomputed; winner A first, no other winner claim."""
    a = 5 * .35 + 4 * .25 + 5 * .20 + 5 * .20
    b = 2 * .35 + 5 * .25 + 3 * .20 + 1 * .20
    c = 1 * .35 + 5 * .25 + 3 * .20 + 1 * .20
    d = 2 * .35 + 2 * .25 + 2 * .20 + 2 * .20
    assert (round(a, 2), round(b, 2), round(c, 2), round(d, 2)) == (4.75, 2.75, 2.40, 2.00)
    assert "**4.75**" in STUDY_TEXT
    assert STUDY_TEXT.index("**Winner: Option A") > STUDY_TEXT.index("## Ranked reading")


def test_study_note_and_prior_work_present():
    """Five-part STUDY note plus named predecessors and plain-path FILES."""
    for part in ("ASKS", "BEST", "DATA", "PLAN", "DONE-10/10"):
        assert part in STUDY_TEXT
    for prior in ("help-release-outcomes-1210.md", "done-taxonomy-1210.md",
                  "wave-landing-order-1210.md", "sweep-precedence-outcomes-1210.md"):
        assert prior in STUDY_TEXT
    assert "- studies/decided-land-precedence-1210.md (new)" in STUDY_TEXT
    assert "t_2612110222040ea70c" in STUDY_TEXT


def test_files_of_root_cause_measured_live():
    """Root cause, measured live: claimed set never holds the allocated path."""
    prose = ("## FILES\nOne file per seat as allocated above "
             "(studies/<slug>.md per allocation list).\n")
    assert files_of(prose) == [chr(79) + "ne"]  # first prose token
    bullet = "## FILES\n- git19 -> studies/decided-land-precedence-1210.md\n"
    assert files_of(bullet) == ["git19"]
    plain = "## FILES\n- studies/decided-land-precedence-1210.md\n"
    assert files_of(plain) == ["studies/decided-land-precedence-1210.md"]
    # The embedded study must state this measured ground (FIX-round patch).
    assert "['One']" in STUDY_TEXT and "['git19']" in STUDY_TEXT
    assert "tests/test_decided_land_precedence_1210.py" in STUDY_TEXT
    assert "0c1b1ad" in STUDY_TEXT


def test_no_leak_literal_in_embedded_study():
    """No email-shaped or home-path literal ships in the study text."""
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    """Landed-file pin: after READY-PATCH lands, xfail goes XPASS(strict)."""
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
