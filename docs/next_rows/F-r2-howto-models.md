# Runnable example for picking models by public data

INTENT: Add a runnable example, `python3 -m examples.howto_models`, that builds a tiny in-memory models.dev-shaped dict and leaderboard dict, runs them through the five landed F modules, and prints the picked model per task kind with its score and cost. A new user sees the whole public-data picking flow in one command, with no input files, accounts or network needed, and can copy the script as a starting point for their own sources. Standard library only.

OPEN ROWS: Builds only on the landed F modules. F-r2-pipeline.md and F-r2-cli-models.md expose the same flow as a library call and a command, share no files with this row, and are not imported here, so this example stays runnable whichever of them lands first.

DONE WHEN:
- `python3 -m examples.howto_models` exits 0
- tests/test_howto_models.py runs the example as a subprocess and checks the output names the expected picked model for each task kind and contains no Traceback
- `python3 -m pytest -q tests/test_howto_models.py` passes

FILES:
- examples/howto_models.py (new)
- tests/test_howto_models.py (new)

CHECK: python3 -m pytest -q tests/test_howto_models.py
