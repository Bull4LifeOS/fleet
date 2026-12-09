# CLI: landing commands in the kit command line

## INTENT
Add landing queue and worktree commands to python3 -m superleader so a lead can queue, merge, test and land a row from the shell without writing Python, moving area C from library-only to a runnable command line.

## OPEN ROWS
superleader/cli.py currently exposes rank, lint, retro, dm, status, meter, wake and board; no landing or worktree commands exist. Landing modules landing_queue, landing_branch, landing_merge, landing_runner, landing_decide and landing_apply already implement the steps. Changes only cli.py and adds tests/test_cli_landing.py.

## DONE WHEN
- `superleader land queue PATH ROW BRANCH WORKTREE` enqueues a row and prints its record
- `superleader land run PATH REPO` processes the queue and prints counts
- `superleader land apply PATH REPO BRANCH` applies a land decision and prints the landed sha
- `python3 -m pytest -q tests/test_cli_landing.py tests/test_cli.py` passes, standard library only

## FILES
- superleader/cli.py (changed)
- tests/test_cli_landing.py (new)

## CHECK
`python3 -m pytest -q tests/test_cli_landing.py tests/test_cli.py`