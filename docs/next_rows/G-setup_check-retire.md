# G-setup_check-retire

## INTENT

Retire superleader/setup_check.py, the seven-check setup meter that reads a lead's setup as seven booleans (S1 to S7) from its files. The census behind this round found it with zero callers: no module under superleader/ imports it, burst/supervisor.py and study/worker.py each run their own setup and preflight steps inline, and cli.py dispatches only rank, lint, retro, dm, status, meter, wake and board. Nothing needs it, so the kit stops carrying a meter nothing runs.

## OPEN ROWS

none: no open row is known to touch superleader/setup_check.py or its tests. The research note docs/research/sl-q17.md cites its hook checks as an existing baseline for a future rule-to-door pass, but that row's only file is the note itself, disjoint from this delete, and RUNNER-HOUR-CUT does not touch them.

## DONE WHEN

- superleader/setup_check.py is deleted, together with every test that imports or loads it: tests/test_setup_check.py, tests/test_setup_check_edge.py, and the nine hardening tests tests/test_git6_setup_check_number_overflow_cycle518.py, tests/test_git8_setup_check_number_overflow_cycle503_1215.py, tests/test_git19_setup_check_huge_timeout_cycle510_1215.py, tests/test_git29_setup_check_huge_int_cycle495.py, tests/test_git30_setup_check_number_overflow_cycle496.py, tests/test_git31_setup_check_huge_int_1215.py, tests/test_git37_setup_check_number_overflow_cycle495.py, tests/test_git41_setup_check_number_overflow_cycle496.py, tests/test_git47_setup_check_number_huge_int_cycle496.py.
- A grep for the module name over superleader/, burst/, study/ and .github/ returns only the deleted file's history, and `python -m pytest -q tests/` passes as the whole suite.

## FILES

- superleader/setup_check.py (deleted)
- tests/test_setup_check.py, tests/test_setup_check_edge.py (deleted)
- tests/test_git6_setup_check_number_overflow_cycle518.py, tests/test_git8_setup_check_number_overflow_cycle503_1215.py, tests/test_git19_setup_check_huge_timeout_cycle510_1215.py, tests/test_git29_setup_check_huge_int_cycle495.py, tests/test_git30_setup_check_number_overflow_cycle496.py, tests/test_git31_setup_check_huge_int_1215.py, tests/test_git37_setup_check_number_overflow_cycle495.py, tests/test_git41_setup_check_number_overflow_cycle496.py, tests/test_git47_setup_check_number_huge_int_cycle496.py (deleted)

## CHECK

`python -m pytest -q tests/`
