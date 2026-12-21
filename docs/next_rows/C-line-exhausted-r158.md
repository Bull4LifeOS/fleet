# C-line-exhausted-r158: line C is planned or kept - nothing left to file

## INTENT
Re-plan line C for round 158 (this row, t_2612210635356d3ece), re-measured live on HEAD 355290ef: ten of the line's eleven modules are no longer on main, each deleted by a landed SL-C retire commit and recorded in tests/retired_modules.txt, and the one module still on main, superleader/landing_runner.py, is KEPT with no row. Its job is running a row's test suite - the check pass - which this brief pins as NOT a gap (12 % of seat time; never plan a row that shortens or skips it), and burst/supervisor.py runs its own check pass (run_check_pass at :888, called from run_row at :1511) without landing_runner. The exam runner evals/run_evals.py imports it by name (:50) and calls landing_runner.run_tests (:351) for every exam scenario, tests/test_run_evals.py:462-464 pin that identity, and tests/test_sl_kit_k17_rerun_alone.py:15 is the executable check of the kit's K17 RERUN-ALONE rule (landing_runner.rerun_alone at :646), so retiring the module deletes the only executable check of that admin rule. RETIRE-SCOPE (12-20) admits only evals/cases/*.json and examples/*.py, never evals/run_evals.py, so no retire row can remove that import and keep the suite green; docs/howto/landing.md (held now by t_261221053525e25fb5) pins the module in section 2 and cannot be edited this round either. A WIRE row also does not fit: RUNNER-HOUR-CUT and STATUS-PREFLIGHT are open on the supervisor's run_row/run_agent, so no WIRE row may name them this round.

## OPEN ROWS
- none naming a line-C module: HELD NOW (2026-12-21T06:35:29Z) holds no superleader/landing_*.py path and no filed docs/next_rows/C-*.md names one; it holds docs/howto/landing.md (t_261221053525e25fb5, SL-B B-land_gate-retire), the page whose section 2 documents landing_runner, and docs/howto/landing-events.md (t_2612210022322a79a3), so a retire row for landing_runner could not edit its pinning page this round either; both facts reinforce the no-row dispositions below.

## DISPOSITIONS (re-measured live on HEAD 355290ef)
| module | on main | disposition |
| --- | --- | --- |
| landing_apply.py | no | no row: retired on main by 2a44e3c3 (SL-C C-landing-apply-cluster-retire, row t_261220002711e379cc); recorded tests/retired_modules.txt:8 |
| landing_bisect.py | no | no row: retired on main by ce4d0d01 (C-landing-bisect-retire, row t_2612190856258bb342); pre-record era, unrecorded |
| landing_branch.py | no | no row: retired on main by 2a44e3c3 (same cluster row t_261220002711e379cc); recorded tests/retired_modules.txt:9 |
| landing_decide.py | no | no row: retired on main by 2a44e3c3 (same cluster row t_261220002711e379cc); recorded tests/retired_modules.txt:10 |
| landing_events.py | no | no row: retired on main by 2a44e3c3 (same cluster row t_261220002711e379cc); recorded tests/retired_modules.txt:11 |
| landing_merge.py | no | no row: retired on main by 2a44e3c3 (same cluster row t_261220002711e379cc); recorded tests/retired_modules.txt:12 |
| landing_process.py | no | no row: retired on main by 2a44e3c3 (same cluster row t_261220002711e379cc); recorded tests/retired_modules.txt:13 |
| landing_queue.py | no | no row: retired on main by 3e861028 (C-landing-queue-retire, row t_261221005018e6778c); recorded tests/retired_modules.txt:65 |
| landing_recover.py | no | no row: retired on main by b47f37c9 (C-landing-recover-retire, row t_261219151146c3d9b6); recorded tests/retired_modules.txt:7 |
| landing_runner.py | yes | no row: KEPT - see INTENT (exam runner imports and calls it; K17 check requires rerun_alone; pinning howto page held by an open row) |
| landing_verify.py | no | no row: retired on main by b467c862 (C-landing-verify-retire, row t_2612191241312d2d1f); pre-record era, unrecorded |

## DONE WHEN
- The lint CHECK over docs/next_rows/*.md prints an empty problem list for every file, this report and README included.
- Every module in the table above carries one disposition that matches the commit message: WIRE, RETIRE, or no row with its reason; `git ls-tree HEAD superleader/` lists none of the ten retired paths and exactly one line-C path, `superleader/landing_runner.py`.
- `python3 -m pytest -q tests/test_landing_runner.py tests/test_landing_runner_edge.py tests/test_sl_kit_k17_rerun_alone.py tests/test_docs_landing.py` passes at HEAD: the kept module's own tests, its K17 check and the docs pin.
- `python3 -m pytest -q "tests/test_run_evals.py::test_the_runner_reuses_the_kits_command_runner"` passes at HEAD: the exam runner's identity pin.

## FILES
- docs/next_rows/C-line-exhausted-r158.md

## CHECK
`python -c "import glob, superleader.brief_lint as b; [print(f, b.lint(open(f, encoding='utf-8').read(), repo_root='.')) for f in sorted(glob.glob('docs/next_rows/*.md'))]`
`python3 -m pytest -q tests/test_landing_runner.py tests/test_landing_runner_edge.py tests/test_sl_kit_k17_rerun_alone.py tests/test_docs_landing.py "tests/test_run_evals.py::test_the_runner_reuses_the_kits_command_runner"`
