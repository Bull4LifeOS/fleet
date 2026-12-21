# D-line-exhausted-r167: line D planned - model_pick KEPT, the rest absent from main (round 167)

## INTENT
Plan line D for SL-PLAN round 167 (this row, t_26122110214724600e), re-measured live on HEAD: of the line's nine plan-able modules only superleader/model_pick.py is still on main (leaderboard.py, leaderboard_csv.py, ledger.py, lesson_packet.py, memory_pages.py, model_filter.py, model_match.py and model_pipeline.py are absent from main, so each is skipped with no row per the brief "a module no longer on main is skipped"). superleader/loop.py and superleader/meter.py exist but are held by open row t_2612210022322a79a3 and are not re-planned. model_pick.py is KEPT, not retired: a bare-word census (git grep -w model_pick in burst/, study/, .github/, superleader/, examples/) finds no live caller, so it is not already wired into the harness; WIRE does not fit either, because model choice is not one of the measured runner gaps (47 % commit share, doors ending with no change, first-write latency, check pass - pinned not a gap) and burst/supervisor.py walks burst/model_chain.json instead of calling model_pick; and RETIRE would delete the executable check of evals case c11 (class 11: no invented cap without an owner word and a self-test), since superleader.model_pick.rule_gate is imported by tests/test_exam_c11_invented_rule.py and loaded by evals/run_evals.py for case c11, and open row SL-26 also names superleader/model_pick.py. No WIRE or RETIRE brief is filed; this disposition brief is the only line-D file and no superleader/, tests/, burst/, study/ or .github/ file changes.

## OPEN ROWS
SL-26 (model_pick regression tests in tests/test_validate_next_rows.py) names superleader/model_pick.py, so model_pick is not re-planned this round; no open or filed row touches any other plan-able line-D module (docs/next_rows holds only README.md, and the eight absent modules have no files on disk for a row to name).

## DISPOSITIONS (re-measured live on HEAD)
| module | on main | disposition |
| --- | --- | --- |
| leaderboard.py | no | no row: no longer on main; retired, recorded tests/retired_modules.txt |
| leaderboard_csv.py | no | no row: no longer on main |
| ledger.py | no | no row: no longer on main; retired, recorded tests/retired_modules.txt |
| lesson_packet.py | no | no row: no longer on main |
| memory_pages.py | no | no row: no longer on main; retired, recorded tests/retired_modules.txt |
| model_filter.py | no | no row: no longer on main; retired, recorded tests/retired_modules.txt |
| model_match.py | no | no row: no longer on main |
| model_pick.py | yes | no row: KEPT - rule_gate is the executable check of evals case c11 (class 11), pinned by tests/test_exam_c11_invented_rule.py and loaded by evals/run_evals.py; no caller in burst/, study/ or .github/; open row SL-26 names it; WIRE fits no measured gap; RETIRE turns the suite and the c11 exam red |
| model_pipeline.py | no | no row: no longer on main |
| loop.py | yes | held, not planned - open row t_2612210022322a79a3 names superleader/loop.py |
| meter.py | yes | held, not planned - open row t_2612210022322a79a3 names superleader/meter.py |

## DONE WHEN
- `python -c "import glob, superleader.brief_lint as b; [print(f, b.lint(open(f, encoding='utf-8').read(), repo_root='.')) for f in sorted(glob.glob('docs/next_rows/*.md'))]"` prints an empty problem list for every file under docs/next_rows/, README.md included.
- `git ls-tree HEAD -- superleader/` lists superleader/loop.py, superleader/meter.py and superleader/model_pick.py among line D, and none of superleader/leaderboard.py, superleader/leaderboard_csv.py, superleader/ledger.py, superleader/lesson_packet.py, superleader/memory_pages.py, superleader/model_filter.py, superleader/model_match.py, superleader/model_pipeline.py.
- `grep -qxF superleader/leaderboard.py tests/retired_modules.txt` and the same check for superleader/memory_pages.py, superleader/model_filter.py and superleader/ledger.py succeed, while `grep -qxF superleader/model_pick.py tests/retired_modules.txt` fails (model_pick is KEPT, not recorded retired).
- `python3 -m pytest -q tests/test_model_pick.py tests/test_model_pick_edge.py tests/test_exam_c11_invented_rule.py tests/test_validate_next_rows.py tests/test_brief_lint.py tests/test_brief_lint_edge.py tests/test_docs.py tests/test_validate_files_section.py` passes: the kept module's tests, its exam pin, the queue-manifest test, the lint and docs checks stay green.
- The commit message lists every line-D module with WIRE <row file>, RETIRE <row file>, or "no row: <one-line reason>" matching this file's DISPOSITIONS table.

## FILES
- docs/next_rows/D-line-exhausted-r167.md

## CHECK
python -c "import glob, superleader.brief_lint as b; [print(f, b.lint(open(f, encoding='utf-8').read(), repo_root='.')) for f in sorted(glob.glob('docs/next_rows/*.md'))]"
