## INTENT
Harden superleader.brief_lint against the failure class 2 case (c02-reuse-lookup) by adding edge tests that exercise its "(new) claims exists" refusal across nested paths, absolute paths, and windows separators. The landed case proved a rebuild can slip through, so the lint must keep refusing name collisions on every path shape the kit sees.

## OPEN ROWS
Reads evals/cases/c02-reuse-lookup.json; neighbour to I-c02-card-reuse-lookup and the brief_lint module the lead already ships.

## DONE WHEN
- `tests/test_brief_lint_exam_hardening.py` exists and passes, covering (new) detection for a nested path, an absolute path, and a backslash path.
- `python3 -m pytest -q tests/test_brief_lint_exam_hardening.py` exits 0 with every new assertion true.

## FILES
- tests/test_brief_lint_exam_hardening.py (new)

## CHECK
python3 -m pytest -q tests/test_brief_lint_exam_hardening.py
