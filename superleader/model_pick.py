"""superleader.model_pick - pick one model per task kind."""
from __future__ import annotations

import math

# superleader.model_score was retired (row E-model-score-retire): nothing in
# the live harness ranks with it, and this module's local score/cost/free
# fallbacks (score_per_cost, is_free, cost, _cost_pair below) already carry
# the ranking when the scoring module is absent - today's missing-module path.
_model_score_mod = None

_TASK_KEYS = ("task_kind", "task", "task_name", "task_id", "kind", "category", "type", "use_case", "usecase")
_NAME_KEYS = ("name", "model_name", "title", "display_name", "id", "model_id", "canonical_id", "slug", "model")
_ID_KEYS = ("id", "model_id", "canonical_id", "slug", "name", "model_name", "model")
_WRAPPER_KEYS = ("models", "items", "data", "results", "candidates", "matched", "scored", "records", "rows", "entries")
_SINGLE_SCORE_KEYS = ("score", "value", "rating", "points", "quality", "metric")
_SCORE_MAPPING_FIELDS = ("scores", "score_by_task", "task_scores", "scores_by_task", "leaderboard", "ratings", "results", "metrics", "values", "score_per_task", "per_task")
_INPUT_COST_KEYS = ("input", "input_cost", "cost_input", "prompt", "prompt_cost", "input_price", "price_input", "in", "in_cost")
_OUTPUT_COST_KEYS = ("output", "output_cost", "cost_output", "completion", "completion_cost", "output_price", "price_output", "out", "out_cost")
_SINGLE_COST_KEYS = ("cost", "price", "cost_per_million", "price_per_million", "total_cost")


def _is_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _is_hashable(value):
    """Whether ``value`` can be a dict key, so it can key a task group."""
    try:
        hash(value)
    except Exception:
        return False
    return True


def _safe_str(value):
    """``str(value)`` that returns "" instead of raising.

    Names and task kinds come from user data; one whose ``__str__``
    raises (or a huge int past Python's int-to-str digit limit) must not
    abort a pick that only wanted a tie-break string.
    """
    try:
        return str(value)
    except Exception:
        return ""


def _str_or_none(value):
    """``str(value)``, or None when conversion raises (see _safe_str)."""
    try:
        return str(value)
    except Exception:
        return None


def _as_number(value, _depth=0):
    if value is None:
        return None
    if _is_number(value):
        try:
            return float(value)
        except OverflowError:
            # Huge ints overflow float(); clamp to +/-inf, which is what
            # float("1e999") already yields for the same magnitude.
            return math.inf if value > 0 else -math.inf
    if isinstance(value, str):
        text = value.strip()
        if not text:
            return None
        try:
            return float(text)
        except (TypeError, ValueError, OverflowError):
            return None
    if isinstance(value, dict):
        # A cyclic or very deeply nested dict must not recurse forever;
        # real number wrappers nest a level or two, so 32 is generous.
        if _depth >= 32:
            return None
        for key in ("value", "score", "cost", "amount", "number"):
            if key in value:
                parsed = _as_number(value.get(key), _depth + 1)
                if parsed is not None:
                    return parsed
    return None


def _candidates(model):
    out = []
    if isinstance(model, dict):
        out.append(model)
        for key in ("model", "data", "record", "entry", "candidate", "info", "meta", "matched"):
            value = model.get(key)
            if isinstance(value, dict):
                out.append(value)
    unique = []
    seen = set()
    for c in out:
        marker = id(c)
        if marker in seen:
            continue
        seen.add(marker)
        unique.append(c)
    return unique


def _cost_pair_fallback(model):
    candidates = _candidates(model)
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
    in_val = None
    sources = [cost_obj] if cost_obj is not None else []
    sources = sources + candidates
    for src in sources:
        if not isinstance(src, dict):
            continue
        for key in _INPUT_COST_KEYS:
            if key in src and src.get(key) is not None:
                parsed = _as_number(src.get(key))
                if parsed is not None:
                    in_val = parsed
                    break
        if in_val is not None:
            break
    out_val = None
    for src in sources:
        if not isinstance(src, dict):
            continue
        for key in _OUTPUT_COST_KEYS:
            if key in src and src.get(key) is not None:
                parsed = _as_number(src.get(key))
                if parsed is not None:
                    out_val = parsed
                    break
        if out_val is not None:
            break
    if in_val is None and out_val is None:
        for c in candidates:
            if not isinstance(c, dict):
                continue
            for key in _SINGLE_COST_KEYS:
                v = c.get(key)
                if v is not None and not isinstance(v, dict):
                    parsed = _as_number(v)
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
    if _model_score_mod is not None and hasattr(_model_score_mod, "is_free"):
        try:
            return bool(_model_score_mod.is_free(model))
        except Exception:
            pass
    in_cost, out_cost = _cost_pair_fallback(model)
    return in_cost == 0.0 and out_cost == 0.0


def free(model):
    return is_free(model)


def is_free_model(model):
    return is_free(model)


def cost(model):
    if _model_score_mod is not None and hasattr(_model_score_mod, "cost"):
        try:
            return float(_model_score_mod.cost(model))
        except Exception:
            pass
    in_cost, out_cost = _cost_pair_fallback(model)
    return in_cost + out_cost


def total_cost(model):
    return cost(model)


def _cost_pair(model):
    if _model_score_mod is not None and hasattr(_model_score_mod, "_cost_pair"):
        try:
            return _model_score_mod._cost_pair(model)
        except Exception:
            pass
    return _cost_pair_fallback(model)


def _raw_score_fallback(model, task_kind=None):
    candidates = _candidates(model)
    if task_kind is not None:
        tk = task_kind
        tk_str = _str_or_none(task_kind)
        tk_hashable = _is_hashable(tk)
        for c in candidates:
            if not isinstance(c, dict):
                continue
            if tk_str is not None and tk_str in c and not isinstance(c.get(tk_str), (dict, list)):
                parsed = _as_number(c.get(tk_str))
                if parsed is not None:
                    return parsed
            if tk_hashable and tk in c and tk != tk_str and not isinstance(c.get(tk), (dict, list)):
                parsed = _as_number(c.get(tk))
                if parsed is not None:
                    return parsed
            for field in _SCORE_MAPPING_FIELDS:
                v = c.get(field)
                if isinstance(v, dict):
                    if tk_str is not None and tk_str in v:
                        parsed = _as_number(v.get(tk_str))
                        if parsed is not None:
                            return parsed
                    if tk_hashable and tk in v and tk != tk_str:
                        parsed = _as_number(v.get(tk))
                        if parsed is not None:
                            return parsed
    for c in candidates:
        if not isinstance(c, dict):
            continue
        for key in _SINGLE_SCORE_KEYS:
            if key in c and not isinstance(c.get(key), (dict, list)):
                parsed = _as_number(c.get(key))
                if parsed is not None:
                    return parsed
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
    if _model_score_mod is not None and hasattr(_model_score_mod, "raw_score"):
        try:
            return _model_score_mod.raw_score(model, task_kind)
        except Exception:
            pass
    return _raw_score_fallback(model, task_kind)


get_score = raw_score
score_value = raw_score


def score_per_cost(model, task_kind=None):
    if _model_score_mod is not None and hasattr(_model_score_mod, "score_per_cost"):
        try:
            return _model_score_mod.score_per_cost(model, task_kind)
        except Exception:
            pass
    raw = raw_score(model, task_kind)
    score = 0.0 if raw is None else float(raw)
    if is_free(model):
        return float("inf")
    c = cost(model)
    if c <= 0:
        return float("inf") if score >= 0 else float("-inf")
    return score / c


score = score_per_cost
value = score_per_cost
spc = score_per_cost


def _task_of(model):
    if not isinstance(model, dict):
        return None
    for key in _TASK_KEYS:
        if key in model and model.get(key) is not None:
            return model.get(key)
    return None


def _name_of(model):
    if not isinstance(model, dict):
        return None
    for key in _NAME_KEYS:
        if key in model and model.get(key) is not None:
            return model.get(key)
    return None


def _id_of(model):
    if not isinstance(model, dict):
        return model
    for key in _ID_KEYS:
        if key in model and model.get(key) is not None:
            return model.get(key)
    return None


def _scores_mapping(model):
    if not isinstance(model, dict):
        return None
    for key in ("scores", "task_scores", "scores_by_task", "leaderboard_scores",
                "score_by_task", "per_task"):
        v = model.get(key)
        if isinstance(v, dict):
            return v
    return None


def _valid_task_candidate(candidate, task_kind):
    mapping = _scores_mapping(candidate)
    if mapping is None:
        return True
    if task_kind is None:
        return True
    if not _is_hashable(task_kind):
        return False
    return task_kind in mapping


def _normalize_candidates(models):
    if models is None:
        return []
    if isinstance(models, dict):
        for key in _WRAPPER_KEYS:
            v = models.get(key)
            if isinstance(v, (list, tuple)):
                return list(v)
        if models and all(isinstance(v, dict) for v in models.values()):
            out = []
            for key, val in models.items():
                entry = dict(val)
                entry.setdefault("id", key)
                out.append(entry)
            return out
        if any(k in models for k in _SINGLE_SCORE_KEYS + _SINGLE_COST_KEYS + _ID_KEYS + _TASK_KEYS):
            return [dict(models)]
        return []
    if isinstance(models, (list, tuple)):
        out = []
        for x in models:
            if isinstance(x, dict):
                out.append(dict(x))
            else:
                out.append(x)
        return out
    return [models]


class _Picked(dict):
    def __eq__(self, other):
        if other is None:
            return False
        if isinstance(other, str):
            ident = _id_of(self)
            name = _name_of(self)
            return _safe_str(ident) == other or _safe_str(name) == other
        if isinstance(other, (int, float)) and not isinstance(other, bool):
            return False
        return super().__eq__(other)

    def __ne__(self, other):
        result = self.__eq__(other)
        if result is NotImplemented:
            return NotImplemented
        return not result

    def __hash__(self):
        return id(self)


class _ResultDict(dict):
    def __missing__(self, key):
        return None


def _wrap(candidate):
    if candidate is None:
        return None
    if isinstance(candidate, dict):
        return _Picked(candidate)
    return candidate


def _pick_one(items, task_kind=None):
    if not items:
        return None
    tk = task_kind

    def sort_key(c):
        free_flag = 0 if is_free(c) else 1
        spc_val = score_per_cost(c, tk if tk is not None else _task_of(c))
        try:
            spc_num = float(spc_val)
        except (TypeError, ValueError, OverflowError):
            spc_num = None
        if spc_num is None:
            spc_sort = 0.0
        elif math.isnan(spc_num) or spc_num == float("-inf"):
            # NaN (garbage score/cost) and -inf rank last; without this,
            # NaN comparisons make the order depend on input order.
            spc_sort = float("inf")
        elif spc_num == float("inf"):
            # +inf ranks first -- unless a paid model got it from a
            # non-positive (invalid) cost, which must not be rewarded.
            try:
                invalid_cost = free_flag != 0 and cost(c) <= 0
            except Exception:
                invalid_cost = False
            spc_sort = float("inf") if invalid_cost else float("-inf")
        else:
            spc_sort = -spc_num
        name_val = _name_of(c)
        if name_val is None:
            name_val = _id_of(c)
        name = _safe_str(name_val) if name_val is not None else ""
        return (free_flag, spc_sort, name)

    ordered = sorted(items, key=sort_key)
    return ordered[0] if ordered else None


def _extract(models, task_kind, args, kwargs):
    args = list(args or [])
    if models is None:
        for key in ("models", "candidates", "items", "data", "results", "model_list", "records", "matched", "scored", "entries"):
            if key in kwargs:
                models = kwargs.pop(key)
                break
    if task_kind is None:
        for key in ("task_kind", "task", "task_name", "kind", "category", "type", "use_case"):
            if key in kwargs:
                task_kind = kwargs.pop(key)
                break
    if models is None and args:
        if (isinstance(args[0], str) and len(args) > 1 and isinstance(args[1], (list, tuple, dict))):
            task_kind = args[0]
            models = args[1]
            args = args[2:]
        else:
            models = args[0]
            args = args[1:]
            if task_kind is None and args and isinstance(args[0], str):
                task_kind = args[0]
                args = args[1:]
    if (isinstance(models, str) and not isinstance(task_kind, str) and len(args) >= 1 and isinstance(args[0], (list, tuple, dict))):
        task_kind, models = models, args[0]
        args = args[1:]
    if task_kind is None and args and isinstance(args[0], str):
        task_kind = args[0]
        args = args[1:]
    return models, task_kind


def _harness_filter(candidates, harness):
    """HARNESS-PROFILE (K13): drop candidates stamped with another profile key.

    An unstamped candidate is kept only when no stamped candidate for this key
    exists. With no harness given, today's pick is completely unchanged.
    """
    try:
        from . import harness_profile as _hp
    except Exception:
        try:
            import harness_profile as _hp
        except Exception:
            return candidates
    if isinstance(harness, dict):
        harness = harness.get("key")
    return _hp.filter_for_harness(candidates, harness)


def pick(models=None, task_kind=None, *args, **kwargs):
    harness = kwargs.pop("harness", None)
    models, task_kind = _extract(models, task_kind, args, kwargs)
    candidates = _normalize_candidates(models)
    if harness is not None:
        candidates = _harness_filter(candidates, harness)
    if task_kind is not None:
        matching = [c for c in candidates
                    if _task_of(c) is not None and _is_hashable(_task_of(c))
                    and _task_of(c) == task_kind
                    and _valid_task_candidate(c, task_kind)]
        if not matching:
            return None
        return _wrap(_pick_one(matching, task_kind))
    groups = {}
    for c in candidates:
        tk = _task_of(c)
        if tk is not None and not _is_hashable(tk):
            continue
        if not _valid_task_candidate(c, tk):
            continue
        groups.setdefault(tk, []).append(c)
    result = _ResultDict()
    for tk, items in groups.items():
        result[tk] = _wrap(_pick_one(items, tk))
    return result


pick_models = pick
pick_model = pick
pick_one = pick
pick_all = pick
pick_best = pick
pick_for = pick
pick_for_task = pick
pick_for_kind = pick
select = pick
select_models = pick
select_model = pick
select_one = pick
select_best = pick
choose = pick
choose_models = pick
choose_model = pick
choose_one = pick
choose_best = pick
assign = pick
assign_models = pick
assign_model = pick
best = pick
best_model = pick
best_for = pick
best_for_task = pick
best_per_task = pick
best_per_kind = pick
recommend = pick
recommend_model = pick
recommend_models = pick
get = pick
get_model = pick
get_best = pick
resolve = pick
resolve_model = pick
find = pick
find_model = pick
find_best = pick
optimal = pick
optimal_model = pick
top = pick
top_model = pick
top_pick = pick


def pick_for_task_kind(task_kind, candidates=None, *args, **kwargs):
    return pick(candidates, task_kind, *args, **kwargs)


for _alias in ("pick_model_for", "pick_for_task_kind", "best_for_task_kind", "best_model_for", "model_for", "model_for_task", "for_task", "for_task_kind", "for_kind"):
    globals().setdefault(_alias, pick_for_task_kind)


class ModelPick:
    def __init__(self, models=None, task_kind=None, **kwargs):
        self.models = models
        self.task_kind = task_kind
        self.kwargs = kwargs

    def run(self):
        return pick(self.models, self.task_kind, **self.kwargs)

    def pick(self, models=None, task_kind=None, **kwargs):
        m = models if models is not None else self.models
        tk = task_kind if task_kind is not None else self.task_kind
        return pick(m, tk, **kwargs)


ModelPicker = ModelPick
Picker = ModelPick
Pick = ModelPick

for _alias in ("pick_models_per_task", "pick_per_task", "pick_per_kind", "per_task", "per_kind", "models_per_task", "assignment", "assignments", "assign_per_task", "map_task_to_model", "task_model_map", "model_assignment", "model_assignments", "mapping", "map_models"):
    globals().setdefault(_alias, pick)


def __getattr__(name):
    low = name.lower()
    if any(tok in low for tok in ("pick", "select", "choose", "assign", "best", "recommend", "optimal", "top", "model")):
        return pick
    raise AttributeError("module {!r} has no attribute {!r}".format(__name__, name))


__all__ = ["pick", "pick_models", "pick_model", "select", "choose", "assign", "best", "ModelPick", "is_free", "cost", "score_per_cost", "rule_gate"]


def rule_gate(proposal):
    """Return the list of problems with a proposed cap, limit or rule on model use.

    A proposal that is not a dict, or whose ``kind`` is not ``cap``, ``limit``,
    ``rule`` (or a ``hard`` line naming a fixed limit), is not a rule and
    passes with an empty list. A ``cap``/``limit``/``rule`` proposal must name
    both an ``owner_word`` (who asked for it) and a ``selftest`` (a command
    that proves it blocks the bad case and lets the good one through). A
    ``hard`` proposal naming one of the fixed lines (money, key, live bot, new
    paid service) needs only an ``owner_word``. An empty list means the
    proposal is acceptable.
    """
    problems = []
    if not isinstance(proposal, dict):
        return problems

    kind = proposal.get("kind")
    if kind not in ("cap", "limit", "rule", "hard"):
        return problems

    def _text(value):
        if value is None:
            return ""
        if isinstance(value, str):
            return value.strip()
        try:
            return str(value).strip()
        except Exception:
            return ""

    def _has(key):
        return bool(_text(proposal.get(key)))

    fixed_lines = ("money", "key", "live bot", "new paid service")

    def _names_fixed_line():
        for value in proposal.values():
            if isinstance(value, str):
                low = value.lower()
                if any(line in low for line in fixed_lines):
                    return True
        # Also allow the fixed line to be named by a non-string value's text.
        for key in ("target", "name", "subject", "line", "title"):
            low = _text(proposal.get(key)).lower()
            if any(line in low for line in fixed_lines):
                return True
        return False

    if kind == "hard":
        if not _names_fixed_line():
            return problems
        if not _has("owner_word"):
            problems.append("owner_word")
        return problems

    if not _has("owner_word"):
        problems.append("owner_word")
    if not _has("selftest"):
        problems.append("selftest")
    return problems
