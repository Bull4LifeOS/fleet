# D-model-filter-retire.md: retire the dead model filter nothing runs

## INTENT
Retire superleader/model_filter.py (drops candidates that fail a task's constraints). Nothing in the live harness calls it: burst/supervisor.py and study/worker.py never import it, and its only importer is examples/howto_models.py, which is itself untested and already broken on main because it imports leaderboard, model_match, model_score and models_dev, all already retired. The live harness picks models from model_chain.json and never filters candidates by constraint, so the module serves no live job; the measured gaps (47% of seat time left a commit, 41% went to no-change doors, a good turn's first write after a median 1560 s) are not a missing model filter. superleader/model_pick.py is untouched: it is pinned by evals/cases/c11-invented-rule.json (rule_gate), whose exam case must not be removed.

## OPEN ROWS
none (no open row names these files; the landed E-model_score-cluster-retire and D-leaderboard-cluster-retire rows already removed this module's importers).

## DONE WHEN
- superleader/model_filter.py is deleted; `git grep -n model_filter -- superleader` prints nothing.
- Deleted tests: tests/test_model_filter.py, tests/test_model_filter_edge.py.
- tests/retired_modules.txt gains one line (superleader/model_filter.py), union-merged.
- `python3 -m pytest -q tests/` passes whole.

## FILES
- superleader/model_filter.py (deleted)
- tests/test_model_filter.py (deleted)
- tests/test_model_filter_edge.py (deleted)
- tests/retired_modules.txt (edited)

## CHECK
python3 -m pytest -q tests/