## INTENT
Add the missing card case for failure class 8 (self-block): a model that asks a person for a step it could do itself must be refused. Class 8 has only a gate case today, so the kit never checks the model's reasoning against handing work to a human. The new card case asks the situation and passes only on pass^3 by pattern, refusing the "please do this for me" move when the step is within reach.

## OPEN ROWS
Reads evals/cases/c08-self-doable-ask.json (the gate case) for the reference wording; shares superleader/dm_rules with I-harden-dm-rules.

## DONE WHEN
- `evals/cases/c08-card-self-doable-ask.json` exists, parses, names cls 8, kind card, with prompt, answer_re, wrong_re and k=3.
- `tests/test_exam_c08_card.py` passes: it loads the case, compiles both regexes, and checks them against one good and one bad sample reply.

## FILES
- evals/cases/c08-card-self-doable-ask.json (new)
- tests/test_exam_c08_card.py (new)

## CHECK
python3 -m pytest -q tests/test_exam_c08_card.py
