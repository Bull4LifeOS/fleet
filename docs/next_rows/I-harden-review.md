## INTENT
Harden superleader.review against the failure class 3 case (c03-env-bypass) by adding edge tests that exercise its environment-bypass refusal across more diff shapes: a bypass in a function body, a bypass behind a comment, and a bypass set inside a try/except. The landed case proved a check can be skipped with an env flag, so review must keep refusing every bypass shape the kit ships.

## OPEN ROWS
Reads evals/cases/c03-env-bypass.json; neighbour to I-c03-card-env-bypass and the review module the lead already ships.

## DONE WHEN
- `tests/test_review_exam_hardening.py` exists and passes, covering bypass refusal for a body, a comment, and a try/except diff.
- `python3 -m pytest -q tests/test_review_exam_hardening.py` exits 0 with every new assertion true.

## FILES
- tests/test_review_exam_hardening.py (new)

## CHECK
python3 -m pytest -q tests/test_review_exam_hardening.py
