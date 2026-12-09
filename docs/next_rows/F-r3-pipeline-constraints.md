# Model pipeline honours task constraints before picking

## INTENT
Teach `model_pipeline.assign` a per-task-kind constraints table so a task that needs a modality, a minimum context or a capped cost drops the candidates that fail it before the pick, by running the candidates through `model_filter.filter_candidates`. Picking ranks free models first, so a free model with too little context wins a task kind today and only fails once the work starts; the pipeline is the single call a lead makes, so it must honour the constraints, and the landed filter runs before `model_pick.pick` only in its own tests, with no production caller.

## OPEN ROWS
Extends `model_pipeline.assign` with one new keyword, `constraints`, defaulting to no filtering, so every existing call keeps its result and the diagnostics gain one new key. The CLI, config and notice briefs in this set touch other files and may land in any order. No new module is added.

## DONE WHEN
- `assign` accepts `constraints` mapping a task kind to any of `require_modality`, `min_context`, `max_cost`, `free_only`, `min_score`, and passes each kind's scored candidates through `model_filter.filter_candidates` with that kind's values before `model_pick.pick`; an unknown constraint key or a non-mapping per-kind value raises `ValueError` naming the kind and key before any pick is made
- with a minimum context constraint, a free model with too small a context loses its task kind to the cheapest kept candidate, while the same fixtures without constraints still pick the free model
- a candidate failing any other constraint (modality, max cost, free-only, min score) is dropped, a candidate exactly at a context, cost or score limit is kept, and a task kind whose every candidate is rejected assigns None
- diagnostics gains a `rejected` list with one JSON-safe entry per dropped candidate naming the model id, the task kind, the failed constraint and the reason, empty when nothing is dropped, and the whole result still serialises with `json.dumps(result, allow_nan=False)`
- tests/test_model_pipeline_constraints.py covers each constraint, the boundary case, the unknown-key case and the no-constraints unchanged case, and passes with `python3 -m pytest -q tests/test_model_pipeline_constraints.py tests/test_model_pipeline.py` using in-memory dict sources only

## FILES
- superleader/model_pipeline.py (changed)
- tests/test_model_pipeline_constraints.py (new)

## CHECK
`python3 -m pytest -q tests/test_model_pipeline_constraints.py tests/test_model_pipeline.py`