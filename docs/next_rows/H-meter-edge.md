# H: harden superleader/meter.py: edge cases and bad input

## INTENT
Harden `superleader/meter.py` so metering survives missing files, malformed usage records and unusual numeric inputs instead of raising, matching the edge-case coverage given to other kit modules. The meter is the entry point for cost tracking, so a single bad record must not abort a run.

## OPEN ROWS
Changes only `superleader/meter.py` and adds `tests/test_meter_edge.py`; it imports the same helpers the base tests use and lands in any order with the other H briefs. Base behaviour and return shape stay unchanged, so `tests/test_meter.py` keeps passing.

## DONE WHEN
- `meter` on a missing, empty or non-JSON usage file returns zero counts and touches no file
- a malformed usage record is reported or skipped and the pass continues with the remaining records
- numeric inputs that are None, strings or out of range are coerced or rejected without raising
- `python3 -m pytest -q tests/test_meter_edge.py tests/test_meter.py` passes, standard library only, with no network use

## FILES
- superleader/meter.py (changed)
- tests/test_meter_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_meter_edge.py tests/test_meter.py`