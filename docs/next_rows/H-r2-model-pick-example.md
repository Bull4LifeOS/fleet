# H: runnable example for picking a model

INTENT: Add a runnable offline example that reads a small sample models file in the shape superleader/models_dev.py parses, joins it with a small leaderboard file through superleader/model_match.py, and prints the pick from superleader/model_pick.py, so a new user learns free-first score-per-cost selection from local files alone.

OPEN ROWS: The model modules and their tests have landed; tests/test_model_pick.py shows the candidate shape with a task kind that superleader/model_pick.py picks from, and this example reuses that shape with sample data held in memory or in a temp file written by its test.

DONE WHEN:
- `python3 -m examples.howto_models` exits 0 and prints the picked model id for the sample task kind
- tests/test_howto_models.py passes and asserts the free sample model is picked over a higher-scored paid sample model
- `python3 -m pytest tests/test_howto_models.py -q` passes using only embedded sample data, temp files and the standard library, with no network call
- `python3 -m pytest -q` is green

FILES:
- examples/howto_models.py (new)
- tests/test_howto_models.py (new)

CHECK: `python3 -m pytest tests/test_howto_models.py -q`
