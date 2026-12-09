# H: document the public-data model picking flow

## INTENT
Add a docs/howto/models.md page that walks a new user through picking a model per task kind from public data using the landed F modules, mirroring the existing examples/howto_models.py walkthrough, so the area has written documentation like the board, landing, briefs and agents howto pages already do. The page names each module (models_dev, leaderboard, model_match, model_score, model_pick, model_pipeline), the input file shapes, the free-first rule, and the command that runs the example, with no accounts or network needed.

## OPEN ROWS
Builds only on modules that already exist (models_dev, leaderboard, model_match, model_score, model_pick, model_pipeline) and on examples/howto_models.py; no code changes. Sibling H briefs touch other modules and land in any order. The page must stay consistent with the example's printed output, so it references the same tiny in-memory fixtures rather than inventing new ones.

## DONE WHEN
- docs/howto/models.md exists and explains the five-step flow, the two input shapes, the free-first pick rule, and how to run python -m examples.howto_models
- tests/test_docs_howto_models.py passes and asserts every superleader/<name>.py path named in the page exists and that the page names models_dev, leaderboard, model_match, model_score, model_pick and model_pipeline
- the documented module names and function names match the landed code, and every command in the page runs from a clean checkout
- python3 -m pytest -q tests/test_docs_howto_models.py passes, since this row adds no code beyond the test

## FILES
- docs/howto/models.md (new)
- tests/test_docs_howto_models.py (new)

## CHECK
`python3 -m pytest -q tests/test_docs_howto_models.py`
