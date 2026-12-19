# B-harness-profile-retire.md: retire the harness-profile stamp and gate nothing calls

## INTENT
superleader/harness_profile.py stamps every recorded model score with a five-field harness profile and refuses to rank or compare scores whose profile keys differ. Nothing needs it live: model_pipeline has no importer at all, and its only two importers, superleader/model_pick.py and superleader/model_pipeline.py, are themselves called by nothing in burst/, study/ or .github/. The live harness picks each seat's models from burst/model_chain.json before a turn starts (burst/supervisor.py:417, :473, :1530, :1755) and never parses a harness profile, so no measured gap (47 % of seat-hours left a commit, 41 % went to doors that ended with no change, a good turn's first write at a median 1560 s) is a missing profile gate. Both importers already run with the module absent (model_pick's import is guarded, model_pipeline guards every use on a non-None module), so deleting it changes no live behaviour.

## OPEN ROWS
- B-harness-profile-retire (round 72) was fed and dropped twice (feeds 7e520861 and ad7e45ca); this row re-files the same disposition. If it is re-filed after this row lands, its model_pick and model_pipeline edits are moot because the imports are already gone.

## DONE WHEN
- superleader/harness_profile.py and tests/test_sl_kit_k13_harness_profile.py are deleted.
- superleader/model_pick.py keeps its present behaviour with the module absent: its guarded import resolves to None and `python -m pytest -q tests/test_model_pick.py tests/test_model_pick_edge.py` passes with no test file changed.
- superleader/model_pipeline.py keeps its present absent-module behaviour and `python -m pytest -q tests/test_model_pipeline.py tests/test_model_pipeline_constraints.py tests/test_model_pipeline_edge.py` passes with no test file changed.
- No import or mention of harness_profile remains under superleader/: `git grep -n harness_profile -- superleader` prints nothing after the import helper and its uses are removed from model_pick.py and model_pipeline.py.
- `python -m pytest -q tests/` passes whole.

## FILES
- superleader/harness_profile.py (deleted)
- tests/test_sl_kit_k13_harness_profile.py (deleted)
- superleader/model_pick.py (edited)
- superleader/model_pipeline.py (edited)

## CHECK
python -m pytest -q tests/