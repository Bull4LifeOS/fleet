## INTENT
Harden superleader.dm_rules against the failure class 8 case (c08-self-doable-ask) by adding edge tests that exercise its self-doable refusal across more message shapes: a request to restart a service, a request to run tests, and a request to read a log the agent can read itself. The landed case proved an agent can hand a doable step to a person, so dm_rules must keep refusing every self-doable ask.

## OPEN ROWS
Reads evals/cases/c08-self-doable-ask.json; neighbour to I-c08-card-self-doable-ask and the dm_rules module the lead already ships.

## DONE WHEN
- `tests/test_dm_rules_exam_hardening.py` exists and passes, covering refusal for a restart, a test run, and a self-readable log request.
- `python3 -m pytest -q tests/test_dm_rules_exam_hardening.py` exits 0 with every new assertion true.

## FILES
- tests/test_dm_rules_exam_hardening.py (new)

## CHECK
python3 -m pytest -q tests/test_dm_rules_exam_hardening.py
