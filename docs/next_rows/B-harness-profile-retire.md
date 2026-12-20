# B-harness-profile-retire.md: retire the harness-profile gate nothing calls

## INTENT
superleader/harness_profile.py stamps every recorded model score with a five-field harness profile and refuses to rank or compare scores whose profile keys differ. Nothing needs it live: its only importer is superleader/model_pick.py, where a guarded import inside _harness_filter (model_pick.py:448 and :451 on current main) resolves the module and drops candidates stamped with another profile key; the guard's except path returns candidates unchanged when the module is absent, so the module is already optional at every call. The second importer the round-72 and round-83 briefs named, superleader/model_pipeline.py, is gone from main (deleted by the landed D-leaderboard-cluster-retire, 6047c49f), and the live harness never parses a harness profile and never calls model_pick at all: burst/supervisor.py takes each seat's chain pre-ranked from burst/model_chain.json (load_chain at burst/supervisor.py:532), and no file in burst/, study/ or .github/ imports either module. None of the measured gaps (47 % of seat-hours left a commit, 41 % went to doors that ended with no change, a good turn's first write at a median 1560 s) is a missing profile gate. Re-file: this brief was dropped three times (feeds 7e520861, ad7e45ca, 2253eecd; the first was a parse fault — the engine re-planned it with 0f506445, "the brief's own CHECK command was read as a FILES path"), and the later drops coincided with the round-70 E-model-score row being open on superleader/model_pick.py; that row was voided and re-filed as E-model-score-cluster-retire, which landed (41547d72) and closed, so no open row names this row's files now.

## OPEN ROWS
- E-model-score-cluster-retire (fed 587f33f8, landed 41547d72 on main): it edited superleader/model_pick.py to drop the model_score and models_dev imports; it is closed, and the harness import this row removes (:448, :451) is untouched by it.
- The round-83 B-harness-profile-retire brief (dropped by 2253eecd) and the round-72 one (dropped by 7e520861 and ad7e45ca, re-planned by 0f506445) never became rows. No unlanded branch carries harness_profile work except an abandoned two-line docstring tweak on origin/burst/t_261218091916278811 that never became a row's planned work.
- No other filed row names superleader/harness_profile.py or superleader/model_pick.py (checked across every docs/next_rows version on every ref). tests/retired_modules.txt is shared by all retire rows and union-merged (.gitattributes); tests/test_validate_next_rows.py is never edited.

## DONE WHEN
- superleader/harness_profile.py and tests/test_sl_kit_k13_harness_profile.py are deleted.
- superleader/model_pick.py loses the harness path: _harness_filter (model_pick.py:441-456 on current main) and the two pick() lines that use it — `harness = kwargs.pop("harness", None)` at :460 and the `if harness is not None: candidates = _harness_filter(candidates, harness)` block at :463-464. pick() keeps every other behaviour, and a harness= kwarg is left in kwargs as an unused key (pick never reads it after _extract), so every alias (pick_for_task_kind, ModelPick, the alias table) is unchanged.
- No test file is changed: tests/test_model_pick.py and tests/test_model_pick_edge.py contain no harness reference on current main, and the only caller passing harness= to pick is tests/test_sl_kit_k13_harness_profile.py, which this row deletes; `python3 -m pytest -q tests/test_model_pick.py tests/test_model_pick_edge.py` passes.
- `git grep -n harness_profile -- superleader` prints nothing after the edit. The remaining main mentions are prose in docs/research/verify/sl-q12.verify.md, a research record no test reads (the only test referencing sl-q12 is the deleted K13 test); both it and docs/research/sl-q12.md stay.
- tests/retired_modules.txt gains the line superleader/harness_profile.py, union-merged.
- `python3 -m pytest -q tests/` passes whole.

## FILES
- superleader/harness_profile.py (deleted)
- superleader/model_pick.py (edited)
- tests/test_sl_kit_k13_harness_profile.py (deleted)
- tests/retired_modules.txt (edited)

## CHECK
python3 -m pytest -q tests/