## INTENT
Retire superleader/branch_prune.py: no caller anywhere in burst/, study/, .github/ or superleader/ uses it, and burst/supervisor.py never prunes merged row branches during a seat run; branch cleanup is not one of the measured gaps (47% commit rate, 41% no-change doors, 1560s first write), so the module gains nothing.

## OPEN ROWS
none (no open row touches these files).

## DONE WHEN
- Delete superleader/branch_prune.py and the test files listed below.
- Remove every import of branch_prune inside superleader/ (including any cli.py dispatch line).
- The full test suite passes.

## FILES
- superleader/branch_prune.py
- tests/test_branch_prune.py

## CHECK
python -m pytest -q
