# Pick a model per task kind from public data

This page walks a new user through choosing a model for each task kind from
public data, using the landed modules in this repository. Everything runs
in memory from a clean checkout: no accounts, no keys and no network calls.

Note: `superleader/models_dev.py` and `superleader/model_score.py` were
retired (row `E-model-score-retire`); their logic is now inlined in
`superleader/model_pipeline.py` (see "One call instead of five" below).
The executable example `examples/howto_models.py` was removed with them.
The surviving modules (`leaderboard`, `model_match`, `model_filter`,
`model_pick`) are unchanged.

## The two input shapes

The flow joins two independent public sources. The fixtures below are the
same ones the (now retired) example carried; they are reproduced here so
the page stays self-contained.

The first shape is a models.dev `api.json` document: provider id -> provider
object -> `models` object -> model id -> model object. Each model carries
its id, name, `cost` per million input and output tokens, `modalities`,
and a context `limit`.

```python
MODELS_DEV = {
    "provider-a": {
        "id": "provider-a",
        "name": "Provider A",
        "models": {
            "model-free-coder": {
                "id": "model-free-coder",
                "name": "Model Free Coder",
                "cost": {"input": 0, "output": 0},
                "modalities": {"input": ["text"], "output": ["text"]},
                "limit": {"context": 8192},
            },
            "model-paid-coder": {
                "id": "model-paid-coder",
                "name": "Model Paid Coder",
                "cost": {"input": 3, "output": 3},
                "modalities": {"input": ["text"], "output": ["text"]},
                "limit": {"context": 128000},
            },
        },
    },
    "provider-b": {
        "id": "provider-b",
        "name": "Provider B",
        "models": {
            "model-cheap-chat": {
                "id": "model-cheap-chat",
                "name": "Model Cheap Chat",
                "cost": {"input": 1, "output": 1},
                "modalities": {"input": ["text"], "output": ["text"]},
                "limit": {"context": 64000},
            },
            "model-pricey-chat": {
                "id": "model-pricey-chat",
                "name": "Model Pricey Chat",
                "cost": {"input": 10, "output": 10},
                "modalities": {"input": ["text"], "output": ["text"]},
                "limit": {"context": 200000},
            },
        },
    },
}
```

The second shape is a leaderboard numbers file: model id -> task kind ->
numeric public score. `superleader/leaderboard.py` normalizes this object
shape, and the equivalent list-of-records shapes, into
`{model: {task kind: number}}`; missing or non-numeric scores are skipped.
A model can only win a task kind the public numbers cover.

```python
LEADERBOARD = {
    "model-free-coder": {"coding": 60},
    "model-paid-coder": {"coding": 90, "chat": 70},
    "model-cheap-chat": {"coding": 70, "chat": 85},
    "model-pricey-chat": {"coding": 95, "chat": 96},
}
```

## The flow

The flow is now one call (`model_pipeline.assign`), which wires together
the surviving steps plus the inlined `models_dev.read` and
`model_score.annotate` logic. See "One call instead of five" below.

The individual surviving steps, for inspection or alteration:

```python
from superleader import leaderboard, model_match, model_pick

# 1. leaderboard.parse - parse the public scores.
scores = leaderboard.parse(LEADERBOARD)

# 2. model_match.match - join scores onto model records.
#    (records come from the now-inlined models_dev.read step.)
matched = model_match.match(records, scores)

# 3. model_pick.pick - one winner per task kind.
picked = model_pick.pick(candidates)
print(picked["coding"]["id"], picked["chat"]["id"])
```

- `superleader/leaderboard.py` - `leaderboard.parse` accepts a path, a
  file-like object, a JSON string, or already-parsed data, and returns the
  normalized score mapping.
- `superleader/model_match.py` - `model_match.match` tries id, then name,
  then normalized slug; unmatched models are kept so you can see coverage.
- `superleader/model_pick.py` - `model_pick.pick` groups the candidates by
  `task_kind` and returns the best one per kind.
- `superleader/model_filter.py` - `model_filter.filter_candidates` drops
  candidates that fail a task's constraints before picking.

## The free-first rule

`model_pick` computes value as the raw score divided by total cost (input
plus output). A model is free only when both costs are zero, and missing
costs count as zero. A free model's value is infinite, so it ranks above
every paid model even one with a higher raw score. Among paid models, the
highest score per cost wins.

In the fixtures, the free coder wins `coding` with a score of 60 and cost 0.
For `chat`, the cheap chat model scores 85 at cost 2, so 42.5 per cost,
beating the pricey model's 96 at cost 20, or 4.8 per cost. `model_pick.pick`
applies the same rule, so the expected picks are:

```
coding: model-free-coder (score=60, cost=0)
chat: model-cheap-chat (score=85, cost=2)
```

## One call instead of five

`superleader/model_pipeline.py` wires the same steps together (including
the now-inlined `models_dev.read` and `model_score.annotate` logic).
`model_pipeline.assign(models_source, leaderboard_source)` returns plain,
JSON-safe ids:

```python
result = model_pipeline.assign(MODELS_DEV, LEADERBOARD)
print(result["assignments"])  # {'chat': 'model-cheap-chat', 'coding': 'model-free-coder'}
print(result["diagnostics"]["unmatched_models"])  # []
```

The `assignments` mapping holds one model id per task kind, or `None` when no
candidate covers it. The `diagnostics` mapping names the task kinds found and
the models that matched no leaderboard entry. Use the individual surviving
steps when you want to inspect or alter each stage; use `model_pipeline.assign`
when you only need the final choice.