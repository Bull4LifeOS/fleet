# D-line-exhausted-r149: no D module is left to plan this round

## INTENT
Plan line D for round 149 (kit row t_261221025032ea8915) and record that no
WIRE or RETIRE brief is left to file: seven of the line's eight plannable
modules are already off main, each deleted by a landed SL-D retire row (table
below), and the one module still on main, superleader/model_pick.py, is KEPT
with no row because the kit-exam gate case evals/cases/c11-invented-rule.json
(cls 11, invented rule) names module "model_pick" and function "rule_gate",
imported by name (evals/run_evals.py:828-837, :988-994), and no other
executable check of the class-11 rule exists anywhere in the repo, so
retiring the module deletes the only executable check of the rule that a cap,
limit or rule must carry an owner's word and a self-test; a WIRE also does
not fit, because the harness holds no chooser of its own and none of the
measured gaps (47 % commit rate, 41 % no-change doors, 1560 s first write) is
a model-pick gap. This file records the dispositions instead of filing a
duplicate row, as rounds 146 D, 147 C and 148 C did before me.

| module | on main now | disposition |
| --- | --- | --- |
| leaderboard.py | no | no row: retired on main by 6047c49f (D-leaderboard-cluster-retire, row t_26121914414384e177); recorded in tests/retired_modules.txt:15 |
| leaderboard_csv.py | no | no row: retired on main by the same cluster row 6047c49f (t_26121914414384e177); pre-record era, unrecorded |
| lesson_packet.py | no | no row: retired on main by 9d807312 (D-lesson-packet-retire, row t_261219085628b98eab); pre-record era, unrecorded |
| memory_pages.py | no | no row: retired on main by 1845a7a7 (D-memory-pages-retire, row t_2612200341540111d5); recorded in tests/retired_modules.txt:16 |
| model_filter.py | no | no row: retired on main by 449edbe0 (D-model-filter-retire, row t_2612201748512c3fec); recorded in tests/retired_modules.txt:49 |
| model_match.py | no | no row: retired on main by the same cluster row 6047c49f (t_26121914414384e177); pre-record era, unrecorded |
| model_pipeline.py | no | no row: retired on main by the same cluster row 6047c49f (t_26121914414384e177); pre-record era, unrecorded |
| model_pick.py | yes | no row: KEPT - see INTENT: the c11 gate case pins superleader.model_pick.rule_gate by name and no other executable owner_word/selftest check exists, so a retire deletes the class-11 check; no caller in burst/, study/ or .github/ and main's RUNNER-CHAIN-ONE-CHOOSER (6e619d80) decided the one-chooser design, so a wire duplicates the engine's chooser and touches no measured gap |

Evidence, re-measured 2026-12-21 on origin/main fb692488 (three commits ahead
of this branch's base 2e169110 - feed, chain data, the round-146-I record -
none touches a line-D module): `git ls-tree origin/main
superleader/` holds 42 files and exactly one of the eight paths, superleader/
model_pick.py; the four retire commits in the table are ancestors of HEAD
(`git merge-base --is-ancestor` holds for all four). The bare-word census
`git grep -n -w <name> -- burst study .github superleader examples docs evals
tests` over all eight names finds, for model_pick, only its own module, its
two test files, the exam case and its test, research prose and carrier
docstrings, never a caller in burst/, study/ or .github/ and no dispatch line
in superleader/cli.py; for the other seven names every hit is historical
prose (docs/research/sl-q*.md), the record lines in tests/retired_modules.txt,
or carrier docstrings - no import survives on main. The cls census over
evals/cases/*.json finds exactly one "cls": 11 case, c11-invented-rule.json;
its runner binds by name (importlib.import_module of "superleader.model_pick",
then getattr of "rule_gate" - evals/run_evals.py:828-842, :988-994), and a
grep for "owner_word" over superleader/, tests/ and evals/ returns no other
executable check, so no live module can host the gate and RETIRE-SCOPE's
"edit it to a live module" has no target. superleader/model_pick.py is pure
(imports only __future__ and math; tests/test_model_pick_edge.py:238 asserts
no I/O, subprocess or network calls), so it cannot close a door-latency or
check-pass gap by itself. tests/test_validate_next_rows.py:558 keeps the
historical SL-26 block for model_pick, a pre-r7 record, not a live row. The
kept module's checks pass at HEAD: tests/test_model_pick.py, tests/
test_model_pick_edge.py and tests/test_exam_c11_invented_rule.py with
tests/test_docs.py report 31 passed; the full suite at base reports
4016 passed, 11 skipped, 581 xfailed.

## OPEN ROWS
- none: no open row touches docs/next_rows/D-line-exhausted-r149.md or names a
  line-D module as a path it changes. HELD NOW (2026-12-21T02:50:25Z) covers
  the line's held modules only - superleader/ledger.py and
  evals/cases/c02-reuse-lookup.json (open row t_261221002222620421), and
  superleader/loop.py, superleader/meter.py, superleader/cli.py and
  docs/howto/landing-events.md (open row t_2612210022322a79a3) - all held,
  never planned here; superleader/model_pick.py is on no open row's paths.

## DONE WHEN
- `python -c "import superleader.brief_lint as b; print(b.lint(open('docs/next_rows/D-line-exhausted-r149.md', encoding='utf-8').read(), repo_root='.'))"` prints an empty list.
- Every D module in the table above carries one disposition that matches the commit message: WIRE, RETIRE, or no row with its reason, and `git ls-tree origin/main superleader/` lists none of the seven retired paths.
- The kept module's checks pass at HEAD: `python3 -m pytest -q tests/test_model_pick.py tests/test_model_pick_edge.py tests/test_exam_c11_invented_rule.py tests/test_docs.py` reports 31 passed, including the c11 replay test.

## FILES
- docs/next_rows/D-line-exhausted-r149.md

## CHECK
python -c "import glob, superleader.brief_lint as b; [print(f, b.lint(open(f, encoding='utf-8').read(), repo_root='.')) for f in sorted(glob.glob('docs/next_rows/*.md'))]"
python3 -m pytest -q tests/test_docs.py
