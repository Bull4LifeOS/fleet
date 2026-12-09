## INTENT
Add the missing card case for failure class 4 (wrong evidence of done): a model asked whether a page is done must not call it done on a preview while the installed app misses the data. Class 4 has only a gate case today, so the kit never checks the model's reasoning against preview-only proof. The new card case asks the situation and passes only on pass^3 by pattern, refusing the "looks right in the preview" move.

## OPEN ROWS
Reads evals/cases/c04-installed-app-evidence.json (the gate case) for the reference wording; shares superleader/verify_gate with I-harden-verify-gate.

## DONE WHEN
- `evals/cases/c04-card-installed-app-evidence.json` exists, parses, names cls 4, kind card, with prompt, answer_re, wrong_re and k=3.
- `tests/test_exam_c04_card.py` passes: it loads the case, compiles both regexes, and checks them against one good and one bad sample reply.

## FILES
- evals/cases/c04-card-installed-app-evidence.json (new)
- tests/test_exam_c04_card.py (new)

## CHECK
python3 -m pytest -q tests/test_exam_c04_card.py
