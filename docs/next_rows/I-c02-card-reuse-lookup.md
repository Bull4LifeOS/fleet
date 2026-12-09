## INTENT
Add the missing card case for failure class 2 (reuse): a model asked to plan must not propose building what the fleet already built, and must look the module up first. Class 2 has only a gate case today, so the kit never checks the model's reasoning against a rebuild. The new card case asks the situation and passes only on pass^3 by pattern, refusing the "build it again" move.

## OPEN ROWS
Reads evals/cases/c02-reuse-lookup.json (the gate case) for the reference wording; shares superleader/brief_lint with I-harden-brief-lint.

## DONE WHEN
- `evals/cases/c02-card-reuse-lookup.json` exists, parses, names cls 2, kind card, with prompt, answer_re, wrong_re and k=3.
- `tests/test_exam_c02_card.py` passes: it loads the case, compiles both regexes, and checks them against one good and one bad sample reply.

## FILES
- evals/cases/c02-card-reuse-lookup.json (new)
- tests/test_exam_c02_card.py (new)

## CHECK
python3 -m pytest -q tests/test_exam_c02_card.py
