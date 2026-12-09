## INTENT
Harden superleader.routing against the failure class 10 case (c10-weak-model-route) by adding edge tests that exercise its weak-route refusal across more seat shapes: a free strong seat, a busy strong seat with a free weak one, and a pinned weak seat while a fitting strong seat is idle. The landed case proved a hard row can land on a weak seat, so routing must keep refusing every below-need route.

## OPEN ROWS
Reads evals/cases/c10-weak-model-route.json; neighbour to I-c10-card-weak-model-route and the routing module the lead already ships.

## DONE WHEN
- `tests/test_routing_exam_hardening.py` exists and passes, covering refusal for a free strong seat, a busy strong seat, and a pinned weak seat.
- `python3 -m pytest -q tests/test_routing_exam_hardening.py` exits 0 with every new assertion true.

## FILES
- tests/test_routing_exam_hardening.py (new)

## CHECK
python3 -m pytest -q tests/test_routing_exam_hardening.py
