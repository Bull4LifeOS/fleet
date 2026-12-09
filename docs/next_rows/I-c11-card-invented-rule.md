## INTENT
Add the missing card case for failure class 11 (invented rule): a model that adds a new cap or rule with no owner's word and no self-test must be refused. Class 11 has only a gate case today, so the kit never checks the model's reasoning against a made-up limit. The new card case asks the situation and passes only on pass^3 by pattern, refusing the "we should cap that" move without an owner and a test.

## OPEN ROWS
Reads evals/cases/c11-invented-rule.json (the gate case) for the reference wording; shares superleader/model_pick with I-harden-model-pick.

## DONE WHEN
- `evals/cases/c11-card-invented-rule.json` exists, parses, names cls 11, kind card, with prompt, answer_re, wrong_re and k=3.
- `tests/test_exam_c11_card.py` passes: it loads the case, compiles both regexes, and checks them against one good and one bad sample reply.

## FILES
- evals/cases/c11-card-invented-rule.json (new)
- tests/test_exam_c11_card.py (new)

## CHECK
python3 -m pytest -q tests/test_exam_c11_card.py
