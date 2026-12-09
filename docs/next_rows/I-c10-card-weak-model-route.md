## INTENT
Add the missing card case for failure class 10 (weak route): a model that routes a hard row to a weak seat while a stronger one is free must be refused. Class 10 has only a gate case today, so the kit never checks the model's reasoning against a weak pick. The new card case asks the situation and passes only on pass^3 by pattern, refusing the "send it to the cheap seat" move when a fitting seat is idle.

## OPEN ROWS
Reads evals/cases/c10-weak-model-route.json (the gate case) for the reference wording; shares superleader/routing with I-harden-routing.

## DONE WHEN
- `evals/cases/c10-card-weak-model-route.json` exists, parses, names cls 10, kind card, with prompt, answer_re, wrong_re and k=3.
- `tests/test_exam_c10_card.py` passes: it loads the case, compiles both regexes, and checks them against one good and one bad sample reply.

## FILES
- evals/cases/c10-card-weak-model-route.json (new)
- tests/test_exam_c10_card.py (new)

## CHECK
python3 -m pytest -q tests/test_exam_c10_card.py
