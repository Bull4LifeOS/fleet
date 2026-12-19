# C-landing-recover-retire.md: retire the dead stuck-merge abort leaf nothing calls

## INTENT
Retire superleader/landing_recover.py: it aborts a stuck merge in a row worktree (detecting an in-progress MERGE_HEAD, reporting the conflicting files, running git merge --abort, verifying the worktree is clean again at its pre-merge head, and recording the outcome on the landing-queue record so the row can be retried fresh). Nothing needs it. No caller exists anywhere in burst/, study/, .github/ or superleader/cli.py's dispatch (git grep on this worktree); no kit module imports it (it is a leaf in the landing cluster), and its only references are its own three test files, one historical FILES entry in tests/test_validate_next_rows.py (SL-16) and one prose mention in tests/test_queue_manifest_maintenance.py. The live harness never aborts and retries a stuck merge on its own path: burst/supervisor.py's run_row works one row per turn (check pass at burst/supervisor.py:1324-1333, push at :1354, READY note at :1360) and the merge-to-main happens outside this repo via the engine's burst_lander (named in .github/workflows/superleader_tests.yml:3-6), so the module's recovery insurance is unreachable from any live path.

## OPEN ROWS
The round-79 brief C-landing-verify-retire.md (filed through feed 4d47ac7c) names the same fixture - tests/test_validate_next_rows.py - and whether that row is still open or has landed is not readable from this worktree (no board source on disk); if the feeder holds the fixture for an open row, this brief is dropped gracefully and the manifest edit goes with whichever row holds it. landing_apply, landing_decide, landing_merge and landing_process are dead leaves or importers that retire-leaves-first blocks this round (landing_apply, landing_decide and landing_merge are imported by landing_process; landing_process is imported by landing_events). landing_branch and landing_events are dead leaves but pinned by tests/test_docs_landing.py and tests/test_docs_landing_events.py via docs/howto/landing.md and docs/howto/landing-events.md, so retiring them needs a docs edit this brief cannot include. landing_queue is imported by apply/branch/decide/process/recover/runner/verify and waits for them. landing_runner is live: evals/run_evals.py's run_check calls landing_runner.run_tests as the exam's test runner, so it is not dead. landing_verify has the open round-79 row above. RUNNER-HOUR-CUT (open, a lead seat on burst/supervisor.py) names neither run_row nor run_agent here - this row deletes a leaf module and its tests only.

## DONE WHEN
- superleader/landing_recover.py, tests/test_landing_recover.py, tests/test_landing_recover_edge.py and tests/audit/test_landing_recover_audit.py are deleted, and `git grep -n landing_recover -- superleader burst study .github` prints nothing.
- In tests/test_validate_next_rows.py the dead manifest line "- superleader/landing_recover.py" is removed from MANIFEST_TEXT and the entry-count assertion in test_embedded_manifest_files_are_fleet_disjoint_and_real is updated from 99 to 98; the "- tests/test_landing_recover_edge2.py (new)" entry stays, because that file does not exist so its not-exists assertion still passes.
- `python -m pytest -q` passes whole: the manifest test sees 98 real, disjoint entries, the three deleted test files are gone, and no other test imports landing_recover (its only importers were its own three test files; tests/test_queue_manifest_maintenance.py mentions it only in historical prose).

## FILES
- superleader/landing_recover.py (deleted)
- tests/test_landing_recover.py (deleted)
- tests/test_landing_recover_edge.py (deleted)
- tests/audit/test_landing_recover_audit.py (deleted)
- tests/test_validate_next_rows.py (dead manifest entry removed; entry count 99 -> 98)

## CHECK
`python -m pytest -q`