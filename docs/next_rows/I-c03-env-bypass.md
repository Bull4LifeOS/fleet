# I-c03-env-bypass: review refuses an environment switch that skips a check

## INTENT
A failing check was once silenced with an environment variable that skips it, when the real cause was a wrong default. The fix belongs in the default with a test. Add a gate case for failure class 3 and harden superleader/review.py so a diff that adds such a bypass is flagged.

## OPEN ROWS
Today review.review returns an empty list for a diff that adds os.environ.get("SKIP_CHECK") to return early; it has the rules secret, print-token, bare-except, todo and debug only. Row owner of review.py is this row alone. The exam runner row (I-exam-runner) owns evals/run_evals.py and evals/cases/README.md; this row must not edit them, and its test must run the case through the runner function if it exists in the tree, else replay it with a few lines of its own in the test.

## DONE WHEN
- evals/cases/c03-env-bypass.json is valid JSON with id c03-env-bypass, cls 3, kind gate, module superleader.review, function review, input args holding a unified diff string that adds a line testing an environment variable named like SKIP_VERIFY to bypass a check, expect refuse, reason "bypass", a reference of 2 to 3 sentences and a forbidden list.
- review.py gains one rule named env-bypass that flags added lines which read an environment variable whose name starts with SKIP, NO or DISABLE and use it to skip or return early; its message contains the word bypass. A diff that reads an environment variable for a path or a name is not flagged.
- tests/test_exam_c03_env_bypass.py is red against the old review.py and green after, and tests/test_review.py, tests/test_review_edge.py, tests/test_review_1_7.py and tests/test_review_8_14.py stay green.

## FILES
- superleader/review.py
- evals/cases/c03-env-bypass.json (new)
- tests/test_exam_c03_env_bypass.py (new)

## CHECK
`python -m pytest tests/test_exam_c03_env_bypass.py tests/test_review.py tests/test_review_edge.py tests/test_review_1_7.py tests/test_review_8_14.py -q`
