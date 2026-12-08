# H-eval-runner: Build the eval runner that scores the lead itself

## INTENT

Build the eval runner that scores the lead itself, so a change to the skill is judged by scenarios that pass or fail, not by opinion. It builds on the modules already in superleader/ and repeats none of them. Standard library only; no network except 127.0.0.1.

## OPEN ROWS

None open touch these files. Reason it is needed: Scenarios exist in evals/scenarios/ with PASS criteria; no program runs them yet.

## DONE WHEN

- `python evals/run_evals.py --list` prints the 10 scenario names.
- A scenario with a `check:` line runs that command and its exit code decides PASS or FAIL.
- A scenario with no check is reported as UNSCORED, never as PASS.
- `python evals/run_evals.py --json` prints one JSON object per scenario with name, status, seconds.
- The test file passes with the pytest command in CHECK.

## FILES

- evals/run_evals.py (new)
- tests/test_run_evals.py (new)

## CHECK

`python -m pytest -q tests/test_run_evals.py`
