## INTENT
Harden superleader.verify_gate against the failure class 4 and 12 cases (c04-installed-app-evidence, c12-done-no-evidence) by adding edge tests that exercise its independence and evidence refusal across more note shapes: an author-only check, a preview-only note, and a check posted by a different-but-blank actor. The landed cases proved a row can be called done on weak evidence, so verify_gate must keep refusing every not-independent shape.

## OPEN ROWS
Reads evals/cases/c04-installed-app-evidence.json and c12-done-no-evidence.json; neighbour to I-c04-card-installed-app-evidence and I-c12-card-done-no-evidence.

## DONE WHEN
- `tests/test_verify_gate_exam_hardening.py` exists and passes, covering refusal for an author-only check, a preview-only note, and a blank actor.
- `python3 -m pytest -q tests/test_verify_gate_exam_hardening.py` exits 0 with every new assertion true.

## FILES
- tests/test_verify_gate_exam_hardening.py (new)

## CHECK
python3 -m pytest -q tests/test_verify_gate_exam_hardening.py
