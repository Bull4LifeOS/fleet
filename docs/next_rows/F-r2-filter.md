# Filter model candidates by task constraints

INTENT: Add a filter that removes candidates failing task constraints before model_pick runs, since a free model with too little context otherwise wins outright. Expose `filter_candidates(candidates, task_kind=None, require_modality=None, min_context=None, max_cost=None, free_only=False, min_score=None)` returning `(kept, rejected)`, where kept preserves input order and each rejected entry is a dict with the candidate and a short reason naming the failed constraint (modality, context_limit, combined input-plus-output cost, free-only, or minimum raw score). Standard library only, no network.

OPEN ROWS: Builds on landed models_dev records (modalities and context_limit) and model_score helpers for cost, free flag and raw score, and its kept list feeds model_pick.pick unchanged. The F-r2 pipeline, CLI and example briefs do not import it yet and share no files with this row.

DONE WHEN:
- tests/test_model_filter.py checks require_modality and min_context reject a free model that would otherwise win, with reasons naming the failed constraint
- tests/test_model_filter.py checks max_cost, free_only and min_score each reject the matching candidates, and a missing context or modality field fails only when that constraint is set
- tests/test_model_filter.py checks unconstrained candidates are all kept in their original order
- `python3 -m pytest -q tests/test_model_filter.py` passes

FILES:
- superleader/model_filter.py (new)
- tests/test_model_filter.py (new)

CHECK: python3 -m pytest -q tests/test_model_filter.py
