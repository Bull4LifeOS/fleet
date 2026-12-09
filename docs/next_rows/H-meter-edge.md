## INTENT
Harden superleader/meter.py against an empty events path, a malformed event line, and a non-numeric busy span so the meter still prints a usable summary on a fresh repo.

## OPEN ROWS
Tests superleader/meter only; FILES are disjoint from every other row.

## DONE WHEN
- `tests/test_meter_edge.py` passes under `python3 -m pytest -q` with cases for a missing file, a broken JSON line, and a None timestamp.
- The new tests import superleader.meter and assert safe output, not a crash.

## FILES
- tests/test_meter_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_meter_edge.py`
