# C-landing-queue-retire.md: retire the dead landing-queue leaf nothing calls

## INTENT
superleader/landing_queue.py (883 lines) is a plain-JSON record of the row branches awaiting land: enqueue, dequeue, list and a LandingQueue object form over one file on disk. Nothing on main runs it. The bare-word grep over burst/, study/ and .github/ prints nothing for it, superleader/cli.py holds no dispatch line for any "landing_queue" name, and no evals/cases/*.json names it. Its only in-package reference is the inert guarded import at superleader/landing_runner.py:34-39 (a try/except that binds landing_queue to None when the module is absent; no function body ever reads it), the "landing_queue" entry in that file's __all__ at :758, and two docstring cross-references at :17 and :291. The live harness already keeps the record this module would hold, by the board's own notes: run_row in burst/supervisor.py:1185 pushes the row's branch and posts `SEEN: pytest on the branch: ...` at :1405-1408 and `READY <branch> <sha>` at :1409 on the row itself, and land_gate.decide in superleader/land_gate.py:110 turns those notes into the land/hold verdict. A second JSON copy of the same fact is a second source for one goal (C13), and no measured gap closes with it: the gaps this brief names (47 % of seat-hours left a commit, 41 % went to doors that ended with no change, a good turn's first write at a median 1560 s) all live inside run_row, which no row may name while RUNNER-HOUR-CUT is open. This retires the module and its two test files, removes the inert references from landing_runner.py, and edits the two test files and the howto page that pin it.

## OPEN ROWS
- docs/next_rows on main holds only README.md (read 12-20 here): no filed brief file names landing_queue.py, landing_runner.py, docs/howto/landing.md or any test file listed below.
- Feed e32cf926 ("1 planned briefs filed as board rows, 1 dropped", 12-20 05:46Z) consumed two briefs - this line's C-landing-queue-retire.md (round 116, d3280152) and the A line's A-fleet-data-cluster-retire.md - and its message does not say which was filed. No branch anywhere retires landing_queue since that feed: the module is still on main and no worktree branch touches it, so no row is being worked on it. DECIDED: re-plan the module, which is on main and dead by every caller test named above; S02 forbids only an unchanged re-file, and this brief differs from round 116's in current origin/main line numbers (run_row moved to :1185 and the SEEN/READY notes to :1405-1409 under STATUS-PREFLIGHT) and a fresh whole-suite measurement.
- RUNNER-HOUR-CUT and STATUS-PREFLIGHT are open on burst/supervisor.py; this row edits nothing under burst/ or study/, so neither is touched and no WIRE row competes for the same live file.
- SL-PLAN rounds 74-82 (brief r6) are open on every letter; they plan other lines' modules and name no file here.
- superleader/config.py:171,249,288,309,372 carries a `landing_queue_path` settings field that outlives the module. config.py belongs to line I and is not this row's file, and the field is a string setting, never an import of the module.
- tests/test_validate_next_rows.py holds a frozen sample brief whose FILES name this module. That test is never edited for a retire, and it stays green on its own: its manifest check excuses a path listed in tests/retired_modules.txt, which is why this row adds that line instead.

## DONE WHEN
- `ls superleader/landing_queue.py tests/test_landing_queue.py tests/test_landing_queue_edge.py` reports no such file for all three: the module and its two test files (5 and 22 tests) are deleted.
- `git grep -n -w landing_queue -- burst study .github superleader evals examples` prints one line only, `superleader/config.py:249`, whose `"landing_queue"` is a config-key alias string and not an import: the guarded import block at superleader/landing_runner.py:34-39, the "landing_queue" entry in its __all__ at :758 and the two docstring mentions at :17 and :291 (reworded to "a branch record" / "a queue record", the shape they describe) are gone.
- `python3 -m pytest -q tests/test_landing_runner.py` prints 7 passed and no skip: the `pytest.importorskip("superleader.landing_queue")` guard at tests/test_landing_runner.py:14 is removed, so its seven tests run instead of silently skipping once the module is gone (a skip mark would weaken the check, not fix it).
- `python3 -m pytest -q tests/test_docs_landing.py tests/test_config_landing.py tests/test_run_evals.py tests/test_validate_next_rows.py` passes: docs/howto/landing.md loses its "## 1. Queue the row" section and its landing_queue bullet while still naming landing_runner, ready_note and land_gate, and its word count stays inside the 400-1200 range test_word_count_in_range pins; tests/test_docs_landing.py drops "landing_queue" from LANDING_MODULES and its enqueue assertion; tests/retired_modules.txt carries the one new line `superleader/landing_queue.py`, so test_retired_modules_are_really_gone passes.
- `python -c "from superleader import landing_runner; print(landing_runner.run_tests.__name__)"` exits 0: the live consumer evals/run_evals.py:50,351 still imports and calls the runner, which this row keeps.
- The retire row's own commit message carries `TEST-CHANGE-OK: retires landing_queue` for the two edited test files (the lander's K9 check reads a removed assert as a weakened check otherwise).
- `python -m pytest -q tests/` passes whole.

## FILES
- superleader/landing_queue.py (deleted)
- superleader/landing_runner.py (edited: the inert import block, the __all__ name, its two docstring mentions)
- tests/test_landing_queue.py (deleted)
- tests/test_landing_queue_edge.py (deleted)
- tests/test_landing_runner.py (edited: the importorskip guard)
- tests/test_docs_landing.py (edited)
- tests/retired_modules.txt (edited)
- docs/howto/landing.md (edited: its queue section only)

## CHECK
python -m pytest -q tests/