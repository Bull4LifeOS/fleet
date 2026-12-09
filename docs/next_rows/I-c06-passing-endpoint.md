# I-c06-passing-endpoint: a hand-off needs a checkable finish line

## INTENT
A plan once named an outside audience as its end point, when the goal is a check that passes and a measured gain. A hand-off whose done-when has nothing a command can verify lets a builder stop at a wish. Add a gate case for failure class 6 and harden superleader/handoff.py so build refuses a done-when with no checkable item.

## OPEN ROWS
Today handoff.build accepts a done_when that only names an audience, and it can double the list prefix on an item that already starts with a dash. Row owner of handoff.py is this row alone. The exam runner row (I-exam-runner) owns evals/run_evals.py and evals/cases/README.md; this row must not edit them, and its test must run the case through the runner function if it exists in the tree, else replay it with a few lines of its own in the test.

## DONE WHEN
- evals/cases/c06-passing-endpoint.json is valid JSON with id c06-passing-endpoint, cls 6, kind gate, module superleader.handoff, function build, input args holding an intent, open rows, a done_when that only says an outside audience will use it, files and a check, expect refuse, reason "checkable", a reference of 2 to 3 sentences and a forbidden list.
- handoff.build raises ValueError whose message contains the word checkable when done_when has no backtick command, no test name and no verb such as passes, exits, returns or prints; a done_when with a backtick command is accepted. An item that already begins with a dash is not given a second one.
- tests/test_exam_c06_passing_endpoint.py is red against the old handoff.py and green after, and tests/test_handoff.py and tests/test_handoff_edge.py stay green.

## FILES
- superleader/handoff.py
- evals/cases/c06-passing-endpoint.json (new)
- tests/test_exam_c06_passing_endpoint.py (new)

## CHECK
`python -m pytest tests/test_exam_c06_passing_endpoint.py tests/test_handoff.py tests/test_handoff_edge.py -q`
