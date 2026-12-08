# H-zombie-class: Build the agent state classifier so working

## INTENT

Build the agent state classifier so working, idle, stalled and zombie are read from records instead of asked of the agent. It builds on the modules already in superleader/ and repeats none of them. Standard library only; no network except 127.0.0.1.

## OPEN ROWS

None open touch these files. Reason it is needed: The fleet meters count idle time but never class a dead session that still holds a claim.

## DONE WHEN

- `superleader.zombie.classify(record, now)` returns one of working, idle, stalled, zombie.
- A record with a claim but no live session is zombie.
- A live session silent past its limit is stalled.
- The test file passes with the pytest command in CHECK.

## FILES

- superleader/zombie.py (new)
- tests/test_zombie.py (new)

## CHECK

`python -m pytest -q tests/test_zombie.py`
