# F-pass_ledger-retire.md: retire the pass-only feature ledger and keep gate nothing runs

## INTENT
Retire superleader/pass_ledger.py: a pass-only feature ledger whose :func:`mark` moves one
``passes`` field, a keep-or-revert :func:`decide` over meters, and the held-out
:func:`keep_gate` that keeps a changed harness only when its pass share beats its parents on
held-out rows. Nothing needs it. A census of main finds no caller anywhere: no import in
burst/, study/ or .github/, no superleader/ module imports it, no cli.py dispatch line names
it, and the import_module string-lookup check finds nothing; its keep_gate landed 12-18 as
the q16 research product (commit 4225f953) and still waits for a consumer that does not exist
in this repository. The live harness has no code point that decides keep-or-revert on a meter:
burst/supervisor.py works one row per turn (check pass, push, READY note; supervisor header
lines 4-7) and the merge-to-main happens outside this repo via the engine's burst_lander
(named in .github/workflows/superleader_tests.yml:3-6), so a keep gate is unreachable from any
live path. None of the measured gaps (47 % of seat time left a commit, 41 % went to doors with
no change, 1560 s median to a good turn's first write) names a keep-or-revert decision, and the
check pass that ends each row must never be shortened or skipped, so no WIRE row may add a
keep-or-revert verdict beside it either.

## OPEN ROWS
C-landing-verify-retire (filed, feed 4d47ac7c) also edits tests/test_validate_next_rows.py:
it removes its own dead manifest FILES entry and moves the entry-count assertion one lower.
This row removes a different manifest line (the SL-36 row's "- superleader/pass_ledger.py")
and moves the same assertion one lower; whichever row lands second sets the assertion to the
number of entries the manifest then lists, exactly as the landed C-landing-bisect-retire did
(ce4d0d01, 100 -> 99); if the feeder holds tests/test_validate_next_rows.py for that open row,
this brief is dropped gracefully and the manifest edit goes with the holder. No open row names
superleader/pass_ledger.py or its test files: the round-70 F briefs own pace, precompact, queue,
review and routing only, and the in-flight round-79 brief D-ledger-retire edits ledger.py,
tests/test_paths.py and tests/test_review_8_14.py, none of which this row touches.

## DONE WHEN
- superleader/pass_ledger.py is deleted and `git grep -n -E "superleader\.pass_ledger|from \. import .*pass_ledger|import pass_ledger" -- superleader burst study .github` prints nothing.
- Its ten test files are deleted with it (the list in FILES), and `git grep -l pass_ledger -- tests` then lists only tests/test_validate_next_rows.py, whose embedded manifest keeps the SL-36 row's prose but no longer carries its "- superleader/pass_ledger.py" FILES line.
- In tests/test_validate_next_rows.py the entry-count assertion in test_embedded_manifest_files_are_fleet_disjoint_and_real equals the number of entries the embedded manifest then lists (one fewer than before this row); the "- tests/test_pass_ledger_edge.py (new)" entry stays, because that file does not exist so its not-exists assertion still passes.
- `python3 -m pytest -q` passes whole: no module or test imports pass_ledger any more, and the manifest test sees its entries real and disjoint.

## FILES
- superleader/pass_ledger.py (deleted)
- tests/test_pass_ledger.py (deleted)
- tests/test_sl_kit_k15_keep_gate.py (deleted)
- tests/test_git1_pass_ledger_huge_int_cycle506.py (deleted)
- tests/test_git13_pass_ledger_huge_int_cycle496.py (deleted)
- tests/test_git18_pass_ledger_huge_int_cycle496.py (deleted)
- tests/test_git35_pass_ledger_huge_int_cycle495.py (deleted)
- tests/test_git38_pass_ledger_huge_int_cycle495.py (deleted)
- tests/test_git42_pass_ledger_readings_huge_int_cycle495.py (deleted)
- tests/test_git43_pass_ledger_summary_totals_cycle516.py (deleted)
- tests/test_git48_pass_ledger_huge_int_cycle495.py (deleted)
- tests/test_validate_next_rows.py (dead manifest FILES entry removed; entry count one lower)

## CHECK
python -m pytest -q
