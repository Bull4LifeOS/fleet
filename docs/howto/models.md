# Pick a model per task kind from public data

This page walks a new user through choosing a model for each task kind from
public data, using the landed modules in this repository. Everything runs
in memory from a clean checkout: no accounts, no keys and no network calls.
`examples/howto_models.py` is the executable version of this page; run it
last to see the same picks printed.

## The two input shapes

The flow joins two independent public sources. The example carries both as
small module-level dicts in `examples/howto_models.py`, and this page uses
those same dicts rather than inventing new fixtures.

The first shape is a models.dev `api.json` document: provider id -> provider
object -> `models` object -> model id -> model object. Each model carries its
id, name, `cost` per million input and output tokens, `modalities`, and a
context `limit`. `superleader/models_dev.py` flattens that nesting into one
plain record per model, adding `input_cost`, `output_cost`, `free` and
`context_limit`.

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

## The five-step flow

The flow is five calls, one per module. The snippet below imports the two
fixtures from the example and runs the whole chain.

```python
from examples.howto_models import LEADERBOARD, MODELS_DEV
from superleader import leaderboard, model_match, model_pick, model_score, models_dev

# 1. models_dev.read - flatten the models.dev-shaped data.
records = models_dev.read(MODELS_DEV)

# 2. leaderboard.parse - parse the public scores.
scores = leaderboard.parse(LEADERBOARD)

# 3. model_match.match - join scores onto model records.
matched = model_match.match(records, scores)

# 4. model_score.annotate - one scored candidate per (model, task kind).
candidates = []
for model in matched:
    for task_kind in sorted(model.get("scores") or {}):
        candidates.append(model_score.annotate(model, task_kind))

# 5. model_pick.pick - one winner per task kind.
picked = model_pick.pick(candidates)
print(picked["coding"]["id"], picked["chat"]["id"])
```

- `superleader/models_dev.py` - `models_dev.read` accepts a path, a file-like
  object, a JSON string, or already-parsed data, and returns flat records.
- `superleader/leaderboard.py` - `leaderboard.parse` accepts the same kinds of
  sources and returns the normalized score mapping.
- `superleader/model_match.py` - `model_match.match` tries id, then name, then
  normalized slug; unmatched models are kept so you can see coverage.
- `superleader/model_score.py` - `model_score.annotate` stamps the task kind,
  its raw score, total cost and `score_per_cost` onto a copy of the model.
  Step 4 expands each matched model into one candidate per task kind because
  a model can carry scores for several kinds at once.
- `superleader/model_pick.py` - `model_pick.pick` groups the candidates by
  `task_kind` and returns the best one per kind.

## The free-first rule

`model_score` computes value as the raw score divided by total cost (input
plus output). A model is free only when both costs are zero, and missing
costs count as zero. A free model's value is infinite, so it ranks above
every paid model even one with a higher raw score. Among paid models, the
highest score per cost wins.

In the fixtures, the free coder wins `coding` with a score of 60 and cost 0.
For `chat`, the cheap chat model scores 85 at cost 2, so 42.5 per cost,
beating the pricey model's 96 at cost 20, or 4.8 per cost. `model_pick.pick`
applies the same rule, so the example prints:

```
Picked models:
  coding: model-free-coder (score=60, cost=0, score_per_cost=inf)
  chat: model-cheap-chat (score=85, cost=2, score_per_cost=42.5)
```

## Run the example

From the repository root, run:

```bash
python3 -m examples.howto_models
```

Use `python -m examples.howto_models` instead when `python` is your Python 3
interpreter name. From the repository root, either command prints the five
steps, the four flattened records, the matched count, the candidate count and
the picked model per task kind, ending with the two picked lines above.

## One call instead of five

`superleader/model_pipeline.py` wires the same five steps together.
`model_pipeline.assign(models_source, leaderboard_source)` returns plain,
JSON-safe ids:

```python
from examples.howto_models import LEADERBOARD, MODELS_DEV
from superleader import model_pipeline

result = model_pipeline.assign(MODELS_DEV, LEADERBOARD)
print(result["assignments"])  # {'chat': 'model-cheap-chat', 'coding': 'model-free-coder'}
print(result["diagnostics"]["unmatched_models"])  # []
```

The `assignments` mapping holds one model id per task kind, or `None` when no
candidate covers it. The `diagnostics` mapping names the task kinds found and
the models that matched no leaderboard entry. Use the five explicit steps
when you want to inspect or alter each stage; use `model_pipeline.assign`
when you only need the final choice.
