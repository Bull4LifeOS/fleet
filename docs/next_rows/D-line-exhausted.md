# D-line-exhausted: no D module is left to plan this round

## INTENT
Plan line D for round 146 (kit row t_26122100225730745b) and record that no WIRE or RETIRE brief is left to file: seven of the line's eight plannable modules (leaderboard, leaderboard_csv, lesson_packet, memory_pages, model_filter, model_match, model_pipeline) are already off main, each retired by a landed SL-D row, and the one module still on main, superleader/model_pick.py, is KEPT with no row because the kit-exam gate case evals/cases/c11-invented-rule.json (cls 11, invented rule) names module "model_pick" and function "rule_gate", which evals/run_evals.py imports by name from the case file, so retiring the module would delete the only executable check of the class-11 rule that a cap, limit or rule must carry an owner's word and a self-test; its pick functions have no live caller, and the engine already picks per-seat models itself (RUNNER-CHAIN-ONE-CHOOSER, main 282a908f), so a WIRE would duplicate what exists and touch no measured gap. This file records each disposition instead of filing a duplicate row, as rounds 147 C and E did before me.

| module | on main now | disposition |
| --- | --- | --- |
| leaderboard.py | no | no row: retired on main by 6047c49f (SL-D D-leaderboard-cluster-retire.md, row t_26121914414384e177); recorded in tests/retired_modules.txt:15 |
| leaderboard_csv.py | no | no row: retired on main by the same cluster row 6047c49f (row t_26121914414384e177); gone from main since that commit, pre-record era so not in tests/retired_modules.txt |
| lesson_packet.py | no | no row: retired on main by 9d807312 (SL-D D-lesson-packet-retire.md, row t_261219085628b98eab); pre-record era so not in tests/retired_modules.txt |
| memory_pages.py | no | no row: retired on main by 1845a7a7 (SL-D D-memory-pages-retire.md, row t_2612200341540111d5); recorded in tests/retired_modules.txt:16 |
| model_filter.py | no | no row: retired on main by 449edbe0 (SL-D D-model-filter-retire.md, row t_2612201748512c3fec); recorded in tests/retired_modules.txt:49 |
| model_match.py | no | no row: retired on main by the same cluster row 6047c49f (row t_26121914414384e177); gone from main since that commit, pre-record era so not in tests/retired_modules.txt |
| model_pipeline.py | no | no row: retired on main by the same cluster row 6047c49f (row t_26121914414384e177); gone from main since that commit, pre-record era so not in tests/retired_modules.txt |
| model_pick.py | yes | no row: KEPT - the gate case evals/cases/c11-invented-rule.json (cls 11) pins superleader.model_pick.rule_gate (imported by name at evals/run_evals.py:991-994), the only executable check of the class-11 no-invented-cap rule; a retire deletes that check, and no WIRE fits: the bare-word census finds no caller in burst/, study/ or .github/, and the engine's own chooser (RUNNER-CHAIN-ONE-CHOOSER, main 282a908f) already picks per-seat models, so wiring would duplicate what exists and touch no measured gap (47% commit rate, 41% no-change doors, 1560s first write) |

## OPEN ROWS
- none: no open row touches docs/next_rows/D-line-exhausted.md.
- held, so never planned here: superleader/ledger.py and evals/cases/c02-reuse-lookup.json are held by open row t_261221002222620421 (SL-D D-ledger-retire.md), and superleader/loop.py, superleader/meter.py, superleader/cli.py and docs/howto/landing-events.md are held by open row t_2612210022322a79a3 (SL-D CLI: D-loop-meter-cluster-retire.md); the HELD NOW list (2026-12-21T00:50:23Z) names none of the eight modules planned above.

Evidence at the branch base 8cbbfb31 (main): `git ls-tree main superleader/` holds 43 modules and exactly one of these eight paths, superleader/model_pick.py; the four retire commits named in the table are ancestors of main (`git merge-base --is-ancestor` holds for 6047c49f, 9d807312, 1845a7a7, 449edbe0). The bare-word census `git grep -n -w <name> -- burst study .github superleader examples docs evals tests` over all eight names finds, for model_pick, only its own module file, its two test files, the exam case and its test (evals/cases/c11-invented-rule.json, tests/test_exam_c11_invented_rule.py), research prose (docs/research/sl-q16.md) and carrier docstrings (three tests/test_git*_cycle*.py files name it as sibling-method prose), never a caller in burst/, study/, .github/, examples/ or a dispatch line in superleader/cli.py (the name appears nowhere in that file). For the other seven names every surviving hit is historical prose (docs/research/sl-q*.md), the record lines in tests/retired_modules.txt, or carrier docstrings (tests/test_git8_ledger_unicode_nfc_cycle496.py, tests/test_git41_*, tests/test_git49_* - prose about live modules outside this line); no import of any of them survives on main. tests/test_validate_next_rows.py:558 keeps the historical SL-26 regression-row block for model_pick, a pre-r7 record, not a live row. The kept module stays checked at HEAD: tests/test_model_pick.py, tests/test_model_pick_edge.py and tests/test_exam_c11_invented_rule.py pass together (26 passed in 0.23s).

## DONE WHEN
- `python -c "import superleader.brief_lint as b; print(b.lint(open('docs/next_rows/D-line-exhausted.md', encoding='utf-8').read(), repo_root='.'))"` prints an empty list.
- Every D module in the table above has one disposition that matches the commit message: WIRE, RETIRE, or no row with its reason.
- The kept module's checks pass at HEAD: `python3 -m pytest -q tests/test_model_pick.py tests/test_model_pick_edge.py tests/test_exam_c11_invented_rule.py` reports 26 passed, including the c11 case replay test_case_file_replays_as_refuse.

## FILES
- docs/next_rows/D-line-exhausted.md

## CHECK
python -c "import glob, superleader.brief_lint as b; [print(f, b.lint(open(f, encoding='utf-8').read(), repo_root='.')) for f in sorted(glob.glob('docs/next_rows/*.md'))]"
python3 -m pytest -q tests/test_docs.py
