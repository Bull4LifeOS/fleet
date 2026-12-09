# Add a how-to guide for seeing the fleet

## INTENT
Write docs/howto/fleet.md explaining how a lead generates the static fleet report from the board and event log, so a new user can see who works on what without reading source.

## OPEN ROWS
docs/howto/ has guides for agents, boards, briefs and landing, but no fleet guide exists; examples/howto_fleet.py and tests/test_howto_fleet.py already cover the runnable example. Changes only add docs/howto/fleet.md.

## DONE WHEN
- docs/howto/fleet.md exists and documents the fleet report commands
- the guide names the markdown and HTML outputs and their inputs
- python3 -m pytest -q tests/test_howto_fleet.py passes

## FILES
- docs/howto/fleet.md (new)

## CHECK
`test -f docs/howto/fleet.md && python3 -m pytest -q tests/test_howto_fleet.py`