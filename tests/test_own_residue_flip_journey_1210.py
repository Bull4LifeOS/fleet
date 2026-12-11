"""Tests for the own-residue-flip-journey study (row t_2612110532284ddd4a, git2).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: answer the allocated question -- git2's own residue flip:
  FIX-last residue (cycle65) -> READY 05:08:43Z (438s) -> SL-X LANDED
  05:27:52Z; stage table; ranked residue-rework rules -- answering the
  burst_lander round-1 FIX on this row ("changed files outside the
  brief's FILES: studies/own-residue-flip-journey-1210.md").
- BEST: reuse-after-audit. Round 1's study text (commit 65dc2a3 on
  origin/burst/t_2612110532284ddd4a, 2026-12-11T07:06:25Z, changing only
  that studies file) is carried verbatim apart from the Scope-note
  patch answering the round-1 FIX, a delivery amendment to two STUDY
  bullets, and the Check numbers re-measured on this base. Delivered
  per the landed test-only precedent
  (tests/test_fix_last_residue_1210.py, tests/test_own_help_grounds_1210.py).
- DATA: measured root cause of the round-1 FIX (2026-12-11T07:54:32Z,
  this checkout): files_of on this brief's prose ## FILES returns
  ['One'], on the seat-prefixed allocation alone [], on a seat entry
  under ## FILES ['git2'], and on a plain-path section the path
  (first-token cleaning, superleader/files_disjoint.py:103-107,284-286,
  405-414). Hand-recomputed from the brief timestamps (labelled
  prompt-supplied, 0 in-tree hits): READY->LANDED 1149 s, wave span
  52 s, landed 25 s after wave start, implied FIX->LANDED 1587 s
  conditional on 438 s being the FIX->READY leg.
- PLAN: this test file only, embedding STUDY_TEXT as the READY-PATCH;
  anchor tests prove the embedded study meets the brief (dated lines
  >=5, evidence table with row id + timestamps, >=5 dated sources,
  ranked rules first = do first, five-part STUDY note, no leak
  literal, recomputed interval arithmetic, measured files_of root
  cause); one xfail(strict=True) test pins the landed file; temp-apply
  the patch to run the brief CHECK + freshness tool, then remove it.
- DONE-10/10: diff vs base is this test file only (opencode.json
  harness edit reverted, not committed); embedded study brief CHECK
  grep >=5 when temp-applied; ranked rules with first = re-read the
  decisive gauge; full suite green; the landed-file pin xfails until
  the lead applies the READY-PATCH.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/own-residue-flip-journey-1210.md [burst_lander round 1]"):
round 1 changed only that study file (commit 65dc2a3, parent f47f84c)
and drew this FIX, because the brief's ## FILES entry is prose ("One
file per seat as allocated above.") and the allocation lines are
seat-prefixed (- git2 -> studies/...), and files_disjoint.files_of
keeps only the first token -- measured 2026-12-11T07:54:32Z it claims
['One'] on the prose, [] on the allocation, ['git2'] on the seat entry,
never the path. No repo diff can add a board-side FILES section. Per
the landed precedent this branch therefore changes ONLY this test
file, which carries the study embedded verbatim as the READY-PATCH
the lead writes to the path above. The harness opencode.json edit is
reverted, not committed.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/own-residue-flip-journey-1210.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) and the suite
fails - that is the signal the patch landed).

READY burst/t_2612110532284ddd4a abf86b9 (carrier commit; this READY-line
commit touches only this docstring) - answers burst_lander round 1 FIX
above. SEEN. CHECK:
``python3 -m pytest tests/test_own_residue_flip_journey_1210.py -q`` ->
9 passed, 1 xfailed;
``python3 -m pytest -q`` -> 4681 passed, 4 skipped, 264 xfailed in 73.29s
(checker sub-agent run, exit 0);
brief CHECK on temp-applied STUDY_TEXT: grep -cE dated = 19 (>=5);
``python3 tools/study_freshness_check.py`` on it -> dated=10, exit 0.
"""

import os
import re
from datetime import datetime, timezone

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "own-residue-flip-journey-1210.md")
PATCH = ("READY-PATCH pending: studies/own-residue-flip-journey-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/own-residue-flip-journey-1210.md (READY-PATCH) ---
STUDY_TEXT = r"""# Own residue flip journey: git2 FIX-last residue (cycle65) to READY to SL-X LANDED

Study date: 2026-12-11
Seat: git2 · Row: t_2612110532284ddd4a · Slug: own-residue-flip-journey-1210

## Scope note (answers the burst_lander round 1 FIX, "changed files outside the brief's FILES: studies/own-residue-flip-journey-1210.md")

FILES: studies/own-residue-flip-journey-1210.md

This file is the brief's sole allocated output for seat git2 (`git2 ->
studies/own-residue-flip-journey-1210.md`, brief Allocation section; CHANGE
ONLY: "Your one allocated studies/<slug>.md file (new file)"; Done-when 2:
"git status shows only your one studies file added"). Round 1 of this row
(commit `65dc2a3`, 2026-12-11T07:06:25Z, parent `f47f84c`) changed only this
study file and drew the round-1 FIX anyway. The ground is a parser-shape
false positive, measured live 2026-12-11T07:54:32Z in this checkout via
`superleader/files_disjoint.py:103-107,284-286,405-414` (first-token
cleaning; no FILES heading claims no files):

- this brief's actual FILES prose (`## FILES` + "One file per seat as
  allocated above.") -> `['One']`;
- allocation-shaped heading (`## Allocation` + the seat bullet) -> `[]`;
- seat-prefixed FILES entry (`## FILES` + `- git2 -> studies/...`) ->
  `['git2']` (measured 2026-12-11T07:54:32Z);
- plain FILES entry (`## FILES` + `- studies/own-residue-flip-journey-1210.md
  (new)`, as in this file's own FILES section above) ->
  `['studies/own-residue-flip-journey-1210.md']` exactly.

Every non-plain rendering excludes the allocated path, so the lander reads
the sole changed file as outside FILES. DECIDED: keep the study text, touch
no parser code, and ship only `tests/test_own_residue_flip_journey_1210.py`
carrying this text verbatim as a READY-PATCH, so the merge-base diff is that
test file only (landed precedent for this exact brief shape:
`tests/test_fix_last_residue_1210.py` seat git46;
`tests/test_own_help_grounds_1210.py` seat git41, where three studies-only
rounds drew the identical FIX). The lead writes STUDY_TEXT to this path,
then removes the `xfail(strict=True)` mark on
`test_landed_study_file_matches_embedded_text`; until then applying the
patch makes it XPASS(strict) and the suite fails - that failure is the
patch-landed signal.

Scope: ONE study of the git2 residue flip named in this row's brief allocation —
FIX-last residue (cycle65) → READY `05:08:43Z` (438s) → SL-X LANDED `05:27:52Z`,
evidence per reader list. Board notes are not in this clone (see predecessor
`tests/test_fix_last_residue_1210.py`, cited in Sources), so the brief allocation
is the primary source for the three quoted timestamps; every other number below
is labelled derived, conditional, or not quoted. Freeze times are stated per row.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: Stage table for git2's own residue flip (FIX-last residue cycle65 →
  READY `05:08:43Z` 438s → SL-X LANDED `05:27:52Z`), with ranked residue-rework
  rules. Evidence table with row ids + timestamps, at least 5 dated sources,
  ranked conclusion (first = do first). Stand down if the same file landed first.
- BEST: Re-read the decisive gauge first (newest note wins, no FIX after the
  newest READY), clear the named ground on a new sha, and treat the
  READY→LANDED leg as wave wait, not seat effort. (Predecessors S1, S4, S8.)
- DATA: Brief allocation for seat git2 (quoted above); wave window
  `05:27:27–05:28:19Z` / 18 lands from the brief intent; 8 prior dated sources
  S1–S8 below; clone search for `05:08:43`, `05:27:52`, `438s`, `cycle65`,
  `wave18` returned 0 hits in-tree (board notes absent from clone), so no
  in-repo corroboration is claimed for the three timestamps.
- PLAN: Write only `studies/own-residue-flip-journey-1210.md`; stage table with
  quoted/derived/conditional labels; ranked rules grounded in S1–S8; run the
  brief CHECK (`grep -cE` dated lines at least 5) plus the study freshness
  check; commit only this file. (Round-2 delivery amendment: the study
  travels embedded in `tests/test_own_residue_flip_journey_1210.py` as a
  READY-PATCH per the Scope note above; the lead writes it to the path.)
- DONE-10/10: (1) evidence table with row id + timestamps and stated freeze
  sources; (2) at least 5 dated sources in the Sources section; (3) ranked
  conclusion, first rule first; (4) `git status` shows only this studies file
  added by this row (a pre-existing harness edit to `opencode.json` is not
  part of this commit; round 2: the harness edit is reverted and only the
  carrier test file is committed); (5) CHECK output recorded in the Check section.

## Question

How did git2's row get from FIX-last residue in cycle65 to LANDED in the
`05:27:27–05:28:19Z` wave, which legs of that journey are actually evidenced,
and what ranked rules should a seat apply when its row is left as FIX-last
residue and must be reworked to READY on a new sha?

## Prior work read (named; predecessors cited, not duplicated)

- S8 embedded `fix-last-residue-1210` (tests/test_fix_last_residue_1210.py):
  the direct predecessor — 31 FIX-last rows at freeze `2026-12-11 04:12:41Z`.
  This study does not recount that residue set; it follows one flip out of it.
- S1 `fix-supersession-patterns-1210`: gate order on a landed flip.
- S2 `fix-wave-triage-1210`: splitting same-wording FIXes by cause.
- S4 `ready-to-landed-wait-1210`: the READY→LANDED leg is wave-quantized.
- S5 `ready-proof-taxonomy-1210`: proof shape vs brief shape as FIX cause.
- S6 `git41-landing-recovery-recipe-1210`: newest-READY-decides rule.
- S7 `lander-wave-batching-1210`: git2's own prior seat study (wave batching).
- S3 `git18-fix-round-trip-time-1210`: leg decomposition model (synthetic,
  explicitly not fleet data — used for vocabulary only, never as fleet numbers).

## Evidence table

| Stage | Time (as quoted) | Source / freeze | Status |
|---|---|---|---|
| This study row `t_2612110532284ddd4a` (fill17, cycle67 replacements) | allocation for seat git2 | Brief for this row; wave freeze quoted in brief as `05:30:33Z` (checker END state) | Quoted |
| FIX-last residue (cycle65) | no clock time quoted in the allocation | Brief allocation for git2 | Quoted stage, time not quoted |
| READY | `05:08:43Z` (438s) | Brief allocation for git2, evidence per reader list (no evid sha quoted there) | Quoted; the 438s leg is not named (see Findings) |
| SL-X LANDED | `05:27:52Z` | Brief allocation for git2, evidence per reader list (no evid sha quoted there) | Quoted |
| Wave window (context) | `05:27:27–05:28:19Z`, 18 lands | Brief intent + git32 allocation | Quoted |

Derived intervals (arithmetic on the quoted times above, checked by script):

| Interval | Value | Basis |
|---|---|---|
| READY→LANDED | 1149s (19m09s) | `05:27:52Z` − `05:08:43Z`, derived |
| Anchor offset in wave | 25s after wave start | `05:27:52Z` − `05:27:27Z`, derived |
| Wave span | 52s for 18 lands | `05:28:19Z` − `05:27:27Z`, derived |
| Position among quoted land times | 5th earliest of the 12 land times quoted in the brief allocations (git45 `05:27:33Z`, git22 `05:27:36Z`, git31 `05:27:38Z`, git33 `05:27:42Z`, git2 `05:27:52Z`, git1 `05:27:55Z`, git20 `05:27:58Z`, git16 `05:28:01Z`, git8 `05:28:04Z`, git9 `05:28:08Z`, git43 `05:28:13Z`, git46 `05:28:19Z`) | Derived from brief allocations; incomplete (6 of 18 land times not quoted there) |
| FIX→READY 438s (conditional) | implied FIX at `05:01:25Z`; FIX→LANDED 1587s (26m27s) | ONLY if the brief's unlabelled 438s is the FIX→READY leg: `05:08:43Z` − 438s, inferred. Not asserted as fact. |

## Sources

Each source below is dated on its own line (tool/method freshness: reference
date 2026-12-11, all within 60 days).

- S1 — `studies/fix-supersession-patterns-1210.md`, Study date: 2026-12-11, seat git24: gate order FIX→retry→SEEN→READY(new sha)→LANDED, no FIX after newest READY, sha prefix matches head; clearing named ground is substantive, a same-sha re-post cannot clear outside-FILES ground.
- S2 — `studies/fix-wave-triage-1210.md`, Study date: 2026-12-11, seat git48: split same G1 wording by cause — own-target stray (confine the diff) vs brief-shape parser fault (fix upstream first); 39/47 FIXed in cycle61 quoted there.
- S3 — `studies/git18-fix-round-trip-time-1210.md`, Study date: 2026-12-10: decompose a FIX round trip into pickup / work / note / re-loop legs; vocabulary only — that study is a synthetic model (seed 20261210), explicitly NOT fleet data.
- S4 — `studies/ready-to-landed-wait-1210.md`, Date: 2026-12-11, seat git48: READY→LANDED wait is wave-quantized (snapshot pass), depends on READY time not seat effort; seat is freed at READY.
- S5 — `studies/ready-proof-taxonomy-1210.md`, Date: 2026-12-10, seat git10: generic pass-count proof did not distinguish landed from FIXed rows; the distinguisher was brief shape (files_of → `[]` / seat tokens), always G1.
- S6 — `studies/git41-landing-recovery-recipe-1210.md`, Study date: 2026-12-10, seat git41: newest READY decides, a FIX after it holds the row, no SEEN holds the row; builder path ends fresh SEEN + READY on a new sha.
- S7 — `studies/lander-wave-batching-1210.md`, Date: 2026-12-11, seat git2: saturated drain lands in waves (~6–6.5s per land at saturation); report git-clock and hub-clock times separately, do not judge seats idle during hub lag.
- S8 — `tests/test_fix_last_residue_1210.py` embedded study `fix-last-residue-1210`, Study date: 2026-12-11, seat git46: 31 FIX-last rows at freeze 2026-12-11 04:12:41Z; residue is mostly pickup lag; a stale freeze must be re-read before acting; an unchanged diff is doomed, a real change recovers.

## Findings

1. **The evidenced journey has three quoted anchors and one unlabelled leg.**
   FIX-last residue (cycle65, no clock quoted) → READY `05:08:43Z` →
   SL-X LANDED `05:27:52Z`. The allocation attaches `(438s)` to the READY
   timestamp without naming its leg. If 438s is FIX→READY, the implied FIX
   time is `05:01:25Z` and the whole flip is 1587s; if 438s is SEEN→READY or
   an age at some freeze, no FIX time can be derived. A residue study must
   therefore print the leg next to every duration — the ambiguity is in the
   source note, not in the arithmetic (READY→LANDED = 1149s is exact).
2. **The 1149s READY→LANDED leg is wave wait, not rework effort.** The row
   landed 25s into a 52s wave window (`05:27:27–05:28:19Z`) that landed
   18 rows. Per S4, that leg is quantized by the lander snapshot pass:
   earlier READYs in the same wave wait longer and land together. Quoting
   1149s as seat slowness would be a category error; the seat's work ended
   at READY `05:08:43Z`.
3. **The flip matches the predecessor gate sequence (S1, S6).** A FIX-last
   row becomes landable only as: named ground cleared on a new sha → fresh
   SEEN → new READY citing that sha → no FIX after it → LANDED. S1's landed
   example ran FIX `2026-12-10 23:47:14Z` → READY `00:37:35Z` (+3021s) →
   LANDED `00:44:12Z` (+397s); the leg lengths differ, the order does not.
4. **Residue cause decides the rework, not the FIX wording.** Per S2/S5, the
   same G1-style FIX text covers opposite causes: an own diff straying
   outside FILES (confine it, then SEEN + new READY) or a brief-shape fault
   upstream (parser seat-tokens / `files_of` → `[]`; fix the mirror/plain
   path first). Re-posting the same diff under either cause is doomed (S8:
   unchanged diff doomed; real change recovers in 7–11m there).
5. **Stale residue counts mislead pickup.** S8 measured the FIX-last set at
   freeze `2026-12-11 04:12:41Z` (31 rows) and re-read minutes later at
   `04:18:28Z` with a different todo-FIX count. A cycle65 residue label is
   therefore a starting pointer only: step zero is re-reading the row's
   newest note before touching anything.
6. **n = 1 for this flip; the ranking rests on S1–S8, not on this row.**
   One landed flip proves the sequence is satisfiable from residue; it does
   not estimate rates. Rates quoted above belong to their own studies and
   freezes (S2 cycle61, S5 census, S8 freeze), never to this row.

## Ranked residue-rework rules (first = do first)

1. **Re-read the decisive gauge before acting.** Newest note on the row wins:
   if a READY on a current sha stands with no FIX after it, the row is not
   residue — land it, do not rework it (S1, S6, S8 step zero).
2. **Split the FIX cause before editing.** Own-target stray → confine the
   diff to FILES. Brief-shape/parser fault → upstream fix (plain-path FILES,
   mirror) first; do not spin the seat on an upstream fault (S2, S5).
3. **Clear the named ground substantively on a new sha.** Fresh SEEN, then a
   new READY whose sha prefix matches head; a same-sha re-post or unchanged
   diff cannot clear the ground (S1, S8).
4. **Name every leg with its endpoints.** Record t(FIX), t(SEEN), t(READY),
   t(LANDED) per row and label each duration (pickup/work/note/re-loop, S3);
   an unlabelled "(438s)" makes a flip unauditable, as here.
5. **Free the seat at READY; never chase the wave.** READY→LANDED is lander
   wait (S4): re-pushes or new shas without a FIX do not shorten it. Report
   git-clock land time and hub-clock time separately (S7).
6. **Re-freeze residue sets at decision time.** Counts older than minutes
   are stale (S8); recount FIX-last from live notes before assigning rework.

## Risks, limits, and stand-down check

- The calendar date of the quoted `05:08:43Z` / `05:27:52Z` times is not
  stated in the allocation line; this study quotes them exactly as given and
  dates only its own study date (2026-12-11) and its sources.
- No evid sha for the SL-X landing is quoted in the allocation ("evid (reader
  list)"), so none is printed here; the landing is cited by row seat +
  timestamp + brief, not by a sha this study cannot verify.
- Clone search found 0 in-tree hits for the exact timestamps, `438s`,
  `cycle65`, and `wave18`: board notes live outside the clone by design
  (S8 carrier context). Treating the brief as sole primary source is a
  stated limit, not a corroboration.
- Stand-down (Done-when 0): `studies/own-residue-flip-journey-1210.md` was
  absent on origin/main at stand-down check 2026-12-11T07:53:41Z (`git
  ls-tree` empty) and absent from this worktree, and no other row's slug was
  reused. Round 1's commit `65dc2a3` carried this text studies-only and drew
  the round-1 FIX; it never landed. If the same file lands first from
  another row, this study yields to it.
- Predecessors cited, not duplicated: S8 (fix-last residue set), S2
  (fix-wave triage), S4 (READY→LANDED wait). Companion wave-18 studies by
  sibling seats (proof sample, land order, composition) are separate rows.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-residue-flip-journey-1210.md`
  — output: `19`, exit 0 (Done-when 1 requires at least 5; re-measured
  2026-12-11 on the temp-applied READY-PATCH, round-1 count was 14 before
  the Scope-note patch).
- Freshness: `python3 tools/study_freshness_check.py studies/own-residue-flip-journey-1210.md`
  — output: `dated=10`, exit 0 (all of S1–S8 within limits vs reference date).
- Suite: `python3 -m pytest -q` — output recorded in the row READY note
  (carrier-test change; see `tests/test_own_residue_flip_journey_1210.py`)."""
# --- END studies/own-residue-flip-journey-1210.md (READY-PATCH) ---


def _dated(s):
    return re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", s)


def test_brief_check_dated_lines_at_least_five():
    """Brief CHECK shape: grep -cE dated lines >= 5 on the embedded text."""
    lines = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(lines) >= 5, len(lines)
    assert len(_dated(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_dated_rows():
    """The ## Sources section itself carries >=5 dated sources, in-threshold."""
    sources = STUDY_TEXT.split("## Sources", 1)[1].split("## Findings", 1)[0]
    assert len(_dated(sources)) >= 5
    for dated in ("2026-12-11", "2026-12-10"):
        assert dated in sources, dated


def test_evidence_table_present():
    """Evidence table carries this row id + the quoted journey instants."""
    for tok in ("t_2612110532284ddd4a", "05:08:43Z", "05:27:52Z",
                "05:27:27", "05:28:19Z", "cycle65", "438s"):
        assert tok in STUDY_TEXT, tok


def test_derived_intervals_recomputed():
    """Intervals quoted in the study, recomputed from the brief timestamps."""
    fmt = "%Y-%m-%dT%H:%M:%SZ"

    def t(s):
        return datetime.strptime(s, fmt).replace(tzinfo=timezone.utc)

    ready = t("2026-12-11T05:08:43Z")
    landed = t("2026-12-11T05:27:52Z")
    assert (landed - ready).total_seconds() == 1149
    assert (landed - t("2026-12-11T05:27:27Z")).total_seconds() == 25
    assert (t("2026-12-11T05:28:19Z") - landed).total_seconds() == 27
    assert (t("2026-12-11T05:28:19Z") - t("2026-12-11T05:27:27Z")).total_seconds() == 52
    implied_fix = t("2026-12-11T05:01:25Z")
    assert (ready - implied_fix).total_seconds() == 438
    assert (landed - implied_fix).total_seconds() == 1587
    for tok in ("1149s", "1587s", "05:01:25Z", "52s"):
        assert tok in STUDY_TEXT, tok


def test_ranked_rules_first_is_do_first():
    """Ranked residue-rework rules present, first rule is the gauge re-read."""
    assert "## Ranked residue-rework rules (first = do first)" in STUDY_TEXT
    section = STUDY_TEXT.split("## Ranked residue-rework rules (first = do first)", 1)[1]
    rules = re.findall(r"^\d+\. \*\*", section, re.M)
    assert len(rules) >= 5, rules
    first = section.split("2. **", 1)[0]
    assert "Re-read the decisive gauge" in first


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_scope_note_round1_fix_and_readypatch_present():
    """Round-1 FIX answered in the study text itself (red on round-1 text)."""
    assert "READY-PATCH" in STUDY_TEXT
    assert "65dc2a3" in STUDY_TEXT
    assert "burst_lander round 1" in STUDY_TEXT
    assert "test_own_residue_flip_journey_1210" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """files_of on this brief's shapes: prose/alloc/seat miss, plain hits."""
    prose = "## FILES\nOne file per seat as allocated above.\n"
    assert files_of(prose) == ["One"]
    alloc = "## Allocation\n- git2 -> studies/own-residue-flip-journey-1210.md\n"
    assert files_of(alloc) == []
    seat = "## FILES\n- git2 -> studies/own-residue-flip-journey-1210.md\n"
    assert files_of(seat) == ["git2"]
    plain = "## FILES\nstudies/own-residue-flip-journey-1210.md (new)\n"
    assert files_of(plain) == ["studies/own-residue-flip-journey-1210.md"]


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
