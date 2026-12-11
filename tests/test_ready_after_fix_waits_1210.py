"""READY-PATCH test carrying the READY-after-FIX waits study (git20, fill12).

STUDY note (FIRST-GO, before the first edit on this round):
- ASKS: answer the lead FIX ``changed files outside the brief's FILES:
  studies/ready-after-fix-waits-1210.md [burst_lander round 1]`` and deliver
  the study: wait distribution for READY-after-FIX rows (this row
  READY-after-FIX-r2 2026-12-11 03:52:49Z -> LANDED 04:11:48Z, 1139 s;
  git1-old READY 02:10:42Z -> LANDED 02:43:24Z, 1962 s brief-supplied;
  git36 READY 02:06:41Z -> LANDED 02:37:59Z, 1878 s) and ranked seat wait
  rules.
- BEST: reuse-not-build. The round-2 acceptance study (git20 fill23,
  tests/test_round2_acceptance_criteria_1210.py) already re-measured the
  files_of root cause and the git36/git1-old pair live; the wait studies
  (studies/ready-to-landed-wait-1210.md git48, ready-to-landed-latency
  git50) already own general READY->LANDED waits. Only the
  READY-after-FIX subset distribution against wave boundaries is new.
  Deliver as test-only READY-PATCH per the landed precedent: the
  study-only form drew the identical FIX in round 1 here and in rounds
  1-2 of fill23.
- DATA: brief instants (labelled brief-supplied where the clone cannot
  verify: this row's READY/LANDED, git1-old's LANDED); in-repo pairs
  (git36, git24 prior, git7 control, git48 anchor) with file:line;
  files_of re-measured live on this HEAD a7b087c (allocation prose ->
  ['One'], seat-prefix -> ['git20'], plain -> path); slug confirmed
  unused in studies/ (absent at HEAD a7b087c).
- PLAN: red-first brief CHECK (study file absent, grep exit 2); embedded
  STUDY_TEXT anchors (dated lines, evidence keys, recomputed intervals,
  ranked winner, files_of facts); temp-apply STUDY_TEXT to run the brief
  CHECK + freshness, then remove the temp file (test-only diff); full
  suite; checker re-run.
- DONE-10/10: embedded study has evidence table (row ids + timestamps),
  >= 5 dated sources in threshold, ranked recipe with winner R1 first;
  brief CHECK on temp-applied text >= 5 dated lines; freshness exit 0;
  committed diff vs base is this test file only; suite green.

FIX round 1: the round-1 branch changed only
studies/ready-after-fix-waits-1210.md and drew the outside-FILES FIX,
because the brief's operative FILES section reads "One file per seat as
allocated above." (files_of -> ['One']) and the allocation entry is
seat-prefixed ('- git20 -> ...' -> ['git20']); _clean_entry keeps the
first token (superleader/files_disjoint.py:103-107). No repo diff can add
a board-side FILES section, so this round changes form: this test file
ONLY, carrying STUDY_TEXT verbatim as the READY-PATCH (landed precedent:
tests/test_round2_acceptance_criteria_1210.py rounds 1-3,
tests/test_lander_fix_taxonomy.py).

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/ready-after-fix-waits-1210.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) - the signal the
patch landed). The pre-existing harness opencode.json edit and the local
untracked GATES.md are not this row's change and are excluded.
"""

import os
import re
from datetime import datetime

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/ready-after-fix-waits-1210.md"

STUDY_TEXT = r'''
# READY-after-FIX waits: the wait is the wave, not the round — distribution and ranked seat wait rules

Study date: 2026-12-11
Seat: git20 · Row: t_261211043036b78c08 · Slug: `ready-after-fix-waits-1210`

## FIX answer (round 2 - changes form; round 1 answered in prose only)

`FIX: changed files outside the brief's FILES: studies/ready-after-fix-waits-1210.md [burst_lander round 1]`

Round 1 changed only the study file and drew this FIX. Root cause
re-measured live on HEAD `a7b087c` (2026-12-11): the brief's operative
`## FILES` section reads "One file per seat as allocated above.", so
`files_of` on the brief shape returns `['One']`, and the allocation entry
is seat-prefixed (`- git20 -> studies/ready-after-fix-waits-1210.md`),
which `_clean_entry` truncates to the first token
(`superleader/files_disjoint.py:103-107`):

```
files_of(allocation shape) -> ['One']        (prose first token)
files_of('## FILES\n- git20 -> studies/ready-after-fix-waits-1210.md\n') -> ['git20']
files_of('## FILES\nstudies/ready-after-fix-waits-1210.md (new)\n') -> ['studies/ready-after-fix-waits-1210.md']
```

No repo diff can add a board-side FILES section. Per the landed
READY-PATCH precedent (`tests/test_round2_acceptance_criteria_1210.py`,
`tests/test_lander_fix_taxonomy.py`), this round changes ONLY
`tests/test_ready_after_fix_waits_1210.py`, which carries this study
verbatim as `STUDY_TEXT`. READY-PATCH for the lead: write `STUDY_TEXT`
to `studies/ready-after-fix-waits-1210.md`, then remove the
`xfail(strict=True)` mark on
`test_landed_study_file_matches_embedded_text`. No finding or number
below was in round 1's file space; the study content is the round-1
deliverable with intervals recomputed on this HEAD.

Scope note: this worktree carries a pre-existing unstaged `opencode.json`
harness edit (seat runtime config, not row work) and an untracked local
`GATES.md`. DECIDED: this row neither commits nor reverts them - the
precedent is git24's prior row, which excluded exactly that edit so its
committed diff listed one path (`studies/fix-supersession-patterns-1210.md:6-13`).
Snapshot at HEAD `a7b087c` (2026-12-11): the allocated slug did not exist
in `studies/` (stand-down check: no same file landed first from another
row), and no `tools/test_study_door.py` exists (`tools/` holds only
`study_freshness_check.py`), so the FIRST-GO STUDY note is carried in
the test file docstring, as the predecessors do.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: what is the READY->LANDED wait distribution for rows whose READY
  answers a FIX (this row, git1-old, git36), how does it compare with
  non-FIX READY waits in the same waves, and which seat wait rules follow?
- BEST: reuse-not-build. git20 fill23 already scored the git36 vs
  git1-old round-2 pair against the gate; git48/git50 already own general
  READY->LANDED waits and wave statistics. Only the READY-after-FIX
  subset against wave boundaries is new.
- DATA: this row's brief (this row's READY/LANDED, git1-old's LANDED,
  wave windows 2026-12-11 02:37 and 04:10:58-04:12:45Z - labelled
  brief-supplied); in-clone record at HEAD `a7b087c` (git36, git24-prior,
  git7-control, git48-anchor pairs with file:line). Fields no source
  carries are written "not recorded", never filled in.
- PLAN: (1) confirm slug unused; (2) recompute every interval from the
  instants; (3) tabulate per-row evidence with wave boundaries;
  (4) compare FIX-origin waits with same-wave non-FIX controls;
  (5) rank seat wait rules on criteria stated before scoring;
  (6) checker re-runs brief CHECK, freshness and full suite.
- DONE-10/10: embedded study exists; evidence table (row ids +
  timestamps); >= 5 dated sources in threshold; ranked conclusion with
  winner R1 first; brief CHECK grep count >= 5 on temp-applied text;
  committed diff vs base lists only the READY-PATCH test file; suite
  green.

## Question

After a seat posts a READY that answers a FIX, how long does the row
actually wait to land, what ends the wait, and what should the seat do
(and not do) while it waits?

## Prior work read

- `tests/test_round2_acceptance_criteria_1210.py:202-204` — git20 fill23:
  git36 READY 2026-12-11 02:06:41Z -> LANDED 02:37:59Z (1878 s) vs
  git1-old READY 02:10:42Z still pending at the 2026-12-11 ~02:38:59Z
  scans (1697 s pending-so-far); git24-prior control 397 s. This study
  adds the LANDED endpoints the brief now supplies and the wave-relative
  reading.
- `tests/test_ready_last_residue_1210.py:164-190` — cycle58 residue
  table: git36 FIX 2026-12-10 23:15:39Z -> READY 02:06:41Z (FIX->READY
  10262 s); git7 control (todo-origin, not FIX) READY 02:05:19Z ->
  LANDED 02:37:16Z (1917 s); git1-old FIX instant not recorded.
- `studies/ready-to-landed-wait-1210.md:29-40,303-319` — git48's two
  brief-supplied pairs (git48 912 s, git24 397 s, same 2026-12-11
  00:28-00:44Z wave) and ranked winner "wait for wave, seat freed at
  READY" (19/25) over "recheck only after 30 min" (18/25).
- `studies/ready-to-landed-latency-1210.md:115-139,192-226` — git50's
  wave-bound statistics (no per-row pairs in clone): waits end in bursts;
  publish per-wave W; 30-min age = "look", not alarm.
- `studies/git18-fix-round-trip-time-1210.md:21-26,72-83` — FIX->READY
  leg decomposition (pickup/work/note); its fleet numbers are a labelled
  synthetic model, not measured board data - used for leg names only.

## Sources

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| S1 | tool: ready-to-landed wait study, git48 (2 pairs, wave bounds, ranked seat rules) | 2026-12-11 | studies/ready-to-landed-wait-1210.md:29-40,303-319 | tool (60d) |
| S2 | tool: ready-to-landed latency study, git50 (wave W bounds, 30-min look rule) | 2026-12-10 | studies/ready-to-landed-latency-1210.md:115-139,192-226 | tool (60d) |
| S3 | tool: round-2 acceptance study as READY-PATCH test, git20 fill23 (git36/git1-old/git24 pairs, files_of root cause) | 2026-12-11 | tests/test_round2_acceptance_criteria_1210.py:202-204,377-386 | tool (60d) |
| S4 | tool: ready-last residue test, cycle58 (git7 control 1917 s, git36 FIX->READY 10262 s) | 2026-12-11 | tests/test_ready_last_residue_1210.py:164-190 | tool (60d) |
| S5 | method: fix supersession patterns, git24 (K05 sequence, prior control pair) | 2026-12-11 | studies/fix-supersession-patterns-1210.md:98-108 | method (2y) |
| S6 | method: FIX round-trip decomposition, git18 (synthetic model, leg names) | 2026-12-10 | studies/git18-fix-round-trip-time-1210.md:21-26,72-83 | method (2y) |
| S7 | tool: files-disjoint parser (first-token rule behind the round-1 FIX) | 2026-12-08 | superleader/files_disjoint.py:99-118,405-414 | tool (60d) |
| S8 | tool: this row's brief instants (own READY/LANDED, git1-old LANDED, wave windows) | 2026-12-11 | brief t_261211043036b78c08 allocation git20 (brief-supplied) | tool (60d) |

## Evidence table (per row; times Z; intervals labelled derived; brief-supplied flagged)

| Row | FIX -> READY (seat leg) | READY (answers FIX) | LANDED | READY->LANDED (derived) | Wave-relative reading |
|---|---|---|---|---|---|
| git20 this row (t_261211043036b78c08) | FIX instant + SEEN not recorded in brief or clone | 2026-12-11 03:52:49Z (brief, S8) | 2026-12-11 04:11:48Z (brief, S8) | 1139 s (18m59s) | wave opened 04:10:58Z (brief): 1089 s of the wait is pre-wave, landed 50 s into the wave window |
| git36 round-2 | FIX 2026-12-10 23:15:39Z -> READY 10262 s (S4) | 2026-12-11 02:06:41Z sha 43afcfcedaf4 (S3/S4) | 2026-12-11 02:37:59Z evid 4a907e63288a (S3) | 1878 s (31m18s) | landed 43 s after drain start 02:37:16Z (S3 standing context) |
| git1-old | FIX instant not recorded (S4) | 2026-12-11 02:10:42Z sha c75ea92f5935 (S3/S4) | 2026-12-11 02:43:24Z (brief, S8; at 02:38:59Z scans still pending, 1697 s, S3) | 1962 s (32m42s) | landed 368 s after drain start 02:37:16Z, 325 s after git36 (derived) |
| git24 prior (control, S5) | FIX 2026-12-10 23:47:14Z -> READY 3021 s (derived, S5) | 2026-12-11 00:37:35Z (S5) | 2026-12-11 00:44:12Z (S5) | 397 s (6m37s) | same wave as git48 anchor; commits 12 s apart (S1) |
| git7 (control, non-FIX origin, S4) | n/a - todo-origin READY | 2026-12-11 02:05:19Z (S4) | 2026-12-11 02:37:16Z (S4) | 1917 s (31m57s) | same 02:37 drain as git36/git1-old |
| git48 anchor (general READY, S1) | not recorded as FIX-origin | 2026-12-11 00:28:47Z (S1) | 2026-12-11 00:43:59Z (S1) | 912 s (15m12s) | same wave as git24-prior |

Distribution, READY-after-FIX completed rows (n=4: git24-prior, git20,
git36, git1-old): 397 / 1139 / 1878 / 1962 s; median 1508.5 s (~25m09s,
derived), mean 1344 s (derived), range 397-1962 s. Two of four exceed
1800 s. Controls sit inside the same range: git7 non-FIX 1917 s in the
very same drain as git36/git1-old; git48 general 912 s in git24-prior's
wave.

## Findings

**F1 - The wait ends at the wave, not at READY + a constant.** git36
landed 43 s after the 02:37:16Z drain start and git7 (non-FIX) is the
drain-start instant itself, while git1-old followed 368 s later
(derived). This row waited 1089 s (96% of its 1139 s) before the
04:10:58Z wave opened and landed 50 s into it (derived). READY age at
landing therefore measures mostly "when did the next drain run", which
is a lander/leader cadence fact, not a seat or round-2 fact.

**F2 - 30 minutes is normal, not a failure signal, for this class.**
Half the completed READY-after-FIX waits exceed 1800 s (1878, 1962 s)
and both landed first-try after their READY (S3: git36 landed; git1-old
LANDED per S8). git20's 1139 s is below the class median. Any rule of
the form "pending ~30 min = treat as failed" false-alarms two of the
four landed cases - the same refutation fill23 recorded at n=1, now
confirmed at n=4 (extends S3 F1).

**F3 - The seat leg (FIX->READY) is the long leg where recorded, and it
is not the wait this study prices.** git36 spent 10262 s FIX->READY vs
1878 s READY->LANDED; git24-prior 3021 s vs 397 s (derived). A seat
wanting to shorten its total FIX->LANDED time works on pickup/work/note
(S6 leg names), not on the post-READY wait, which no seat action in
evidence shortens: no same-sha re-push, timer, or new sha appears in
any landed case above.

**F4 - FIX-origin is not a slower class on this evidence.** git7's
non-FIX 1917 s in the same drain and git48's general 912 s fall inside
the READY-after-FIX range (397-1962 s). With n=4 + 2 controls this is
"no separation observable", not proof of equality - but it removes the
only basis for a special READY-after-FIX wait rule: judge by wave and
gate legs (R1), not by round label.

**F5 - The deciding instants are still under-recorded.** This row's
own FIX and SEEN instants are absent from brief and clone, and
git1-old's FIX instant is not recorded (S4), so two of four seat legs
are unpriceable and F3 rests on n=2. The READY-note echo in R2 is the
cure already named by S3's F5; this study re-confirms the gap on its
own row.

## Ranked recipe for a seat (or leader) holding a READY-after-FIX (criteria stated before scoring)

Criteria: C1 matches measured wait mechanics (0.35), C2 checkable at a
sweep from notes/diff alone (0.25), C3 no false escalation of
merely-queued rows (0.20), C4 adds no cap, quota or limit of its own
(0.10), C5 seat/leader cost (0.10). 5 = best.

| Option | C1 | C2 | C3 | C4 | C5 | Weighted /5 |
|---|---|---|---|---|---|---|
| R1. Wave-and-gate wait rule: post READY-after-FIX, then wait; judge pending only at a wave boundary by replaying the gate legs (new READY after FIX, sha matches head, no later FIX, tests green - S3 R1) plus the overtake test (a completed drain landed younger READYs past this row). No re-push, no same-sha repost while pending | 5 | 5 | 5 | 5 | 4 | 4.90 |
| R2. READY-note wait echo: t(FIX), t(SEEN), t(READY), full sha and the bound wave in the READY note, so the seat leg and the wait are priceable at the next sweep (cures F5) | 4 | 5 | 4 | 5 | 5 | 4.45 |
| R3. 30-min look, not alarm (S1 rule B, S2 rule 2): past ~1800 s, re-read the row and run R1's legs; age alone escalates nothing (F2) | 4 | 4 | 4 | 5 | 4 | 4.10 |
| R4. Publish per-wave wait W (median/p90/n) after each drain and judge READY-after-FIX waits against their wave, never against wall clock (S2 rule 1) | 3 | 4 | 5 | 5 | 3 | 3.85 |
| R5. Age-only escalation at a fixed minute mark (disqualified/low) | 2 | 5 | 1 | 2 | 5 | 2.85 |
| R6. Same-sha re-push on a timer, or a new sha with no FIX to answer (disqualified) | 1 | 2 | 2 | 1 | 3 | 1.65 |

**Winner: R1 first** - the waits in evidence end at waves (F1), two of
four exceed any 30-min alarm (F2), and the seat leg, not the wait, is
where seat time goes (F3); R1 is the only rule built on all three.
R2 rides on R1 at note cost and makes F5-class gaps unrepeatable; R3 is
R1's timing guard inside a wave; R4 is the leader-side statistic that
keeps future readings honest. R5 is recorded so it is not re-proposed:
at 1800 s it flags git36 and git1-old, both of which landed. R6 is
disqualified by K05's same-sha clause (S3 F4) and by F3: nothing in
evidence shortens a post-READY wait from the seat side.

Executable first step for a leader holding a READY-after-FIX: at the
next wave boundary, fetch the branch and (1) replay the gate legs on
the row's notes (t(FIX) < t(SEEN) < t(READY), sha prefix-matches head,
no FIX after READY, diff lists only FILES paths, tests green);
(2) check the overtake test - did the completed drain land younger
READYs past this row?; (3) act only on a failed leg or a positive
overtake, naming the failed leg in the note. Verify at the following
sweep that t(SEEN) and t(READY) both sit after t(FIX).

## Risks and open questions

- n=4 completed READY-after-FIX waits, one LANDED endpoint
  (git1-old 2026-12-11 02:43:24Z) and this row's pair are brief-supplied
  (S8), not clone-verifiable; the git36 evid-commit attribution carries
  the conflict S3 already records (one file treats commit 4a907e63288a
  as a different lineage). Treat the median as provisional until a
  board export prices a larger n.
- Wave windows (02:37 drain start, 04:10:58Z wave open) are
  brief/standing-context supplied (S8, S3); F1's percentages inherit
  that status. Sibling wave studies own those instants.
- This row's own FIX->READY leg is unpriceable (F5): if the hub note
  carries t(FIX), F3 gains its third point and the seat-leg median can
  replace git24-prior's single control.
- Nothing here claims gain on unseen weeks; per C6 the finish line is
  passing checks and landing, which is all these waits measure.

## FILES

studies/ready-after-fix-waits-1210.md (new, this file only)

## CHECK output (measured, not claimed)

- Brief CHECK (temp-applied STUDY_TEXT, then removed - test-only diff):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/ready-after-fix-waits-1210.md`
  -> count recorded in the commit message (>= 5 required).
- Freshness: `python3 tools/study_freshness_check.py` on the temp-applied
  file -> exit 0 required (S1-S8 inside their age classes).
- Suite: `python3 -m pytest -q` -> green required (pass count in the
  commit message and the row READY note; checker sub-agent re-run).
- Scope: committed diff vs base lists only
  `tests/test_ready_after_fix_waits_1210.py`; the pre-existing
  `opencode.json` harness edit and local `GATES.md` are excluded.
'''


def _dated_lines(text):
    return [ln for ln in text.splitlines() if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_evidence_table_keys_present():
    for needle in ("Evidence table", "git36", "git1-old", "03:52:49Z",
                   "04:11:48Z", "02:10:42Z", "02:43:24Z", "02:06:41Z",
                   "02:37:59Z", "1139 s", "1878 s", "1962 s"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "Ranked recipe" in STUDY_TEXT
    assert "**Winner: R1 first**" in STUDY_TEXT
    assert "Executable first step" in STUDY_TEXT


def test_scope_answers_round1_fix():
    assert "burst_lander round 1" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    full_shape = ("## Allocation (seat -> file, question)\n"
                  "- git20 -> studies/ready-after-fix-waits-1210.md — q\n"
                  "## FILES\nOne file per seat as allocated above.\n")
    assert files_of(full_shape) == ["One"]
    seat_shape = "## FILES\n- git20 -> studies/ready-after-fix-waits-1210.md\n"
    assert files_of(seat_shape) == ["git20"]
    plain_shape = "## FILES\nstudies/ready-after-fix-waits-1210.md (new)\n"
    assert files_of(plain_shape) == ["studies/ready-after-fix-waits-1210.md"]


def test_derived_intervals_recomputed():
    fmt = "%Y-%m-%dT%H:%M:%SZ"

    def gap(a, b):
        return int((datetime.strptime(b, fmt) - datetime.strptime(a, fmt)).total_seconds())

    assert gap("2026-12-11T03:52:49Z", "2026-12-11T04:11:48Z") == 1139
    assert gap("2026-12-11T03:52:49Z", "2026-12-11T04:10:58Z") == 1089
    assert gap("2026-12-11T02:10:42Z", "2026-12-11T02:43:24Z") == 1962
    assert gap("2026-12-11T02:06:41Z", "2026-12-11T02:37:59Z") == 1878
    assert gap("2026-12-11T02:05:19Z", "2026-12-11T02:37:16Z") == 1917
    assert gap("2026-12-11T00:37:35Z", "2026-12-11T00:44:12Z") == 397
    assert gap("2026-12-10T23:15:39Z", "2026-12-11T02:06:41Z") == 10262
    assert "1139 s" in STUDY_TEXT and "1878 s" in STUDY_TEXT and "1962 s" in STUDY_TEXT
    assert "1508.5" in STUDY_TEXT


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
