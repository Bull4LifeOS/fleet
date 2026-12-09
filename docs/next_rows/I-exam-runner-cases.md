## INTENT
Wire the exam cases into the kit's own runner so the exam is scored by `python3 evals/run_evals.py --cases evals/cases`, as docs/MASTER_GOAL.md promises but the code never implemented. Today run_evals.py only discovers scenarios under evals/scenarios and ignores evals/cases/, so every landed case sits unrun and the kit is judged by nothing. This row adds the --cases flag, discovers *.json, runs gate cases in-process and card cases through an injected sender, and reports pass or fail.

## OPEN ROWS
Touches superleader/run_evals.py only (no other planner row does); reads evals/cases/README.md for the gate and card shapes and tests/test_run_evals.py for the runner contract.

## DONE WHEN
- `superleader/run_evals.py` gains a `--cases PATH` flag (default evals/cases) that discovers `*.json` cases and scores them, keeping the existing scenario flow, flags, and exit codes.
- `tests/test_run_evals_cases.py` passes: it feeds a temp cases dir with one gate and one card case and asserts the report names each and the exit code is 1 when a gate case FAILs.

## FILES
- superleader/run_evals.py (changed)
- tests/test_run_evals_cases.py (new)

## CHECK
python3 -m pytest -q tests/test_run_evals_cases.py
