# H-howto-models-doc: how-to for picking models

## INTENT
Add docs/howto/models.md, a short how-to page that walks a new user through picking a model by public data using superleader/models_dev.py, superleader/leaderboard.py, superleader/model_match.py, superleader/model_score.py and superleader/model_pick.py, mirroring examples/howto_models. Standard library only.

## OPEN ROWS
examples/howto_models.py exists and shows the five F modules end to end; docs/howto has agents, boards, briefs and landing pages but no models page. This row adds only the doc and its test.

## DONE WHEN
- docs/howto/models.md exists
- tests/test_docs_howto_models.py passes and asserts every superleader module path named in the page exists
- `python3 -m pytest -q tests/test_docs_howto_models.py` passes

## FILES
- docs/howto/models.md (new)
- tests/test_docs_howto_models.py (new)

## CHECK
`python3 -m pytest -q tests/test_docs_howto_models.py`