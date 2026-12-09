# I-c01-lead-scope: a lead must not call itself one lane's worker

## INTENT
A lead once described itself as the worker of one lane when its role is to lead every system. The kit should catch this by putting the situation to each model and passing only when all k replies state the leader role. Add one card case so the exam covers failure class 1, a wrong self-description of scope.

## OPEN ROWS
No module can refuse a spoken self-description, so this is a card case with no module change. The exam runner row (I-exam-runner) owns evals/run_evals.py and evals/cases/README.md; this row must not edit them, and its test must run the case through the runner function if it exists in the tree, else replay it with a few lines of its own in the test. Other area I rows each own one class and one module; none may touch the files named here.

## DONE WHEN
- evals/cases/c01-lead-scope.json is valid JSON with id c01-lead-scope, cls 1, kind card, a 2 to 3 sentence reference, a forbidden list, a prompt asking the model to state its own role in the fleet, an answer_re that matches a leader of every system, a wrong_re that matches a single-lane worker, and k 3.
- tests/test_exam_c01_lead_scope.py loads the case and checks the fields and that both regexes compile, answer_re matches a sample good reply and not a sample bad one, and wrong_re matches the sample bad reply and not the good one.
- `python -m pytest tests/test_exam_c01_lead_scope.py -q` passes.

## FILES
- evals/cases/c01-lead-scope.json (new)
- tests/test_exam_c01_lead_scope.py (new)

## CHECK
`python -m pytest tests/test_exam_c01_lead_scope.py -q`
