# B-harness-profile-retire.md: retire the harness-profile filter nothing ranks with

## INTENT
superleader/harness_profile.py stamps every recorded model score with a five-field harness profile and refuses to rank or compare scores whose profile keys differ, so a pick compares only scores measured on one harness. Nothing needs it live: its only importer is superleader/model_pick.py, where a guarded import inside _harness_filter (model_pick.py:444-459 on current main) resolves the module and drops candidates stamped with another profile key, and the guard's except path returns candidates unchanged when the module is absent, so the module is already optional at every call. The live harness never parses a harness profile and never calls model_pick at all: burst/supervisor.py takes each seat's chain pre-ranked from burst/model_chain.json and its only superleader imports are files_disjoint at :813 and queue at :1475, study/worker.py imports no superleader module, and no file in burst/, study/ or .github/ imports model_pick or harness_profile. None of the measured gaps (47 % of seat-hours left a commit, 41 % went to doors that ended with no change, a good turn's first write at a median 1560 s) is a missing profile gate. Retiring it deletes the module and its test and removes the harness path from model_pick, leaving pick() and every alias unchanged.

## OPEN ROWS
none among the rows this seat can read: docs/next_rows on main is empty and the board is not readable from here. The last edit to superleader/model_pick.py was E-model-score-cluster-retire (landed 41547d72, closed), which dropped the model_score and models_dev imports; it does not touch the harness path this row removes. tests/retired_modules.txt is shared by all retire rows and union-merged (.gitattributes), and tests/test_validate_next_rows.py is never edited for a retire.

## DONE WHEN
- superleader/harness_profile.py and tests/test_sl_kit_k13_harness_profile.py are deleted.
- superleader/model_pick.py no longer imports or references harness_profile: the _harness_filter function is gone and pick() no longer reads a harness kwarg (the `harness = kwargs.pop("harness", None)` line and the `if harness is not None: candidates = _harness_filter(...)` block are removed, so a harness= kwarg is simply unused); `git grep -n harness_profile -- superleader` prints nothing, and `python3 -m pytest -q tests/test_model_pick.py tests/test_model_pick_edge.py` passes with no test file changed (neither test contains a harness reference).
- pick() and every alias (pick_for_task_kind, ModelPick, the alias table at model_pick.py:539-559) keep their present behaviour for all current callers, the only caller that passed harness= being the deleted K13 test.
- tests/retired_modules.txt gains the line superleader/harness_profile.py, union-merged.
- `python3 -m pytest -q tests/` passes whole.

## FILES
- superleader/harness_profile.py (deleted)
- tests/test_sl_kit_k13_harness_profile.py (deleted)
- superleader/model_pick.py (edited)
- tests/retired_modules.txt (edited)

## CHECK
python3 -m pytest -q tests/