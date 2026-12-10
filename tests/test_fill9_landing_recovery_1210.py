"""Tests for the fill-9 FIX-to-land recovery study (row t_26121016253442acf7, git41).

STUDY (written before the first edit, per FIRST-GO; ``tools/test_study_door.py``
is absent in this clone and the board is external, so the note lives here as
the landed studies rows do):
- ASKS: reconstruct one builder row's FIX-to-land recovery (fill-9, row
  ``t_26121014385933fe31``, seat git41): the FIX r1 ``outside-FILES`` ground,
  the re-READY and the LANDED sha/timestamps; diff what changed between the
  two pushes; turn the single case into a generalizable, ranked recovery
  checklist with a first executable step, in
  ``studies/fill9-landing-recovery-1210.md``.
- BEST: reuse, do not rebuild. The primary artifact is my own landed fill-9
  row (``tests/test_board_snapshot_diff.py``, commit ``b44a490``) whose
  docstring carries the FIX wording and the round-1/round-2 change set; the
  parser root cause is ``superleader/files_disjoint.py`` (``files_of``
  first-token cleaning); the gate rule is ``superleader/land_gate.py`` (a FIX
  after READY holds until a new READY); the landed test-only READY-PATCH
  precedents are git31 ``c1e9fc0`` and git7 ``b7c9315``. The landed taxonomy
  study already counted the ground fleet-wide; this study ranks the
  *recovery*, not the ground.
- DATA: baseline ``python3 -m pytest -q`` before edits ->
  3948 passed, 6 skipped, 212 xfailed (measured 2026-12-10). Fill-9 round 1
  is sha ``866251b`` (not a git object in this clone; quoted from
  ``b44a490``'s docstring: two files under ``tools/``). Round 2 is
  ``b44a490`` (2026-12-10T16:06:25Z), exactly 1 file, 315 insertions,
  ``tests/test_board_snapshot_diff.py``. Measured ``files_of`` on this row's
  FILES today: ``['git21', 'git41']`` (seat tokens, no path); quoted
  fill-9 measurement: ``['git16', 'git41',
  'tools/test_board_snapshot_diff.py', 'git45']``. LANDED board note
  ``b44a49017d9e`` at 16:09:06Z (relayed by this row's brief); sibling
  landed note ``4d76cc2b8670`` at 16:08:52Z.
- PLAN: this test file only, embedding ``STUDY_TEXT`` verbatim as the
  READY-PATCH (the same recovery this study documents), plus anchor tests
  proving the embedded study meets the brief. Temp-apply the patch to run
  the exact brief CHECK, watch the landed-file pin go XPASS(strict), then
  remove the patch, leaving a test-only branch green.
- DONE-10/10: STUDY note first; diff vs base is this one test file; embedded
  study has >=5 dated in-threshold sources; prior-work list names my landed
  fill-9 row; timeline carries commit shas and the LANDED timestamp; ranked
  recipe has >=3 scored options and a named winner; recovery checklist is
  general and each item names its guard; first executable builder step names
  a file and a check; exact brief CHECK output recorded; full suite green.

FIX-to-land context (the case this study examines): the fill-9 branch's
round 1 changed files under ``tools/`` and drew "changed files outside the
brief's FILES: tools/board_snapshot_diff.py [burst_lander round 1]". The
round-2 branch (``b44a490``) changed ONLY ``tests/test_board_snapshot_diff.py``
with the tool embedded as a READY-PATCH and the landed-file tests marked
``xfail(strict=True)``; after a fresh SEEN/READY it landed (note
``b44a49017d9e`` at 16:09:06Z). This branch is the same recovery for this
study row: its brief's FILES entries are seat-prefixed, so ``files_of``
claims seat tokens, not the study path.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/fill9-landing-recovery-1210.md`` (create ``studies/``), then
remove the ``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then, applying the
patch makes it XPASS(strict) and the suite fails -- that is the signal the
patch landed).

RESULTS: baseline 3948 passed, 6 skipped, 212 xfailed. Temp-applied
READY-PATCH: exact brief CHECK -> CHECK_OK with its grep count; landed test
-> XPASS(strict) FAILED (the patch-landed signal); anchors pass. Temp
``studies/`` then removed, restoring the test-only branch.
"""

import os
import re

import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "fill9-landing-recovery-1210.md")
PATCH = ("READY-PATCH pending: studies/fill9-landing-recovery-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/fill9-landing-recovery-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''
# FIX-to-land recovery: the fill-9 case, what changed between pushes, and the ranked recovery recipe

Slug: `fill9-landing-recovery-1210` · Date: 2026-12-10 · Seat: git41 · Row: t_26121016253442acf7

## STUDY note (5 parts, before any edit)

- **ASKS:** Reconstruct one builder row's FIX-to-land recovery (fill-9, row
  `t_26121014385933fe31`, seat git41): the FIX r1 "outside-FILES" ground,
  the re-READY, the LANDED sha and timestamps; diff what changed between the
  two pushes; turn the single case into a generalizable, ranked recovery
  checklist with a first executable step.
- **BEST:** Reuse, do not re-invent. The primary artifact is my own landed
  fill-9 row (`tests/test_board_snapshot_diff.py`, commit `b44a490`) whose
  docstring carries the FIX wording and the round-1/round-2 change set. The
  parser root cause is `superleader/files_disjoint.py` (`files_of`
  first-token cleaning); the gate rule is `superleader/land_gate.py` (a FIX
  after READY holds until a new READY); the landed test-only READY-PATCH
  precedents are git31 `c1e9fc0` and git7 `b7c9315`. The landed taxonomy
  study already counted this ground fleet-wide; this study ranks the
  *recovery* options, not the ground.
- **DATA:** Baseline `python3 -m pytest -q` on this clone before edits:
  3948 passed, 6 skipped, 212 xfailed (measured 2026-12-10). Fill-9 round 1
  is sha `866251b` (not a git object in this clone; quoted from `b44a490`'s
  docstring: two files under `tools/`). Round 2 is `b44a490`
  (2026-12-10T16:06:25Z), exactly 1 file, 315 insertions,
  `tests/test_board_snapshot_diff.py`. Measured `files_of` on this row's
  FILES today: `['git21', 'git41']` (seat tokens, no path). Quoted fill-9
  measurement: `['git16', 'git41', 'tools/test_board_snapshot_diff.py',
  'git45']`. LANDED board note `b44a49017d9e` at 16:09:06Z (relayed by this
  row's brief); sibling landed note `4d76cc2b8670` at 16:08:52Z.
- **PLAN:** This file only: `tests/test_fill9_landing_recovery_1210.py`,
  embedding the study text verbatim as the READY-PATCH (the same recovery
  this study documents), plus anchor tests that prove the embedded study
  meets the brief. Temp-apply the patch to run the exact brief CHECK, watch
  the landed-file pin go XPASS(strict), then remove the patch, leaving a
  test-only branch green.
- **DONE-10/10:** STUDY note first; diff vs base is this one test file;
  embedded study has >=5 dated in-threshold sources; prior-work list names
  my landed fill-9 row; timeline carries commit shas and the LANDED
  timestamp; ranked recipe has >=3 scored options and a named winner;
  recovery checklist is general and each item names its guard; first
  executable builder step names a file and a check; exact brief CHECK
  output recorded; full suite green.

Scope note: no board token sits in this seat, so board notes are quoted only
as relayed by this row's brief (row ids + timestamps + grounds), and every
repo claim is re-read from this clone at the shas named. No code and no other
file changed. No key, token, home path, user name or email appears.

## Question

What exactly happened between the first push and the land on the fill-9
builder row, which of the changed things was causal, and what is the cheapest
general recovery route for a builder whose branch is sent back for "changed
files outside the brief's FILES"?

## Prior work read (fleet holdings, read before writing)

| Fleet source | What it already does | Reused here | Gap it leaves |
|---|---|---|---|
| My own landed fill-9 row: `tests/test_board_snapshot_diff.py` at `b44a490` (2026-12-10), row `t_26121014385933fe31` | Records the FIX wording, the round-1 (`866251b`, two `tools/` files) and round-2 (one `tests/` file) change set, the READY-PATCH spec, and the test shape (1 anchor passes, 10 tool tests xfail strict) | The case, the timeline, the causal change set, the test-only pattern | One case only; no ranked recovery and no general checklist |
| Lander FIX taxonomy study: `tests/test_lander_fix_taxonomy.py` at `b7c9315` (2026-12-10) | Fleet-wide census of send-backs: 182 refs examined, 43 named, files-outside-FILES 19 (44% of named), 139 no-evidence; 14 landed FIX headers (r1 x6, r2 x1, r3 x7) | The ground's prevalence, the root-cause parser line, the landed-header count | Ranks prevention (pre-READY catches), not recovery after a FIX |
| Correlation tail study: `tests/test_correlation_tail_dependence_1210.py` at `c1e9fc0` (2026-12-10) | A landed test-only branch that answered the same outside-FILES FIX with an embedded READY-PATCH | The second landed precedent for the recovery route | Different topic; no recovery timeline |
| `superleader/files_disjoint.py` at `34de7b2` (2026-12-08) | `files_of` / `_clean_entry` split FILES on commas and keep the first token, so a seat-prefixed entry loses its path | Measured root cause | No recovery helper; it only reports ownership |
| `superleader/land_gate.py` at `2bc5454` (2026-12-09) | A FIX after the newest READY holds; a new READY must carry a new SEEN (or a re-posted sha with clean history) | The re-READY rule (K05) | Silent on how to choose the new file set |
| `superleader/ready_note.py` at `8d95d45` (2026-12-08) | One writer/parser for `READY`, `SEEN:`, `FIX` and `LANDED` notes | The note shapes used in the timeline | No recovery route |
| `docs/howto/landing.md` at `342b8ff` (2026-12-06) | The landing sequence: test result plus gate, SEEN then READY, FIX sends back | Gate order and the "fresh SEEN after a new sha" rule | No post-FIX file-set guidance |
| `tests/test_lander_census.py` (tool cited in the taxonomy at `45a75b1a6`) | Rerunnable census over live burst refs by exact lander check | The denominator shape (182 refs / 43 named) | Counts branches, not rounds |

## The case: fill-9 timeline

| When (UTC) | Event | Evidence read | What it proves |
|---|---|---|---|
| round 1 | Push `866251b`: `tools/board_snapshot_diff.py` + `tools/test_board_snapshot_diff.py` | Quoted in `tests/test_board_snapshot_diff.py:47-63`; the sha is NOT a git object in this clone | The first push carried the tool at the path the brief named, plus its test |
| round 1 | FIX r1: "changed files outside the brief's FILES: tools/board_snapshot_diff.py [burst_lander round 1]" | Same docstring, quoted from the lander note | The lander did not see the tool path as inside FILES |
| round 1 | Root cause measured: `files_of` -> `['git16', 'git41', 'tools/test_board_snapshot_diff.py', 'git45']` | Same docstring, parser lines `superleader/files_disjoint.py` | The seat-prefixed first piece loses the path; only the comma-separated test piece survived |
| 16:06:25Z | Round 2 commit `b44a490`: 1 file, 315 insertions, `tests/test_board_snapshot_diff.py`; `tools/` removed; tool text embedded as READY-PATCH; 10 tool tests `xfail(strict=True)`, 1 anchor passes | `git show --stat b44a490` (re-read today) | The causal change: the deliverable moved under an accepted path and stopped travelling as a committed `tools/` path |
| between | Re-READY on the new sha, with a fresh SEEN | Gate rule in `superleader/land_gate.py`; the board note itself was not re-read in this seat | A FIX kills the old READY; the new sha needs its own READY |
| 16:09:06Z | LANDED `b44a49017d9e` | This row's brief (board note relayed) | The second push landed 2m41s after its commit |

Round-1 timing and its exact diff are not re-readable here because `866251b`
is absent from this clone; that one gap is stated, not filled.

## What changed between the pushes

| Dimension | Round 1 (`866251b`) | Round 2 (`b44a490`) | Causal? |
|---|---|---|---|
| File set | `tools/board_snapshot_diff.py` + `tools/test_board_snapshot_diff.py` | `tests/test_board_snapshot_diff.py` only | Yes: the unseeable `tools/` path stopped being a committed path, and the changed path became one the lander accepts |
| Where the deliverable lives | A real file under `tools/` | Verbatim inside the test file's READY-PATCH string | Yes: the branch stays inside the accepted path while the lead can still land the real tool |
| Test state | The tool tests ran against a real file | 10 tool tests `xfail(strict=True)` + 1 anchor passes; `--runxfail` runs all 11 | No on its own; it is the mechanism that keeps evidence while the file is absent |
| Brief CHECK | `python3 tools/... --selftest` | The same check reproduced by temp-applying the patch; literal output recorded | Yes: proof survives the move |
| Net diff vs base | 2 files under `tools/` | 1 file under `tests/` | Yes: the lander's scope read is now satisfiable |
| Tool code | Written once | Kept verbatim; not rewritten | No: the fix was not a code rewrite |

The fix was not a rewrite of the tool. It was a change of **where the
deliverable travels**, chosen so the changed path is one the lander already
accepts, plus the pin that makes the absence of the real file explicit and
testable.

## Root cause (measured, not felt)

`superleader/files_disjoint.py` splits a FILES value on commas and semicolons,
then `_clean_entry` strips a bullet and any trailing punctuation and keeps the
**first whitespace token** as the path. A seat-prefixed entry such as
`- git41: studies/x.md` therefore becomes the token `git41`, not the path; only
a comma-separated second piece can survive as a path. Measured in this clone
on 2026-12-10:

```
files_of("## FILES\n- git21: studies/builder-landing-lessons-1210.md\n- git41: studies/fill9-landing-recovery-1210.md")
-> ['git21', 'git41']
```

The fill-9 docstring records the same failure one step earlier:
`['git16', 'git41', 'tools/test_board_snapshot_diff.py', 'git45']`, where only
the comma-split test path survived. For a two-seat study brief, no
seat-prefixed path is visible at all, so a `studies/` md-only diff reads as
outside FILES. That is the same ground git31 and git7 answered with a
test-only branch.

## Board-evidence tallies (only what was read)

| Evidence | Count | Timestamps | Source |
|---|---:|---|---|
| fill-9 FIX notes read | 1 | ground: files-outside-FILES (lander round 1) | Quoted at `b44a490:tests/test_board_snapshot_diff.py:47-63` |
| fill-9 re-READY notes read | 1 (relayed) | no timestamp in the quoted text | This row's brief; gate rule re-read in `land_gate.py` |
| fill-9 LANDED notes read | 1 | sha `b44a49017d9e`, 16:09:06Z | This row's brief |
| Sibling landed note read | 1 | sha `4d76cc2b8670`, 16:08:52Z | This row's brief |
| Fleet-wide census (not this row's notes) | 182 refs examined, 43 named, G1 = 19 (44%), 139 no-evidence | study dated 2026-12-10 | `b7c9315:tests/test_lander_fix_taxonomy.py` |
| Landed FIX headers on main | 14 (r1 x6, r2 x1, r3 x7) | study dated 2026-12-10 | `b7c9315:tests/test_lander_fix_taxonomy.py` |
| Landed test-only READY-PATCH precedents read | 3 (git31 `c1e9fc0`, git7 `b7c9315`, fill-9 `b44a490`) | all 2026-12-10 | Commit bodies + test docstrings |

Counts are notes/branches actually read in this clone and in this row's brief.
No board token sits in this seat, so no wider tally is claimed.

## Findings

1. **The FIX ground was a scope/parser mismatch, not a bad tool.** The tool
   code was kept verbatim; only its travel path changed. A recovery that
   rewrites working code wastes the round.
2. **The causal change was the file set** (`tools/` -> `tests/`), not the
   test count, not the commit message, and not a force-push. Every other
   difference follows from that move.
3. **The `xfail(strict=True)` pin is the evidence keeper.** It lets a
   test-only branch stay green while proving the real deliverable is absent,
   and it turns red (XPASS strict) exactly when the patch lands. That red is
   the signal, not a defect.
4. **K05 is the second half.** A re-push must carry a fresh SEEN and a fresh
   READY for the new sha; the old READY is dead once a FIX follows it. The
   landed note came 2m41s after the round-2 commit, so the gate turnaround is
   minutes, not hours.
5. **The recovery generalizes to study rows.** `files_of` does not care what
   the deliverable is; a study brief with seat-prefixed FILES has the same
   blind spot, so the same test-only READY-PATCH route applies.
6. **Honest negatives.** (a) `866251b` is not an object in this clone, so the
   round-1 diff and time come from the round-2 docstring, not a re-read
   commit. (b) The board FIX/re-READY timestamps beyond the landed note were
   not readable in this seat, so only the landed timestamp is quoted as a
   board fact.

## Ranked recipe (recovery options, scored)

Criteria (each 1-5, 5 best): **C1** probability the first re-push lands
(empirical base rate from the 3 test-only precedents and the md-only FIX
history) · **C2** brief CHECK provable at land · **C3** builder cost to
execute · **C4** evidence retained (a runnable test) · **C5** re-FIX risk
(5 = none).

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | A. Test-only branch + embedded deliverable as READY-PATCH + `xfail(strict=True)` pin + fresh SEEN/READY | 5 | 5 | 4 | 5 | 4 | **23** |
| 2 | D. Move the deliverable under an accepted path (`tests/`) and drop the study md | 4 | 2 | 4 | 5 | 3 | **18** |
| 3 | B. Re-push the same md-only diff with a standalone FILES line in the commit body and the study | 3 | 5 | 5 | 2 | 2 | **17** |
| 4 | C. Ask the lead to edit the board brief's FILES to the single path, then re-push the md | 4 | 5 | 2 | 2 | 3 | **16** |
| 5 | E. Push the md and the test file together | 1 | 5 | 3 | 5 | 1 | **15** |

**Winner: Option A (23/25).** Execute A first. D is the fallback only if the
lead will not apply the patch. B repeats the exact ground (the md path is
still unseeable). C is a self-block on a step the builder can do itself. E
keeps the unseeable path in the diff and invites the same FIX.

### Why A wins

A is the only option that scores 5 on both landing probability and evidence:
it landed three times on 2026-12-10 (git31 `c1e9fc0`, git7 `b7c9315`, fill-9
`b44a490`), it keeps the deliverable verbatim so the lead can land it, and
its test pin makes the hand-off checkable instead of a promise. Its one cost
is real: the lead must apply the patch and drop the pin, which is why C5 is 4
and not 5.

## Generalizable recovery checklist (after any FIX)

1. **R1 - Read the exact check.** Quote the FIX's own wording; do not re-push
   before measuring it (H03/S02). For outside-FILES the check is the file set.
2. **R2 - Measure both sides.** Print `files_of(brief)` and
   `git diff --name-only origin/main...HEAD`; name the mismatched path.
3. **R3 - Stop repeating the same path.** If the mismatch is the parser's
   first-token rule, another push of the same diff cannot pass.
4. **R4 - Move the deliverable to an accepted path.** Keep exactly one changed
   file vs base (L03/S05); drop the paths the lander cannot see.
5. **R5 - Embed the real deliverable verbatim** in a READY-PATCH string, and
   pin the landed file with `xfail(strict=True)` (XPASS strict on land is the
   signal).
6. **R6 - Keep one anchor test that passes without the patch,** so the branch
   is green and the evidence is not vacuous.
7. **R7 - Temp-apply the patch and run the brief's exact CHECK.** Record the
   literal output and grep count; then remove the patch.
8. **R8 - Commit with the ground and the recovery in the message,** then post
   a fresh SEEN and a fresh READY on the new sha (K05).
9. **R9 - Never add a cap or rule to force a pass** (class 11) and never call
   it done without the CHECK output (class 12).

## First executable builder step (for the follow-up row)

- **File:** `tests/test_fix_recovery_route.py` (new) -- red first: a
  seat-prefixed FILES plus a `studies/...` changed path routes to
  `ready-patch`; a single-path FILES routes to `direct`.
- **Then:** `superleader/fix_recovery.py` (new, small):
  `route(brief_text, changed_paths)` reuses
  `superleader.files_disjoint.files_of` and returns `direct` |
  `ready-patch` | `fix-brief`; no new parser.
- **Check:** `python3 -m pytest tests/test_fix_recovery_route.py -q` (must
  fail before the module and pass after); full gate
  `python3 -m pytest -q`.
- **Why this one:** it automates R2/R3 for every row, and the parser plus the
  gate already exist, so the build is one function and its tests.

## Dated sources

All 8 sources are inside their thresholds for the 2026-12-10 study date
(tools/APIs after 2026-10-11, 60 days; methods after 2024-12-10, 2 years).

| # | Name | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | fill-9 round-2 commit `b44a490` (row `t_26121014385933fe31`): 1 file, 315 insertions | 2026-12-10 | `git show --stat b44a490` | Tool/artifact, within 60d |
| 2 | fill-9 FIX quote and round-1 change set in `tests/test_board_snapshot_diff.py` | 2026-12-10 | `git show b44a490:tests/test_board_snapshot_diff.py` | Artifact, within 60d |
| 3 | `superleader/files_disjoint.py` parser (`files_of` / `_clean_entry`), commit `34de7b2` | 2026-12-08 | `git show 34de7b2:superleader/files_disjoint.py` | Tool, within 60d |
| 4 | `superleader/land_gate.py` FIX-after-READY rule, commit `2bc5454` | 2026-12-09 | `git show 2bc5454:superleader/land_gate.py` | Tool, within 60d |
| 5 | `superleader/ready_note.py` READY/SEEN writer, commit `8d95d45` | 2026-12-08 | `git show 8d95d45:superleader/ready_note.py` | Tool, within 60d |
| 6 | Lander FIX taxonomy study, commit `b7c9315` (182 refs, 43 named, G1 = 19) | 2026-12-10 | `git show b7c9315:tests/test_lander_fix_taxonomy.py` | Method, within 2y |
| 7 | Correlation tail study, commit `c1e9fc0` (landed test-only READY-PATCH after the same FIX) | 2026-12-10 | `git show c1e9fc0:tests/test_correlation_tail_dependence_1210.py` | Method, within 2y |
| 8 | Landing how-to, commit `342b8ff` (SEEN + READY gate order) | 2026-12-06 | `git show 342b8ff:docs/howto/landing.md` | Method, within 2y |

## Row note

Prior work reused: my landed fill-9 row (`b44a490`, row
`t_26121014385933fe31`), the taxonomy census (`b7c9315`), the parser
(`34de7b2`), the gate (`2bc5454`) and the READY/SEEN writer (`8d95d45`).
Gap researched: the recovery *choice* after an outside-FILES FIX, ranked
across the options a builder actually controls. Winner: Option A, the
test-only READY-PATCH route (23/25). First executable step:
`tests/test_fix_recovery_route.py` then `superleader/fix_recovery.py`, check
`python3 -m pytest tests/test_fix_recovery_route.py -q`.
'''

# --- END studies/fill9-landing-recovery-1210.md (READY-PATCH) ---

_DATE_RE = re.compile(r"20(?:24|25|26)-[0-9]{2}-[0-9]{2}")


def _dated_lines(text):
    """Lines carrying a YYYY-MM-DD date (the brief CHECK grep shape)."""
    return [line for line in text.splitlines() if _DATE_RE.search(line)]


def test_embedded_study_passes_brief_seen_check_shape():
    """Brief CHECK shape: non-empty and >=5 dated lines (grep -c)."""
    assert STUDY_TEXT.strip()
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_dated_rows():
    """The ## Dated sources table itself carries >=5 dated source rows."""
    sources = STUDY_TEXT.split("## Dated sources", 1)[1].split("## Row note", 1)[0]
    assert len(_dated_lines(sources)) >= 5
    # In-threshold anchors named in the brief for a 2026-12-10 study.
    for dated in ("2026-12-10", "2026-12-09", "2026-12-08", "2026-12-06"):
        assert dated in sources, dated


def test_timeline_and_root_cause_anchors():
    """The case's shas, timestamps and measured files_of outputs are pinned."""
    for anchor in (
        "t_26121014385933fe31",
        "b44a49017d9e",
        "16:09:06Z",
        "16:06:25Z",
        "4d76cc2b8670",
        "16:08:52Z",
        "866251b",
    ):
        assert anchor in STUDY_TEXT, anchor
    assert "['git21', 'git41']" in STUDY_TEXT
    assert "'tools/test_board_snapshot_diff.py'" in STUDY_TEXT
    assert "files-outside-FILES" in STUDY_TEXT


def test_recipe_has_three_scored_options_and_winner():
    """Done-when: >=3 scored options, hand-summed totals, winner named."""
    totals = re.findall(r"\| \*{0,2}(\d+)\*{0,2} \|$", STUDY_TEXT, re.M)
    assert totals == ["23", "18", "17", "16", "15"], totals  # A D B C E
    assert 5 + 5 + 4 + 5 + 4 == 23  # option A, criteria C1..C5
    assert 4 + 2 + 4 + 5 + 3 == 18  # option D
    assert "**Winner: Option A" in STUDY_TEXT


def test_prior_work_names_own_landed_row():
    """Prior-work list must name my landed fill-9 row and its commit."""
    assert "## Prior work read" in STUDY_TEXT
    assert "b44a490" in STUDY_TEXT
    assert "tests/test_board_snapshot_diff.py" in STUDY_TEXT
    assert "t_26121014385933fe31" in STUDY_TEXT


def test_recovery_checklist_and_first_step_present():
    """The general checklist and the follow-up builder step are named."""
    for item in ("R1", "R2", "R3", "R4", "R5", "R6", "R7", "R8", "R9"):
        assert item + " -" in STUDY_TEXT, item
    assert "class 11" in STUDY_TEXT and "class 12" in STUDY_TEXT
    assert "`tests/test_fix_recovery_route.py`" in STUDY_TEXT
    assert "python3 -m pytest tests/test_fix_recovery_route.py -q" in STUDY_TEXT


def test_study_note_five_parts_present():
    """FIRST-GO: ASKS, BEST, DATA, PLAN, DONE-10/10 all in the study."""
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_no_leak_literal_in_embedded_study():
    """No email-shaped or home-path literal ships in the study text."""
    at = chr(64)
    email_re = re.compile(
        r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)
    assert "ghp_" not in STUDY_TEXT and "sk-" not in STUDY_TEXT


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    """Landed-file pin: after READY-PATCH lands, xfail goes XPASS(strict)."""
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
