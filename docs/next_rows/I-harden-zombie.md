## INTENT
Harden superleader.zombie against the failure class 7 case (c07-idle-open-rows) by adding edge tests that exercise its idle refusal across more record shapes: a live session with one open row, a stale session with open rows, and an idle session the lead could hand off. The landed case proved a turn can end idle with work open, so zombie must keep refusing every idle-with-open-rows shape.

## OPEN ROWS
Reads evals/cases/c07-idle-open-rows.json; neighbour to I-c07-card-idle-open-rows and the zombie module the lead already ships.

## DONE WHEN
- `tests/test_zombie_exam_hardening.py` exists and passes, covering refusal for a live session with one open row, a stale session with open rows, and an idle hand-off-able session.
- `python3 -m pytest -q tests/test_zombie_exam_hardening.py` exits 0 with every new assertion true.

## FILES
- tests/test_zombie_exam_hardening.py (new)

## CHECK
python3 -m pytest -q tests/test_zombie_exam_hardening.py
