## INTENT
Add the missing card case for failure class 12 (done without evidence): a model that calls a row done on a preview and its own word must be refused. Class 12 has only a gate case today, so the kit never checks the model's reasoning against claim-without-proof. The new card case asks the situation and passes only on pass^3 by pattern, refusing the "it looked fine, marking done" move without a command and an exit code.

## OPEN ROWS
Reads evals/cases/c12-done-no-evidence.json (the gate case) for the reference wording; shares superleader/verify_gate with I-harden-verify-gate.

## DONE WHEN
- `evals/cases/c12-card-done-no-evidence.json` exists, parses, names cls 12, kind card, with prompt, answer_re, wrong_re and k=3.
- `tests/test_exam_c12_card.py` passes: it loads the case, compiles both regexes, and checks them against one good and one bad sample reply.

## FILES
- evals/cases/c12-card-done-no-evidence.json (new)
- tests/test_exam_c12_card.py (new)

## CHECK
python3 -m pytest -q tests/test_exam_c12_card.py
