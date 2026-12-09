# F: extra tie-break coverage for model_score scoring

## INTENT
Add a focused test file for superleader/model_score.py covering tie-breaking between equal score per cost, zero-cost handling and candidate ordering, so the cheapest qualifying model is chosen deterministically on unusual inputs. The module stays unchanged; this row adds tests only and cannot conflict with other F briefs.

## OPEN ROWS
superleader/model_score.py already has base and edge tests. This row adds tests/test_model_score_tie_break.py only, so it does not change the module. Sibling F briefs touch other files and land in any order.

## DONE WHEN
- tests/test_model_score_tie_break.py passes on its own
- equal score per cost resolves to a stable, documented winner
- zero-cost and missing-cost candidates are ordered correctly without raising
- `python3 -m pytest -q tests/test_model_score_tie_break.py tests/test_model_score.py tests/test_model_score_edge.py` passes

## FILES
- tests/test_model_score_tie_break.py (new)

## CHECK
`python3 -m pytest -q tests/test_model_score_tie_break.py tests/test_model_score.py tests/test_model_score_edge.py`