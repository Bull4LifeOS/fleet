## INTENT
Retire superleader/effort_scale.py: no caller anywhere in burst/, study/, .github/ or superleader/ uses it, and burst/supervisor.py does not size sub-agent teams from it; team sizing is not one of the measured gaps (47% commit rate, 41% no-change doors, 1560s first write), so the module gains nothing.

## OPEN ROWS
none (no open row touches these files).

## DONE WHEN
- Delete superleader/effort_scale.py and the test files listed below.
- Remove every import of effort_scale inside superleader/ (including any cli.py dispatch line).
- The full test suite passes.

## FILES
- superleader/effort_scale.py
- tests/test_effort_scale.py
- tests/test_effort_scale_inf_cap_1215.py
- tests/test_git17_effort_scale_cap_1215.py
- tests/test_git20_effort_scale_audit_cycle496_1215.py
- tests/test_git9_effort_scale_cap_cycle496.py

## CHECK
python -m pytest -q
