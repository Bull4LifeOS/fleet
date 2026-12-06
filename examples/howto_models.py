"""examples.howto_models - pick a model per task kind from public data.

A new user runs ``python -m examples.howto_models`` and sees the whole
public-data picking flow in one command, with no input files, accounts or
network needed: a tiny in-memory models.dev-shaped dict and a leaderboard
dict are run through the five F modules -- ``models_dev`` (flatten the
models file), ``leaderboard`` (parse the public scores), ``model_match``
(join scores onto models), ``model_score`` (score per cost, free first)
and ``model_pick`` (one pick per task kind) -- and the picked model per
task kind is printed with its score and cost.

Copy this script as a starting point for your own sources: replace
``MODELS_DEV`` and ``LEADERBOARD`` below with your own files' contents
(or read them with the same ``read``/``parse`` calls) and the rest of the
flow stays the same.

Only the standard library is used.
"""

import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from superleader import leaderboard, model_match, model_pick, model_score, models_dev

# A miniature models.dev api.json: provider id -> provider -> models.
# The costs are per million tokens and are chosen on purpose:
# "model-free-coder" costs nothing, "model-cheap-chat" is cheap, and
# "model-pricey-chat" has the best raw scores but a high cost.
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

# A miniature leaderboard numbers file: model id -> task kind -> score.
# Note the free coder has only a coding score, so it is not in the
# running for chat -- a model can only be picked for a task kind the
# public numbers actually cover.
LEADERBOARD = {
    "model-free-coder": {"coding": 60},
    "model-paid-coder": {"coding": 90, "chat": 70},
    "model-cheap-chat": {"coding": 70, "chat": 85},
    "model-pricey-chat": {"coding": 95, "chat": 96},
}

# Display order for the picks; any other task kinds found in the data
# are printed afterwards, sorted.
TASK_KINDS = ("coding", "chat")


def _per_task_candidates(matched):
    """Expand matched models into one scored candidate per task kind.

    ``model_pick`` groups candidates by their ``task_kind``, but a
    matched model carries scores for several task kinds at once, so
    each (model, task kind) pair becomes its own candidate.
    ``model_score.annotate`` stamps that task kind, the raw score for
    it, the total cost and the score per cost onto the candidate --
    exactly the fields the printout below needs. Models matched to no
    leaderboard score produce no candidates.
    """
    candidates = []
    for model in matched:
        scores = model.get("scores")
        if not isinstance(scores, dict):
            continue
        for task_kind in sorted(scores, key=str):
            candidates.append(model_score.annotate(model, task_kind))
    return candidates


def _num(value):
    """Format a score or cost compactly: 60.0 -> '60', inf -> 'inf'."""
    return "%g" % float(value)


def main():
    print("Picking models by public data (in memory, no files or network)")
    print()

    # --- 1. models_dev: flatten the models.dev-shaped dict -------------
    print("1. models_dev.read - flatten the models.dev-shaped dict")
    records = models_dev.read(MODELS_DEV)
    print("   %d model records" % len(records))
    for record in records:
        print(
            "   - %s (%s, cost input=%s output=%s)"
            % (
                record.get("id"),
                record.get("provider"),
                _num(record.get("input_cost") or 0),
                _num(record.get("output_cost") or 0),
            )
        )
    print()

    # --- 2. leaderboard: parse the public scores -----------------------
    print("2. leaderboard.parse - parse the leaderboard dict")
    parsed_scores = leaderboard.parse(LEADERBOARD)
    print("   public scores for %d models" % len(parsed_scores))
    print()

    # --- 3. model_match: join the scores onto the models ---------------
    print("3. model_match.match - join scores onto model records")
    matched = model_match.match(records, parsed_scores)
    matched_count = sum(1 for model in matched if model.get("matched"))
    print("   %d of %d models matched to a leaderboard entry" % (matched_count, len(matched)))
    print()

    # --- 4. model_score: one scored candidate per (model, task) --------
    print("4. model_score.annotate - score each candidate by score per cost")
    candidates = _per_task_candidates(matched)
    print("   %d per-task candidates (free models score inf by design)" % len(candidates))
    print()

    # --- 5. model_pick: one winner per task kind -----------------------
    print("5. model_pick.pick - pick one model per task kind")
    picked = model_pick.pick(candidates)
    print("Picked models:")
    ordered_kinds = [kind for kind in TASK_KINDS if kind in picked]
    ordered_kinds += sorted(kind for kind in picked if kind not in TASK_KINDS)
    for task_kind in ordered_kinds:
        winner = picked.get(task_kind)
        if winner is None:
            print("  %s: none" % task_kind)
            continue
        model_id = winner.get("id") or winner.get("name")
        print(
            "  %s: %s (score=%s, cost=%s, score_per_cost=%s)"
            % (
                task_kind,
                model_id,
                _num(winner.get("score") or 0),
                _num(winner.get("cost") or 0),
                _num(winner.get("score_per_cost")),
            )
        )
    print()
    print("Free models rank first; among paid models, score per cost wins.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
