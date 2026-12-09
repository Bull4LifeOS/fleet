# CLI: models and notify commands in the kit command line

## INTENT
Add two delegating commands to `python3 -m superleader`, so a new user with only Python and git reaches areas F and G without writing code. `models --api FILE --leaderboard FILE [--task KIND] [--json]` reads local public-data files through `model_pipeline.assign` and prints one line per task kind with the picked model id, and `notify TEXT [--file PATH | --webhook URL] [--dry-run]` sends one `dm_rules`-allowed ask through `notify.notify`, taking TEXT as the remaining words joined with single spaces. Both areas landed as libraries with no command-line path today: the command list has rank, lint, retro, dm, status, meter, wake and board only.

## OPEN ROWS
This is the only brief in this set that changes `superleader/cli.py`, as its "CLI:" title allows, so the commands land one at a time instead of competing with another CLI row. The commands dispatch like the existing meter, wake and board commands; the one-per-line `--help` list stays unchanged in this row, so the existing exact-help test in `tests/test_end_to_end.py` keeps passing untouched. Every other brief in this set touches only its own module and tests, and a real webhook send is exercised in tests only as a dry run, so no test touches the network.

## DONE WHEN
- tests/test_cli_models_notify.py writes a tiny public models api.json and a leaderboard JSON file under tmp_path, runs `models --api A --leaderboard B` through `cli.main`, and checks sorted-by-kind lines naming the expected free-first pick ids, with `-` for a kind no candidate covers
- the same test checks `models --json` parses as a task-kind to model-id-or-null object with sorted keys and no Infinity or NaN token, `--task KIND` prints only that kind (one entry in json mode too), and an unknown `--task` kind exits 2
- the same test checks a missing, unreadable or invalid-JSON api or leaderboard file, an unknown option and a missing option value each exit 2 with one token-free stderr line and no traceback
- the same test runs `notify --dry-run --webhook URL` with a loopback URL string, and checks exit 0, a parseable JSON payload on stdout holding the ask, and no transport or file side effect; `notify --dry-run --file PATH` likewise prints the payload and creates no file
- the same test runs `notify --file` into a nested tmp_path, checks exactly one JSON line holding the allowed payload, and checks a DONE status exits 1 naming the `dm_rules` reason with the file not created
- the same test checks exit 2 for no notify text, for `--file` and `--webhook` together, and for neither a sink nor `--dry-run`
- `python3 -m pytest -q tests/test_cli_models_notify.py tests/test_cli.py tests/test_end_to_end.py` passes, standard library only, with no network use

## FILES
- superleader/cli.py
- tests/test_cli_models_notify.py (new)

## CHECK
`python3 -m pytest -q tests/test_cli_models_notify.py tests/test_cli.py tests/test_end_to_end.py`