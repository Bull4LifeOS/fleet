# C-landing-apply-cluster-retire.md: retire the 7 dead landing cluster modules - landing_apply, landing_branch, landing_decide, landing_events, landing_merge, landing_process and landing_recover

## INTENT
Retire the seven surviving dead landing cluster modules: superleader/landing_apply.py (merges a decided-land branch into main), superleader/landing_branch.py (creates row branch and worktree), superleader/landing_decide.py (combines test result and gate into land/send_back/hold), superleader/landing_events.py (records landing outcomes into the shared event log), superleader/landing_merge.py (merges newest main into row branch), superleader/landing_process.py (sequential row landing pass over queue) and superleader/landing_recover.py (aborts stuck merge). Nothing in the live harness runs any of them - no burst/, study/ or .github/ line touches any of the seven, and superleader/landing_runner.py's optional import of landing_queue and re-exports stay because landing_queue and landing_runner are live. The live harness handles landing via burst/supervisor.py directly (agent_loop runs rows and reports verdicts), so none of the measured gaps (47% of seat-hours left a commit, 41% went to doors that ended with no change, first write at median 1560 s) is a missing landing script. The surviving live modules in the line - landing_queue.py and landing_runner.py - stay. Docs and tests referencing the retired modules are trimmed or updated.

## OPEN ROWS
- D-loop-meter-retire (round 83, feed e996057f) owns docs/howto/landing-events.md and tests/test_docs_landing_events.py: this row names neither of those files, leaving landing-events doc handling entirely to D-loop-meter-retire.
- E-notice-cluster-retire (round 86, feed d89a36d1) owns notice modules and notice docs: disjoint.
- Local board is empty and remote gh unauthenticated; other open rows (D-ledger-retire, D-memory-pages-retire, D-leaderboard-cluster-retire, H-worktree-retire, F-scale-sim-retire, B-handoff-gate-retire, B-handoff-retire, B-land-gate-retire) name entirely disjoint sets of files.

## DONE WHEN
- The seven modules are deleted, and no superleader/ file imports any of them except landing_runner.py's guarded import/re-export of landing_queue: `git grep -nE "from superleader import .*(landing_apply|landing_branch|landing_decide|landing_events|landing_merge|landing_process|landing_recover)\\b" -- superleader` prints nothing.
- These 18 test files are deleted: tests/test_landing_apply.py, tests/test_landing_apply_edge.py, tests/test_landing_branch.py, tests/test_landing_branch_edge.py, tests/test_landing_decide.py, tests/test_landing_decide_edge.py, tests/test_landing_events.py, tests/test_landing_merge.py, tests/test_landing_merge_edge.py, tests/test_landing_process.py, tests/test_landing_process_edge.py, tests/test_landing_recover.py, tests/test_landing_recover_edge.py, tests/audit/test_landing_apply_audit.py, tests/audit/test_landing_branch_audit.py, tests/audit/test_landing_merge_audit.py, tests/audit/test_landing_process_audit.py, and tests/audit/test_landing_recover_audit.py.
- docs/howto/landing.md and tests/test_docs_landing.py are trimmed to cover only the live landing modules (landing_queue, landing_runner, land_gate, ready_note).
- tests/test_sl_kit_k17_rerun_alone.py is edited to strip the landing_process import and the 5 integration tests while keeping the 8 landing_runner tests intact.
- `python -m pytest -q tests/` passes successfully.

## FILES
- superleader/landing_apply.py (deleted)
- superleader/landing_branch.py (deleted)
- superleader/landing_decide.py (deleted)
- superleader/landing_events.py (deleted)
- superleader/landing_merge.py (deleted)
- superleader/landing_process.py (deleted)
- superleader/landing_recover.py (deleted)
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
- tests/test_landing_recover.py (deleted)
- tests/test_landing_recover_edge.py (deleted)
- tests/audit/test_landing_apply_audit.py (deleted)
- tests/audit/test_landing_branch_audit.py (deleted)
- tests/audit/test_landing_merge_audit.py (deleted)
- tests/audit/test_landing_process_audit.py (deleted)
- tests/audit/test_landing_recover_audit.py (deleted)
- docs/howto/landing.md (edited)
- tests/test_docs_landing.py (edited)
- tests/test_sl_kit_k17_rerun_alone.py (edited)

## CHECK
python -m pytest -q tests/
