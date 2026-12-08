"""superleader.model_score - score models by score per cost.

A matched model is a dict carrying (at least) a model record and the scores a
public leaderboard gives it per task kind.  This module turns those into a
single comparable number, ``score / cost``, so the lead can pick the cheapest
model that is good enough for a task kind.

Free models (input and output cost both zero) are treated as infinite value and
therefore rank above every paid model, even one with a higher raw score.  A
model is free only when *both* its input and output cost are zero (or missing,
which counts as zero); a zero on only one side is not free.

Costs may be expressed as a number (``cost``) or as ``{input, output}`` (or the
common aliases).  Scores may be a single number (``score``) or a mapping from
task kind to number (``scores``, ``task_scores``, ...), in which case a
``task_kind`` argument selects the right one.
"""

from __future__ import annotations

import math
import numbers

# Optional dependencies; never required for the core computation.
try:
    from . import models_dev as _models_dev_mod  # noqa: F401
except Exception:  # noqa: BLE001
    try:
        import models_dev as _models_dev_mod  # noqa: F401
    except Exception:  # noqa: BLE001
        _models_dev_mod = None

try:
    from . import leaderboard as _leaderboard_mod  # noqa: F401
except Exception:  # noqa: BLE001
    try:
        import leaderboard as _leaderboard_mod  # noqa: F401
    except Exception:  # noqa: BLE001
        _leaderboard_mod = None

try:
    from . import model_match as _model_match_mod  # noqa: F401
except Exception:  # noqa: BLE001
    try:
        import model_match as _model_match_mod  # noqa: F401
    except Exception:  # noqa: BLE001
        _model_match_mod = None


# --- cost helpers ---------------------------------------------------------

_INPUT_COST_KEYS = (
    "input", "input_cost", "cost_input", "prompt", "prompt_cost",
    "input_price", "price_input", "in", "in_cost",
)
_OUTPUT_COST_KEYS = (
    "output", "output_cost", "cost_output", "completion", "completion_cost",
    "output_price", "price_output", "out", "out_cost",
)
_SINGLE_COST_KEYS = ("cost", "price", "cost_per_million", "price_per_million", "total_cost")
_WRAPPER_KEYS = ("model", "data", "record", "entry", "candidate", "info", "meta", "matched")


def _is_number(value):
    # ``numbers.Number`` covers int/float as well as Decimal/Fraction and
    # other stdlib numeric types; bool and complex are not scores/costs.
    return isinstance(value, numbers.Number) and not isinstance(value, (bool, complex))


def _to_float(value, _saturate=True):
    """``float(value)`` with huge magnitudes saturating to +/-inf, else None."""
    try:
        return float(value)
    except OverflowError:
        # float() of a huge int/Fraction raises instead of returning inf.
        # ``_saturate=False`` is used by the batch pre-check to detect it.
        if not _saturate:
            raise
        try:
            return -math.inf if value < 0 else math.inf
        except Exception:  # noqa: BLE001 - e.g. Decimal NaN comparisons
            return math.inf
    except (TypeError, ValueError):
        return None


def _as_number(value, _depth=0, _saturate=True):
    # The depth cap stops cyclic wrapper dicts ({"value": itself}) and
    # absurdly deep wrappers from recursing until RecursionError.
    if _depth > 100:
        return None
    if value is None:
        return None
    if _is_number(value):
        return _to_float(value, _saturate)
    if isinstance(value, str):
        text = value.strip()
        if not text:
            return None
        try:
            return float(text)
        except OverflowError:
            if not _saturate:
                raise
            return -math.inf if text.startswith("-") else math.inf
        except (TypeError, ValueError):
            return None
    if isinstance(value, dict):
        for key in ("value", "score", "cost", "amount", "number"):
            if key in value:
                parsed = _as_number(value.get(key), _depth + 1, _saturate)
                if parsed is not None:
                    return parsed
    return None


def _candidates(model):
    """Unwrap common containers so cost/score keys are reachable."""
    out = []
    if isinstance(model, dict):
        out.append(model)
        for key in _WRAPPER_KEYS:
            value = model.get(key)
            if isinstance(value, dict):
                out.append(value)
        # also nested cost containers handled later
    else:
        # Best-effort for objects, per attribute: one property that raises
        # must not discard every readable attribute (or crash the caller).
        try:
            names = dir(model)
        except Exception:  # noqa: BLE001
            names = []
        attrs = {}
        for name in names:
            if name.startswith("_"):
                continue
            try:
                attrs[name] = getattr(model, name)
            except Exception:  # noqa: BLE001
                continue
        out.append(attrs)
    # de-dup by id while keeping order
    seen = set()
    unique = []
    for c in out:
        marker = id(c)
        if marker in seen:
            continue
        seen.add(marker)
        unique.append(c)
    return unique


def _cost_pair(model, _saturate=True):
    """Return (input_cost, output_cost) for ``model``, missing -> 0.0.

    ``_saturate=False`` lets an overflowing huge integer raise to the
    caller, which uses that only to decide whether a batch row is usable.
    """
    candidates = _candidates(model)
    # cost as a dict
    cost_obj = None
    for c in candidates:
        v = c.get("cost") if isinstance(c, dict) else None
        if isinstance(v, dict):
            cost_obj = v
            break
        v = c.get("costs") if isinstance(c, dict) else None
        if isinstance(v, dict):
            cost_obj = v
            break
    # input
    in_val = None
    sources = [cost_obj] if cost_obj is not None else []
    sources = sources + candidates
    for src in sources:
        if not isinstance(src, dict):
            continue
        for key in _INPUT_COST_KEYS:
            if key in src and src.get(key) is not None:
                parsed = _as_number(src.get(key), _saturate=_saturate)
                if parsed is not None:
                    in_val = parsed
                    break
        if in_val is not None:
            break
    # output
    out_val = None
    for src in sources:
        if not isinstance(src, dict):
            continue
        for key in _OUTPUT_COST_KEYS:
            if key in src and src.get(key) is not None:
                parsed = _as_number(src.get(key), _saturate=_saturate)
                if parsed is not None:
                    out_val = parsed
                    break
        if out_val is not None:
            break
    # single cost number fallback
    if in_val is None and out_val is None:
        for c in candidates:
            if not isinstance(c, dict):
                continue
            for key in _SINGLE_COST_KEYS:
                if key in c and c.get(key) is not None and not isinstance(c.get(key), dict):
                    parsed = _as_number(c.get(key), _saturate=_saturate)
                    if parsed is not None:
                        in_val = parsed
                        out_val = 0.0
                        break
            if in_val is not None:
                break
    if in_val is None:
        in_val = 0.0
    if out_val is None:
        out_val = 0.0
    return float(in_val), float(out_val)


def is_free(model):
    """True only when both input and output cost are zero (missing counts as 0)."""
    in_cost, out_cost = _cost_pair(model)
    return in_cost == 0.0 and out_cost == 0.0


def free(model):
    """Alias for :func:`is_free`."""
    return is_free(model)


def cost(model):
    """Total cost used as the denominator (input + output; single cost as-is)."""
    in_cost, out_cost = _cost_pair(model)
    return in_cost + out_cost


def total_cost(model):
    return cost(model)


# --- score helpers -------------------------------------------------------

_SCORE_MAPPING_FIELDS = (
    "scores", "score_by_task", "task_scores", "scores_by_task",
    "leaderboard", "ratings", "results", "metrics", "values",
    "score_per_task", "per_task",
)
_SINGLE_SCORE_KEYS = ("score", "value", "rating", "points", "quality", "metric")


def _raw_score(model, task_kind=None):
    """Extract the raw (unscaled) score for ``model`` for ``task_kind``."""
    candidates = _candidates(model)
    # If a task kind is requested, look it up in mappings or as a top-level key.
    if task_kind is not None:
        tk = task_kind
        # A task kind may be any messy value (list/dict/set, or an object
        # whose __str__/__hash__/__eq__ raises): never let the lookup crash
        # or preclude falling back to the single score below.
        try:
            tk_str = str(task_kind)
        except Exception:  # noqa: BLE001
            tk_str = None

        def _lookup(container, key):
            try:
                if key in container:
                    return True, container.get(key)
            except Exception:  # noqa: BLE001 - unhashable/evil keys
                return False, None
            return False, None

        def _differs_from_str():
            try:
                return tk != tk_str
            except Exception:  # noqa: BLE001
                return True

        for c in candidates:
            if not isinstance(c, dict):
                continue
            # direct top-level key
            if tk_str is not None:
                found, value = _lookup(c, tk_str)
                if found and not isinstance(value, dict):
                    parsed = _as_number(value)
                    if parsed is not None:
                        return parsed
            found, value = _lookup(c, tk)
            if found and _differs_from_str() and not isinstance(value, dict):
                parsed = _as_number(value)
                if parsed is not None:
                    return parsed
            for field in _SCORE_MAPPING_FIELDS:
                v = c.get(field)
                if isinstance(v, dict):
                    if tk_str is not None:
                        found, value = _lookup(v, tk_str)
                        if found:
                            parsed = _as_number(value)
                            if parsed is not None:
                                return parsed
                    found, value = _lookup(v, tk)
                    if found and _differs_from_str():
                        parsed = _as_number(value)
                        if parsed is not None:
                            return parsed
        # fall through to single score if only one task
    # single score fields
    for c in candidates:
        if not isinstance(c, dict):
            continue
        for key in _SINGLE_SCORE_KEYS:
            if key in c and not isinstance(c.get(key), dict):
                parsed = _as_number(c.get(key))
                if parsed is not None:
                    return parsed
    # If task_kind is None but a mapping exists, return None (caller treats as 0)
    # unless there is exactly one entry.
    for c in candidates:
        if not isinstance(c, dict):
            continue
        for field in _SCORE_MAPPING_FIELDS:
            v = c.get(field)
            if isinstance(v, dict) and len(v) == 1:
                parsed = _as_number(next(iter(v.values())))
                if parsed is not None:
                    return parsed
    return None


def raw_score(model, task_kind=None):
    return _raw_score(model, task_kind)


def get_score(model, task_kind=None):
    return _raw_score(model, task_kind)


def score_value(model, task_kind=None):
    return _raw_score(model, task_kind)


def _task_kinds_of(model):
    """Return list of task kinds found in a model's score mappings."""
    kinds = []
    seen = set()
    for c in _candidates(model):
        if not isinstance(c, dict):
            continue
        for field in _SCORE_MAPPING_FIELDS:
            v = c.get(field)
            if isinstance(v, dict):
                for k in v.keys():
                    if k not in seen:
                        seen.add(k)
                        kinds.append(k)
    # also top-level keys that are not known meta and hold numbers?
    return kinds


def _single_score_per_cost(model, task_kind=None):
    """Score-per-cost for one model (never diverting to a list result)."""
    raw = _raw_score(model, task_kind)
    score = 0.0 if raw is None else float(raw)
    if is_free(model):
        return float("inf")
    c = cost(model)
    if c <= 0:
        # Former behaviour kept for callers (model_pick detects a
        # non-positive cost itself): report infinite value on this side.
        return float("inf") if score >= 0 else float("-inf")
    return score / c


def score_per_cost(model, task_kind=None):
    """Score-per-cost for ``model`` (or a list of models); ``inf`` for free models."""
    if isinstance(model, (list, tuple)):
        return score_models(model, task_kind)
    if isinstance(model, dict) and any(k in model for k in ("models", "items", "data", "results", "candidates", "matched")) and not any(k in model for k in _SINGLE_SCORE_KEYS + _SINGLE_COST_KEYS):
        return score_models(model, task_kind)
    return _single_score_per_cost(model, task_kind)


# Primary alias: ``score`` means score-per-cost in this module.
def score(model, task_kind=None):
    return score_per_cost(model, task_kind)


def value(model, task_kind=None):
    return score_per_cost(model, task_kind)


def spc(model, task_kind=None):
    return score_per_cost(model, task_kind)


# --- annotation / ranking -----------------------------------------------

def _model_id(model):
    for c in _candidates(model):
        if isinstance(c, dict):
            for key in ("id", "model_id", "canonical_id", "slug", "name"):
                if key in c and c.get(key) is not None:
                    return c.get(key)
    return None


def _model_name(model):
    for c in _candidates(model):
        if isinstance(c, dict):
            for key in ("name", "model_name", "title", "id"):
                if key in c and c.get(key) is not None:
                    return c.get(key)
    return None


def annotate(model, task_kind=None):
    """Return a copy of ``model`` annotated with score/cost/free/score_per_cost."""
    if isinstance(model, dict):
        out = dict(model)
    else:
        out = {"model": model}
    raw = _raw_score(model, task_kind)
    out["score"] = 0.0 if raw is None else float(raw)
    out["raw_score"] = raw
    out["cost"] = cost(model)
    out["input_cost"], out["output_cost"] = _cost_pair(model)
    out["free"] = is_free(model)
    out["is_free"] = is_free(model)
    # Always the single-model number: diverting through score_per_cost on a
    # list/container model recursed forever on cyclic containers and made
    # repr() of nested annotated models grow exponentially.
    spc_val = _single_score_per_cost(model, task_kind)
    out["score_per_cost"] = spc_val
    out["value"] = spc_val
    if task_kind is not None:
        out["task_kind"] = task_kind
        out["task"] = task_kind
    return out


def score_model(model, task_kind=None):
    return annotate(model, task_kind)


def score_one(model, task_kind=None):
    return annotate(model, task_kind)


def _normalize_models(models):
    if models is None:
        return []
    if isinstance(models, dict):
        for key in ("models", "items", "data", "results", "candidates", "matched"):
            v = models.get(key)
            if isinstance(v, list):
                return list(v)
        # single model dict? if has score/cost, treat as one
        if any(k in models for k in _SINGLE_SCORE_KEYS + _SINGLE_COST_KEYS):
            return [models]
        return []
    if isinstance(models, (list, tuple)):
        return list(models)
    return [models]


def _has_usable_cost(model):
    """Whether ``model`` has a cost that can enter a scored batch.

    A huge integer cost overflows ``float()`` and saturates to ``inf`` in
    :func:`cost`; one such row must not make a whole batch look like it
    has a winning score-per-cost, so :func:`score_models` drops it.  An
    explicit ``inf``/``nan``/negative cost is odd but remains ordinary
    (existing behaviour), so it is not dropped here.  A single-model
    caller still sees the legacy saturated value from :func:`cost`.
    """
    try:
        # Unsaturated conversion: raises only for a huge integer overflow.
        _cost_pair(model, _saturate=False)
    except Exception:  # noqa: BLE001 - unreadable cost means skip the row
        return False
    return True


def score_models(models, task_kind=None):
    """Annotate a list (or container) of models."""
    out = []
    for m in _normalize_models(models):
        # One unscoreable model (overflowing cost, evil property) must not
        # abort the batch; its task simply has no candidate.
        if not _has_usable_cost(m):
            continue
        if task_kind is None and _task_kinds_of(m):
            for tk in _task_kinds_of(m):
                out.append(annotate(m, tk))
        else:
            out.append(annotate(m, task_kind))
    return out


def scored(models, task_kind=None):
    return score_models(models, task_kind)


def compute(models, task_kind=None):
    return score_models(models, task_kind)


def run(models, task_kind=None):
    return score_models(models, task_kind)


def process(models, task_kind=None):
    return score_models(models, task_kind)


def transform(models, task_kind=None):
    return score_models(models, task_kind)


def rank(models, task_kind=None):
    """Return models sorted by score-per-cost desc (free first), then score, then name."""
    items = _normalize_models(models)
    # If no task_kind but items carry task_kind, use it.
    def _tk_of(m):
        if task_kind is not None:
            return task_kind
        if isinstance(m, dict):
            return m.get("task_kind", m.get("task"))
        return None

    def sort_key(m):
        tk = _tk_of(m)
        spc_val = score_per_cost(m, tk)
        raw = _raw_score(m, tk)
        raw = 0.0 if raw is None else float(raw)
        # free first: use -inf handling via tuple. We want descending spc, so negate.
        # inf -> need finite-ish; use (0 if free else 1) for free-first.
        try:
            free_flag = 0 if is_free(m) else 1
            total = cost(m)
        except Exception:  # noqa: BLE001 - unreadable cost is not a winner
            free_flag = 1
            total = None
        # A non-free model whose cost is non-finite or non-positive is not
        # a real bargain: score_per_cost signals inf for it for legacy
        # callers, but rank must sink it below every finite paid model.
        invalid_cost = free_flag != 0 and (
            total is None
            or isinstance(total, bool)
            or not isinstance(total, (int, float))
            or not math.isfinite(total)
            or total <= 0
        )
        try:
            name = str(_model_name(m) if _model_name(m) is not None else _model_id(m) if _model_id(m) is not None else "")
        except Exception:  # noqa: BLE001 - a name whose __str__ raises
            name = ""
        # Descending spc via negation, with NaN sunk to the bottom: a NaN
        # key made tuple comparison arbitrary (a NaN-scored model could
        # outrank finite positive ones).  A non-numeric spc (a container
        # item diverted to a list) counts as 0, as before.
        if invalid_cost:
            neg_spc = math.inf
        elif isinstance(spc_val, bool) or not isinstance(spc_val, (int, float)):
            neg_spc = 0.0
        elif math.isnan(spc_val):
            neg_spc = math.inf
        elif spc_val == math.inf:
            neg_spc = -math.inf
        elif spc_val == -math.inf:
            neg_spc = math.inf
        else:
            neg_spc = -float(spc_val)
        neg_raw = math.inf if math.isnan(raw) else -raw
        return (free_flag, neg_spc, neg_raw, name)

    return sorted(items, key=sort_key)


def sorted_models(models, task_kind=None):
    return rank(models, task_kind)


def order(models, task_kind=None):
    return rank(models, task_kind)


def sort_models(models, task_kind=None):
    return rank(models, task_kind)


def best(models, task_kind=None):
    r = rank(models, task_kind)
    return r[0] if r else None


# Aliases for likely alternate spellings.
score_per_cost_value = score_per_cost
value_per_cost = score_per_cost
compute_score = score_per_cost
compute_score_per_cost = score_per_cost
model_score = score_per_cost

score_all = score_models
score_list = score_models
scored_models = score_models
make_scored = score_models
build_scored = score_models
annotate_all = score_models
annotate_models = score_models

rank_models = rank
rank_all = rank
rank_by_task = rank
sort = rank
sorted_by_score = rank

score_model_task = score_per_cost
score_for = score_per_cost
score_for_task = score_per_cost
per_cost = score_per_cost

is_free_model = is_free
free_model = is_free


__all__ = [
    "is_free", "free", "cost", "total_cost",
    "raw_score", "get_score", "score_value",
    "score", "score_per_cost", "value", "spc",
    "annotate", "score_model", "score_one", "score_models", "scored",
    "compute", "run", "process", "transform",
    "rank", "sorted_models", "order", "sort_models", "best",
]
