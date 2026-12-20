# B-land-gate-retire.md: retire the READY/SEEN/FIX land gate nothing in the harness calls

## INTENT
superleader/land_gate.py turns a row's note list into a land-or-hold verdict: the newest READY decides, a SEEN must sit between the previous READY and it, no FIX may come after that READY, and the READY sha must prefix-match the branch head. Nothing in the live harness runs it: burst/supervisor.py works one row per turn and never imports land_gate (its only superleader imports are files_disjoint at :813 and queue at :1475), study/worker.py imports no superleader module, and no workflow runs it. Its only importer inside superleader/ is status.py, which uses just land_gate._note_text (status.py:137), and status.py itself has no caller in burst/, study/ or .github/ (its importers are the kit CLI, fleet_data and zombie, none live). No code outside the tests calls decide() (the only non-test reference to land_gate anywhere is status.py's _note_text use), so nothing in the live harness runs the gate; the measured gaps (47 % of seat-hours left a commit, 41 % went to doors that ended with no change, a good turn's first write at a median 1560 s) are not a missing land gate. Retiring it inlines _note_text into status.py, trims the landing howto page, and deletes the module with its tests and the study-carrier re-runs of decide().

## OPEN ROWS
docs/howto/landing.md and tests/test_docs_landing.py may also be named by a letter-C landing retire row; this row removes only the land_gate section and its LANDING_MODULES entry, written without fixed line numbers, so the two stay disjoint if both are filed. status.py is scheduled for deletion by a letter-G status retire row if one is filed and lands, so if that lands first this row's status.py edit is a no-op and either order stays green. No other open row is known to this seat to name these files (docs/next_rows on main is empty; the board is not readable from here).

## DONE WHEN
- superleader/land_gate.py is deleted.
- tests/test_land_gate.py, tests/test_land_gate_edge.py, tests/test_git5_land_gate_repost_stale_seen_1215.py and tests/audit/test_land_gate_audit.py are deleted.
- superleader/status.py no longer imports land_gate and inlines land_gate._note_text (the small note-to-text helper) so status._note_text keeps its present behaviour; `python3 -m pytest -q tests/test_status.py tests/test_status_edge.py` passes with no test file changed.
- Every test assert this row removes is covered by the commit-message line 'TEST-CHANGE-OK: retires land_gate' (the lander's K9 check reads a removed assert as a weakened check otherwise). The tests that re-run the retired gate are edited to drop it: tests/test_review_1_7.py loses its land_gate import and its land_gate section; tests/test_own_help_blocked_path_1210.py, tests/test_seen_pairing_rate_1210.py and tests/test_seen_duration_tail_1210.py lose their `from superleader.land_gate import ...` lines and only the test functions that call decide/_had_seen/_is_seen, with no other assertion in those files changed.
- docs/howto/landing.md no longer names superleader/land_gate.py and tests/test_docs_landing.py drops "land_gate" from LANDING_MODULES and the `"land_gate" in text` assertion; `python3 -m pytest -q tests/test_docs_landing.py` passes.
- `git grep -n -w land_gate -- superleader` prints nothing after the edits.
- The only examples/ hit for land_gate is the words "land_gate.py" inside the GOOD_BRIEF demo string at examples/walkthrough.py:41, not an import (walkthrough.py imports board, brief_lint, loop, queue only) and no test asserts that file exists, so no example is edited or deleted; no evals/cases case names land_gate.
- tests/retired_modules.txt gains the line superleader/land_gate.py, union-merged.
- `python3 -m pytest -q tests/` passes whole.

## FILES
- superleader/land_gate.py (deleted)
- tests/test_land_gate.py (deleted)
- tests/test_land_gate_edge.py (deleted)
- tests/test_git5_land_gate_repost_stale_seen_1215.py (deleted)
- tests/audit/test_land_gate_audit.py (deleted)
- superleader/status.py (edited)
- tests/test_review_1_7.py (edited)
- tests/test_own_help_blocked_path_1210.py (edited)
- tests/test_seen_pairing_rate_1210.py (edited)
- tests/test_seen_duration_tail_1210.py (edited)
- docs/howto/landing.md (edited)
- tests/test_docs_landing.py (edited)
- tests/retired_modules.txt (edited)

## CHECK
python3 -m pytest -q tests/