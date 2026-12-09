# F-howto-models-integration: show model_filter in the models example

## INTENT
Extend examples/howto_models.py so it runs superleader.model_filter.filter_candidates before picking, printing which candidates are kept and which are rejected and why, so a user sees how a free model with too little context is dropped instead of winning outright. Standard library only, no network.

## OPEN ROWS
examples/howto_models.py currently calls only models_dev, leaderboard, model_match, model_score and model_pick; superleader/model_filter.py is landed with tests/test_model_filter.py and tests/test_model_filter_edge.py. This row changes the example and adds its own test; it does not touch model_filter or any other module.

## DONE WHEN
- tests/test_howto_models_filter.py runs the example as a subprocess and asserts exit 0 with no Traceback
- tests/test_howto_models_filter.py asserts stdout names both a kept candidate and a rejected candidate with a reason
- `python3 -m pytest -q tests/test_howto_models_filter.py` passes

## FILES
- examples/howto_models.py
- tests/test_howto_models_filter.py (new)

## CHECK
`python3 -m pytest -q tests/test_howto_models_filter.py`