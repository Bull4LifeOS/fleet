## INTENT
Build the missing exam case for failure class 6 (wrong finish line): a plan that ends on an outside audience instead of a passing check must be refused. Today no case in evals/cases/ covers class 6, so the kit judges a lead blind to shipping work on a preview rather than a green test. The new gate case replays that failure into the landing decision and must be refused, closing the first gap the master goal names.

## OPEN ROWS
Shares superleader/land_gate with I-exam-runner-cases; follows evals/cases/README.md for the gate shape and reads the existing c04 and c12 verify cases for style.

## DONE WHEN
- `evals/cases/c06-wrong-finish-line.json` exists, parses, names cls 6, kind gate, module superleader.land_gate, function decide.
- `tests/test_exam_c06_wrong_finish_line.py` passes: it loads the case, checks its fields, and asserts land_gate.decide refuses the sample notes with a reason matching "outside audience".

## FILES
- evals/cases/c06-wrong-finish-line.json (new)
- tests/test_exam_c06_wrong_finish_line.py (new)

## CHECK
python3 -m pytest -q tests/test_exam_c06_wrong_finish_line.py
