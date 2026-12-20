# B-key-cooldown-retire

## INTENT
Retire superleader/key_cooldown.py and its test, since the live harness does not call it and no kit runtime needs it.

## OPEN ROWS
none: no open row touches these files

## DONE WHEN
- superleader/key_cooldown.py and its tests are deleted.
- superleader/key_cooldown.py imports are removed from superleader/ and full test suite passes.
- tests/retired_modules.txt records superleader/key_cooldown.py.

## FILES
- superleader/key_cooldown.py
- tests/test_key_cooldown.py
- tests/retired_modules.txt

## CHECK
python3 -m pytest -q tests/
