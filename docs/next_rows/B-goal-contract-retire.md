# B-goal-contract-retire.md: retire the goal-contract checker nothing calls

## INTENT
superleader/goal_contract.py binds every DONE WHEN atom to an executable predicate and freezes a two-sided goal contract with known-good and known-bad controls, admitting and verifying hand-offs. Nothing needs it live: it has no importer in superleader/, burst/, study/ or .github/, and the live harness performs no goal-contract admission. Its only mention inside superleader/ is a string key in handoff.py ("goal_contract": "contract", handoff.py:161), which treats the contract as opaque JSON and does not import the module, so deleting it leaves handoff working. The measured gaps (47 % of seat-hours left a commit, 41 % went to doors that ended with no change, a good turn's first write at a median 1560 s) are not a missing goal-contract checker.

## OPEN ROWS
none among filed rows for the files this row names.

## DONE WHEN
- superleader/goal_contract.py and tests/test_sl_kit_k8_goal_contract.py are deleted.
- No import of goal_contract remains under superleader/: `git grep -n "goal_contract" -- superleader` prints only the opaque string key at handoff.py:161.
- `python -m pytest -q tests/` passes whole.

## FILES
- superleader/goal_contract.py (deleted)
- tests/test_sl_kit_k8_goal_contract.py (deleted)

## CHECK
python -m pytest -q tests/