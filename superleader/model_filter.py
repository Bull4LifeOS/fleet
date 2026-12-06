"""superleader.model_filter - drop candidates that fail a task's constraints.

Why this runs before ``model_pick.pick``: picking ranks free models first, so
a free model with too little context (or without the modality the task needs)
would otherwise win outright and only fail once the work starts. Filtering
first keeps the kept list directly usable by ``model_pick.pick`` unchanged.

Constraints are read from the landed record shapes: ``modalities`` and
``context_limit`` (or ``limit.context``) from ``superleader.models_dev``, and
combined input-plus-output cost, the free flag and the raw score from
``superleader.model_score``. A missing context or modality field fails only
when that constraint is set; unconstrained candidates are always kept.
"""

from __future__ import annotations

try:
    from . import model_score as _model_score
except Exception:  # noqa: BLE001 - allow running as a top-level module too
    try:
        import model_score as _model_score  # type: ignore[no-redef]
    except Exception:  # noqa: BLE001
        _model_score = None

_WRAPPER_KEYS = ("model", "data", "record", "entry", "candidate", "info", "meta", "matched")
_CONTEXT_KEYS = (
    "context_limit", "context_window", "max_context", "context",
    "context_length", "max_tokens", "max_input_tokens",
)
_LIMIT_CONTEXT_KEYS = (
    "context", "context_limit", "max_context", "context_window",
    "tokens", "max_tokens", "context_length",
)
_COST_KEYS = (
    "cost", "costs", "input_cost", "output_cost", "cost_input",
    "cost_output", "input", "output", "price", "total_cost",
)


def _as_number(value):
    """Return ``value`` as a float, or None when it is not a usable number."""
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        return float(value)
    if isinstance(value, str):
        text = value.strip()
        if not text:
            return None
        try:
            return float(text)
        except ValueError:
            return None
    if isinstance(value, dict):
        for key in ("value", "amount", "number"):
            if key in value:
                parsed = _as_number(value[key])
                if parsed is not None:
                    return parsed
    return None


def _fmt(value):
    """Format a number compactly for a rejection reason (8192.0 -> '8192')."""
    number = float(value)
    if number.is_integer():
        return str(int(number))
    return "%g" % number


def _candidate_dicts(candidate):
    """Return the candidate dict plus any nested record dicts it wraps."""
    out = []
    if isinstance(candidate, dict):
        out.append(candidate)
        for key in _WRAPPER_KEYS:
            value = candidate.get(key)
            if isinstance(value, dict):
                out.append(value)
    else:
        # Best effort for record objects carrying their fields as attributes.
        try:
            attrs = vars(candidate)
        except TypeError:
            attrs = None
        if isinstance(attrs, dict) and attrs:
            out.append(attrs)
    return out


def _modalities_from(value):
    """Collect supported modality names (lowercase) from one modalities value."""
    if value is None:
        return set()
    if isinstance(value, str):
        text = value.strip().lower()
        return {text} if text else set()
    if isinstance(value, dict):
        if "input" in value:
            # models.dev shape: {"input": [...], "output": [...]}. The task
            # needs an input modality, so only the input side counts.
            return _modalities_from(value.get("input"))
        found = set()
        for key, item in value.items():
            if item is True:
                found.add(str(key).strip().lower())
            elif isinstance(item, (list, tuple, set)):
                found |= _modalities_from(item)
            elif isinstance(item, str) and item.strip():
                found.add(item.strip().lower())
        return found
    if isinstance(value, (list, tuple, set)):
        found = set()
        for item in value:
            if isinstance(item, str) and item.strip():
                found.add(item.strip().lower())
            elif item is not None and not isinstance(item, dict):
                found.add(str(item).strip().lower())
        return found
    return set()


def _modalities_of(candidate):
    """All input modalities recorded for ``candidate`` (empty when missing)."""
    found = set()
    for record in _candidate_dicts(candidate):
        for key in ("modalities", "modality", "supported_modalities", "input_modalities"):
            if key in record:
                found |= _modalities_from(record.get(key))
    found.discard("")
    return found


def _required_modalities(require_modality):
    """Normalize ``require_modality`` (a name or names) to a lowercase list."""
    if require_modality is None:
        return []
    if isinstance(require_modality, str):
        text = require_modality.strip().lower()
        return [text] if text else []
    if isinstance(require_modality, (list, tuple, set)):
        required = []
        for item in require_modality:
            if isinstance(item, str) and item.strip():
                required.append(item.strip().lower())
        return required
    text = str(require_modality).strip().lower()
    return [text] if text else []


def _context_of(candidate):
    """The candidate's context limit in tokens, or None when not recorded."""
    for record in _candidate_dicts(candidate):
        for key in _CONTEXT_KEYS:
            if key in record:
                parsed = _as_number(record.get(key))
                if parsed is not None:
                    return parsed
        limit = record.get("limit")
        if isinstance(limit, dict):
            for key in _LIMIT_CONTEXT_KEYS:
                if key in limit:
                    parsed = _as_number(limit.get(key))
                    if parsed is not None:
                        return parsed
        elif limit is not None:
            parsed = _as_number(limit)
            if parsed is not None:
                return parsed
    return None


def _total_cost(candidate):
    """Combined input-plus-output cost (model_score, with a small fallback)."""
    if _model_score is not None:
        try:
            return float(_model_score.cost(candidate))
        except Exception:  # noqa: BLE001
            pass
    for record in _candidate_dicts(candidate):
        cost = record.get("cost")
        if isinstance(cost, dict):
            total = 0.0
            for key in ("input", "output"):
                parsed = _as_number(cost.get(key))
                if parsed is not None:
                    total += parsed
            return total
        parsed = _as_number(cost)
        if parsed is not None:
            return parsed
    return 0.0


def _is_free(candidate):
    """True when both input and output cost are zero.

    Defers to ``model_score.is_free``; an explicit free flag is honoured only
    when the candidate carries no cost information at all.
    """
    dicts = _candidate_dicts(candidate)
    has_cost = any(
        key in record and record.get(key) is not None
        for record in dicts
        for key in _COST_KEYS
    )
    if not has_cost:
        for record in dicts:
            for key in ("is_free", "free", "free_model"):
                value = record.get(key)
                if isinstance(value, bool):
                    return value
                if isinstance(value, int) and value in (0, 1):
                    return bool(value)
    if _model_score is not None:
        try:
            return bool(_model_score.is_free(candidate))
        except Exception:  # noqa: BLE001
            pass
    return _total_cost(candidate) == 0.0


def _raw_score(candidate, task_kind):
    """Raw score for ``task_kind`` via model_score, or None when unrecorded."""
    if _model_score is not None:
        try:
            raw = _model_score.raw_score(candidate, task_kind)
        except Exception:  # noqa: BLE001
            raw = None
        parsed = _as_number(raw)
        if parsed is not None:
            return parsed
    for record in _candidate_dicts(candidate):
        parsed = _as_number(record.get("score"))
        if parsed is not None:
            return parsed
    return None


def _as_list(candidates):
    """Normalize the candidates argument to a list without reordering it."""
    if candidates is None:
        return []
    if isinstance(candidates, dict):
        looks_like_candidate = any(
            key in candidates
            for key in ("id", "name", "score", "cost", "modalities",
                        "context_limit", "task_kind")
        )
        if not looks_like_candidate:
            for key in ("candidates", "models", "items", "data", "results",
                        "matched", "scored", "records"):
                value = candidates.get(key)
                if isinstance(value, (list, tuple)):
                    return list(value)
        return [candidates]
    if isinstance(candidates, (list, tuple)):
        return list(candidates)
    if not isinstance(candidates, (str, bytes)) and hasattr(candidates, "__iter__"):
        return list(candidates)
    return [candidates]


def _first_failure(candidate, task_kind, required_modalities, min_context,
                   max_cost, free_only, min_score):
    """Return ``(constraint, reason)`` for the first failed constraint, or None.

    One reason per rejected candidate keeps the output short; checks run in
    signature order so the reported constraint is deterministic.
    """
    if required_modalities:
        supported = _modalities_of(candidate)
        missing = [name for name in required_modalities if name not in supported]
        if missing:
            names = ", ".join("'%s'" % name for name in missing)
            if not supported:
                return "modality", (
                    "modality: no modalities recorded; requires %s" % names
                )
            return "modality", "modality: requires %s" % names

    if min_context is not None:
        context = _context_of(candidate)
        if context is None:
            return "context_limit", (
                "context_limit: no context limit recorded; "
                "requires at least %s" % _fmt(min_context)
            )
        if context < min_context:
            return "context_limit", (
                "context_limit: %s below required minimum %s"
                % (_fmt(context), _fmt(min_context))
            )

    if max_cost is not None:
        total = _total_cost(candidate)
        if total > max_cost:
            return "cost", (
                "cost: combined input-plus-output cost %s exceeds max_cost %s"
                % (_fmt(total), _fmt(max_cost))
            )

    if free_only and not _is_free(candidate):
        return "free_only", "free_only: candidate is not free"

    if min_score is not None:
        raw = _raw_score(candidate, task_kind)
        if raw is None:
            # model_score treats a missing raw score as 0, so only a
            # positive minimum rejects a scoreless candidate.
            if min_score > 0:
                return "min_score", (
                    "min_score: no raw score recorded; requires at least %s"
                    % _fmt(min_score)
                )
        elif raw < min_score:
            return "min_score", (
                "min_score: raw score %s below minimum %s"
                % (_fmt(raw), _fmt(min_score))
            )

    return None


def filter_candidates(candidates, task_kind=None, require_modality=None,
                      min_context=None, max_cost=None, free_only=False,
                      min_score=None):
    """Split ``candidates`` into ``(kept, rejected)`` by task constraints.

    ``kept`` preserves the input order and can be passed straight to
    ``model_pick.pick``. Each rejected entry is a dict with the original
    ``candidate``, the failed ``constraint`` name and a short ``reason``
    naming that constraint. ``task_kind`` does not filter by itself; it only
    selects the per-task raw score used for ``min_score``. Boundary values
    pass: context, cost and score exactly at their limits are kept.
    """
    required = _required_modalities(require_modality)
    min_context_value = _as_number(min_context) if min_context is not None else None
    max_cost_value = _as_number(max_cost) if max_cost is not None else None
    min_score_value = _as_number(min_score) if min_score is not None else None

    kept = []
    rejected = []
    for candidate in _as_list(candidates):
        failure = _first_failure(
            candidate,
            task_kind=task_kind,
            required_modalities=required,
            min_context=min_context_value,
            max_cost=max_cost_value,
            free_only=bool(free_only),
            min_score=min_score_value,
        )
        if failure is None:
            kept.append(candidate)
        else:
            constraint, reason = failure
            rejected.append({
                "candidate": candidate,
                "constraint": constraint,
                "reason": reason,
            })
    return kept, rejected


__all__ = ["filter_candidates"]
