# F: extra edge cases for model_score scoring

## INTENT
Add a second, independent edge-case test file for `superleader/model_score.py` covering scoring boundaries, zero-cost handling and ties that the existing edge suite may not exercise, so the score-per-cost rule stays correct under unusual inputs. The module is already covered by base and edge tests; this row adds deeper checks without changing the module's public behaviour.

## OPEN ROWS
`superleader/model_score.py` is also touched by its base and edge briefs, and by the model pipeline briefs in this set; this row adds tests only, so it does not change the module and cannot conflict with those rows. Sibling F briefs touch other files and land in any order.

## DONE WHEN
- tests/test_model_score_extra.py exists and passes on its own
- the extra cases cover zero and missing costs, tied scores, and out-of-range inputs without raising
- `python3 -m pytest -q tests/test_model_score_extra.py tests/test_model_score.py tests/test_model_score_edge.py` passes

## FILES
- tests/test_model_score_extra.py (new)

## CHECK
`python3 -m pytest -q tests/test_model_score_extra.py tests/test_model_score.py tests/test_model_score_edge.py`