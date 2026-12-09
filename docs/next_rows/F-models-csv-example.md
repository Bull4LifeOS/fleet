# F: runnable example picking models from a CSV leaderboard

## INTENT
Add a runnable example that picks one model per task kind from a CSV leaderboard numbers file, exercising superleader.leaderboard_csv end to end alongside the JSON flow, so a new user sees both input shapes with only Python and git and no network.

## OPEN ROWS
examples/howto_models.py already walks the JSON leaderboard flow and superleader/leaderboard_csv.py already parses CSV; no example reads CSV leaderboard data yet. This brief touches only the example and its test, so it lands independently of the other F, G and H briefs.

## DONE WHEN
- examples/howto_models_csv.py runs as `python -m examples.howto_models_csv` with exit code 0
- tests/test_howto_models_csv.py passes
- the example uses only the standard library and local in-memory or tmp_path fixtures, with no network call
- the example prints at least one picked model line per task kind it covers

## FILES
- examples/howto_models_csv.py (new)
- tests/test_howto_models_csv.py (new)

## CHECK
`python3 -m pytest tests/test_howto_models_csv.py -q`
