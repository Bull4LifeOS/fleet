# C-landing-apply-cluster-retire.md: retire the dead landing-pipeline cluster - queue, branch, merge, process, decide, apply, events

## INTENT
Retire the seven-module dead landing cluster: superleader/landing_queue.py (the JSON queue of waiting rows), landing_branch.py (creates the row branch and worktree), landing_merge.py (merges the newest main into the branch), landing_process.py (processes the whole queue in one pass), landing_decide.py (combines the test result and the gate into land/send_back/hold), landing_apply.py (merges a decided-land branch into main and records the landed sha) and landing_events.py (records each landing outcome in the event log). Nothing in the live harness runs any of them: no burst/, study/ or .github/ line imports or calls any of the seven, superleader/cli.py has no dispatch for them, and their only importers are each other. The live harness lands rows without them - burst/supervisor.py runs each seat's doors, turn, check pass and push, and the engine's lander merges and lands READY branches - so none of the measured gaps (47 % of seat-hours left a commit, 41 % went to doors that ended with no change, first write at a median 1560 s) is a missing landing module, and the check pass that 12 % of seat time goes to is not a gap this row may touch. landing_runner.py is NOT retired here: evals/run_evals.py, the scenario runner docs/MASTER_GOAL.md:16 names, calls landing_runner.run_tests as its process primitive, so it has a live caller and stays; docs/howto/landing.md goes with the pipeline, while docs/howto/landing-events.md keeps its stale landing_events mention for a later doc row.

## OPEN ROWS
- No open row names the seven modules: docs/next_rows on main holds only README.md, and the SL-PLAN rounds already filed do not name them.
- C-landing-recover-retire, C-landing-verify-retire and C-landing-bisect-retire already landed and removed landing_recover.py, landing_verify.py and landing_bisect.py: disjoint from these seven.
- landing_runner.py stays (the evals/run_evals.py consumer); no row retires or wires it, and this row edits none of its source files - only the stale queue guard in its test.
- tests/test_docs_landing_events.py is shared with any docs row; this row only adds landing_events to RETIRED_BUT_STILL_NAMED, the same one-line edit C-landing-recover-retire made, and never touches docs/howto/landing-events.md itself.

## DONE WHEN
- The seven module files are deleted: `ls superleader/landing_*.py` prints only superleader/landing_runner.py. The only references to the seven left in superleader/ are inert - landing_runner.py's guarded optional landing_queue import (a try/except that binds landing_queue to None when the module is absent, and no function body reads it), landing_runner.py's docstring and comment mentions, and config.py:249's unrelated landing_queue_path config-key string, which is a config field name and not an import - so the full-suite pass below is the proof that no import of a deleted module dangles.
- The nineteen test files are deleted and the two carriers edited: tests/test_landing_runner.py drops its `pytest.importorskip("superleader.landing_queue")` line (test_run_queue_record passes a plain dict, so the guard is stale) and tests/test_docs_landing_events.py adds "landing_events" to RETIRED_BUT_STILL_NAMED. `python3 -m pytest -q tests/test_landing_runner.py tests/test_docs_landing_events.py` passes.
- tests/retired_modules.txt carries one new line per retired module (seven lines).
- landing_runner still runs: `python3 -c "from superleader import landing_runner; print(landing_runner.run_tests.__name__)"` exits 0.
- The commit message carries `TEST-CHANGE-OK: retires landing_events` for the test_docs_landing_events.py edit.
- `python -m pytest -q tests/` passes whole.

## FILES
- superleader/landing_apply.py (deleted)
- superleader/landing_branch.py (deleted)
- superleader/landing_decide.py (deleted)
- superleader/landing_events.py (deleted)
- superleader/landing_merge.py (deleted)
- superleader/landing_process.py (deleted)
- superleader/landing_queue.py (deleted)
- docs/howto/landing.md (deleted)
- tests/test_landing_apply.py (deleted)
- tests/test_landing_apply_edge.py (deleted)
- tests/test_landing_branch.py (deleted)
- tests/test_landing_branch_edge.py (deleted)
- tests/test_landing_decide.py (deleted)
- tests/test_landing_decide_edge.py (deleted)
- tests/test_landing_events.py (deleted)
- tests/test_landing_merge.py (deleted)
- tests/test_landing_merge_edge.py (deleted)
- tests/test_landing_process.py (deleted)
- tests/test_landing_process_edge.py (deleted)
- tests/test_landing_queue.py (deleted)
- tests/test_landing_queue_edge.py (deleted)
- tests/test_sl_kit_k17_rerun_alone.py (deleted)
- tests/audit/test_landing_apply_audit.py (deleted)
- tests/audit/test_landing_branch_audit.py (deleted)
- tests/audit/test_landing_merge_audit.py (deleted)
- tests/audit/test_landing_process_audit.py (deleted)
- tests/test_docs_landing.py (deleted)
- tests/test_landing_runner.py (edited)
- tests/test_docs_landing_events.py (edited)
- tests/retired_modules.txt (edited)

## CHECK
python -m pytest -q tests/