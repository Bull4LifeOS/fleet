# F-rule_ledger-retire.md: retire the rule-to-check ledger nothing runs

## INTENT

Retire superleader/rule_ledger.py, the rule-to-check ledger built from the
q6 research Take first (commit e5bb1d5b: every written rule names an executable
check, a passing and a known-bad fixture, and a with-rule/without-rule ablation
over frozen held-out cases), because nothing needs it: a bare-word census of
main 28be1827 (`git grep -n -w rule_ledger -- burst study .github superleader
examples docs evals`) finds no caller anywhere - no import in burst/, study/
or .github/, no other superleader/ importer (its only historical importer,
superleader/gap_rows.py at its line 27, was itself retired off main), no
cli.py dispatch line (cli dispatches rank, lint, retro, dm, status, meter,
wake, board), no eval case names it as a gate module (evals/cases c01..c17
name review, routing and other modules, never rule_ledger), and no
docs/howto page imports it. The live fault-to-check path already runs without
it: a repeated fault becomes a case in evals/cases and evals/run_evals.py
replays it in-suite through tests/test_run_evals_cases.py, while the retro
command of superleader/cli.py ranks repeated faults into checks. 373 lines of
ledger nothing runs gains nothing.

## OPEN ROWS

- F-rule_ledger-retire (round 75, fed at a523944c among its 5-filed-1-dropped
  batch, per the round-92 planner's board read) may still be open on the board
  and names these same files; if it is, the feeder's disjointness rule drops
  this brief and the refile follows the kit's standing pattern. No other known
  row names superleader/rule_ledger.py or tests/test_sl_kit_k5_rule_ledger.py:
  docs/next_rows on main holds no brief file for it, and
  tests/test_validate_next_rows.py never names the module.

## DONE WHEN

- superleader/rule_ledger.py and its only test file
  tests/test_sl_kit_k5_rule_ledger.py are deleted, and
  `git grep -n -w rule_ledger -- superleader burst study .github examples evals`
  prints nothing: gap_rows.py, the module's only historical importer, is
  already off main, so no other file imports it before or after.
- tests/retired_modules.txt gains the one line superleader/rule_ledger.py
  (union-merged), so tests/test_validate_next_rows.py's
  test_retired_modules_are_really_gone passes.
- `python -m pytest -q tests/` passes whole: no superleader/ file and no other
  test imports rule_ledger, so no test beyond the deleted pair changes.

## FILES

- superleader/rule_ledger.py (deleted)
- tests/test_sl_kit_k5_rule_ledger.py (deleted)
- tests/retired_modules.txt (one line added)

## CHECK

`python -m pytest -q tests/`
