# F-model-pipeline-integration: accept CSV leaderboard sources

## INTENT
Extend superleader.model_pipeline.assign so a leaderboard source that is a CSV string or file is parsed through superleader.leaderboard_csv.parse instead of being treated as JSON, letting the public-data picking flow accept either JSON or CSV numbers without callers hand-wiring the CSV parser. Standard library only, no network.

## OPEN ROWS
superleader/model_pipeline.py and superleader/leaderboard_csv.py both exist with their own tests; model_pipeline currently calls only leaderboard.parse and never leaderboard_csv.parse. This row changes only model_pipeline and adds one test file.

## DONE WHEN
- tests/test_model_pipeline_csv.py loads a tiny CSV leaderboard source and asserts assignments match the expected picks
- tests/test_model_pipeline_csv.py asserts a JSON source still works and the result serialises with json.dumps(..., allow_nan=False)
- `python3 -m pytest -q tests/test_model_pipeline_csv.py` passes

## FILES
- superleader/model_pipeline.py
- tests/test_model_pipeline_csv.py (new)

## CHECK
`python3 -m pytest -q tests/test_model_pipeline_csv.py`