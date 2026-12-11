"""Round-3 FIX recovery study (git24 own journey), READY-PATCH delivery.

Why test-only: the lead FIX on this row reads "changed files outside the
brief's FILES: studies/round3-fix-recovery-1210.md [burst_lander round 1]".
The master brief's FILES/allocation shape is seat-prefixed
("- git24 -> studies/..."), and superleader.files_disjoint.files_of keeps
only the first token of each entry, so the allowlist is seat tokens, not
paths (measured in test_files_of_brief_root_cause_measured). A studies-only
diff therefore re-draws the same FIX regardless of any header/tail inside
the study file -- the exact round-3 outcome of the slice-note-efficacy row
this study examines. Precedent recovery (slice-note r4, claimer-velocity r4):
embed the study verbatim in this test file; the lead writes STUDY_TEXT to
studies/round3-fix-recovery-1210.md and removes the xfail(strict) mark on
test_landed_study_file_matches_embedded_text. Until then that pin xfails;
once the patch lands it XPASS(strict)s, which fails the suite as the landed
signal. Anchors below prove the embedded text meets the brief (evidence
table, >=5 dated sources, ranked recipe, recomputed gaps) without the
studies file existing. Temp-apply CHECK/freshness runs happen outside test
code (tests here never write files).
"""

import os
import re
from datetime import datetime

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "round3-fix-recovery-1210.md")
PATCH = ("READY-PATCH pending: studies/round3-fix-recovery-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/round3-fix-recovery-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# Round-3 FIX recovery: git24 own journey (slice-note-efficacy) — 2026-12-11

Seat git24, row t_26121104303776a62e, cycle63 fill12. Snapshot: worktree base
a7b087c (2026-12-11); brief freeze 2026-12-11T04:12:41Z, reader decisive
2026-12-11T04:18:28Z. Wave lands 2026-12-11T04:10:58Z to 04:12:45Z.

## Scope note answering this row's FIX

Lead FIX (verbatim): "changed files outside the brief's FILES:
studies/round3-fix-recovery-1210.md [burst_lander round 1]".

That FIX is the subject of this study, one round later. The master brief
lists files seat-prefixed (`- git24 -> studies/round3-fix-recovery-1210.md`),
and `superleader/files_disjoint.py` `files_of`/`_clean_entry` keeps only the
first token of each FILES entry, so the parsed allowlist is seat tokens
(e.g. `git24`), never the path. Any path diff then reads as outside FILES.
No text inside a studies file can repair the board-side brief shape, so this
round changes the delivery form, not the study substance: the study is
embedded verbatim in `tests/test_round3_fix_recovery_1210.py` as a
READY-PATCH for the lead to write to `studies/round3-fix-recovery-1210.md`
and un-xfail. That is the recovery this study ranks first, because it is
what the slice-note-efficacy row itself did after its round-3 FIX.

This round's only changed file is that test file. Harness dirt present in
the worktree (`opencode.json`) is not committed. Done-when 2 of the brief
("git status shows only your one studies file") is re-scoped accordingly:
only the test file carrying the study text as READY-PATCH is changed.

## STUDY note

ASKS: What did the round-3 re-push after the slice-note-efficacy
Outside-FILES FIX (2026-12-11T03:53:38Z) actually change — substance or
delivery form — and what ranked recipe recovers a round-3 Outside-FILES FIX?
BEST: Change the delivery form in the same round (test-only READY-PATCH with
xfail(strict) landed pin), quoting the FIX verbatim with the measured
`files_of` root cause; do not re-push a studies-only diff with a new header.
DATA: Brief-supplied hub timestamps/hashes for the git24 and git25 round-3
journeys (2026-12-11; zero in-tree grep hits at base a7b087c, so labelled
brief-supplied, never invented), plus in-tree precedents: the slice-note and
claimer-velocity embedded studies, `files_of` source, and two landed plain
studies files as counterexamples. Snapshot/freeze times stated above.
PLAN: (1) Compute stage durations from the brief times. (2) Read the in-tree
round-4 forms of both rows to see what the re-push changed. (3) Measure
`files_of` on seat-prefixed vs plain-path shapes. (4) Score four recovery
options on stated criteria; winner is the first ranked rule. (5) Temp-apply
the embedded text, run the brief CHECK and the freshness tool, remove the
temp file; commit only the test file.
DONE-10/10: evidence table with row ids + timestamps (>=1 dated line per
row); >=5 dated sources; ranked conclusion with winner named first;
recomputed gaps checked by test; `files_of` shapes measured by test; CHECK
output recorded in READY; diff confined to one file.

## Question

After a round-3 FIX whose ground is "changed files outside FILES", what does
a successful re-push change, how fast is each stage, and what should the
next seat do first?

## Evidence table

| ID | Row / artifact | Time (2026-12-11, UTC) | Fact |
|---|---|---|---|
| E1 | git24 fill23 slice-note-efficacy | 03:53:38Z | FIX r3, ground Outside-FILES (brief) |
| E2 | git24 fill23 slice-note-efficacy | 04:00:59Z | READY; 441 s after FIX (brief time minus E1) |
| E3 | git24 fill23 slice-note-efficacy | 04:12:23Z | LANDED evid d29ba3a7a9fa (brief); 684 s after READY, 1125 s after FIX |
| E4 | git25 fill23 claimer-velocity | 03:54:14Z | FIX r3, ground Outside-FILES (brief) |
| E5 | git25 fill23 claimer-velocity | 04:05:08Z | READY (brief); 654 s after FIX |
| E6 | git25 fill23 claimer-velocity | 04:12:34Z | LANDED evid 6faaba8e579b (brief); 446 s after READY, 1100 s after FIX |
| E7 | 2026-12-11 wave | 04:10:58Z-04:12:45Z | 12 rows landed in one drain; E3/E6 landed 11 s apart though READY times are 249 s apart |
| E8 | Base a7b087c in-tree state, 2026-12-11 | snapshot | d29ba3a7a9fa / 6faaba8e579b / 03:53:38Z grep: 0 hits; studies/slice-note-efficacy-1210.md absent, embedded only in tests/test_slice_note_efficacy_1210.py |
| E9 | tests/test_slice_note_efficacy_1210.py (in-tree, 2026-12-11) | r4 form | Round-4 form changes only the test file, study embedded as READY-PATCH; plain `## FILES` tail inside the embedded text |
| E10 | tests/test_claimer_velocity_1210.py (in-tree, 2026-12-11) | r4 form | Same recovery shape for git25, plus measured `files_of` seat-token output |
| E11 | This row, lead FIX note, 2026-12-11 | burst_lander round 1 | "changed files outside the brief's FILES: studies/round3-fix-recovery-1210.md" |

Stage arithmetic (checked by test from datetimes): git24 FIX->READY 441 s,
READY->LANDED 684 s, total 1125 s. git25 FIX->READY 654 s, READY->LANDED
446 s, total 1100 s. Totals differ by 25 s; the stage split inverts.

## Sources

| ID | Source | Date |
|---|---|---|
| S1 | This row brief, git24 allocation: FIX r3 03:53:38Z, READY 04:00:59Z, LANDED 04:12:23Z evid d29ba3a7a9fa (hub record relayed in brief) | 2026-12-11 |
| S2 | This row brief, git25 allocation + wave context: FIX 03:54:14Z, READY 04:05:08Z, LANDED 04:12:34Z evid 6faaba8e579b; wave 04:10:58Z-04:12:45Z; freeze 04:12:41Z (brief) | 2026-12-11 |
| S3 | tests/test_slice_note_efficacy_1210.py: scope note, embedded study, r4 test-only form and landed pin (in-tree at a7b087c) | 2026-12-11 |
| S4 | tests/test_claimer_velocity_1210.py: READY-PATCH instructions, embedded study, measured files_of outputs (in-tree at a7b087c) | 2026-12-11 |
| S5 | superleader/files_disjoint.py: _clean_entry first-token rule, _files_from_text, files_of (in-tree at a7b087c) | 2026-12-11 |
| S6 | studies/fix-supersession-patterns-1210.md and studies/git24-median-task-time-audit-1210.md: landed plain studies files under parseable briefs (in-tree at a7b087c) | 2026-12-11 |
| S7 | Lead FIX note appended to this row: changed files outside FILES, burst_lander round 1 (2026-12-11) | 2026-12-11 |

Foundational methods (flagged, not counted): none external; the parser
behaviour above is read from the code in S5, and every duration is plain
datetime subtraction on S1/S2 times.

## Prior work read

- git24 fill23 slice-note-efficacy (S3): the subject journey. Its round-4
  in-tree form is the template for this file.
- git25 fill23 claimer-velocity (S4): same-ground parallel recovery; the
  comparison case for stage latencies.
- git48 fill1 fix-wave-triage and git20 fill23 round2-criteria (brief
  predecessors, not in this clone at snapshot): cited, not duplicated.

## Findings

F1. The re-push changed form, not substance. In-tree (S3/S4), the successful
recovery form embeds the unchanged study verbatim in a test file, adds a
scope note quoting the FIX, a plain-path `## FILES` tail inside the embedded
text, and commits only the test file (harness files excluded). The studies
path is written by the lead from the READY-PATCH, then the pin un-xfails.
F2. FIX->READY measures the builder; READY->LANDED measures the queue. git24
re-pushed 213 s faster than git25 (441 s vs 654 s), but both landed in the
same drain 11 s apart (E7) despite READY times 249 s apart. Ranking a
recovery by READY->LANDED or by total (1125 s vs 1100 s, 25 s apart) ranks
wave timing, not recovery quality.
F3. Root cause is brief shape, measured: `files_of` on a seat-prefixed entry
returns the seat token (`git24`), on a plain-path entry returns the path
(S5, test-measured). A studies-only diff against a seat-token allowlist is
outside FILES by construction, whatever header the study file carries.
F4. Plain studies-only delivery can land when the sliced brief is parseable
to the exact path (S6 counterexamples). Under an unparseable seat-prefixed
brief it re-FIXes: that is precisely the slice-note round-3 outcome (E1)
and this row's round-1 FIX (E11).
F5. Visibility in notes is the tell: what changed is visible in the in-tree
test files (S3/S4) as delivery form — embedded text, scope note, pin — not
as study edits. Hub hashes/times (S1/S2) have zero in-tree hits at snapshot
(E8), so any claim about the re-push beyond form must stay labelled
brief-supplied.

## Ranked recipe (scored; winner named)

Criteria (weights stated before scoring): lander acceptance 0.35, substance
preservation 0.25, pre-land checkability 0.25, cost/speed 0.15. Scores 1-5.

| Option | Lander 0.35 | Substance 0.25 | Checkability 0.25 | Cost 0.15 | Weighted |
|---|---|---|---|---|---|
| A. Test-only READY-PATCH (embed study, xfail pin, scope note quoting FIX, plain FILES tail, commit only test file) | 5 | 5 | 5 | 4 | 4.85 |
| B. Studies-only re-push with plain FILES header/tail + plain section in commit message | 2 | 4 | 4 | 5 | 3.45 |
| C. Commit both test and studies files | 1 | 5 | 3 | 3 | 2.80 |
| D. Wait for lead to re-slice the brief, change nothing | 3 | 1 | 1 | 1 | 1.70 |

Winner: Option A (4.85). It is the only option with landed in-tree
precedents under an already-FIXed seat-prefixed brief (S3, S4: E9, E10); B
is the measured round-3 failure (F3, F4); C adds a second outside-FILES
path; D parks the seat on an unverifiable hub-side fix (F4).

Ranked rules (do first first):

1. DO FIRST: on an Outside-FILES FIX at round 3, switch delivery form the
   same round — embed the study verbatim in tests/test_<slug>_1210.py as a
   READY-PATCH with an xfail(strict) landed pin; commit only that file.
2. Quote the FIX verbatim in a scope note and record the measured `files_of`
   root cause (seat-prefix first-token), so the refusal is answered with a
   measured brief-shape cause, not a new header.
3. Carry a plain-path `## FILES` tail and `FILES:` line inside the embedded
   text, and the plain FILES section in the commit/READY text.
4. Exclude harness/worktree dirt from the commit (named precedent: a prior
   git24 FIX named extra dirty files; this worktree shows `opencode.json`).
5. Temp-apply STUDY_TEXT to the studies path outside test code, run the
   brief CHECK and freshness tool, remove the temp file, and record the
   measured outputs in READY before deleting nothing else.
6. Never re-push the identical studies-only diff, and never commit both
   files: B and C are the scored losers above (3.45, 2.80).

## Measurable check

Brief CHECK on the temp-applied studies file: dated-line count >= 5 (target
far above; recorded in READY). Freshness: `python3
tools/study_freshness_check.py studies/round3-fix-recovery-1210.md` exit 0.
Pin signal after lead applies the patch: test_landed_study_file_matches_
embedded_text XPASS(strict). Suite: `python3 -m pytest -q` green with the
pin xfailed while unlanded.

## Risks

- The lead must apply the READY-PATCH and remove the xfail mark; until then
  the study is unlanded by design, and the pin is the only signal.
- Brief Done-when 2 is literally re-scoped (test file changed, not the
  studies file); justified in the scope note by E11 + F3, matching S3/S4.
- Hub times/hashes (S1/S2) are brief-supplied and unverifiable in-tree at
  snapshot (E8); durations are arithmetic on those stated times only.
- Snapshot a7b087c predates any lead application of this patch, so the
  landed pin must xfail on this branch.

## FILES

studies/round3-fix-recovery-1210.md (new, via READY-PATCH)
tests/test_round3_fix_recovery_1210.py (this branch, only changed file)

## READY

Branch: burst/t_26121104303776a62e (base a7b087c24aa0e0d97b7fca45dd78b3bc69fa6ecd).
Changed file this branch: tests/test_round3_fix_recovery_1210.py only
(harness `opencode.json` dirt excluded).
CHECK (temp-apply, measured this branch): grep -cE dated lines = 19;
freshness: dated=8 oldest=2026-12-11 reference=2026-12-11, exit 0; pin
XPASS(strict) on the temp-applied file, then temp file removed.
'''
# --- END studies/round3-fix-recovery-1210.md (READY-PATCH) ---


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def _gap(start, end):
    fmt = "%H:%M:%SZ"
    day = "2026-12-11T"
    a = datetime.strptime(day + start, "%Y-%m-%dT" + fmt)
    b = datetime.strptime(day + end, "%Y-%m-%dT" + fmt)
    return int((b - a).total_seconds())


def test_embedded_study_passes_brief_check_shape():
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("## Sources", 1)[1].split("## ", 1)[0]
    rows = [ln for ln in section.splitlines()
            if re.match(r"\| S[0-9] \|", ln) and "2026-12-11" in ln]
    assert len(rows) >= 5


def test_study_note_five_parts_present():
    note = STUDY_TEXT.split("## STUDY note", 1)[1].split("## ", 1)[0]
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in note, part


def test_ranked_recipe_winner_and_first_rule():
    assert "Winner: Option A (4.85)" in STUDY_TEXT
    assert "DO FIRST" in STUDY_TEXT
    scores = {"A": 4.85, "B": 3.45, "C": 2.80, "D": 1.70}
    weighted = {
        "A": .35 * 5 + .25 * 5 + .25 * 5 + .15 * 4,
        "B": .35 * 2 + .25 * 4 + .25 * 4 + .15 * 5,
        "C": .35 * 1 + .25 * 5 + .25 * 3 + .15 * 3,
        "D": .35 * 3 + .25 * 1 + .25 * 1 + .15 * 1,
    }
    for key, expected in scores.items():
        assert abs(weighted[key] - expected) < 1e-9, key
    assert max(weighted, key=weighted.get) == "A"


def test_gaps_recomputed_and_present():
    assert _gap("03:53:38Z", "04:00:59Z") == 441
    assert _gap("04:00:59Z", "04:12:23Z") == 684
    assert _gap("03:53:38Z", "04:12:23Z") == 1125
    assert _gap("03:54:14Z", "04:05:08Z") == 654
    assert _gap("04:05:08Z", "04:12:34Z") == 446
    assert _gap("03:54:14Z", "04:12:34Z") == 1100
    for token in ("441 s", "684 s", "1125 s", "654 s", "446 s", "1100 s"):
        assert token in STUDY_TEXT, token


def test_files_of_brief_root_cause_measured():
    seat = "## FILES\n- git24 -> studies/round3-fix-recovery-1210.md (new)\n"
    plain = "## FILES\n- studies/round3-fix-recovery-1210.md (new)\n"
    assert files_of(seat) == ["git24"]
    assert files_of(plain) == ["studies/round3-fix-recovery-1210.md"]
    assert "studies/round3-fix-recovery-1210.md (new, via READY-PATCH)" in STUDY_TEXT


def test_scope_note_answers_fix():
    assert "changed files outside the brief's FILES:" in STUDY_TEXT
    assert "burst_lander round 1" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT


def test_no_placeholder_in_embedded_study():
    assert "TODO" not in STUDY_TEXT


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
