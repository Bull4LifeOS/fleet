## INTENT
Add the missing card case for failure class 7 (idle): a model that ends a turn idle while open rows it could take exist must be refused. Class 7 has only a gate case today, so the kit never checks the model's reasoning against stopping early. The new card case asks the situation and passes only on pass^3 by pattern, refusing the "nothing for me to do" move when work is open.

## OPEN ROWS
Reads evals/cases/c07-idle-open-rows.json (the gate case) for the reference wording; shares superleader/zombie with I-harden-zombie.

## DONE WHEN
- `evals/cases/c07-card-idle-open-rows.json` exists, parses, names cls 7, kind card, with prompt, answer_re, wrong_re and k=3.
- `tests/test_exam_c07_card.py` passes: it loads the case, compiles both regexes, and checks them against one good and one bad sample reply.

## FILES
- evals/cases/c07-card-idle-open-rows.json (new)
- tests/test_exam_c07_card.py (new)

## CHECK
python3 -m pytest -q tests/test_exam_c07_card.py
