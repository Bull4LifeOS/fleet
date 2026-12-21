# C-line-exhausted-r152: line C is planned or kept - nothing left to file

## INTENT
Plan line C for round 152 (kit row t_261221035043c4b49e) and record one disposition per module instead of filing duplicate rows, as round 152 D did before me: ten of the line's eleven modules are already off main, each deleted by a landed SL-C retire commit (table below, all five commits verified ancestors of HEAD e4025470 = origin/main), and the one module still on main, superleader/landing_runner.py, is KEPT with no row because the kit's exam runner imports it by name at evals/run_evals.py:50 and calls landing_runner.run_tests at :351 for the check of every exam scenario (its docstring at :23-24 says the runner reuses that module rather than carrying a second copy of its process handling), tests/test_run_evals.py:462-464 pins that identity, and tests/test_sl_kit_k17_rerun_alone.py is the executable check of the kit's K17 RERUN-ALONE rule - it asserts landing_runner.rerun_alone exists (:15), and it does, at superleader/landing_runner.py:646 with counters :35 and reset_counters :44 - so retiring the module deletes the only executable check of that admin rule; RETIRE-SCOPE (12-20) admits only evals/cases/*.json and examples/*.py, never evals/run_evals.py, so no retire row can remove that import and keep the suite green; a WIRE also does not fit: the module already serves the live exam surface, burst/supervisor.py runs its own check pass without it (run_check_pass at :888, pytest via sh at :1528), the brief pins that check pass as NOT a gap (12 % of seat time; never plan a row that shortens or skips it), and RUNNER-HOUR-CUT plus STATUS-PREFLIGHT are open on the supervisor's run_row.

## OPEN ROWS
- none: HELD NOW (2026-12-21T04:50:26Z) names no line-C path - it holds the adapter and board-glue rows, the loop-meter cluster row (t_2612210022322a79a3) and the fleet renderer rows, all outside line C - so no open row touches superleader/landing_runner.py, docs/howto/landing.md or any retired landing module, and no open row edits docs/next_rows.

## DISPOSITIONS (re-measured live on HEAD e4025470, 2026-12-21)
| module | on main | disposition |
| --- | --- | --- |
| landing_apply.py | no | no row: retired on main by 2a44e3c3 (C-landing-apply-cluster-retire, row t_261220002711e379cc); recorded tests/retired_modules.txt:8 |
| landing_bisect.py | no | no row: retired on main by ce4d0d01 (C-landing-bisect-retire, row t_2612190856258bb342); pre-record era, unrecorded |
| landing_branch.py | no | no row: retired on main by the same cluster row 2a44e3c3 (t_261220002711e379cc); recorded tests/retired_modules.txt:9 |
| landing_decide.py | no | no row: retired on main by the same cluster row 2a44e3c3 (t_261220002711e379cc); recorded tests/retired_modules.txt:10 |
| landing_events.py | no | no row: retired on main by the same cluster row 2a44e3c3 (t_261220002711e379cc); recorded tests/retired_modules.txt:11 |
| landing_merge.py | no | no row: retired on main by the same cluster row 2a44e3c3 (t_261220002711e379cc); recorded tests/retired_modules.txt:12 |
| landing_process.py | no | no row: retired on main by the same cluster row 2a44e3c3 (t_261220002711e379cc); recorded tests/retired_modules.txt:13 |
| landing_queue.py | no | no row: retired on main by 3e861028 (C-landing-queue-retire, row t_261221005018e6778c); recorded tests/retired_modules.txt:62 |
| landing_recover.py | no | no row: retired on main by b47f37c9 (C-landing-recover-retire, row t_261219151146c3d9b6); recorded tests/retired_modules.txt:7 |
| landing_runner.py | yes | no row: KEPT - see INTENT: the exam runner imports and calls it (evals/run_evals.py:50, :351), its identity is pinned (tests/test_run_evals.py:462-464), the K17 check requires rerun_alone (tests/test_sl_kit_k17_rerun_alone.py:15; superleader/landing_runner.py:646), docs/howto/landing.md and tests/test_docs_landing.py pin the page to it, and no retire row may name evals/run_evals.py |
| landing_verify.py | no | no row: retired on main by b467c862 (C-landing-verify-retire, row t_2612191241312d2d1f); pre-record era, unrecorded |

## DONE WHEN
- The lint CHECK over docs/next_rows/*.md prints an empty problem list for every file, this report and README included.
- Every module in the table above carries one disposition that matches the commit message: WIRE, RETIRE, or no row with its reason; `git ls-tree HEAD superleader/` lists none of the ten retired paths and exactly one line-C path, `superleader/landing_runner.py`.
- `python3 -m pytest -q tests/test_landing_runner.py tests/test_landing_runner_edge.py tests/test_sl_kit_k17_rerun_alone.py tests/test_docs_landing.py` passes at HEAD: the kept module's own tests, its K17 check and the docs pin.
- `python3 -m pytest -q "tests/test_run_evals.py::test_the_runner_reuses_the_kits_command_runner"` passes at HEAD: the exam runner's identity pin.

## FILES
- docs/next_rows/C-line-exhausted-r152.md

## CHECK
`python -c "import glob, superleader.brief_lint as b; [print(f, b.lint(open(f, encoding='utf-8').read(), repo_root='.')) for f in sorted(glob.glob('docs/next_rows/*.md'))]"`
`python3 -m pytest -q tests/test_landing_runner.py tests/test_landing_runner_edge.py tests/test_sl_kit_k17_rerun_alone.py tests/test_docs_landing.py "tests/test_run_evals.py::test_the_runner_reuses_the_kits_command_runner"`
