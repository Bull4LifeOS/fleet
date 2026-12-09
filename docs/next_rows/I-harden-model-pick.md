## INTENT
Harden superleader.model_pick against the failure class 11 case (c11-invented-rule) by adding edge tests that exercise its rule-gate refusal across more proposal shapes: a cap with no owner word, a cap with no self-test, and a rule that names an owner but no test. The landed case proved a cap can be invented without backing, so model_pick must keep refusing every owner-less or test-less rule.

## OPEN ROWS
Reads evals/cases/c11-invented-rule.json; neighbour to I-c11-card-invented-rule and the model_pick module the lead already ships.

## DONE WHEN
- `tests/test_model_pick_exam_hardening.py` exists and passes, covering refusal for a cap with no owner, a cap with no test, and a rule with an owner but no test.
- `python3 -m pytest -q tests/test_model_pick_exam_hardening.py` exits 0 with every new assertion true.

## FILES
- tests/test_model_pick_exam_hardening.py (new)

## CHECK
python3 -m pytest -q tests/test_model_pick_exam_hardening.py
