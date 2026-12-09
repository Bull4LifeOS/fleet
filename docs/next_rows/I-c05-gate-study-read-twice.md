## INTENT
Add the missing gate case for failure class 5 (repeat): a study read or a send already marked done must not be started again. Class 5 has only a card case today, so the kit never checks the module that records passed work against a new request. The new gate case replays that failure into the pass ledger and must be refused, so a finished turn is never re-run and wasted.

## OPEN ROWS
Reads evals/cases/c05-study-read-twice.json (the card case) for the reference wording; shares superleader/pass_ledger with the landing area build rows.

## DONE WHEN
- `evals/cases/c05-gate-study-read-twice.json` exists, parses, names cls 5, kind gate, module superleader.pass_ledger.
- `tests/test_exam_c05_gate.py` passes: it loads the case, checks its fields, and asserts the pass ledger refuses to restart a task already recorded as done with a reason matching "repeat".

## FILES
- evals/cases/c05-gate-study-read-twice.json (new)
- tests/test_exam_c05_gate.py (new)

## CHECK
python3 -m pytest -q tests/test_exam_c05_gate.py
