# G-setup-check-retire.md: retire the seven-check setup meter nothing runs

## INTENT
superleader/setup_check.py reads a lead's setup as seven booleans (rules import, hooks, pinned model and effort, fresh session) from files under a root folder, with no network call. Nothing needs it live: it has no importer in superleader/, burst/, study/ or .github/, and the live harness performs no setup metering (burst/supervisor.py and study/worker.py never import it). The measured gaps (47 % of seat-hours left a commit, 41 % went to doors that ended with no change, a good turn's first write at a median 1560 s) are not a missing setup check, so this dead module and its tests are retired.

## OPEN ROWS
none among filed rows for the files this row names.

## DONE WHEN
- superleader/setup_check.py is deleted.
- No import of setup_check remains under superleader/: `git grep -n "setup_check" -- superleader` prints nothing.
- The module's own tests are deleted, and every other test that imported it is edited so `python -m pytest -q tests/` passes whole.

## FILES
- superleader/setup_check.py (deleted)
- tests/test_setup_check.py (deleted)
- tests/test_setup_check_edge.py (deleted)
- tests/test_git6_setup_check_number_overflow_cycle518.py (deleted)
- tests/test_git8_setup_check_number_overflow_cycle503_1215.py (deleted)
- tests/test_git19_setup_check_huge_timeout_cycle510_1215.py (deleted)
- tests/test_git29_setup_check_huge_int_cycle495.py (deleted)
- tests/test_git30_setup_check_number_overflow_cycle496.py (deleted)
- tests/test_git31_setup_check_huge_int_1215.py (deleted)
- tests/test_git37_setup_check_number_overflow_cycle495.py (deleted)
- tests/test_git41_setup_check_number_overflow_cycle496.py (deleted)
- tests/test_git47_setup_check_number_huge_int_cycle496.py (deleted)

## CHECK
python -m pytest -q tests/