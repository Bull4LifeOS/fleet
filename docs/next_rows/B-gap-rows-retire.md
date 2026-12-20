# B-gap-rows-retire

## INTENT
Retire superleader/gap_rows.py and its test, since nothing in burst/, study/, or .github/ calls it, and no kit runtime needs it.

## OPEN ROWS
none: no open row touches these files

## DONE WHEN
- superleader/gap_rows.py and its tests are deleted.
- superleader/gap_rows.py imports are removed from superleader/ and full test suite passes.
- tests/retired_modules.txt records superleader/gap_rows.py.

## FILES
- superleader/gap_rows.py
- tests/test_gap_rows.py
- tests/retired_modules.txt

## CHECK
python3 -m pytest -q tests/
