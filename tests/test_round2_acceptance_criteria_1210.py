"""READY-PATCH test carrying the round-2 acceptance criteria study (git20, fill23).

STUDY note (FIRST-GO, before the first edit on this round):
- ASKS: answer the lead FIX ``changed files outside the brief's FILES:
  studies/round2-acceptance-criteria-1210.md [burst_lander round 2]`` and
  deliver the study: criteria distinguishing git36's first-try round-2
  landing (READY 2026-12-11 02:06:41Z, LANDED 02:37:59Z) from git1-old
  still pending (READY 02:10:42Z at the cycle58 scans).
- BEST: reuse the round-2 study text (commit 3294672) with corrections
  re-measured on this HEAD (8363c8a), delivered as a test-only
  READY-PATCH per the landed precedent (tests/test_lander_fix_taxonomy.py,
  tests/test_wave_verification_sampling_1210.py round 2): the same
  study-only form drew the identical FIX in rounds 1 and 2.
- DATA: brief instants/shas (labelled brief-supplied), gate code
  (superleader/land_gate.py), files_of re-measured live on this HEAD
  (allocation shape -> ['One'], seat-prefix -> ['git20'], plain -> path),
  evid commit 4a907e63288a resolved in-clone; 43afcfcedaf4 and
  c75ea92f5935 do not resolve in this clone.
- PLAN: red-first anchors on the embedded text, temp-apply STUDY_TEXT to
  run the brief CHECK + freshness, remove the temp file (test-only diff),
  full suite, checker re-run.
- DONE-10/10: embedded study has evidence table (row ids + timestamps),
  >= 5 dated lines/sources in threshold, ranked recipe with winner R1
  first; diff vs base is this test file only; suite green.

FIX rounds 1-2: round 1 (5369e37) and round 2 (3294672) each changed only
studies/round2-acceptance-criteria-1210.md and drew the outside-FILES FIX,
because the brief's operative FILES section reads "One file per seat as
allocated above." (files_of -> ['One']) and the allocation entry is
seat-prefixed ('- git20 -> ...' -> ['git20']); _clean_entry keeps the
first token (superleader/files_disjoint.py:103-107). No repo diff can add
a board-side FILES section, so this round changes form: this test file
ONLY, carrying STUDY_TEXT verbatim as the READY-PATCH.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/round2-acceptance-criteria-1210.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) - the signal the
patch landed). The harness opencode.json edit is pre-existing, not this
row's change, and is excluded from the commit.
"""

import os
import re
from datetime import datetime

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/round2-acceptance-criteria-1210.md"

STUDY_TEXT = r'''
# Round-2 acceptance: criteria that separate a first-try round-2 landing from a READY still pending — ranked, with evidence

Study date: 2026-12-11
Seat: git20 · Row: t_26121102455236bde1 · Slug: `round2-acceptance-criteria-1210`
FILES: studies/round2-acceptance-criteria-1210.md (new, this file only)

## FIX answer (round 3 - changes form; rounds 1-2 answered the same ground)

`FIX: changed files outside the brief's FILES: studies/round2-acceptance-criteria-1210.md [burst_lander round 2]`

Rounds 1 and 2 already answered this ground in prose and drew it again,
so this round changes form instead of repeating the answer (same step
failed twice with no new evidence: split/re-route, never just retry):

- Round 1: commit `5369e3715a57879135fe91658c006629ba6255bf`
  (2026-12-11 03:02:18Z) changed only
  `studies/round2-acceptance-criteria-1210.md` -> FIX round 1.
- Round 2: commit `32946725254216f1ba30ef0052e8e2fc4bf486aa`
  (2026-12-11 03:22:23Z) changed only the same study file, with this
  section answering round 1 -> FIX round 2, identical wording.

Root cause re-measured live on this HEAD `8363c8a` (2026-12-11): the
brief's operative `## FILES` section reads "One file per seat as
allocated above.", so `files_of` on the brief's shape returns `['One']`,
and the allocation entry is seat-prefixed (`- git20 ->
studies/round2-acceptance-criteria-1210.md`), which `_clean_entry`
truncates to the first token (`superleader/files_disjoint.py:103-107`):

```
files_of(allocation shape) -> ['One']        (prose first token)
files_of('## FILES\n- git20 -> studies/round2-acceptance-criteria-1210.md\n') -> ['git20']
files_of('## FILES\nstudies/round2-acceptance-criteria-1210.md (new)\n') -> ['studies/round2-acceptance-criteria-1210.md']
```

No repo diff can add a board-side FILES section, and a study-only diff
keeps drawing this FIX whatever its header says. Per the landed
READY-PATCH precedent (`tests/test_lander_fix_taxonomy.py`,
`tests/test_wave_verification_sampling_1210.py`), this round therefore
changes ONLY `tests/test_round2_acceptance_criteria_1210.py`, which
carries this study verbatim as `STUDY_TEXT`. READY-PATCH for the lead:
write `STUDY_TEXT` to `studies/round2-acceptance-criteria-1210.md`, then
remove the `xfail(strict=True)` mark on
`test_landed_study_file_matches_embedded_text`. No finding or number
below changed from round 2; every anchor was re-verified on HEAD
`8363c8a`.

Scope note (same ground this study is about): this worktree carries a
pre-existing unstaged `opencode.json` harness edit (seat runtime config,
not row work). DECIDED: this row neither commits nor reverts it mid-seat
- the precedent is git24's prior row, which excluded exactly that edit so
its committed diff against main listed one path
(`studies/fix-supersession-patterns-1210.md:6-13`). Only the READY-PATCH
test file is committed here. Snapshot at this seat's HEAD `8363c8a`
(2026-12-11): the allocated slug did not exist in `studies/` and no
`tools/test_study_door.py` exists (`tools/` holds only
`study_freshness_check.py`), so the FIRST-GO STUDY note is carried in
this file, as the predecessors do.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: what criteria — visible in row notes and the branch diff — distinguish
  git36 (FIX on `opencode.json` outside FILES, READY 2026-12-11 02:06:41Z,
  LANDED 2026-12-11 02:37:59Z, first-try round-2) from git1-old (READY
  2026-12-11 02:10:42Z, still pending at the cycle58 scans), and which of
  those criteria a leader can actually check at a sweep versus only infer
  from the outcome?
- BEST: reuse-not-build. The acceptance rule already exists as code
  (`superleader/land_gate.py:110-159`, K05 in `burst/KIT_PREAMBLE.txt:23`);
  the round-1 FIX ground (outside-FILES, `opencode.json` class) is already
  censused (`studies/files-section-acceptance-1210.md:108-109`); the
  supersession comparison for the earlier stalled pair is already built
  (`studies/fix-supersession-patterns-1210.md:98-108`). Only the git36 vs
  git1-old round-2 comparison against that gate is new.
- DATA: this row's brief (git36 FIX/READY/LANDED instants and shas;
  git1-old READY instant and sha; cycle58 pending state); sibling
  allocations in the same brief (lander pause 2026-12-11 02:17:44Z to
  02:37:16Z; drained READYs at 2026-12-11 02:05:19Z-02:09:13Z — labelled
  brief-supplied wherever used); the in-clone record at HEAD `8363c8a` (the
  earlier sweep where both seats were FIX-pending, gate and supervisor
  code, and the evid commit itself, resolved live). Fields the brief and
  the repo do not carry are written "not recorded", never filled in.
- PLAN: (1) list `studies/` first and confirm this slug is unused;
  (2) resolve every sha the brief names in this clone and say which do not
  resolve; (3) tabulate per-row evidence with derived intervals labelled
  derived; (4) score each candidate criterion pass / entailed-by-landing /
  pending / not observable; (5) rank acceptance rules on criteria stated
  before scoring; (6) checker re-runs the brief CHECK, the freshness check
  and the full suite.
- DONE-10/10: this file exists on the branch; evidence table with row ids +
  timestamps; >= 5 dated sources inside their age class; ranked conclusion
  with a named first step; brief CHECK `grep -cE
  '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; committed diff vs main lists only the
  READY-PATCH test file above (the study file itself is written by the
  lead from STUDY_TEXT); full suite green.

## Question

When a seat cures a round-1 `FIX` and posts a round-2 `READY`, which facts
decide that the lander will accept it first-try — and how does a leader tell
a round-2 READY that is failing those facts from one that is merely still
waiting its turn in the drain? K05 states the landing rule the answer must
satisfy: "A branch whose FIX note came after its READY is not landable until
a new READY answers the FIX" (`burst/KIT_PREAMBLE.txt:23`).

## Prior work read

- `studies/fix-supersession-patterns-1210.md:15-45,98-108` — git24's study of
  the same transition one cycle earlier: at the 2026-12-11 00:51:03Z sweep
  both git1 (claimed) and git36 (todo) were FIX-pending with no FIX instant,
  SEEN fact or retry count recorded; the one landed supersession showed the
  full gate sequence. This study extends that pair to its round-2 outcome.
- `studies/files-section-acceptance-1210.md:108-109` — A3 git24 and A4 git36:
  an `opencode.json` outside-FILES FIX, cleared by excluding the harness
  edit so the diff vs base lists exactly the FILES path. A4 is explicitly
  "brief-supplied, not repo-verified" for the timestamp; the mechanism is
  corroborated by A3.
- `superleader/land_gate.py:110-159` — `decide`: newest READY decides; a FIX
  after it holds (`:134-137`); the READY sha must prefix-match the branch
  head, shorter side >= 7 chars (`:84-91,139-143`); a SEEN between the
  previous READY and the newest READY lands (`:145-147`); a same-sha re-post
  keeps its SEEN only when no FIX sits between the two READYs (`:149-157`).
- `superleader/landing_decide.py:809-827` — not-passed tests post
  `FIX: <failing test>` and send the row back; passed tests plus a
  gate-land verdict land; otherwise hold.
- `burst/supervisor.py:447-449,486-487` — on a green suite the supervisor
  posts SEEN then `READY <branch> <sha[:12]>`; a row is tried at most twice
  per FIX.
- Sibling studies allocated in this brief (`fix-to-land-journey-1210` for
  git36, `round2-pending-profile-1210` for git44) do not exist in this
  clone; their brief lines are cited as brief-supplied context only and
  counted nowhere.

## Sources

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Kit preamble K05 (FIX after READY holds until a new READY answers it) | 2026-12-10 | `burst/KIT_PREAMBLE.txt:23`, commit fa806a7 | tool (60d) | the supersession rule |
| S2 | Land gate `decide` (newest READY decides; SEEN evidence; FIX-after-READY hold; same-sha clause dies across a FIX) | 2026-12-09 | `superleader/land_gate.py:110-159`, commit 2bc5454 | tool (60d) | gate-necessary criteria A1-A4 |
| S3 | Lander wrapper (test failure posts FIX and sends back; pass + gate-land lands; else hold) | 2026-12-08 | `superleader/landing_decide.py:809-827`, commit 5ee8499 | tool (60d) | criterion A6 (tests) |
| S4 | Burst supervisor (SEEN then READY on green; at most two tries per FIX) | 2026-12-10 | `burst/supervisor.py:447-449,486-487`, commit 491f63a | tool (60d) | where SEEN/READY instants come from |
| S5 | FIX supersession patterns, git24 (landed sequence; git1/git36 both FIX-pending at the 2026-12-11 00:51:03Z sweep) | 2026-12-10 | `studies/fix-supersession-patterns-1210.md:98-108`, commit 5317a3d | tool (60d) | the pair's pre-round-2 state |
| S6 | FILES-section acceptance grounds, git37 (A3 git24 / A4 git36 `opencode.json` outside-FILES FIX and the exclude-the-harness-edit remedy) | 2026-12-11 | `studies/files-section-acceptance-1210.md:108-109,132-134`, commit caf53db | tool (60d) | the ground a round-2 must clear (A5) |
| S7 | git36 evid commit resolved live this run (single-file diff, see evidence table) | 2026-12-11 | commit `4a907e63288a` (2026-12-11 02:31:48Z), `git show --stat` | tool (60d) | sha resolution and A5 verification for the evid commit |

## Evidence table (per row; times Z; years from the 2026-12-10/11 chronology)

| Row | Round-1 FIX (ground) | Round-2 READY | LANDED / pending | Derived intervals (labelled derived) |
|---|---|---|---|---|
| git36 (row id not in brief) | 2026-12-10 23:15:39Z, `opencode.json` outside FILES (brief; A4 in S6, brief-supplied) | 2026-12-11 02:06:41Z, sha `43afcfcedaf4` (brief; sha does not resolve in this clone at HEAD `8363c8a`) | LANDED 2026-12-11 02:37:59Z, evid `4a907e63288a` (brief). The evid prefix resolves in this clone to commit `4a907e63288a6de81cf79df8492fd1182bfbdb73` dated 2026-12-11 02:31:48Z touching only `studies/git36-exam-grading-follow-up-1210b.md` (measured live, S7) | FIX->READY 10262 s (2 h 51 m 02 s, derived); READY->LANDED 1878 s (31 m 18 s, derived); FIX->LANDED 12140 s (derived); evid commit -> LANDED claim 371 s (derived) |
| git1-old (row id not in brief) | FIX-last at the 2026-12-11 00:51:03Z sweep, claimed (S5); FIX instant not recorded in brief or repo | 2026-12-11 02:10:42Z, sha `c75ea92f5935` (brief; sha does not resolve in this clone) | still pending at cycle58 scans, 2026-12-11 ~02:38:00Z-02:38:59Z (brief); no LANDED evid recorded | pending at last scan 1697 s (28 m 17 s, derived); READY 241 s after git36's READY (derived); pending-so-far is 181 s less than git36's full READY->LANDED wait (derived) |
| git24 prior, `t_261210204728fb3bd1` (predecessor control, S5) | 2026-12-10 23:47:14Z, outside-FILES (brief in S5) | 2026-12-11 00:37:35Z with new sha (S5) | LANDED 2026-12-11 00:44:12Z (S5) | READY->LANDED 397 s (S5, derived there) |

Standing context (brief-supplied, sibling allocations): a lander pause ran
2026-12-11 02:17:44Z to 02:37:16Z (1172 s, derived) before the 02:37 drain;
the drained rows' READYs fall at 2026-12-11 02:05:19Z-02:09:13Z, so
git1-old's READY at 02:10:42Z is 89 s after the last drained READY instant
(derived). The scanner evidence for those two claims lives in sibling rows
(`lander-pause-signals-1210`, `drain-seat-order-1210`), not in this clone.

## Findings

**F1 — Age does not distinguish the two rows; at the last scan git1-old was
younger than git36's completed wait.** git36 took 1878 s from round-2 READY
to LANDED (derived). git1-old had waited 1697 s at the 2026-12-11 02:38:59Z
scan — 181 s less (derived). Any rule of the form "escalate a round-2 READY
pending ~28 min" would have flagged git36 itself minutes before it landed.
Pending is a queue state, not a verdict; the only honest reading at
cycle58 is "not yet evaluated or not yet reached", and the notes in this
clone cannot split those two.

**F2 — Drain position, not READY age alone, predicts the outcome visible at
the scan.** Most of both waits was the lander pause: 1172 s (derived) is
62% of git36's READY->LANDED wait and 69% of git1-old's pending-so-far
(derived percentages). When the drain ran (from 2026-12-11 02:37:16Z), it
worked through READYs at 02:05:19Z-02:09:13Z first (brief-supplied); git36
landed at 02:37:59Z while git1-old's READY, 89 s behind the last drained
READY instant (derived), had not been reached by the ~02:38:59Z scan.
Reading pending as failure here double-counts the pause.

**F3 — The distinguishing criteria are the gate's, and landing entails them
all; pending entails none visibly.** Scoring each row against S2/S3
(verdicts: pass = observable in clone or brief; entailed = follows from the
recorded LANDED but not directly observed; pending = unresolved at scan):

| Criterion (source) | What must hold | git36 | git1-old |
|---|---|---|---|
| A1 New READY after the FIX (S1, S2 `:134-137`) | t(new READY) > t(FIX), no FIX after it | pass (brief instants; no later FIX recorded) | pass on the same evidence (READY recorded, no later FIX recorded) |
| A2 SEEN between previous READY and the new READY (S2 `:145-147`) | a `SEEN:` note in that interval; same-sha keeps SEEN only with no FIX between READYs (S2 `:149-157`) | entailed — a hold on this leg cannot land (S2) | pending — no SEEN fact in brief or clone either way |
| A3 READY sha names the branch head (S2 `:139-143`) | prefix match, shorter side >= 7 chars | entailed for the landed head; the brief's READY sha `43afcfcedaf4` and the evid sha `4a907e63288a` differ, and only the evid sha resolves in this clone (S7) — the chain READY-sha -> evid-sha is brief-asserted, not clone-verified | pending — sha `c75ea92f5935` does not resolve in this clone; head match not observable here |
| A4 No FIX after the newest READY (S2 `:134-137`, S3) | newest note-kind after READY is not FIX | entailed (landed; a later FIX would have held it) | pass so far (still READY-last at scans, brief) |
| A5 Ground cleared in the diff (S6) | committed diff lists only FILES paths; the `opencode.json` harness edit excluded | pass for the evid commit: `git show --stat 4a907e63288a` lists exactly one study file, dated 2026-12-11 02:31:48Z, 371 s before the LANDED claim (derived interval; S7) | not observable in this clone (branch not fetched) |
| A6 Tests pass at lander check (S3 `:809-822`, S4) | no failing-test FIX posted; pass + gate-land lands | entailed (landed on first round-2 try, brief) | pending — no lander verdict recorded by cycle58 |

So on observable evidence the rows differ in exactly one way at scan time:
git36's row carries a LANDED evid whose commit exists in-clone and is
FILES-clean (A5 verified, A1/A4 pass, A2/A3/A6 entailed), while git1-old's
row carries only a READY whose A2/A3/A5/A6 legs no evidence in this clone
can check. That is an evidence gap about where the leader looks, not a
measured defect in git1-old's round-2.

**F4 — The same-sha shortcut is disqualified for round-2 by construction.**
S2 `:149-157` keeps a re-posted sha's SEEN only when no FIX intervenes; a
round-2 exists precisely because a FIX intervened. A round-2 READY naming
the pre-FIX sha therefore cannot land on the old SEEN — it needs a fresh
SEEN after the FIX and a new sha whose diff actually clears the ground
(S6). git36's recorded pattern (new READY sha in the brief, evid commit
FILES-clean in-clone) matches that requirement; for git1-old the brief
records a new READY sha (`c75ea92f5935`) but this clone cannot verify it is
post-FIX or head-matching (A3 pending).

**F5 — Evidence quality is itself a criterion a leader can act on.** Two of
the three shas in the brief do not resolve in this clone at HEAD `8363c8a`
(`43afcfcedaf4`, `c75ea92f5935` — measured live); the third (the evid sha)
resolves to a single-file commit (S7). A round-2 READY whose sha cannot be
resolved against the fetched branch head is unverifiable at a sweep
regardless of its merits — recording the full sha and the CHECK exit line
in the READY note (S5's R2, carried below) removes exactly that blind spot.

## Ranked recipe for accepting (or escalating) a round-2 READY (criteria stated before scoring)

Criteria: C1 decides acceptance under the gate (0.35), C2 checkable at a
sweep from notes/diff alone (0.25), C3 no false escalation of merely-pending
rows (0.20), C4 adds no cap, quota or limit of its own (0.10), C5 seat/leader
cost (0.10). 5 = best.

| Option | C1 | C2 | C3 | C4 | C5 | Weighted /5 |
|---|---|---|---|---|---|---|
| R1. Gate-note checklist before any verdict: t(FIX) < t(SEEN) < t(new READY), READY sha prefix-matches fetched head, no FIX after newest READY, diff vs main lists only FILES, tests green — i.e. replay `decide` (S2) plus the S3 test leg on the row's actual notes | 5 | 5 | 5 | 5 | 4 | 4.90 |
| R2. Wait-normalisation: compare a pending round-2 READY's wait against completed READY->LANDED waits and against whether a drain has already overtaken it with younger READYs; escalate only on overtaken-by-younger or a failed R1 leg, never on age alone | 4 | 4 | 5 | 4 | 4 | 4.20 |
| R3. READY-note echo: ground cleared, full new sha, `CHECK exit=0` line in the round-2 READY note, so R1's legs are checkable without fetching (cures F5) | 4 | 5 | 3 | 5 | 5 | 4.25 |
| R4. Record per round-2 row at each sweep: t(FIX), t(SEEN), t(READY), sha resolves yes/no, lander verdict or pending-since — the fields whose absence forced "pending" verdicts in F3 | 2 | 5 | 4 | 5 | 3 | 3.55 |
| R5. Age-only escalation (e.g. pending ~30 min = treat as failed round-2) (disqualified/low) | 2 | 5 | 1 | 2 | 5 | 2.85 |
| R6. Same-sha re-post, re-push without clearing the ground, or raising a time limit (disqualified) | 1 | 2 | 2 | 1 | 3 | 1.65 |

**Winner: R1 first** — it is the only option that tests the legs the gate
actually decides on (F3, A1-A6) from evidence a sweep can read, and it
separates "failing round-2" from "still in queue" by construction. R3 rides
on R1 at note cost only and fixes the sha-resolution blind spot (F5); R2 is
the guard that stops R1's pending rows being misread as failures during a
lander pause (F1/F2); R4 is the instrumentation that makes A2/A3 checkable
next cycle instead of entailed-or-pending. R5 is recorded so it is not
re-proposed: on this evidence it false-alarms the one landed case (F1).
R6 is disqualified by S2 `:149-157` (same-sha SEEN dies across a FIX) and by
the rule against answering a failing job by raising its limit alone.

Executable first step for a leader holding a round-2 READY: fetch the
branch, then (1) `git diff origin/main --name-only` on the READY sha must
list only FILES paths; (2) replay `superleader.land_gate.decide` on the
row's note list with that head sha and record the verdict string; (3) only
if a leg fails — or a completed drain landed younger READYs past it (R2) —
post the FIX/escalation naming the failed leg. Verify at the next sweep
that t(SEEN) and t(READY) both sit after t(FIX).

## Risks and open questions

- n=1 landed vs n=1 pending, and the pending row's A2/A3/A5/A6 legs are
  unobservable from this clone (branch not fetched; shas unresolvable,
  F5). F3 therefore distinguishes evidence states, not proven seat faults;
  if git1-old landed after the cycle58 scans, F1's "younger than git36's
  wait" only strengthens, and R2's overtake test is the leg to re-check.
- The brief chains git36's `opencode.json` FIX to the evid commit
  `4a907e63288a`, whose in-clone subject is a different deliverable name
  (S7: `studies/git36-exam-grading-follow-up-1210b.md`). This study follows
  the brief's identification and verifies only what the clone shows: the
  evid commit exists, is dated 2026-12-11 02:31:48Z, and is FILES-clean.
  The FIX->READY-sha->evid chain itself is brief-asserted (F3, A3).
- The lander-pause and drain-window instants are sibling-brief context, not
  in-clone evidence; F2's percentages inherit that status. Sibling rows
  `lander-pause-signals-1210` / `drain-seat-order-1210` own those claims.
- Round-2 acceptance is judged here only to landing, per K05/C6's finish
  line (passing checks); nothing here claims gain on unseen weeks for
  either row.

## Row handoff note

- Per K02, DONE/READY live on the row; the READY note for this row names
  the branch and tip sha with the CHECK output below.

## FILES

- studies/round2-acceptance-criteria-1210.md

## CHECK output (measured, not claimed)

- Brief CHECK (temp-applied STUDY_TEXT, then removed - test-only diff):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/round2-acceptance-criteria-1210.md`
  -> see the test file's commit message for the measured count (>= 5 required).
- Freshness: `python3 tools/study_freshness_check.py` on the temp-applied
  file -> exit 0, no STALE lines (counts in the commit message).
- Suite: `python3 -m pytest -q` -> exit 0 (pass count in the commit message
  and the row READY note; checker sub-agent re-run on this tree).
- Scope: committed diff vs base lists only
  `tests/test_round2_acceptance_criteria_1210.py`; the pre-existing
  `opencode.json` harness edit is excluded (scope note above).
'''


def _dated_lines(text):
    return [ln for ln in text.splitlines() if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_evidence_table_keys_present():
    for needle in ("Evidence table", "git36", "git1-old", "02:06:41Z",
                   "02:10:42Z", "02:37:59Z", "4a907e63288a"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "Ranked recipe" in STUDY_TEXT
    assert "**Winner: R1 first**" in STUDY_TEXT
    assert "Executable first step" in STUDY_TEXT


def test_scope_answers_round2_fix():
    assert "burst_lander round 2" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    full_shape = ("## Allocation (seat -> file, question)\n"
                  "- git20 -> studies/round2-acceptance-criteria-1210.md \u2014 q\n"
                  "## FILES\nOne file per seat as allocated above.\n")
    assert files_of(full_shape) == ["One"]
    seat_shape = "## FILES\n- git20 -> studies/round2-acceptance-criteria-1210.md\n"
    assert files_of(seat_shape) == ["git20"]
    plain_shape = "## FILES\nstudies/round2-acceptance-criteria-1210.md (new)\n"
    assert files_of(plain_shape) == ["studies/round2-acceptance-criteria-1210.md"]


def test_derived_intervals_recomputed():
    fmt = "%Y-%m-%dT%H:%M:%SZ"

    def gap(a, b):
        return int((datetime.strptime(b, fmt) - datetime.strptime(a, fmt)).total_seconds())

    assert gap("2026-12-10T23:15:39Z", "2026-12-11T02:06:41Z") == 10262
    assert gap("2026-12-11T02:06:41Z", "2026-12-11T02:37:59Z") == 1878
    assert gap("2026-12-11T02:10:42Z", "2026-12-11T02:38:59Z") == 1697
    assert gap("2026-12-11T02:17:44Z", "2026-12-11T02:37:16Z") == 1172
    assert "10262 s" in STUDY_TEXT and "1878 s" in STUDY_TEXT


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
