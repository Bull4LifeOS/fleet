"""examples.howto_models_csv - pick models from a CSV leaderboard file.

A new user runs ``python -m examples.howto_models_csv`` and sees the same
public-data picking flow as ``examples.howto_models``, but with the
leaderboard numbers coming from a CSV file instead of a dict: a small
``model,coding,chat`` file is written to a temporary directory and read
with :func:`superleader.leaderboard_csv.parse`, then the models are joined
onto the scores (``model_match``), scored per cost (``model_score``) and
one winner is picked per task kind (``model_pick``).

Copy this script as a starting point for your own CSV numbers file: replace
``SAMPLE_CSV`` with the contents of your file (or call
``leaderboard_csv.parse("your-file.csv")`` directly) and the rest of the
flow stays the same.  The models.dev-shaped data is shared with
``examples.howto_models`` so the two examples differ only in the score
source.

Only the standard library is used; nothing here touches the network.
"""

import os
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from examples.howto_models import MODELS_DEV, TASK_KINDS
from superleader import leaderboard_csv, model_match, model_pick, model_score, models_dev

# A miniature leaderboard numbers file in wide CSV form: the first column
# is the model id and every other column is a task kind.  The blank chat
# cell for the free coder is skipped, so a model is only picked for the
# task kinds its row actually scores.
SAMPLE_CSV = (
    "model,coding,chat\n"
    "model-free-coder,60,\n"
    "model-paid-coder,90,70\n"
    "model-cheap-chat,70,85\n"
    "model-pricey-chat,95,96\n"
)


def parse_sample_csv(directory):
    """Write ``SAMPLE_CSV`` as a file in *directory* and parse it.

    Returns ``(path, mapping)`` so the caller can show which file was read.
    Going through a real file (rather than the CSV text) exercises the same
    path a user's own numbers file takes.
    """
    path = os.path.join(str(directory), "leaderboard.csv")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(SAMPLE_CSV)
    return path, leaderboard_csv.parse(path)


def _num(value):
    """Format a score or cost compactly: 60.0 -> '60', inf -> 'inf'."""
    return "%g" % float(value)


def _per_task_candidates(matched):
    """Expand matched models into one scored candidate per task kind.

    ``model_pick`` groups candidates by their ``task_kind``, but a matched
    model carries scores for several task kinds at once, so each (model,
    task kind) pair becomes its own candidate.  Going through the score
    mapping directly also avoids ``model_score.score_models`` expanding
    every alias field the matcher attaches to the same scores.
    """
    candidates = []
    for model in matched:
        scores = model.get("scores")
        if not isinstance(scores, dict):
            continue
        for task_kind in sorted(scores, key=str):
            candidates.append(model_score.annotate(model, task_kind))
    return candidates


def main():
    print("Picking models from a CSV leaderboard file (local file, no network)")
    print()

    with tempfile.TemporaryDirectory() as directory:
        # --- 1. models_dev: flatten the models.dev-shaped dict ---------
        print("1. models_dev.read - flatten the models.dev-shaped dict")
        records = models_dev.read(MODELS_DEV)
        print("   %d model records" % len(records))
        print()

        # --- 2. leaderboard_csv: read the CSV numbers file -------------
        print("2. leaderboard_csv.parse - read the CSV leaderboard numbers file")
        path, parsed_scores = parse_sample_csv(directory)
        print(
            "   parsed %d models from %s"
            % (len(parsed_scores), os.path.basename(path))
        )
        for model_id in sorted(parsed_scores):
            cells = ", ".join(
                "%s=%s" % (task_kind, _num(score))
                for task_kind, score in sorted(parsed_scores[model_id].items())
            )
            print("   - %s: %s" % (model_id, cells))
        print()

        # --- 3. model_match: join the scores onto the models -----------
        print("3. model_match.match - join scores onto model records")
        matched = model_match.match(records, parsed_scores)
        matched_count = sum(1 for model in matched if model.get("matched"))
        print(
            "   %d of %d models matched to a CSV leaderboard entry"
            % (matched_count, len(matched))
        )
        print()

        # --- 4. model_score: one scored candidate per (model, task) ----
        print("4. model_score.annotate - score each candidate by score per cost")
        candidates = _per_task_candidates(matched)
        print("   %d per-task candidates (free models score inf by design)" % len(candidates))
        print()

        # --- 5. model_pick: one winner per task kind -------------------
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
