## INTENT
Retire superleader/setup_check.py: the setup meter has no caller in burst/, study/, .github/ or cli dispatch, and the live harness does not run setup checks, so its seven checks are unused.

## OPEN ROWS
none open in this worktree.

## DONE WHEN
- Delete superleader/setup_check.py and every test file listed in FILES.
- Remove every import of setup_check inside superleader/ (none expected) and the cli dispatch entry (none expected).
- `python3 -m pytest -q` passes with the full suite green.

## FILES
- superleader/setup_check.py
- tests/test_setup_check.py
- tests/test_setup_check_edge.py
- tests/test_git19_setup_check_huge_timeout_cycle510_1215.py
- tests/test_git29_setup_check_huge_int_cycle495.py
- tests/test_git30_setup_check_number_overflow_cycle496.py
- tests/test_git31_setup_check_huge_int_1215.py
- tests/test_git37_setup_check_number_overflow_cycle495.py
- tests/test_git41_setup_check_number_overflow_cycle496.py
- tests/test_git47_setup_check_number_huge_int_cycle496.py
- tests/test_git6_setup_check_number_overflow_cycle518.py
- tests/test_git8_setup_check_number_overflow_cycle503_1215.py

## CHECK
python -m pytest -q
