# A-finding-ledger-retire.md

## INTENT
RETIRE superleader/finding_ledger.py. The live harness's burst/supervisor.py already handles ledger-like state for finding results, rendering this module redundant and unused.

## OPEN ROWS: none
none
none

## DONE WHEN
- superleader/finding_ledger.py and tests/test_finding_ledger.py (if it exists) are deleted.
- All imports of superleader.finding_ledger are removed from superleader/.
- tests/retired_modules.txt contains "superleader/finding_ledger.py".
- The full test suite passes.

## FILES
superleader/finding_ledger.py, tests/retired_modules.txt, superleader/

## CHECK
python3 -m pytest -q tests/
