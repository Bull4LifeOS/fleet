# F-rule_ledger-retire.md: retire the rule-to-check ledger with its only caller, the gap miner nothing runs

## INTENT
Retire superleader/rule_ledger.py - the q6 research product (commit e5bb1d5b) that maps every
written rule to an executable check with a passing and a known-bad fixture and guards the
rule's removal with a with-rule / without-rule ablation - together with superleader/gap_rows.py,
its only importer (gap_rows.py:27; the q21 row miner, built in cfab35d9), because the pair is a
chain nothing runs: no import in burst/, study/ or .github/, no other superleader/ module imports
either of them, no cli.py dispatch line names either, and the import_module string-lookup check
finds nothing. The live path that turns a fault into a check already runs without them: a new
failure becomes a case in evals/cases before it becomes a rule and evals/run_evals.py replays it
(the exam, docs/MASTER_GOAL.md area I), while rows reach the board through the engine's feeder
reading planner briefs, so the miner has no live producer and the ledger no live consumer. None
of the measured gaps (47 % of seat time left a commit, 41 % went to doors with no change, 1560 s
median to a good turn's first write) names rule-to-check conversion or gap mining, and a WIRE row
cannot own the pair this round: the wake path that would feed the miner is itself an unwired kit
module (wake.py), and while RUNNER-HOUR-CUT is open no WIRE row names burst/supervisor.py's
run_row or run_agent, where a seat-loop miner would have to sit.

## OPEN ROWS
none names rule_ledger.py or gap_rows.py. The research rows that produced the pair are landed,
not open (q6: rule_ledger built in e5bb1d5b; q21: gap_rows built in cfab35d9); the round-70 brief
F-routing-retire (fed in 32535e18) mentions gap_rows and rule_ledger in its OPEN ROWS prose only
and its FILES stay on routing.py; the in-flight round-76 brief G-shards-retire deletes shards.py
and scale_sim.py, files this row does not touch; the in-flight round-79 brief D-ledger-retire
edits ledger.py, tests/test_paths.py and tests/test_review_8_14.py, files this row does not
touch; and tests/test_validate_next_rows.py never names either module.

## DONE WHEN
- superleader/rule_ledger.py and superleader/gap_rows.py are deleted and `git grep -n -E "rule_ledger|gap_rows" -- superleader burst study .github` prints nothing: gap_rows.py's imports of files_disjoint and rule_ledger go with it, files_disjoint stays untouched (still used by burst/supervisor.py:739), and no other file imports either module before or after.
- tests/test_sl_kit_k5_rule_ledger.py and tests/test_gap_rows.py are deleted with them, and `git grep -l -E "rule_ledger|gap_rows" -- tests` prints nothing; the prose mentions in docs/research/sl-q6.md and sl-q21.md are text, not imports, and stay as they are.
- `python3 -m pytest -q` passes whole: the two deletions leave no dangling import in superleader/ or tests/.

## FILES
- superleader/rule_ledger.py (deleted)
- superleader/gap_rows.py (deleted; its only importer, retired together with it)
- tests/test_sl_kit_k5_rule_ledger.py (deleted)
- tests/test_gap_rows.py (deleted)

## CHECK
python -m pytest -q
