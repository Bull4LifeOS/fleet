# Exam-case marker lifecycle: planner marker -> builder rule -> pull-step removal

Slug: `exam-marker-lifecycle-1210` · Date: 2026-12-10 · Seat: git2 · Row: t_26121014504504e5cd
FILES: studies/exam-marker-lifecycle-1210.md (new, this study only - nothing else changes)

## FIX answer (round 2 - the lead's round-1 send-back, answered first)

`FIX: changed files outside the brief's FILES: studies/exam-marker-lifecycle-1210.md [burst_lander round 1]`

Root cause measured live in this worktree 2026-12-10: the brief's `FILES` entry is
seat-prefixed (`- git2: studies/exam-marker-lifecycle-1210.md`) and
`superleader/files_disjoint.py` `_clean_entry` keeps only the first token of an entry, so

```
files_of('## FILES\n- git2: studies/exam-marker-lifecycle-1210.md\n')  ->  ['git2']
files_of('## FILES\nstudies/exam-marker-lifecycle-1210.md (new)\n')   ->  ['studies/exam-marker-lifecycle-1210.md']
files_of('INTENT: x\nDONE WHEN: y\n')                                   ->  []
```

so the deliverable reads as outside FILES while the branch changes only that one path.
This is the fleet's known defect G1, measured by the landed studies
`tests/test_lander_fix_taxonomy.py` and `tests/test_correlation_tail_dependence_1210.py:561-567`,
and no repo diff can add a board-side FILES section. The round-1 branch also carried a
second path (the supervisor captured my uncommitted test file as `8a06be3`), which this
round removes from scope: this branch changes `studies/exam-marker-lifecycle-1210.md`
only, and `git status` shows nothing else. The READY note for this branch states that.

## STUDY note (5 parts, before any edit, per FIRST-GO)

- ASKS: one whole study on the exam-case marker lifecycle (planner marker -> builder
  rule -> owner pull-step removal; audit trail), delivering a dated ranked recipe in
  this one file. Restores the board done-when of >=50 open goals after the landing
  waves; the previous landed/FIX-pending rows stay untouched.
- BEST: reuse the completed S03 and C14 traversals (`tests/audit/test_delegation_briefs_s03.py`,
  `tests/test_exam_c14_held_breakthroughs.py`) plus the landed embedding/READY-PATCH
  precedent (`tests/test_lander_fix_taxonomy.py`, `tests/test_correlation_tail_dependence_1210.py`,
  `tests/test_dispatch_snapshot_timing.py`, `tests/test_validate_next_rows.py`); research
  only the marker-removal/audit gap. Nothing new is built: this study proposes a
  registry pin test as the first builder step, it does not ship one.
- DATA: measured in this worktree 2026-12-10 at HEAD `c1e9fc0`: 7 `<!-- exam-case: X -->`
  markers in 7 reference files, all landed 2026-12-10 08:31:27-08:38:15 -05:00
  (`git log -S`); 0 marker removals ever (`git log -p -S` pickaxe: zero `-` lines);
  4 of 7 markers pinned by a test that asserts the marker string (2 of 7 at the round-1
  base `19a1a18`, 2026-12-10 10:08:12 -05:00 - the two new pins landed during the FIX
  wait); 7/7 carry a marker + numbered rule + `Why:` line + checklist line;
  `docs/next_rows/` holds only `README.md` (feeder removes briefs at filing, by design);
  in-tree note tallies (board proxy, the board itself is external): `FIX:` 47 lines,
  `SEEN:` 70 lines over tests/+docs/; no board database exists in this repo.
- PLAN: this file only; re-measure every round-1 tally at `c1e9fc0`; answer the FIX
  above; keep the 4-option scored recipe, update the winner spec for the 4/7 pin
  reality; verify sources live (3 arXiv pages re-fetched 2026-12-10).
- DONE-10/10: file exists; brief CHECK `test -s studies/exam-marker-lifecycle-1210.md`
  and dated-line count >= 5 exit 0; >=5 dated in-threshold sources with 3 re-verified
  live today; ranked recipe >=3 scored options, winner named; row note names prior
  work, gap, first builder step (file + check); `git status` shows only this file;
  full-suite `python3 -m pytest -q` green (output pasted on the row).

## Question

What is the full lifecycle of an `<!-- exam-case: <ID> -->` marker that a planner puts
above a new rule in `skills/superleader/references/*.md` - who creates it, what the
builder's rule adds, what exactly the owner (lead) removes at the pull step, and does
the audit trail survive each handoff? Should the marker itself be removed at pull, kept
permanently, or retired in phases?

## Prior work read (named)

| Fleet source | What it already settles | Reused here |
|---|---|---|
| `tests/audit/test_delegation_briefs_s03.py:5-33,61-99` | The only complete traversal in-tree: planner brief quoted with file+sha+branch, round-2 READY-PATCH left `xfail(strict=True)`, rule landed on main, XPASS(strict) on the runner, de-xfail. Pins S03 marker count==1 above rule 15 + Why + checklist parity. | The lifecycle template (Finding 1) and the duplicate hazard wording (Finding 3). |
| `tests/test_exam_c14_held_breakthroughs.py:4,15,22-54` | The second marker pin: C14 above rule 16 in `fleet-health-doctor.md`, Why line, sequential numbering, one checklist line. | Pin shape for the registry spec. |
| `tests/test_exam_restart_midturn_loop.py:17` (landed `3ea87ff`, 2026-12-10 10:30:35 -05:00) | Third pin: `MARKER = "<!-- exam-case: RESTART-MIDTURN -->"`, exactly one such rule. | Evidence that pin coverage grew 2/7 -> 4/7 while this row waited. |
| `tests/audit/test_self_improvement_retro_s07.py:80-84` (landed `4d76cc2`, 2026-12-10 11:01:33 -05:00) | Fourth pin: S07 marker count==1 above rule 3. | Same. |
| `tests/test_lander_fix_taxonomy.py` (git7, landed on main) | Ground G1 "files-outside-FILES" taxonomy + the measured seat-prefix root cause; the FIX-answer precedent (scope note, test-only rounds where the brief can't be fixed repo-side). | This row's FIX answer and the ranked-recipe shape. |
| `tests/test_correlation_tail_dependence_1210.py:561-567` (git31, landed `c1e9fc0`) | `files_of` on seat-prefixed FILES returns the seat tokens - pinned live. | Root-cause citation. |
| `tests/test_validate_next_rows.py:49-82`, `tests/test_study_freshness_check.py:44-59` | The general READY-PATCH removal step: remove `xfail(strict=True)` marks; XPASS(strict) is the patch-landed signal. Freshness thresholds tool <=60d / method <=2y. | Pull-step semantics and source thresholds. |
| `tests/test_run_evals_cases.py:66-68` | Terminology trap: "fails the suite until the marker is removed" - there "marker" means the xfail mark, not the exam-case marker. | Finding 1's warning about conflating the two removals. |
| `docs/next_rows/README.md:3-4`, `docs/MASTER_GOAL.md:39-45` | Planner stage: briefs are files; the feeder files each passing brief as a board row and removes the file. | Planner-end provenance gap. |
| `burst/KIT_PREAMBLE.txt:6-9` | Marker IDs are kit rule IDs (C6, C12, C13, C14, S03, S07, RESTART-MIDTURN) - not eval class numbers. | Namespace collision (Finding 4). |
| `evals/cases/README.md:3-8,42-55` | Exam case format (12 classes, gate/card). No marker format and no lifecycle language; "marker" never appears. | The gap this study fills. |
| `git9 ready-proof study` (`git show da048dc:tests/test_ready_proof_quality_1210.py`, row t_2612101419296e478d, unlanded branch) | Sibling round-3 study read for its FIX answer and study shape; cites the same embedding precedent. | Confirms the FIX answer pattern across seats. |
| `skills/superleader/references/{cost-routing,delegation-briefs,fleet-health-doctor,loop,memory-playbook,self-improvement-retro,verification-landing}.md` | The 7 markers themselves: marker alone on its line, directly above a numbered rule plus indented `Why:`, plus a checklist line, in all 7. | The registry table below. |

Board evidence note: this repo carries no board database export (`.superleader/` is
gitignored) and the board is external, so tallies below are `git log -S` timestamps and
in-tree grep counts measured 2026-12-10, quoted with timestamps instead of publication
dates; in-tree `FIX:`/`SEEN:` note lines stand in as the note sample.

## Board evidence (measured 2026-12-10, HEAD c1e9fc0)

All 7 markers, from `grep -rn "exam-case" skills/` and
`git log -S "exam-case: <ID> -->" -- skills/`:

| Marker | Reference (marker line) | Rule | Landing commit | Timestamp (-05:00) | Diff shape | Pinned by test? |
|---|---|---|---|---|---|---|
| C6 | `verification-landing.md:40` | 14 | `975f45b` | 2026-12-10 08:31:27 | +5, 1 file | no |
| C12 | `cost-routing.md:40` | 14 | `e236f2a` | 2026-12-10 08:31:43 | +5, 1 file | no |
| RESTART-MIDTURN | `loop.md:46` | 17 | `cd1fff7` | 2026-12-10 08:32:00 | +5, 1 file | **yes** (`tests/test_exam_restart_midturn_loop.py:17`, landed `3ea87ff`) |
| C13 | `memory-playbook.md:40` | 14 | `bb2b46f` | 2026-12-10 08:32:49 | +5, 1 file | no |
| S03 | `delegation-briefs.md:42` | 15 | `1766a51` | 2026-12-10 08:33:13 | +5, 1 file | **yes** (`tests/audit/test_delegation_briefs_s03.py:65`) |
| C14 | `fleet-health-doctor.md:44` | 16 | `c59168f` | 2026-12-10 08:35:27 | +5, 1 file | **yes** (`tests/test_exam_c14_held_breakthroughs.py:15`) |
| S07 | `self-improvement-retro.md:17` | 3 | `7e395b7` | 2026-12-10 08:38:15 | +5/-2, 1 file (rule 3 reworded) | **yes** (`tests/audit/test_self_improvement_retro_s07.py:83`, landed `4d76cc2`) |

Tallies actually counted (no invented totals):

- 7 markers, 1 per file, 7 files; all landed within 408 seconds on 2026-12-10
  (08:31:27-08:38:15 -05:00); `git log -S` reconstructs every landing with commit,
  timestamp and row id for 7/7.
- 0 marker removals ever: `git log -p -S "exam-case" -- skills/` contains zero deleted
  marker lines (measured 2026-12-10). The two later reference edits (`fbbe4f2`,
  `d07ad54`, 2026-12-10 11:01 -05:00) changed rule text only and never touched a
  marker line.
- Pin coverage 4/7 (S03, C14, RESTART-MIDTURN, S07); 3/7 unpinned (C6, C12, C13). At
  the round-1 base `19a1a18` (2026-12-10 10:08:12 -05:00) coverage was 2/7: both new
  pins landed during this row's FIX wait (`3ea87ff` 10:30:35, `4d76cc2` 11:01:33).
- Planner provenance: 1/7 documented (S03 quotes its brief file+sha+branch); the
  quoted sha `f83e3e89...` is not an object in this repo (`git cat-file -t`, measured
  2026-12-10); `docs/next_rows/` holds exactly 1 file (its README) - the feeder
  deletes briefs at filing by design.
- Note-sample proxy (the board is external): 47 lines matching `FIX:` and 70 matching
  `SEEN:` across `tests/` and `docs/` at HEAD, counted 2026-12-10. This row's own
  send-back is one of them (quoted at the top).

## Findings

Thresholds: tool/model/API sources after 2026-10-11 (<=60d); method sources after
2024-12-10 (<=2y).

1. The lifecycle as built has four stages, and marker removal is in none of them:
   planner brief in `docs/next_rows/` (names marker, rule number, checklist line,
   "nothing renumbered") -> feeder files the row and removes the brief file -> builder
   lands marker+rule+Why+checklist as a small diff, tests-first branches carrying
   `xfail(strict=True)` READY-PATCH marks -> owner pull step removes the xfail marks
   (XPASS(strict) is the designed landing signal). The exam-case marker survives every
   stage. S03 is the only marker whose full traversal is documented in-tree.
2. The marker is currently the audit trail, not a temporary flag. It is the sole
   in-text link from a rule back to its exam case, landing commit and row
   (`git log -S` works for 7/7 precisely because it stayed). Removing it at pull would
   strand reworded rules: S07's rule 3 was reworded in the same landing
   (`7e395b7`, +5/-2), and rule text alone would then point at nothing.
3. The weak links are the two ends, not the middle: planner briefs are deleted at
   filing; 3/7 landing subjects are generic `SL-<area> CHECK` lines (C6, C12, C13)
   recoverable only through the row id in parentheses; and 3/7 markers are still
   unpinned, so a duplicate (the exact hazard S03's docstring warns about,
   `tests/audit/test_delegation_briefs_s03.py:29-30`), a renumbering, or a checklist
   drift in those three files fails no test. Checklist parity is present for 7/7 by
   inspection but enforced for 4/7.
4. Two namespaces share the `C` prefix and no registry maps them: marker IDs are kit
   rule IDs, not eval classes 1-12 (`evals/cases/c01..c12`, 12 files measured); `C14`
   the kit rule vs class 12 "done without evidence" is a live collision. Every audit
   re-derives the chain by grep.
5. External evidence (3 of these re-fetched and quoted live 2026-12-10) says removal
   without a synchronized check is the failure mode: SATD removal commits rarely add a
   targeted test (3.4% of 5,175 removal events, 784 instances, arXiv:2609.13485);
   deprecated APIs stay retained after deprecation (56.4% keep the source definition,
   830 mappings, arXiv:2609.32618); supersession searches miss dependents whose premise
   was never named (1,060 ADRs, arXiv:2611.21367) - the markers are that named premise,
   and 3/7 are unnamed by any test.

## Sources

| # | Name | Date | Age class | URL / identifier | Verified |
|---|---|---|---|---|---|
| 1 | pytest how-to: skip and xfail - `xfail(strict=True)` makes an XPASS fail the suite (the pull-step signal the READY-PATCH pattern relies on) | 2026-10-27 | tool (44d, fresh) | https://docs.pytest.org/en/stable/how-to/skipping.html | round-1 fetch |
| 2 | pytest changelog 9.2.0: `strict_markers` validates marker names used in `-m` expressions - the strictness idea the registry scan borrows | 2026-10-27 | tool (44d, fresh) | https://docs.pytest.org/en/stable/changelog.html | round-1 fetch |
| 3 | Is Self-Admitted Technical Debt Tested? (784 SATD instances, 5,175 removals; 3.4% targeted) | 2026-09-11 | method (fresh) | https://arxiv.org/abs/2609.13485 | **re-fetched 2026-12-10** |
| 4 | Evolution of Deprecated APIs and Their Replacements in Python Libraries (830 mappings; 56.4% retain the source definition) | 2026-09-26 | method (fresh) | https://arxiv.org/abs/2609.32618 | **re-fetched 2026-12-10** |
| 5 | Premise Recovery in Software Design (1,060 ADRs; unnamed premises missed on supersession) | 2026-11-16 | method (fresh) | https://arxiv.org/abs/2611.21367 | **re-fetched 2026-12-10** |
| 6 | TVR: requirement traceability validation and recovery (validate existing links, recover missing ones) | 2025-04-21 | method (inside 2y) | https://arxiv.org/abs/2504.15427 | round-1 fetch |

Dated lines in this file: >= 5 (the CHECK counts them); 6 of 6 sources carry explicit
in-threshold dates, 3 of them re-verified live on 2026-12-10; none flagged stale or proven.

## Ranked recipe

Criteria (1-5, 5 best): C1 provenance/audit preserved; C2 duplicate + orphan detection;
C3 small diff / low friction; C4 single-door enforcement (one check fails for every
marker); C5 fit with existing pins and pull-step semantics.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | A. Keep marker permanent + one registry pin test | 5 | 5 | 3 | 5 | 5 | **23** |
| 2 | C. Two-phase: marker, then strip to a registry file at pull | 5 | 4 | 2 | 4 | 3 | 18 |
| 3 | D. Status quo, document only (marker permanent, 3/7 unpinned) | 3 | 1 | 5 | 1 | 3 | 13 |
| 4 | B. Remove marker at owner pull step | 2 | 2 | 3 | 3 | 2 | 12 |

Winner: A. The marker is the audit trail (Finding 2); the defect is not permanence but
that 3/7 are unpinned and unregistered (Findings 3-4). B deletes provenance to solve a
problem the evidence does not show (0 removals attempted, 0 duplicates caught without a
marker; the one documented duplicate hazard was caught *because* the pin existed).
C builds a second registry that can itself drift - the same disease one level up.
D costs nothing and fixes nothing.

Winner spec (smallest executable form):

1. New test file `tests/test_exam_case_markers.py` holding a registry table of exactly
   the measured 7 entries {marker id, reference file, rule number} from the table above.
   Parametrized per entry, reusing the S03/C14 pin shapes: marker count in its file ==
   1, marker directly above rule N, indented `Why:` line, one matching checklist line.
   Plus one scan test: any `exam-case:` marker under `skills/superleader/references/`
   not in the registry fails (the `strict_markers` idea from Source 2, applied to exam
   markers).
2. Pull-step rule, stated once in the new test's docstring: at pull, the owner removes
   `xfail(strict=True)` marks and confirms the marker pin is green; the exam-case marker
   itself is not removed. Retirement, if ever wanted, is a separate row converting the
   entry to registry-only - never a silent strip at pull.
3. The four existing pins stay as-is; the new test subsumes their marker assertions for
   the three unpinned files without touching any reference file. Diff: one new test file.

## Row note (for the board)

Prior work reused: `tests/audit/test_delegation_briefs_s03.py` (the only complete
traversal: planner brief sha -> READY-PATCH -> rule landed on main -> XPASS(strict) ->
de-xfail; pins S03 count==1 above rule 15), `tests/test_exam_c14_held_breakthroughs.py`,
`tests/test_exam_restart_midturn_loop.py`, `tests/audit/test_self_improvement_retro_s07.py`
(pin shapes; the last two landed during this row's FIX wait, moving coverage 2/7 -> 4/7),
`tests/test_lander_fix_taxonomy.py` + `tests/test_correlation_tail_dependence_1210.py:561-567`
(ground G1 and the pinned `files_of` root cause behind this row's own FIX, answered
above), `tests/test_validate_next_rows.py:53-55` (pull-step removal semantics),
`evals/cases/README.md` (12 classes, no marker format - the gap), `docs/next_rows/README.md`
(feeder removes brief files), git9's ready-proof study (`git show da048dc`, read for the
same FIX-answer pattern).

Gap researched: marker lifecycle stages and audit-trail breaks. Measured 2026-12-10 at
`c1e9fc0`: 7 markers landed 08:31:27-08:38:15 -05:00, 0 removals ever, pin coverage 4/7,
checklist parity 7/7 by inspection, planner briefs deleted at filing with 1/7 documented
and its sha unresolvable in-repo, kit-rule vs eval-class namespace collision, no registry.
External check (3 re-fetched live): SATD-removal test synchronization, deprecated-API
retention, ADR premise recovery, traceability recovery, pytest xfail-strict/`strict_markers`.

First executable builder step: create `tests/test_exam_case_markers.py` (registry of the
7 measured markers; parametrized count==1 / directly-above-rule / Why: /
checklist-parity pins + an unregistered-marker scan; no reference-file edits).
CHECK: `python3 -m pytest -q tests/test_exam_case_markers.py` passes 7/7 parametrized
ids, and deleting one marker line in a tmp copy of a reference file turns it red.

Skipped / not checked: no board database exists in this repo, so tallies are git-log
timestamps and in-tree note counts, not board notes; the S03 planner-brief sha is not an
object here, so its traversal is cited, not replayed. Risk: the test registry duplicates
id/file/rule-number facts that also live in the references (one-source concern);
mitigated by keeping rule text only in the references and deriving rule numbers from the
marker-adjacent line, never copying rule text into the test.