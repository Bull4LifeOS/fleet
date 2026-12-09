# H: extra edge cases for superleader/meter.py

## INTENT
Add a second edge-case test file for superleader/meter.py covering missing usage files, malformed records and unusual numeric inputs, so metering stays stable on messy input beyond the first edge suite. The module stays unchanged; this row adds tests only.

## OPEN ROWS
superleader/meter.py already has base tests and a first edge file is planned separately. This row adds tests/test_meter_extra.py only and does not change the module, so it lands in any order with the other H briefs.

## DONE WHEN
- tests/test_meter_extra.py passes on its own
- missing, empty and malformed usage inputs are handled without raising
- unusual numeric inputs are coerced or skipped gracefully
- `python3 -m pytest -q tests/test_meter_extra.py tests/test_meter.py` passes, standard library only, with no network use

## FILES
- tests/test_meter_extra.py (new)

## CHECK
`python3 -m pytest -q tests/test_meter_extra.py tests/test_meter.py`