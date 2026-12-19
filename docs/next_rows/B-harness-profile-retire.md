## INTENT

superleader/harness_profile.py stamps every recorded model score with a five-field harness profile (FIELDS, harness_profile.py:26) and refuses to rank or compare scores whose profile keys differ (comparable, rank, filter_for_harness), so a score earned on one harness is never mixed with one earned on another. Retire it because nothing needs it: the live harness scores no models — burst/supervisor.py picks each seat's models from the public data files burst/model_chain.json and burst/free_models.txt before a turn starts, and its only superleader import is files_disjoint.files_of (supervisor.py:720) — and the module's only two importers, superleader/model_pick.py:481 and superleader/model_pipeline.py:37, are themselves called by nothing: no caller in burst/, study/, .github/, tools/, tools_dev/ or superleader/cli.py's dispatch (git grep on main 2f2dc473, 2026-12-19). Both importers already run with the module absent — model_pick's import sits in a try/except that returns its candidates unchanged (model_pick.py:480-489) and model_pipeline guards every use on hp_mod not being None (model_pipeline.py:280,293) — so deleting the stamp-and-gate pair leaves the live harness and both importers behaving exactly as they do today (this row changes nothing under burst/ or study/).

## OPEN ROWS

none among open board rows for the files this row touches. Checked the filed briefs under docs/next_rows/ in git history (rounds 62-71; the Feed commits report 0 dropped): the round-70 retire batch names gap_rows, goal_contract, handoff_gate, key_cooldown and the fleet_* and agent_* lines, round 71 names setup_check and shell_adapter, and no filed brief names harness_profile.py, model_pick.py or model_pipeline.py. Note, not a row: the exam gate case c11 (evals/cases/c11-invented-rule.json) replays into model_pick.rule_gate, which is why this row removes model_pick's harness import only and leaves pick's other behaviour and every existing test untouched.

## DONE WHEN

- superleader/harness_profile.py and tests/test_sl_kit_k13_harness_profile.py are deleted.
- No import or mention of harness_profile remains under superleader/: `git grep -n harness_profile -- superleader` prints nothing after the import helper and its uses are removed from model_pick.py (the `_harness_filter` helper at model_pick.py:474-489 and its only call at :496-497) and model_pipeline.py (the import block at :27-39, the lazy `_hp` helper at :50-62, the hp_mod uses at :280-281, :293-296, :312, :322, :447-448, the comment at :284 and the `"constraint": "harness_profile"` strings at :483 and :513, which belong to the gating feature this row removes).
- superleader/model_pick.py keeps its present behaviour with the module absent: `python -m pytest -q tests/test_model_pick.py tests/test_model_pick_edge.py` passes with no test file changed.
- superleader/model_pipeline.py keeps its present absent-module behaviour and `python -m pytest -q tests/test_model_pipeline.py tests/test_model_pipeline_constraints.py tests/test_model_pipeline_edge.py` passes with no test file changed.
- The full suite stays green: `python -m pytest -q tests/` passes.

## FILES

- superleader/harness_profile.py
- tests/test_sl_kit_k13_harness_profile.py
- superleader/model_pick.py
- superleader/model_pipeline.py

## CHECK

`python -m pytest -q tests/` (the whole suite, per a RETIRE row) and `git grep -n harness_profile -- superleader` printing nothing.
