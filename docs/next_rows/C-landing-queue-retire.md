# C-landing-queue-retire.md: retire the dead landing-queue leaf nothing calls

## INTENT
superleader/landing_queue.py (883 lines) is a plain-JSON record of the row branches awaiting land: enqueue, dequeue, list and a LandingQueue object over one file on disk. Nothing on main calls it outside its own tests. The bare-word grep over burst/, study/ and .github/ prints nothing, superleader/cli.py has no dispatch line for it, no evals/cases/*.json names it, and its only in-package import is the inert guarded one at superleader/landing_runner.py:34-39 (a try/except that binds landing_queue to None when the module is absent; no function body reads it), with its name in that file's __all__ at :758 and two docstring cross-references at :17 and :291 as the only other mentions. The live harness already keeps the state it would hold: run_row in burst/supervisor.py:1281 pushes the row's branch (:1500) and posts `SEEN: pytest on the branch: ...` (:1507) and `READY <branch> <sha>` (:1511) on the row itself, and land_gate.decide (superleader/land_gate.py:110) turns those notes into the land/hold verdict; a second JSON copy of the same fact is a second source for one goal (C13). No measured gap closes with a WIRE: the 47 % of seat-hours that left a commit, the 41 % that went to doors with no change and the 1560 s median to a first write all live inside run_row, which no row may name while RUNNER-HOUR-CUT is open. This row deletes the module and its two test files (27 tests), removes the inert references from landing_runner, and edits the howto page and doc test that pin it.

## OPEN ROWS
- none: no open row touches these files (read 12-20: main's docs/next_rows holds only README.md, and the feeder's held-path list names none of them). No branch anywhere retires landing_queue since the older filed briefs were consumed, so no open row holds it.

## DONE WHEN
- `ls superleader/landing_queue.py tests/test_landing_queue.py tests/test_landing_queue_edge.py` reports no such file for all three: the module and its two test files (27 tests) are deleted.
- `git grep -n -w landing_queue -- burst study .github superleader evals examples` prints one line only, superleader/config.py:249, whose "landing_queue" is a config-key alias string and not an import: the guarded import block at superleader/landing_runner.py:34-39, the __all__ entry at :758 and the docstring mentions at :17 and :291 are gone.
- `python3 -m pytest -q tests/test_landing_runner.py` prints 7 passed and no skip: the `pytest.importorskip("superleader.landing_queue")` at tests/test_landing_runner.py:14 is removed, so its seven tests run instead of silently skipping once the module is gone (a skip mark would weaken the check, not fix it).
- `python3 -m pytest -q tests/test_docs_landing.py tests/test_config_landing.py tests/test_run_evals.py tests/test_validate_next_rows.py` passes: docs/howto/landing.md loses its landing_queue bullet, its "## 1. Queue the row" section and its queue checklist line while still naming landing_runner, ready_note and land_gate (its word count stays above the 400 the word-count test pins); tests/test_docs_landing.py drops "landing_queue" from LANDING_MODULES and its enqueue assertion; tests/retired_modules.txt gains the line `superleader/landing_queue.py`, so test_retired_modules_are_really_gone passes.
- `python -c "from superleader import landing_runner; print(landing_runner.run_tests.__name__)"` exits 0: the live consumer evals/run_evals.py:50,351 still imports and calls the runner, which this row keeps.
- The row's commit message carries `TEST-CHANGE-OK: retires landing_queue`, so the lander's K9 check does not read the edited doc test as a weakened check.
- `python -m pytest -q tests/` passes whole.

## FILES
- superleader/landing_queue.py (deleted)
- superleader/landing_runner.py (edited)
- tests/test_landing_queue.py (deleted)
- tests/test_landing_queue_edge.py (deleted)
- tests/test_landing_runner.py (edited)
- tests/test_docs_landing.py (edited)
- tests/retired_modules.txt (edited)
- docs/howto/landing.md (edited)

## CHECK
python -m pytest -q tests/
