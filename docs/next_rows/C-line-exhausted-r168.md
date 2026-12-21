# C-line-exhausted-r168: line C planned - nothing left to file

## INTENT
Re-plan line C for SL-PLAN round 168 (this row, t_26122110512090a816), re-measured live on HEAD: ten of the line's eleven modules - landing_apply, landing_bisect, landing_branch, landing_decide, landing_events, landing_merge, landing_process, landing_queue, landing_recover, landing_verify - are absent from main (retired by landed SL-C cluster rows and recorded in tests/retired_modules.txt; landing_bisect and landing_verify were retired before that file existed and are unrecorded); the eleventh, superleader/landing_runner.py, is KEPT with no row. Its job is running a row's test suite - the check pass - which this brief pins as NOT a gap (12 % of seat time; never plan a row that shortens or skips it), and burst/supervisor.py runs its own check pass (run_check_pass at :895, called from run_row at :1319) without landing_runner. No caller of landing_runner lives in burst/, study/ or .github/, so it is not already live in the harness; but evals/run_evals.py imports it by name (:50) and calls landing_runner.run_tests (:351) for every exam scenario, tests/test_run_evals.py:463-464 pin that identity, and tests/test_sl_kit_k17_rerun_alone.py:15 is the executable check of the kit's K17 RERUN-ALONE rule (landing_runner.rerun_alone at :646), so retiring the module deletes the only executable check of that admin rule. RETIRE-SCOPE (12-20) admits only evals/cases/*.json and examples/*.py, never evals/run_evals.py, so no retire row can remove that import and keep the suite green. A WIRE row also does not fit: RUNNER-HOUR-CUT and STATUS-PREFLIGHT are open on the supervisor's run_row/run_agent, so no WIRE row may name them this round.

## OPEN ROWS
none: no open row touches these files

## DONE WHEN
- `python -c "import glob, superleader.brief_lint as b; [print(f, b.lint(open(f, encoding='utf-8').read(), repo_root='.')) for f in sorted(glob.glob('docs/next_rows/*.md'))]"` prints an empty problem list for every file under docs/next_rows/, README.md included.
- `git ls-tree HEAD superleader/` lists none of the ten retired line-C paths and exactly one line-C path, `superleader/landing_runner.py`.
- `tests/retired_modules.txt` records the eight retired line-C modules, one path per line: landing_recover (:7), landing_apply (:8), landing_branch (:9), landing_decide (:10), landing_events (:11), landing_merge (:12), landing_process (:13), landing_queue (:66).
- `python3 -m pytest -q tests/test_landing_runner.py tests/test_landing_runner_edge.py tests/test_sl_kit_k17_rerun_alone.py tests/test_docs_landing.py tests/test_run_evals.py` passes at HEAD: the kept module's own tests, its edge tests, the K17 rerun-alone check, the docs pin and the exam-runner identity pin.
- The commit message lists every line-C module with WIRE <row file>, RETIRE <row file>, or "no row: <one-line reason>" matching this file's dispositions below.

## DISPOSITIONS (re-measured live on HEAD)
| module | on main | disposition |
| --- | --- | --- |
| landing_apply.py | no | no row: no longer on main; retired by a landed SL-C cluster row, recorded tests/retired_modules.txt:8 |
| landing_bisect.py | no | no row: no longer on main; retired before tests/retired_modules.txt existed (unrecorded) |
| landing_branch.py | no | no row: no longer on main; retired by a landed SL-C cluster row, recorded tests/retired_modules.txt:9 |
| landing_decide.py | no | no row: no longer on main; retired by a landed SL-C cluster row, recorded tests/retired_modules.txt:10 |
| landing_events.py | no | no row: no longer on main; retired by a landed SL-C cluster row, recorded tests/retired_modules.txt:11 |
| landing_merge.py | no | no row: no longer on main; retired by a landed SL-C cluster row, recorded tests/retired_modules.txt:12 |
| landing_process.py | no | no row: no longer on main; retired by a landed SL-C cluster row, recorded tests/retired_modules.txt:13 |
| landing_queue.py | no | no row: no longer on main; retired by a landed SL-C row, recorded tests/retired_modules.txt:66 |
| landing_recover.py | no | no row: no longer on main; retired by a landed SL-C cluster row, recorded tests/retired_modules.txt:7 |
| landing_runner.py | yes | no row: KEPT - exam runner imports and calls it; K17 rerun-alone check requires rerun_alone; WIRE blocked by open RUNNER-HOUR-CUT and STATUS-PREFLIGHT on run_row/run_agent; check pass pinned NOT a gap; supervisor runs its own check pass without it |
| landing_verify.py | no | no row: no longer on main; retired before tests/retired_modules.txt existed (unrecorded) |

## FILES
- docs/next_rows/C-line-exhausted-r168.md

## CHECK
python -c "import glob, superleader.brief_lint as b; [print(f, b.lint(open(f, encoding='utf-8').read(), repo_root='.')) for f in sorted(glob.glob('docs/next_rows/*.md'))]"
