# C-landing-verify-retire.md: retire the dead post-landing re-test leaf nothing calls

## INTENT
Retire superleader/landing_verify.py: it re-tests main right after a branch lands and
rolls the merge back when the landed tree fails there, so a broken main is never built
on (public verify_landed). Nothing needs it. No caller exists anywhere in burst/, study/,
.github/ or superleader/cli.py's dispatch (git grep on this worktree); it imports no kit
module at module scope (landing_queue and landing_runner are optional, guarded imports)
and no kit module imports it, so it serves only itself. The live harness never
re-tests and rolls back a landed branch on its own path: burst/supervisor.py's run_row
works one row per turn (check pass at burst/supervisor.py:1214-1225, push at :1228,
READY note at :1239) and the merge-to-main happens outside this repo via the engine's
burst_lander (named in .github/workflows/superleader_tests.yml:3-6), so the module's
rollback insurance is unreachable from any live path. Its only remaining references are
its own two test files and one dead FILES entry in the historical queue manifest embedded
in tests/test_validate_next_rows.py.

## OPEN ROWS
none among planned rows for these files. The round-70 brief C-landing-bisect-retire.md
(filed through feed 7afd8a9f) names the same one fixture - tests/test_validate_next_rows.py -
and whether that row is still open or was dropped is not readable from this worktree (no
board source on disk, GitHub issues empty); if the feeder holds the fixture for an open
row, this brief is dropped gracefully and the manifest edit goes with whichever row holds
it. RUNNER-HOUR-CUT (open, a lead seat on burst/supervisor.py) names neither run_row nor
run_agent here - this row deletes a leaf module and its tests only.

## DONE WHEN
- superleader/landing_verify.py, tests/test_landing_verify.py and
  tests/audit/test_landing_verify_audit.py are deleted, and `git grep -n landing_verify --
  superleader burst study .github` prints nothing.
- In tests/test_validate_next_rows.py the dead manifest line
  "- superleader/landing_verify.py" is removed from MANIFEST_TEXT and the entry-count
  assertion in test_embedded_manifest_files_are_fleet_disjoint_and_real is updated from
  100 to 99; the "- tests/test_landing_verify_edge.py (new)" entry stays, because that
  file does not exist so its not-exists assertion still passes.
- `python -m pytest -q` passes whole: the manifest test sees 99 real, disjoint entries,
  the two deleted test files are gone, and no other test imports landing_verify (its
  only importers were its own two test files).

## FILES
- superleader/landing_verify.py (deleted)
- tests/test_landing_verify.py (deleted)
- tests/audit/test_landing_verify_audit.py (deleted)
- tests/test_validate_next_rows.py (dead manifest entry removed; entry count 100 -> 99)

## CHECK
python -m pytest -q