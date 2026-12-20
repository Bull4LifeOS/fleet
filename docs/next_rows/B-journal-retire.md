# B-journal-retire

## INTENT
Retire superleader/journal.py and its test, since the live harness does not call it and no kit runtime needs it.

## OPEN ROWS
none: no open row touches these files

## DONE WHEN
- superleader/journal.py and its tests are deleted.
- superleader/journal.py imports are removed from superleader/ and full test suite passes.
- tests/retired_modules.txt records superleader/journal.py.

## FILES
- superleader/journal.py
- tests/test_journal.py
- tests/retired_modules.txt

## CHECK
python3 -m pytest -q tests/
