# H-effort-scale: Build an effort scaler so a simple task gets one agent and a complex one gets more

## INTENT

Build an effort scaler so a simple task gets one agent and a complex one gets more, with the count capped. It builds on the modules already in superleader/ and repeats none of them. Standard library only; no network except 127.0.0.1.

## OPEN ROWS

None open touch these files. Reason it is needed: Routing picks a model but does not size the team.

## DONE WHEN

- `superleader.effort_scale.agents_for(kind)` returns 1 for fact, 2 to 4 for compare and a capped higher number for research.
- An unknown kind returns 1.
- The cap is a parameter with a default.
- The test file passes with the pytest command in CHECK.

## FILES

- superleader/effort_scale.py (new)
- tests/test_effort_scale.py (new)

## CHECK

`python -m pytest -q tests/test_effort_scale.py`
