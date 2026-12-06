# Read a models.dev api.json file into model records

INTENT: Parse a models.dev api.json-shaped file into flat model records exposing provider, model id, name, cost per million tokens, modalities, context limit, and a free flag, so later rows can score and pick models without re-parsing the nested provider shape. No models_dev module exists yet.

OPEN ROWS: First brief for area F; later F briefs depend on it.

DONE WHEN:
- tests/test_models_dev.py loads a small fixture api.json and checks provider, id, cost, modalities, and free flag.
- `python3 -m pytest -q tests/test_models_dev.py` passes.
- Free models are detected when input and output cost are both zero.

FILES:
- superleader/models_dev.py (new)
- tests/test_models_dev.py (new)

CHECK: `python3 -m pytest -q tests/test_models_dev.py`