# CLI: models command picks a model per task kind

INTENT: Add a `models` command to the kit command line, `python3 -m superleader models --api FILE --leaderboard FILE [--task KIND] [--json]`, that reads the two local files through the landed models_dev, leaderboard, model_match, model_score and model_pick modules and prints one line per task kind naming the picked model. `--json` prints a JSON object mapping task kind to model id instead, and a missing or unreadable file or unknown option exits 2 like the other commands. Standard library only, no network.

OPEN ROWS: This is the only brief in the F-r2 set that changes superleader/cli.py, as its title allows. It builds directly on the five landed F modules, so F-r2-pipeline.md need not land first, and it shares no files with any other F-r2 brief.

DONE WHEN:
- tests/test_cli_models.py writes tiny api.json and leaderboard fixtures to tmp_path, runs the models command through cli.main, and checks one printed line per task kind with the expected picks
- tests/test_cli_models.py checks `--json` output parses as a task-kind to model-id object with no Infinity token, and `--task KIND` prints only that kind
- tests/test_cli_models.py checks a missing api file makes the command return 2
- `python3 -m pytest -q tests/test_cli_models.py` passes

FILES:
- superleader/cli.py
- tests/test_cli_models.py (new)

CHECK: python3 -m pytest -q tests/test_cli_models.py
