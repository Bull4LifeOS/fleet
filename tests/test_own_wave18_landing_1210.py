"""READY-PATCH test carrying the own-wave18-landing study (git22, fill17).

STUDY note (FIRST-GO, before the first edit on this FIX round):
- ASKS: answer the lead FIX ``changed files outside the brief's FILES:
  studies/own-wave18-landing-1210.md [burst_lander round 1]`` and deliver
  the study: my fill23 row's journey SEEN/READY rounds -> FIX wave ->
  READY -> LANDED 2026-12-11T05:27:36Z, as a personal stage table with
  ranked FIX-wave survival rules. Done-when: evidence table (row ids +
  timestamps, brief vs clone labelled), >=5 dated sources, ranked
  conclusion (first = do first), brief CHECK >=5, stand-down first.
- BEST: reuse-after-audit, form-change only. Round 1 (this row, commit
  83545e3) changed only the allocated study and drew the FIX - the
  subject row's own rounds 1-2 reproduced on this row. The landed
  precedent (tests/test_ninety_second_drain_1210.py subject row;
  tests/test_burst_census_on_1210.py rounds 1-2 -> identical FIX x2 ->
  round-3 carrier) changes the vehicle, not the content. Round-1 study
  text is reused verbatim except the FIX-answer section and the
  scope/check lines naming the carrier; no finding/number/ranking changes.
- DATA: reader scan 2026-12-11 (files_of parser in
  superleader/files_disjoint.py first-token rule; land_gate.py checks
  notes only, burst_lander is the external layer that issued the FIX);
  re-measured this run on HEAD f47f84c: allocated study absent
  (stand-down), files_of shapes -> ['One']/['git22']/path, intervals
  566/7542/314/6777/9 s recomputed, prev study dated-lines = 20.
- PLAN: red-first (carrier missing, pytest exit 4 measured 2026-12-11);
  embedded STUDY_TEXT anchors (dated lines, evidence keys, recomputed
  intervals, ranked winner R1, files_of facts, sources S1-S7); temp-apply
  STUDY_TEXT to run brief CHECK + freshness, then remove temp; full
  suite; checker sub-agent re-run; commit carrier test file only
  (pre-existing opencode.json harness edit excluded, gates kept outside repo).
- DONE-10/10: evidence table with row ids + timestamps; >=5 dated
  sources in class; ranked recipe winner R1 first; brief CHECK >=5;
  freshness exit 0; committed diff is this test file only; suite green.

FIX round 1: changed only studies/own-wave18-landing-1210.md (83545e3).
The brief's operative FILES section reads "One file per seat as allocated
above." (files_of -> ['One']) and the allocation is seat-prefixed outside
that heading ('- git22 -> ...' -> ['git22']). No repo diff can add a
board-side FILES section, so this round changes form: this tests file
ONLY carries STUDY_TEXT as the READY-PATCH (precedent:
tests/test_ninety_second_drain_1210.py,
tests/test_burst_census_on_1210.py).

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/own-wave18-landing-1210.md, then remove the xfail(strict=True)
mark on test_landed_study_file_matches_embedded_text (until then,
applying the patch makes it XPASS(strict) - the signal the patch
landed). The harness opencode.json edit is excluded from the commit.
"""

import os
import re
from datetime import datetime

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/own-wave18-landing-1210.md"

STUDY_TEXT = r'''# Own wave-18 landing journey (git22 fill23): SEEN/READY rounds, the FIX wave, and a brief-shape ground cleared by changing the delivery vehicle, not the content

Study date: 2026-12-11
Seat: git22 · Row (this study): t_261211053220478fb8 · Slug: `own-wave18-landing-1210`
Subject row: t_2612110245541a8597 (fill23, `ninety-second-drain-1210`)

Scope note (same ground this study is about): this worktree carries a
pre-existing unstaged `opencode.json` harness edit (measured 2026-12-11,
1 file in `git diff --stat`; seat runtime config, not row work).
DECIDED: this row neither commits nor reverts it mid-seat — the precedent
is `studies/fix-wave-triage-1210.md:6-15`. Round 1 committed only this
study file and drew the outside-FILES FIX answered below; this round
commits only the carrier test file that embeds this text. No `GATES.md`
is created in the repo, for the same outside-FILES reason (the gates
ledger for this round lives outside the repo). Freeze times: the wave-18 window is
2026-12-11T05:27:27Z–05:28:19Z (fill17 brief, below); the clone scan for
this study is HEAD `f47f84c` measured 2026-12-11 (this run). Hub/board
notes are not in this clone (`.superleader/` gitignored), so every
board-side instant below is labelled `brief` and every clone-side instant
is labelled `clone` — never merged.

## FIX answer (round 2 - form changes, content does not)

`FIX: changed files outside the brief's FILES: studies/own-wave18-landing-1210.md [burst_lander round 1]`

Round 1 changed only this study file (commit `83545e3`, 2026-12-11,
1 file, 228 insertions - measured this run) and drew this FIX. That is
this study's own subject reproducing itself: rounds 1-2 of the subject
row (S1) changed only its allocated study and drew the identical FIX.
Root cause re-measured live 2026-12-11 on HEAD `f47f84c`:

```
files_of(this brief shape)          -> ['One']    (FILES prose, first token)
files_of('## FILES\n- git22 -> studies/own-wave18-landing-1210.md\n') -> ['git22']
files_of('## FILES\nstudies/own-wave18-landing-1210.md (new)\n')      -> ['studies/own-wave18-landing-1210.md']
```

The allocation sits outside the operative `## FILES` heading and is
seat-prefixed, so the parser claims `One`/`git22`, never the path
(first-token rule, `superleader/files_disjoint.py`; pinned in S1).
No repo diff can add a board-side FILES section, and re-pushing the
study-only form reproduces the identical FIX - the landed precedent
for this exact ground (subject row S1; `tests/test_burst_census_on_1210.py`,
same brief shape, rounds 1-2 study-only -> identical FIX x2 -> round-3
test-only carrier) is to change the vehicle, not the content.

DECIDED: this round changes ONLY `tests/test_own_wave18_landing_1210.py`,
which carries this study verbatim as `STUDY_TEXT` (addendum = this
section and the scope/check lines naming the carrier; no finding,
number or ranking changes from round 1). READY-PATCH for the lead:
write `STUDY_TEXT` verbatim to `studies/own-wave18-landing-1210.md`,
then remove the `xfail(strict=True)` mark on
`test_landed_study_file_matches_embedded_text` (until then, applying
the patch makes it XPASS(strict) - the signal the patch landed).

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: reconstruct my own fill23 row's landing journey — SEEN/READY
  rounds, the FIX wave, the answering READY, LANDED 2026-12-11T05:27:36Z
  (fill17 brief) — as a personal stage table with stated sources per
  stage, then rank the FIX-wave survival rules this one case actually
  evidences. Done-when: evidence table (row ids + timestamps, brief vs
  clone labelled), >= 5 dated sources in age class, ranked conclusion
  (first = do first), brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'`
  >= 5, `git status` clean except this one studies file (plus the
  pre-existing harness edit above).
- BEST: reuse-after-audit. The row's own FIX text, root cause and
  round-3 resubmission already landed in-clone as
  `tests/test_ninety_second_drain_1210.py:1-46`; the wave-level triage
  (`studies/fix-wave-triage-1210.md`) already classified this ground; the
  gate mechanics live in `superleader/land_gate.py:110-159`. The only gap
  this study fills is the personal stage table joining those records to
  the wave-18 landed instant — reconstructed from stated sources, with
  the missing SEEN/READY instants named as missing, not invented.
- DATA: (a) brief fill17 allocation for git22 (labelled brief): fill23
  row, "SEEN/READY rounds -> FIX wave -> READY -> LANDED 05:27:36Z";
  wave window 05:27:27–05:28:19Z, 18 landed. (b) measured in this clone
  this run: row `t_2612110245541a8597`, round-2 commit `4eb3b0b0b0c0`
  2026-12-11T03:21:54Z (`studies/fix-wave-triage-1210.md:158`), FIX
  ground verbatim and `files_of` root cause
  (`tests/test_ninety_second_drain_1210.py:17-21,35-40,122-137`),
  round-3 carrier commit `d7269a0` in HEAD at committer time
  2026-12-11T00:22:22-05:00 (= 2026-12-11T05:22:22Z, derived; `git show`
  this run). Derived intervals are computed and labelled derived; no
  SEEN-seconds figure for this row appears in the brief or the clone, so
  none is stated.
- PLAN: (1) stand-down check — `studies/own-wave18-landing-1210.md`
  absent, no `wave18`/`05:27:36` hits in-tree (measured this run), so
  write it; (2) stage table from (a)+(b) with source class per row;
  (3) rank survival rules on criteria stated before scoring; (4) brief
  CHECK, freshness check, full suite via checker.
- DONE-10/10: this file exists on the branch; stage table with row ids +
  timestamps and brief/clone labels; >= 5 dated sources fresh at the
  study date; ranked recipe whose first rule is the do-first move;
  committed diff vs main lists only the carrier test file
  (`tests/test_own_wave18_landing_1210.py`); full suite green.
  (`tools/test_study_door.py` does not exist in this clone — named only
  at `burst/KIT_PREAMBLE.txt:12`, measured 2026-12-11 — so FIRST-GO is
  discharged by this note in the file, as in
  `studies/fix-wave-triage-1210.md:54-56`.)

## Question

My fill23 row (`t_2612110245541a8597`, study `ninety-second-drain-1210`)
was FIXed in the 2026-12-11 03:12:28Z–03:34:39Z wave, answered in round
2 within the wave, resubmitted in round 3 as a test-only carrier, and
landed in wave 18 at 2026-12-11T05:27:36Z (brief). Which stages of that
journey decided survival — and which ranked rules, evidenced by this
one case plus the landed triage, should a FIXed row run first next wave?

## Prior work read

- `tests/test_ninety_second_drain_1210.py:1-46` — this row's own record:
  rounds 1–2 changed only `studies/ninety-second-drain-1210.md` and drew
  the FIX anyway (`:35-37`); root cause measured — `files_of` on the
  brief's FILES prose returns `['One']`, on the seat-prefixed allocation
  `['git22']`, on a standalone `## FILES` the path (`:17-21,125-132`);
  round-3 DECIDED carrier route (`:132-137`); "No finding, number or
  ranking changes from round 2" (`:137-139`).
- `studies/fix-wave-triage-1210.md:158,188-201,215-240` — wave scan:
  this row's round-2 commit `4eb3b0b` 03:21:54Z is the first
  subject-explicit recovery in the wave (566 s derived after wave
  start); the brief-shape G1 split (F1/F3) predicts exactly this row's
  failure mode — same FIX wording, brief cause, re-push reproduces it.
- `superleader/land_gate.py:110-159` — newest READY decides; FIX after
  READY holds (`:134-137`); SEEN must sit between previous and newest
  READY (`:145-147`); same-sha SEEN survives only with no intervening
  FIX (`:149-157`). K05: `burst/KIT_PREAMBLE.txt:23`.
- `studies/fix-supersession-patterns-1210.md:98-114` (via
  `fix-wave-triage-1210.md:71-75`) — the exemplar sequence
  FIX → retry → SEEN → superseding READY → LANDED for an outside-FILES
  row, the shape my final legs had to re-earn.

## Sources

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's FIX record + round-3 carrier DECIDED | 2026-12-11 | `tests/test_ninety_second_drain_1210.py:17-21,35-46,122-139` | tool (60d) | FIX ground verbatim; `files_of` root cause; carrier route |
| S2 | FIX-wave triage scan (39 fill23/fill24 FIXes, this row's round-2 row) | 2026-12-11 | `studies/fix-wave-triage-1210.md:1,54-56,158,230-240` | tool (60d) | wave window; 03:21:54 round-2 commit; recovery timing |
| S3 | Land gate `decide` (newest READY; FIX-after-READY hold; SEEN leg; same-sha clause) | 2026-12-09 | `superleader/land_gate.py:110-159` | tool (60d) | which legs a post-FIX recovery must re-earn |
| S4 | Kit preamble K05 (FIX after READY holds until a new READY answers it) | 2026-12-10 | `burst/KIT_PREAMBLE.txt:23` | tool (60d) | supersession rule naming |
| S5 | FILES-section acceptance (seat-prefixed `files_of` tokens; no-heading `[]`) | 2026-12-11 | `studies/files-section-acceptance-1210.md:35-48` via `fix-wave-triage-1210.md:98-102` | tool (60d) | brief-shape G1 cause, distinct from own-target stray |
| S6 | Fill17 brief allocation for git22 + wave window (labelled brief throughout) | 2026-12-11 | this row's brief: LANDED 05:27:36Z; wave 05:27:27–05:28:19Z, 18 landed | tool (60d) | landed instant; wave position (brief-only, not in clone) |
| S7 | Round-3 carrier commit in HEAD (committer 2026-12-11T05:22:22Z derived from -05:00) | 2026-12-11 | `git show d7269a02f7c2`, `tests/test_ninety_second_drain_1210.py` only, 556 insertions | tool (60d) | final-leg timing anchor (commit time, not READY-note time) |

Foundational (not counted): proven math, any age — an interval derived
from two stated instants is arithmetic, labelled `derived` below; a
stage with no stated instant (my SEEN/READY note times) stays unknown
under that discipline, which is a definition, not a dated claim.

## Personal stage table (row t_2612110245541a8597, seat git22)

| Stage | Instant (Z, 2026-12-11) | Source | Fact |
|---|---|---|---|
| FIX wave opens (fill23/fill24, 39 rows) | 03:12:28 | brief via S2 `:19-23,62-64` | wave window 03:12:28–03:34:39 |
| Rounds 1–2 | before 03:21:54 | clone S1 `:35-37` | changed only `studies/ninety-second-drain-1210.md`; drew FIX anyway |
| FIX ground (burst_lander round 2) | in wave window | clone S1 `:35-36` | "changed files outside the brief's FILES: studies/ninety-second-drain-1210.md" |
| Round-2 commit `4eb3b0b0b0c0` answers FIX | 03:21:54 | clone S2 `:158` | first subject-explicit recovery in wave scan; 566 s (derived) after wave start |
| Root cause measured | 2026-12-11 (in-clone) | clone S1 `:17-21,125-132`, S5 | `files_of` → `['One']` / `['git22']`, never the path; standalone `## FILES` → the path. Brief-shape G1, not a seat stray |
| Round-3 resubmission (DECIDED carrier) | after round 2 | clone S1 `:132-139` | test-only READY-PATCH carrier `tests/test_ninety_second_drain_1210.py`; content unchanged from round 2; no parser code touched |
| Final SEEN + READY legs | not stated | brief S6 (vocabulary only) | brief summarises "SEEN/READY rounds -> FIX wave -> READY"; clone fixes the FIX wave *before* the round-2 commit, so the arrow list is stage vocabulary, not chronology — individual instants are not in the brief or clone and are not invented here |
| Carrier commit `d7269a0` in HEAD | 05:22:22 | clone S7 (derived from -05:00) | 314 s (derived) before LANDED; commit time is not the READY-note time |
| LANDED (wave 18) | 05:27:36 | brief S6 only | 9 s (derived) after wave start 05:27:27; 43 s (derived) before wave end 05:28:19 |

Derived intervals (arithmetic on the stated instants above, labelled
derived): wave start → round-2 commit 566 s; round-2 commit → LANDED
7,542 s (2 h 05 m 42 s); FIX-wave end (03:34:39) → LANDED 6,777 s.
Wave position: among the 12 wave-18 instants the fill17 brief itself
cites in its allocations (git45 05:27:33 through git46 05:28:19), this
row is the 2nd earliest cited — a cited-subset position, not a full
18-row rank, because the brief does not state all 18 instants.

## Findings

1. **The ground was brief-shape, so the content never had to change.**
   Rounds 1–2 changed only the allocated study file and were FIXed
   anyway (S1 `:35-37`); the measured parser cause (S1 `:125-132`, S5)
   sits in the brief's FILES shape, upstream of any diff the seat can
   write. Round 3 changed the delivery vehicle only — "no finding,
   number or ranking changes" (S1 `:137-139`) — and that row is the one
   that landed. Survival here = re-routing around a brief defect, not
   improving the deliverable.
2. **Speed inside the wave did not decide landing; the carrier route
   did.** The round-2 answering commit was the wave's first
   subject-explicit recovery (566 s derived after wave start, S2), yet
   the identical path-diff form could not clear a parser-read ground
   (S2 F3 `:215-228`). The row landed 7,542 s (derived) after that fast
   round 2, once it travelled as the test-only carrier the lead applies
   (S1 `:42-46`). Fast re-push of the refused form is wasted motion —
   the triage study's R2 branch, confirmed on this row end to end.
3. **The post-FIX legs had to be re-earned, and the evidence for them is
   the thinnest part of the record.** K05 + the gate (S3/S4) require a
   new READY naming the new sha after the FIX, with SEEN between the
   READY posts — a same-sha re-post across the FIX loses its SEEN
   (`land_gate.py:149-157`). The brief asserts those legs happened; the
   clone holds the carrier commit (S7) but no SEEN/READY note instants
   for this row. That asymmetry is itself the finding: the deciding
   legs are the ones a later reader cannot re-derive here.
4. **Landing position says readiness, not novelty.** At +9 s (derived)
   into a 52 s wave window (brief S6), the row landed with the first
   cited group — consistent with "already carriable when the drain
   opened", not with a last-minute fix (labelled consistency: the
   brief states no per-row READY instants for wave 18, so no stronger
   claim is made).

## Ranked FIX-wave survival rules (criteria stated before scoring)

Criteria: C1 clears the actual ground (0.35); C2 evidenced on this row
or in S1–S7 (0.25); C3 does not waste a round on a refused form (0.20);
C4 measurable at the next sweep (0.10); C5 adds no cap/quota of its own
(0.10). 5 = best.

| Rule | C1 | C2 | C3 | C4 | C5 | Weighted /5 |
|---|---|---|---|---|---|---|
| R1. Split the ground before any re-push: run `files_of` on the brief raw and as plain paths; if the path never parses, it is brief-shape — stop re-pushing the diff | 5 | 5 | 5 | 4 | 5 | **4.85** |
| R2. Brief-shape FIX → change the vehicle, not the content: landed READY-PATCH carrier (test-only file the lead applies) or wait for BRIEF-MIRROR / a plain-path `## FILES`; then re-earn SEEN + new READY on the new sha | 5 | 5 | 4 | 4 | 5 | **4.65** |
| R3. After any FIX: fresh SEEN leg + superseding READY naming the new sha; never a same-sha re-post across a FIX (K05) | 5 | 4 | 4 | 4 | 5 | **4.45** |
| R4. Confine the diff to the carrier file; exclude harness strays (`opencode.json`) from the commit by scope note, not by hope | 4 | 4 | 4 | 5 | 5 | **4.20** |
| R5. Record t(FIX), t(SEEN), t(READY), sha per round on the row as they happen, so the journey is a lookup next time | 3 | 3 | 3 | 5 | 5 | **3.50** |

**Winner: R1 first.** On this row every later rule was downstream of
the split: rounds 1–2 spent the refused form twice before the parser
probe (S1) named the brief-shape cause, and R2's carrier route is what
actually landed. R1's first executable step costs one command batch —
`files_of(brief)` raw vs plain-path, plus the FIX text verbatim — read
before the next commit is shaped. R5 is ranked last only because it
records survival rather than causing it; Finding 3 is the evidence
that its absence is what made this reconstruction partial.

## Risks and open questions

- The LANDED instant (05:27:36Z), the wave window, and the SEEN/READY
  round vocabulary are brief-supplied (S6); grep measured this run
  finds no `wave18`/`05:27:36` hit in-tree. They are used labelled
  brief, never as clone facts.
- My SEEN-seconds value and per-round SEEN/READY instants are not
  stated in the brief allocation or the clone; peers' SEEN figures in
  sibling allocations are not borrowed for this row.
- The brief's arrow order ("SEEN/READY rounds -> FIX wave -> READY")
  conflicts with clone chronology if read as time order (FIX wave
  03:12:28 precedes the 03:21:54 round-2 commit, S2). Read as stage
  vocabulary it is consistent; read as chronology it is not — flagged,
  not silently harmonised.
- The 2nd-of-12 wave position is over brief-cited instants only; a
  full 18-row rank needs the reader/checker lists the brief cites
  but does not reproduce.
- Carrier-commit → LANDED (314 s derived) mixes sources (git committer
  clock vs brief hub clock); the `ninety-second-drain` study (S1
  embedded text) documents hub-lag deltas of hundreds of seconds, so
  this interval is indicative, not a READY→land latency claim.

## FILES

- studies/own-wave18-landing-1210.md (new; written by the lead from
  the carrier `STUDY_TEXT` in `tests/test_own_wave18_landing_1210.py`;
  the builder diff in round 2 is that carrier test file only)

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-wave18-landing-1210.md` (must be >= 5)
CHECK (dating): `python3 tools/study_freshness_check.py studies/own-wave18-landing-1210.md --today 2026-12-11` (must exit 0)
CHECK (suite): `python3 -m pytest -q` (must pass in full)

## READY line

READY burst/t_261211053220478fb8 — branch above; sha and CHECK output on
the board note for this row (the commit carrying the carrier test file
`tests/test_own_wave18_landing_1210.py`, whose `STUDY_TEXT` is this file).
'''


def _dated_lines(text):
    return [ln for ln in text.splitlines() if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 20


def test_study_note_five_parts():
    for needle in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10"):
        assert needle in STUDY_TEXT, needle


def test_evidence_stage_table_keys():
    for needle in ("Personal stage table", "t_2612110245541a8597",
                   "t_261211053220478fb8", "03:21:54", "05:27:36Z",
                   "05:22:22", "566 s", "7,542 s", "314 s", "6,777 s",
                   "burst_lander round 1", "READY-PATCH"):
        assert needle in STUDY_TEXT, needle


def test_sources_at_least_five():
    for needle in ("S1", "S2", "S3", "S4", "S5", "S6", "S7"):
        assert "|" + " " + needle + " |" in STUDY_TEXT, needle


def test_ranked_winner_named():
    assert "Ranked FIX-wave survival rules" in STUDY_TEXT
    assert "**Winner: R1 first.**" in STUDY_TEXT
    assert "4.85" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the round-1 FIX, re-measured on this HEAD."""
    full_shape = ("## Allocation (seat -> file, question)\n"
                  "- git22 -> studies/own-wave18-landing-1210.md \u2014 q\n"
                  "## FILES\nOne file per seat as allocated above.\n")
    assert files_of(full_shape) == ["One"]
    seat_shape = "## FILES\n- git22 -> studies/own-wave18-landing-1210.md\n"
    assert files_of(seat_shape) == ["git22"]
    plain_shape = "## FILES\nstudies/own-wave18-landing-1210.md (new)\n"
    assert files_of(plain_shape) == ["studies/own-wave18-landing-1210.md"]


def test_derived_intervals_recomputed():
    fmt = "%Y-%m-%dT%H:%M:%SZ"

    def gap(a, b):
        return int((datetime.strptime(b, fmt) - datetime.strptime(a, fmt)).total_seconds())

    assert gap("2026-12-11T03:12:28Z", "2026-12-11T03:21:54Z") == 566
    assert gap("2026-12-11T03:21:54Z", "2026-12-11T05:27:36Z") == 7542
    assert gap("2026-12-11T05:22:22Z", "2026-12-11T05:27:36Z") == 314
    assert gap("2026-12-11T03:34:39Z", "2026-12-11T05:27:36Z") == 6777
    assert gap("2026-12-11T05:27:27Z", "2026-12-11T05:27:36Z") == 9
    assert gap("2026-12-11T05:27:27Z", "2026-12-11T05:28:19Z") == 52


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
