# E-model-score-retire.md: retire the model scoring pair nothing ranks with

## INTENT
Retire superleader/model_score.py (scores models by score per cost, free above paid) and superleader/models_dev.py
(reads a models.dev api.json into flat per-model records) because nothing in the live harness computes a score per cost:
burst/supervisor.py takes each seat's chain pre-ranked from burst/model_chain.json (load_chain at burst/supervisor.py:455,
the seat walking it in run_row at :1013), seat_model_sync --chains generates that chain outside this repo from the
free-model census by public rating, and neither burst/supervisor.py nor study/worker.py references either module. Their
only importers are the guarded try/except blocks in superleader/model_filter.py:19-25 and superleader/model_pick.py:6-12,
which already end in the `_model_score = None` fallback for an absent module - this row swaps those try-blocks for that
same fallback line, so both files keep exactly today's missing-module behaviour while the dead import goes.

## OPEN ROWS
- D-q12-harness-stamp (open): extends superleader/model_pipeline.py and mentions model_pick in its body; this row deletes
  neither model_pipeline.py nor model_pick.py and touches model_pick.py only to swap its guarded import for the None
  fallback, so the FILES stay disjoint from its superleader/model_pipeline.py and tests/test_model_pipeline.py.

## DONE WHEN
- superleader/model_score.py and superleader/models_dev.py are deleted, and
  `grep -rn "import model_score|import models_dev" superleader/` is empty: model_filter.py and model_pick.py carry only
  the `_model_score = None` / `_model_score_mod = None` fallback lines where their try-blocks were.
- The pair's own test files are deleted: tests/test_model_score.py, tests/test_model_score_edge.py,
  tests/test_models_dev.py, tests/test_models_dev_edge.py and tests/test_models_dev_windows.py.
- tests/test_model_filter.py passes with its bare `import models_dev` replaced by an inline record fixture, since it
  built its sample records through models_dev; every other test in the suite is untouched.
- `python3 -m pytest -q` passes whole: model_filter.py and model_pick.py run on their None fallback exactly as they do
  today when model_score is absent, model_match.py stays (area D, imported by nobody after this row), and no other
  superleader/ module imports the pair.

## FILES
- superleader/model_score.py (deleted), superleader/models_dev.py (deleted)
- superleader/model_filter.py (guarded import swapped for the None fallback),
  superleader/model_pick.py (guarded import swapped for the None fallback)
- tests/test_model_score.py, tests/test_model_score_edge.py, tests/test_models_dev.py, tests/test_models_dev_edge.py,
  tests/test_models_dev_windows.py (deleted); tests/test_model_filter.py (bare models_dev import inlined)

## CHECK
python -m pytest -q
