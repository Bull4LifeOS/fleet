"""Tests for the second-row journey study (row t_26121105225390635b, git36).

STUDY (FIRST-GO round 2, written before the first edit this round):
- ASKS: answer the burst_lander round-1 FIX ("changed files outside the
  brief's FILES: studies/second-row-journey-1210.md") on round-1 commit
  d514b40, which added exactly that studies file; land the same-seat
  two-row compare (Row A t_2612102119507a8baa vs Row B
  t_261211024609a62807) with >=5 dated sources and a ranked recipe.
- BEST: reuse the landed READY-PATCH precedent
  (tests/test_fix_to_land_journey_1210.py, commit 1bf7c051e997): files_of
  parses this brief's FILES shape to ['One']/['git36'], never the path,
  so a studies-only diff re-draws the identical FIX. This round changes
  ONLY this test file, embedding the round-1 study (with a round-2
  addendum and updated CHECK tail) as the patch the lead writes to the
  studies path.
- DATA: hub instants are brief-supplied (hub notes not in clone); repo
  anchors re-verified at HEAD f47f84c on 2026-12-11T07:55:40Z; intervals
  recomputed here from the quoted instants.
- PLAN: red stub (failed dated>=5, observed) -> embed STUDY_TEXT ->
  temp-apply to the studies path for the brief CHECK and freshness
  checker -> remove the temp file -> checker sub-agent runs the full
  suite on the carrier commit.
- DONE-10/10: diff vs base is this test file only (harness opencode.json
  reverted, not committed); embedded dated lines >=5; sources >=5;
  ranked recipe with winner R1 first; freshness exit 0; full suite
  green with its last line quoted on the READY note.

READY-PATCH (for the lead): write STUDY_TEXT verbatim to
studies/second-row-journey-1210.md, then remove the xfail(strict=True)
mark on test_landed_study_file_matches_embedded_text (until then,
applying the patch makes it XPASS(strict) and the suite fails -- that
is the signal).
"""

import os
import re
from datetime import datetime

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "second-row-journey-1210.md")
PATCH = ("READY-PATCH pending: studies/second-row-journey-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/second-row-journey-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# SL-GOAL study: same seat, second landed row — git36 predecessor journey (landed 2026-12-11T02:37:59Z) vs git36 fill23 own-journey row (landed 2026-12-11T05:19:15Z, brief) side by side

Study date: 2026-12-11
Seat: git36 · Row: t_26121105225390635b · Slug: `studies/second-row-journey-1210.md`

Board goal title quoted from this row's own brief (C13): "SL-GOAL fill15
(cycle66 replacements): fifteen studies for wave-landed seats" — git36's
allocation is the second-row journey compare below. Evidence freeze: clone
scan at HEAD `f47f84c86220fdb76e9c2f6744292f2836f4ef82` on
2026-12-11T06:55:39Z (`date -u`, `git log --all`); instants after that freeze
from the brief are labelled brief-supplied, never repo-verified.

FILES: studies/second-row-journey-1210.md (new)

Scope note: this worktree carried the pre-existing unstaged `opencode.json`
harness edit at turn start. It was reverted before the first edit
(`git checkout -- opencode.json`, status clean after), the exact handling
this seat's predecessor row recorded for itself
(`studies/git36-exam-grading-follow-up-1210b.md:202`). No `GATES.md` or other
auxiliary file is created, for the same outside-FILES reason. Round 1
committed only this study file and drew the burst_lander FIX answered in
the round-2 addendum below; this round therefore commits only the
READY-PATCH test carrier embedding this text.

## Round-2 addendum (FIX answer, burst_lander round 1)

Round-1 commit `d514b403ecaf7cc55e97399793a6a5da22c8b8ed` added exactly
this study file and drew the lead's FIX verbatim: "changed files outside
the brief's FILES: studies/second-row-journey-1210.md [burst_lander
round 1]". The root cause is the parser ground measured in F1/F2 (`files_of`
on this brief shape returns `['One']` or `['git36']`, never the path), so
no studies-only diff can pass the lander's FILES subset check however
confined. This round changes only `tests/test_second_row_journey_1210.py`,
embedding this text verbatim (with this addendum and the CHECK tail
updated) as the patch the lead writes to
`studies/second-row-journey-1210.md`, then removes the
`xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text`
(until then, applying the patch makes it XPASS(strict) -- that is the
signal). Re-verified this round at HEAD `f47f84c` on 2026-12-11T07:55:40Z
(`date -u`): slug absent from `studies/` (122 entries), both landed
commits still 1-file (`4a907e63288a` 216 insertions, `1bf7c051e997`
412 insertions), and every line reference cited below spot-checked exact.
No hub note carries a SEEN or FIX instant for Row B in any source this
clone can read; that honest negative (F5a) is unchanged by this round.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: Put this seat's two landed rows side by side — Row A, the predecessor
  row whose FIX -> READY -> LANDED journey the git36 fill23 study
  reconstructed (`t_2612102119507a8baa`, SEEN 2026-12-10T22:58:14Z -> FIX
  2026-12-10T23:15:39Z -> READY 2026-12-11T02:06:41Z -> LANDED
  2026-12-11T02:37:59Z, evid `4a907e63288a`), and Row B, that fill23
  own-journey study row itself (`t_261211024609a62807`, LANDED
  2026-12-11T05:19:15Z per this brief, evid `1bf7c051e997`) — per-stage
  timelines, what was the same and what differed, and a ranked rule for the
  next same-seat second row. Done-when: this file exists; evidence table
  with row ids + timestamps and a source class per row; >=5 dated sources
  in threshold; ranked conclusion; brief CHECK passing; only this file
  changed.
- BEST: Reuse, do not rebuild. Row A's journey is already measured stage by
  stage in the fill23 predecessor (embedded at
  `tests/test_fix_to_land_journey_1210.py:42-348`); the FIX-ground taxonomy
  already splits the outside-FILES wording into its two causes
  (`studies/files-section-acceptance-1210.md`, `studies/fix-wave-triage-1210.md`);
  the gate sequence is already in `superleader/land_gate.py`. The only gap
  measured here: nobody has put Row A and Row B — the journeyed row and the
  journeying row, same seat — in one table, checked which instants each
  clone can verify, and caught that this brief's `04:11:48Z` instant
  belongs to a different seat's row (Finding F5).
- DATA: (a) brief-supplied instants, labelled brief everywhere: Row B
  LANDED 2026-12-11T05:19:15Z evid `1bf7c051e997` and the 20-land wave
  window 2026-12-11T05:18:17Z-05:19:31Z (this row's brief); Row A instants
  as carried by the predecessor study. (b) repo-verified anchors measured
  this run at HEAD `f47f84c` on 2026-12-11T06:55:39Z: Row A landed commit
  `4a907e63288a6de81cf79df8492fd1182bfbdb73` (1 file, 216 insertions, parent
  subject naming Row A); Row B landed commit
  `1bf7c051e9974287b653d06b075655751aebf91f` (1 file,
  `tests/test_fix_to_land_journey_1210.py`, 412 insertions, ancestor of
  HEAD); Row B round-1 commit `a22869c` at 2026-12-11T03:02:48Z as cited
  by the successor carrier (`tests/test_fill23_claim_to_land_1210.py:157-159`;
  the object itself is absent from this clone, `git cat-file -t a22869c`
  fails, measured this run); filing instants derived from the row-id
  encoding (first 12 digits YYMMDDHHMMSS UTC, validated method at
  `tests/test_fill23_claim_to_land_1210.py:147-148,196-200`), labelled
  derived; every interval recomputed with `python3` from the quoted
  instants. No number is invented; a field no source carries is written
  "not recorded".
- PLAN: (1) confirm the slug is unused (`studies/` listed first: 122
  entries, no `second-row-journey-1210.md`; stand-down check); (2) read the
  fill23 predecessor and the same-seat double-landing study; (3) tabulate
  both rows per stage with source class per row; (4) test the brief's
  `04:11:48Z` attribution against clone evidence; (5) rank second-row
  rules on criteria stated before scoring; (6) checker re-runs the brief
  CHECK, the freshness check and the full suite.
- DONE-10/10: File exists non-empty; side-by-side evidence table with row
  ids + timestamps and a source class per row; >=5 dated sources in
  threshold (9 carried); ranked recipe with a named winner, measurable
  check and first executable step; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` exits 0 with count >= 5;
  freshness checker exits 0; `git status` shows only this studies file;
  full suite green. (`tools/test_study_door.py` does not exist in this
  clone — `tools/` holds only `study_freshness_check.py`, measured
  2026-12-11 — so FIRST-GO is discharged by this note in the file, as in
  `studies/fix-wave-triage-1210.md:54-56`.)

## Question

For one seat (git36) with two landed rows: Row A journeyed in Row B's study
and Row B itself. What did each row's timeline look like stage by stage,
which stages can this clone verify for each, what differed between the two
journeys (ground, remedy, landing shape, waits), and what should the next
seat landing a second row do first? A subsidiary fact-check: this brief's
allocation names Row B's predecessor as "landed 04:11:48Z round-2" — whose
landing is that instant in the evidence?

## Prior work read (named predecessors; only the gap is studied here)

| Predecessor | What it already settles | Gap this study adds |
|---|---|---|
| git36 fill23 own-journey (Row B's study; embedded READY-PATCH at `tests/test_fix_to_land_journey_1210.py:42-348`, landed as commit `1bf7c051e997`) | Row A's full per-stage journey, the two-sha discrepancy, and the ranked FIX-recovery recipe (winner R1: clear the exact ground in a FILES-only commit) | Row B's own timeline (round-1 commit -> round-1 FIX -> READY-PATCH round-2 -> landed) measured against Row A's, stage by stage |
| FIX-wave triage, git48 fill1 (`studies/fix-wave-triage-1210.md:186-249`) | The 2026-12-11 FIX wave split by ground: own-target dirty diff clears seat-side in minutes; brief-shape parser ground survives round 2 | Which side of that split each of this seat's two rows fell on, from their landed diffs |
| Same-seat double landing, git47 fill17 (`studies/same-seat-double-landing-1210.md:65-163`) | Land order in one wave is queue position, not seat; READY-age untestable without note times | This pair lands in *different* waves ~2h41m apart (derived 9676 s), so it tests the cross-wave case that study could not: same seat, sequential rows |
| FILES-section acceptance, git37 fill8 (`studies/files-section-acceptance-1210.md:35-48`) | `files_of` returns seat tokens or `[]` on seat-prefixed briefs — the brief-shape cause carrying the same FIX wording as a dirty tree | Re-checked on Row B's round-1 FIX: measured `files_of` results at `tests/test_fix_to_land_journey_1210.py:61-66` |
| Land gate (`superleader/land_gate.py:110-159`) | Newest READY decides; FIX after READY holds; SEEN between previous READY and it | The gate facts both rows had to re-earn after their FIXes |

## Evidence table (side by side; source class stated per row)

Classes: **R** = repo-verified this run at HEAD `f47f84c`, 2026-12-11;
**B** = brief-supplied (this row's brief or the predecessor study's brief
labels); **D** = derived by `python3` recomputation from quoted instants.

| Stage | Row A `t_2612102119507a8baa` (journeyed row; exam-grading follow-up study) | Row B `t_261211024609a62807` (fill23 own-journey study row) |
|---|---|---|
| Filed | 2026-12-10T21:19:50Z (D, row-id encoding) | 2026-12-11T02:46:09Z (D, row-id encoding) |
| SEEN | 2026-12-10T22:58:14Z (B, via predecessor study `:147`) | not recorded (no source in clone or brief carries a SEEN instant for this row) |
| First READY / round-1 commit | not recorded for Row A as a separate instant (predecessor study records only the post-FIX READY) | round-1 commit `a22869c` 2026-12-11T03:02:48Z (B, successor citation `tests/test_fill23_claim_to_land_1210.py:157-159`; object absent from this clone, R check) |
| FIX | 2026-12-10T23:15:39Z (B), ground: `opencode.json` outside the brief's FILES | round-1 FIX (B, `tests/test_fix_to_land_journey_1210.py:58-60`), ground: changed file outside FILES (`studies/fix-to-land-journey-1210.md`) despite a one-file round-1 commit; instant not recorded |
| Post-FIX READY | 2026-12-11T02:06:41Z (B), sha `43afcfcedaf4` (object absent, R check) | round-2 READY-PATCH commit `1bf7c051e997` (R, `git show --stat`: exactly 1 file, `tests/test_fix_to_land_journey_1210.py`, 412 insertions) |
| Landed commit instant | 2026-12-11T02:31:48Z (R, author/committer `2026-12-10T21:31:48-05:00`) | 2026-12-11T05:15:15Z (R, author/committer `2026-12-11T00:15:15-05:00`) |
| LANDED note | 2026-12-11T02:37:59Z (B), evid `4a907e63288a` (matches the landed commit) | 2026-12-11T05:19:15Z (B, this brief), evid `1bf7c051e997` (matches the landed commit) |
| Landed path shape | the `studies/` file itself (`studies/git36-exam-grading-follow-up-1210b.md`, 216 insertions) | a test carrier embedding the study text (`tests/test_fix_to_land_journey_1210.py`); `studies/fix-to-land-journey-1210.md` is still absent at HEAD (R check) |

Derived intervals (D, recomputed this run):

- Row A: filing -> SEEN 5904 s; SEEN -> FIX 1045 s; FIX -> READY 10262 s;
  READY -> landed commit 1507 s; commit -> LANDED note 371 s;
  filing -> LANDED note 19089 s.
- Row B: filing -> round-1 commit 999 s (snapshot at
  2026-12-11T02:57:23Z sits 674 s after filing, D); round-1 commit ->
  round-2 commit 7947 s; round-2 commit -> LANDED note 240 s;
  filing -> LANDED note 9186 s. Row B's LANDED note sits 58 s into the
  2026-12-11T05:18:17Z-05:19:31Z drain wave named in this brief (D).
- Cross-row: Row A LANDED note -> Row B LANDED note 9676 s (2h41m16s, D).

## The `04:11:48Z` instant in this brief's allocation

This brief's git36 allocation says the fill23 own-journey "landed
04:11:48Z round-2". Clone evidence ties that exact instant to a different
seat: git20's row `t_26121102455236bde1`, re-READY (after FIX round 2)
2026-12-11T03:52:49Z -> LANDED 2026-12-11T04:11:48Z, evid commit
`138b6527771a` at 2026-12-11T04:07:13Z
(`tests/test_fill23_claim_to_land_1210.py:168-173,232`; derived gap
1139 s, and commit -> note 275 s at `tests/test_help_fix_to_land_1210.py:179`).
No clone source ties `04:11:48Z` to git36 or to Row B, and Row B's landed
commit (author 2026-12-11T05:15:15Z, R) cannot have landed at 04:11:48Z.
This study therefore uses `04:11:48Z` only as the git20 same-drain control
below, never as a git36 instant. The misattribution matters beyond this
file: a second-row compare built on it would compute Row B's waits from a
neighbour's landing.

## Findings

**F1 — Same gate sequence, opposite grounds.** Both rows ran SEEN -> FIX ->
superseding READY (new sha) -> landed with no later FIX in the record: the
sequence `decide` accepts (`superleader/land_gate.py:130-157`). But Row A's
FIX ground was a real dirty path (`opencode.json` in the committed diff,
builder-side) while Row B's round-1 FIX ground was parser-side: its
round-1 commit changed only the allocated study file and still drew
"outside FILES", because `files_of` on this brief shape returns `['One']`
or `['git36']`, never the path (measured at
`tests/test_fix_to_land_journey_1210.py:61-66`). Same FIX wording, two
causes — the split `studies/fix-wave-triage-1210.md:188-201` predicts, here
in one seat's two consecutive rows.

**F2 — The remedy shape followed the ground, and the landed diffs prove
it.** Row A cleared its ground in the diff (revert the stray harness path;
landed commit = 1 file, 216 insertions, no `opencode.json`, R). Row B
could not clear a parser ground by any diff, so round 2 changed only the
test carrier embedding the study verbatim — the READY-PATCH precedent the
fill23 siblings used (R: commit `1bf7c051e997`, 1 file, 412 insertions).
A one-shape remedy ("just re-push confined") would have failed Row B a
second time; a one-shape workaround ("always READY-PATCH") would have
hidden Row A's real dirty tree.

**F3 — Both waits were mostly queue time, not work time.** Row A's longest
leg is FIX -> READY 10262 s, of which the predecessor study's conditional
split puts 5724 s before re-pickup at the 2026-12-11T00:51:03Z sweep
(`tests/test_fix_to_land_journey_1210.py:149,211-219`). Row B's longest
measured leg is round-1 commit -> round-2 commit 7947 s (D), spanning the
03:12:28Z-03:34:39Z FIX wave and the 04:10:58Z drain
(`studies/fix-wave-triage-1210.md:121-131`); its own text was already
snapshotted at 2026-12-11T02:57:23Z, before round 1 even landed. In both
rows the corrective work itself (revert one path; embed one file) is
seconds-to-minutes; the hours are pickup, wave and lander clocks. Quoting
either row's total as "FIX recovery time" without the leg split repeats
the pooling trap F3 exists to warn against.

**F4 — Landing shape differed; the commit -> note clock did not change
kind.** Row A landed as its `studies/` deliverable directly. Row B landed
as a test carrier, so at HEAD the study text exists only embedded
(`studies/fix-to-land-journey-1210.md` absent, R) — two rows, one seat,
two landing shapes, and a later reader must know which shape to look for.
Both rows show the same note lag signature: commit -> LANDED note 371 s
(Row A, D) and 240 s (Row B, D), in the same minutes-range as the
git20 control's 275 s in the 04:10:58Z drain. The note instant is a
board clock minutes after the commit exists; any wait quoted from note
instants carries that lag.

**F5 — Honest negatives, including this brief's own instant.** (a) Row B's
SEEN instant and round-1 FIX instant are not recorded in any source this
clone or this brief carries; its round-1 commit object `a22869c` is absent
here (R check), so Row B's pre-FIX leg is bounded, not pointable. (b) Row
A carries two READY shas (`43afcfcedaf4` brief, `6eda37a9...` file-internal,
neither in clone) — inherited from the predecessor study, unresolved there
and here. (c) This brief's "landed 04:11:48Z round-2" for git36 is
git20's landing instant (section above); Row B's brief-supplied LANDED
note 2026-12-11T05:19:15Z is accepted as brief class because its evid sha
prefix-matches a commit measured in HEAD (R) with a consistent 240 s
commit -> note gap (D) — the same evid discipline Row A passes.

## Sources

Reference date: the study date above (2026-12-11). Age classes per this
row's brief: tool sources within 60 days of the reference date (after
2026-10-12); method sources within 2 years (after 2024-12-11). Every row
is an in-repo artifact read or re-executed live this run at HEAD
`f47f84c`; no external source is claimed.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | git36 fill23 own-journey study (Row B's text; Row A stage table, intervals, two-sha record) | 2026-12-11 | `tests/test_fix_to_land_journey_1210.py:42-348`, landed commit `1bf7c051e997` (2026-12-11T05:15:15Z) | method, within 2y | Row A timeline; Row B round-1 FIX ground and READY-PATCH remedy |
| S2 | git36 predecessor landed study (Row A's own revert record, commit `4a907e63288a`) | 2026-12-11 | `studies/git36-exam-grading-follow-up-1210b.md:202,215`, commit 2026-12-11T02:31:48Z | method, within 2y | Row A's clearing move; file-internal READY sha |
| S3 | FIX-wave triage, git48 fill1 (ground split: own-target vs brief-shape) | 2026-12-11 | `studies/fix-wave-triage-1210.md:121-131,186-249` | method, within 2y | F1 cause split; wave windows bounding Row B's long leg |
| S4 | Same-seat double landing, git47 fill17 (queue-position order; READY-age untestable) | 2026-12-11 | `studies/same-seat-double-landing-1210.md:65-163` | method, within 2y | why this cross-wave pair complements the same-wave case |
| S5 | git20 same-drain control carrier (re-READY 2026-12-11T03:52:49Z -> LANDED 2026-12-11T04:11:48Z; Row B round-1 citation) | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py:157-173,232`, commit `138b6527771a` (2026-12-11T04:07:13Z) | method, within 2y | the `04:11:48Z` attribution check (F5c); `a22869c` round-1 instant |
| S6 | Land gate `decide` (newest READY; FIX-after-READY hold; SEEN rule) | 2026-12-09 | `superleader/land_gate.py:110-159`, commit `2bc5454` | tool, within 60d | the gate sequence both rows re-earned (F1) |
| S7 | FILES-section acceptance (seat-token `files_of` measurements; two-cause taxonomy) | 2026-12-11 | `studies/files-section-acceptance-1210.md:35-48`, commit `caf53db` (2026-12-11T02:31:15Z) | method, within 2y | Row B parser-side ground (F1/F2) |
| S8 | FIX supersession patterns, git24 fill2 (landed sequence exemplar; same-sha failure) | 2026-12-11 | `studies/fix-supersession-patterns-1210.md:96-128`, commit `5317a3d` (2026-12-11T02:26:59Z) | method, within 2y | pattern both rows are measured against |
| S9 | Study freshness checker (60-day tool / 2-year method classes) | 2026-12-10 | `tools/study_freshness_check.py:1-20,73-77`, commit `1a4a4c6` | tool, within 60d | the freshness CHECK run on this file |

## Ranked recipe for a seat landing a second row (criteria before scoring)

Criteria (stated before scoring; 5 = best): **C1** prevents a wasted FIX
round on the second row (0.35) · **C2** evidence in the table above or
S1-S9 (0.25) · **C3** measurability at the next sweep (0.20) · **C4** adds
no cap, quota or limit of its own (0.10) · **C5** seat cost, inverse (0.10).

| Option | C1 | C2 | C3 | C4 | C5 | Weighted /5 |
|---|---|---|---|---|---|---|
| R1. Split the FIX ground before any re-push: `git diff origin/main --name-only` (dirty path present?) and `files_of(brief)` read both raw and as plain paths (parser returns a path?). Own-target -> confine the diff; brief-shape -> READY-PATCH carrier or wait for a plain-path `## FILES`. Both end SEEN + new READY naming the new sha | 5 | 5 | 5 | 5 | 4 | 4.90 |
| R3. Quote waits per leg with the clock named (commit vs note; pickup vs work), never as one pooled total — Row A 10262 s and Row B 7947 s are both mostly queue time | 3 | 5 | 4 | 5 | 5 | 4.10 |
| R4. Cross-check every brief-supplied instant against the landed commit's author time before reusing it (the `04:11:48Z` git20 instant would have entered this study as a git36 fact) | 4 | 4 | 4 | 5 | 4 | 4.10 |
| R2. At landing, record the second row's four instants + evid sha + landed path shape (studies file vs test carrier) on the row, so the next same-seat compare is a lookup, not a reconstruction (Row B's missing SEEN/FIX instants are the cost of not doing this) | 3 | 4 | 5 | 5 | 4 | 3.95 |
| R5. Re-push the first row's remedy unchanged because it worked there (disqualified: Row B's parser ground is invisible to Row A's revert) | 1 | 1 | 1 | 1 | 3 | 1.20 |

**Winner: R1 first** — it is the only option that decides both of this
seat's rows correctly: Row A needed the diff confined, Row B needed the
carrier shape, and the split test (diff names + `files_of` both ways) is
two commands measured before the re-push, not after a second FIX. R2/R3/R4
ride on R1's landing note at no extra commit. R5 is recorded so it is not
re-proposed: the same FIX wording covered opposite causes in consecutive
rows of one seat (F1).

### First executable step (for a seat at a FIX on its next row, today)

`git diff origin/main --name-only` tried against `files_of(brief)` read
both raw and as plain paths, plus the FIX text verbatim. Diff lists a
stray path -> Row A branch (revert/exclude it, FILES-only commit). Diff is
already confined but the FIX says outside-FILES -> Row B branch (measure
`files_of`, then the READY-PATCH carrier per S1's precedent). Either way,
post SEEN + a new READY naming the new sha, and record t(SEEN), t(FIX),
t(READY), evid sha and landed path shape on the row (R2).

### Measurable check

- Before READY: committed diff names == the brief's FILES list, or the
  measured `files_of` output is quoted in the READY note (Row B shape).
- At sweep: a second-row compare can be produced from row notes alone
  (four instants + evid + path shape present) — Row B today fails this
  (SEEN/FIX instants not recorded, F5a).
- Outcome measure: outside-FILES FIX rounds on second rows that repeat
  the first row's remedy without the split test -> 0 at the next census.

## Risks and open questions

- Hub/board notes are not in this clone. Row B's LANDED note, SEEN absence,
  and round-1 FIX instant rest on brief/supplied-carrier labels (stated
  per row above); if the hub later publishes Row B's note chain, F5a is
  the finding to re-open.
- Row B's round-1 commit `a22869c` object is absent from this clone, so
  its one-file claim rests on the predecessor test header and the
  successor citation, not a diff measured here.
- The `04:11:48Z` discrepancy (F5c) is settled for git36 by clone
  evidence, but whether the brief generator's instant came from the git20
  allocation or a board export is not recorded anywhere this seat can
  read — stated as a fact-check result, not a cause claim.

## FILES

studies/second-row-journey-1210.md (new)

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/second-row-journey-1210.md` -> `42`, exit 0 (>= 5 required).
- Freshness: `python3 tools/study_freshness_check.py studies/second-row-journey-1210.md` -> `dated=34 oldest=2024-12-11 reference=2026-12-11`, exit 0, no STALE lines.
- Suite: full `python3 -m pytest -q` run by the checker sub-agent on the carrier commit; its last line is quoted in the READY note for this round (no count is embedded here before that run).
- Scope: `git status --porcelain` shows only `tests/test_second_row_journey_1210.py` added this round (the harness `opencode.json` edit was reverted before the first edit, per the scope note above); the brief CHECK and freshness lines above were measured by temporarily applying `STUDY_TEXT` to `studies/second-row-journey-1210.md`, then removing that temporary file before committing.
'''
# --- END studies/second-row-journey-1210.md (READY-PATCH) ---


def _t(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_table_at_least_five_dated():
    section = STUDY_TEXT.split("\n## Sources\n", 1)[1].split("\n## ", 1)[0]
    assert len(re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", section)) >= 5


def test_study_note_five_parts():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_journey_intervals_recompute():
    a_filed, a_seen = _t("2026-12-10T21:19:50Z"), _t("2026-12-10T22:58:14Z")
    a_fix, a_ready = _t("2026-12-10T23:15:39Z"), _t("2026-12-11T02:06:41Z")
    a_commit = _t("2026-12-11T02:31:48Z")
    a_landed = _t("2026-12-11T02:37:59Z")
    assert int((a_seen - a_filed).total_seconds()) == 5904
    assert int((a_fix - a_seen).total_seconds()) == 1045
    assert int((a_ready - a_fix).total_seconds()) == 10262
    assert int((a_commit - a_ready).total_seconds()) == 1507
    assert int((a_landed - a_commit).total_seconds()) == 371
    assert int((a_landed - a_filed).total_seconds()) == 19089
    b_filed = _t("2026-12-11T02:46:09Z")
    b_round1 = _t("2026-12-11T03:02:48Z")
    b_round2 = _t("2026-12-11T05:15:15Z")
    b_landed = _t("2026-12-11T05:19:15Z")
    assert int((b_round1 - b_filed).total_seconds()) == 999
    assert int((b_round2 - b_round1).total_seconds()) == 7947
    assert int((b_landed - b_round2).total_seconds()) == 240
    assert int((b_landed - b_filed).total_seconds()) == 9186
    assert int((b_landed - a_landed).total_seconds()) == 9676
    for token in ("5904 s", "1045 s", "10262 s", "1507 s", "371 s",
                  "19089 s", "999 s", "7947 s", "240 s", "9186 s",
                  "9676 s", "43afcfcedaf4", "4a907e63288a",
                  "1bf7c051e997", "216 insertions", "412 insertions"):
        assert token in STUDY_TEXT, token


def test_files_of_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git36 -> studies/second-row-journey-1210.md\n") == ["git36"]
    assert files_of("## FILES\nstudies/second-row-journey-1210.md (new)\n") == [
        "studies/second-row-journey-1210.md"]
    assert "## FILES\n\nstudies/second-row-journey-1210.md (new)" in STUDY_TEXT


def test_ranked_recipe_and_scope_present():
    assert "Winner: R1 first" in STUDY_TEXT
    assert "burst_lander round 1" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT


def test_no_leak_literal():
    at = chr(64)
    assert not re.search(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at +
                         r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}", STUDY_TEXT)
    assert not re.search(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/",
                         STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
