# C-line-exhausted-r161: line C is planned or kept - nothing left to file

## INTENT
Re-plan line C for SL-PLAN round 161 (this row, t_2612210750353ecf92), re-measured live on HEAD 6d06f1cf: ten of the line's eleven modules - landing_apply, landing_bisect, landing_branch, landing_decide, landing_events, landing_merge, landing_process, landing_queue, landing_recover, landing_verify - are no longer on main, each deleted by a landed SL-C retire row and recorded (eight of them) in tests/retired_modules.txt; the eleventh, superleader/landing_runner.py, is KEPT with no row. Its job is running a row's test suite - the check pass - which this brief pins as NOT a gap (12 % of seat time; never plan a row that shortens or skips it), and burst/supervisor.py runs its own check pass (run_check_pass at :888, called from run_row at :1511) without landing_runner. The exam runner evals/run_evals.py imports it by name (:50) and calls landing_runner.run_tests (:351) for every exam scenario, tests/test_run_evals.py:463-464 pin that identity, and tests/test_sl_kit_k17_rerun_alone.py:15 is the executable check of the kit's K17 RERUN-ALONE rule (landing_runner.rerun_alone at :646), so retiring the module deletes the only executable check of that admin rule. RETIRE-SCOPE (12-20) admits only evals/cases/*.json and examples/*.py, never evals/run_evals.py, so no retire row can remove that import and keep the suite green; docs/howto/landing.md (held now by t_261221053525e25fb5, SL-B B-land_gate-retire) pins the module in section 2 and cannot be edited this round. A WIRE row also does not fit: RUNNER-HOUR-CUT and STATUS-PREFLIGHT are open on the supervisor's run_row/run_agent, so no WIRE row may name them this round, and the check pass is pinned NOT a gap.

## OPEN ROWS
none naming a line-C module: HELD NOW (2026-12-21T07:50:28Z) holds no superleader/landing_*.py path and no filed docs/next_rows/C-*.md names one; it holds docs/howto/landing.md (t_261221053525e25fb5, SL-B B-land_gate-retire), the page whose section 2 documents landing_runner, and docs/howto/landing-events.md (t_2612210022322a79a3), so a retire row for landing_runner could not edit its pinning page this round either; both facts reinforce the no-row dispositions below.

## DISPOSITIONS (re-measured live on HEAD 6d06f1cf)
| module | on main | disposition |
| --- | --- | --- |
| landing_apply.py | no | no row: no longer on main; retired by a landed SL-C cluster row, recorded tests/retired_modules.txt:8 |
| landing_bisect.py | no | no row: no longer on main; retired before tests/retired_modules.txt existed (unrecorded) |
| landing_branch.py | no | no row: no longer on main; retired by a landed SL-C cluster row, recorded tests/retired_modules.txt:9 |
| landing_decide.py | no | no row: no longer on main; retired by a landed SL-C cluster row, recorded tests/retired_modules.txt:10 |
| landing_events.py | no | no row: no longer on main; retired by a landed SL-C cluster row, recorded tests/retired_modules.txt:11 |
| landing_merge.py | no | no row: no longer on main; retired by a landed SL-C cluster row, recorded tests/retired_modules.txt:12 |
| landing_process.py | no | no row: no longer on main; retired by a landed SL-C cluster row, recorded tests/retired_modules.txt:13 |
| landing_queue.py | no | no row: no longer on main; retired by a landed SL-C row, recorded tests/retired_modules.txt:65 |
| landing_recover.py | no | no row: no longer on main; retired by a landed SL-C row, recorded tests/retired_modules.txt:7 |
| landing_runner.py | yes | no row: KEPT - see INTENT (exam runner imports and calls it; K17 check requires rerun_alone; pinning howto page held by an open row; WIRE blocked by RUNNER-HOUR-CUT and the not-a-gap check pass) |
| landing_verify.py | no | no row: no longer on main; retired before tests/retired_modules.txt existed (unrecorded) |

## DONE WHEN
- The lint CHECK over docs/next_rows/*.md prints an empty problem list for every file, this report and README included.
- `git ls-tree HEAD superleader/` lists none of the ten retired line-C paths and exactly one line-C path, `superleader/landing_runner.py`.
- `python3 -m pytest -q tests/test_landing_runner.py tests/test_landing_runner_edge.py tests/test_sl_kit_k17_rerun_alone.py tests/test_docs_landing.py tests/test_run_evals.py` passes at HEAD: the kept module's own tests, its K17 check, the docs pin and the exam-runner identity pin.
- The commit message lists every line-C module with WIRE <file>, RETIRE <file>, or "no row: <one-line reason>" matching this file's DISPOSITIONS table.

## FILES
- docs/next_rows/C-line-exhausted-r161.md

## CHECK
python -c "import glob, superleader.brief_lint as b; [print(f, b.lint(open(f, encoding='utf-8').read(), repo_root='.')) for f in sorted(glob.glob('docs/next_rows/*.md'))]"
python3 -m pytest -q tests/test_landing_runner.py tests/test_landing_runner_edge.py tests/test_sl_kit_k17_rerun_alone.py tests/test_docs_landing.py tests/test_run_evals.py
