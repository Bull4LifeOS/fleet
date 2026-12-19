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

import math

# superleader.model_score was retired (row E-model-score-retire): nothing in
# the live harness ranks with it, and this module's local cost/free/score
# fallbacks (_total_cost, _is_free, _raw_score below) already carry the
# decision when the scoring module is absent - today's missing-module path.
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
# Record fields that can hold a {task_kind: score} mapping. The local
# ``_raw_score`` fallback reads the entry matching ``task_kind`` when a
# candidate carries no single top-level ``score`` (the retired model_score
# read these; the local fallback now does the same).
_SCORE_MAPPING_FIELDS = (
    "scores", "score_by_task", "task_scores", "scores_by_task",
    "leaderboard", "ratings", "results", "metrics", "values",
    "score_per_task", "per_task",
)
# Attribute names read from record objects whose fields are not in ``__dict__``
# (slots, namedtuples): every key the accessors below may look up.
_RECORD_KEYS = tuple(dict.fromkeys(
    ("id", "name", "title", "task_kind", "task", "score", "scores", "limit",
     "modalities", "modality", "supported_modalities", "input_modalities",
     "is_free", "free", "free_model")
    + _CONTEXT_KEYS + _COST_KEYS + _WRAPPER_KEYS
))
# Real records nest a wrapper or two; anything deeper is cyclic or corrupt
# input, and bounding the walk keeps it from recursing forever.
_MAX_NESTING = 100


def _safe_get(record, key):
    """``record.get(key)`` that returns None instead of raising.

    Messy input can be a dict subclass whose accessors raise; reading such a
    record as "field missing" keeps one bad candidate from aborting the run.
    """
    try:
        return record.get(key)
    except Exception:  # noqa: BLE001
        return None


def _safe_has(record, key):
    """True when ``key in record``, False when that check itself raises."""
    try:
        return key in record
    except Exception:  # noqa: BLE001
        return False


def _as_number(value, _depth=0):
    """Return ``value`` as a float, or None when it is not a usable number.

    NaN is not usable: every comparison with it is False, so keeping it would
    let a candidate silently pass any limit. Huge integers overflow float
    conversion; they saturate to infinity with their sign instead of raising,
    which preserves their ordering against every finite limit.
    """
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        try:
            number = float(value)
        except OverflowError:
            return float("inf") if value > 0 else float("-inf")
        except Exception:  # noqa: BLE001
            return None
        return None if math.isnan(number) else number
    if isinstance(value, str):
        try:
            text = value.strip()
        except Exception:  # noqa: BLE001
            return None
        if not text:
            return None
        try:
            number = float(text)
        except Exception:  # noqa: BLE001
            return None
        return None if math.isnan(number) else number
    if isinstance(value, dict):
        if _depth >= _MAX_NESTING:
            return None
        for key in ("value", "amount", "number"):
            if _safe_has(value, key):
                parsed = _as_number(_safe_get(value, key), _depth + 1)
                if parsed is not None:
                    return parsed
    return None


def _fmt(value):
    """Format a number compactly for a rejection reason (8192.0 -> '8192')."""
    number = _as_number(value)
    if number is None:
        try:
            return "%g" % float(value)
        except Exception:  # noqa: BLE001
            try:
                return str(value)
            except Exception:  # noqa: BLE001
                return "?"
    if number.is_integer():
        return str(int(number))
    return "%g" % number


def _candidate_dicts(candidate):
    """Return the candidate dict plus any nested record dicts it wraps."""
    out = []
    if isinstance(candidate, dict):
        record = candidate
    else:
        # Best effort for record objects carrying their fields as attributes.
        # vars() fails for slots/namedtuples and can raise anything for an
        # object with a broken __dict__; fall back to reading the known
        # field names directly, skipping any that raise.
        try:
            attrs = vars(candidate)
        except Exception:  # noqa: BLE001
            attrs = None
        if isinstance(attrs, dict) and attrs:
            record = attrs
        else:
            record = {}
            for key in _RECORD_KEYS:
                try:
                    record[key] = getattr(candidate, key)
                except Exception:  # noqa: BLE001
                    continue
    if record:
        out.append(record)
        for key in _WRAPPER_KEYS:
            value = _safe_get(record, key)
            if isinstance(value, dict):
                out.append(value)
    return out


def _modalities_from(value, _depth=0):
    """Collect supported modality names (lowercase) from one modalities value.

    The walk is depth-bounded: a self-referential ``{"input": ...}`` shape
    (or any corrupt nesting past the bound) yields no modalities instead of
    recursing until Python gives up.
    """
    if _depth > _MAX_NESTING:
        return set()
    if value is None:
        return set()
    if isinstance(value, str):
        try:
            text = value.strip().lower()
        except Exception:  # noqa: BLE001
            return set()
        return {text} if text else set()
    if isinstance(value, dict):
        if _safe_has(value, "input"):
            # models.dev shape: {"input": [...], "output": [...]}. The task
            # needs an input modality, so only the input side counts.
            return _modalities_from(_safe_get(value, "input"), _depth + 1)
        found = set()
        try:
            items = list(value.items())
        except Exception:  # noqa: BLE001
            return set()
        for key, item in items:
            try:
                if item is True:
                    found.add(str(key).strip().lower())
                elif isinstance(item, (list, tuple, set)):
                    found |= _modalities_from(item, _depth + 1)
                elif isinstance(item, str) and item.strip():
                    found.add(item.strip().lower())
            except Exception:  # noqa: BLE001
                continue
        return found
    if isinstance(value, (list, tuple, set)):
        found = set()
        try:
            iterator = iter(value)
        except Exception:  # noqa: BLE001
            return set()
        try:
            for item in iterator:
                try:
                    if isinstance(item, str) and item.strip():
                        found.add(item.strip().lower())
                    elif item is not None and not isinstance(item, dict):
                        found.add(str(item).strip().lower())
                except Exception:  # noqa: BLE001
                    continue
        except Exception:  # noqa: BLE001
            pass
        return found
    return set()


def _modalities_of(candidate):
    """All input modalities recorded for ``candidate`` (empty when missing)."""
    found = set()
    for record in _candidate_dicts(candidate):
        for key in ("modalities", "modality", "supported_modalities", "input_modalities"):
            if _safe_has(record, key):
                found |= _modalities_from(_safe_get(record, key))
    found.discard("")
    return found


def _required_modalities(require_modality):
    """Normalize ``require_modality`` (a name or names) to a lowercase list.

    Any failure to read it (a raising ``__str__``, an iterable that raises)
    means no modality was usable, so the constraint is dropped rather than
    aborting the filter run.
    """
    try:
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
    except Exception:  # noqa: BLE001
        return []


def _context_of(candidate):
    """The candidate's context limit in tokens, or None when not recorded."""
    for record in _candidate_dicts(candidate):
        for key in _CONTEXT_KEYS:
            if _safe_has(record, key):
                parsed = _as_number(_safe_get(record, key))
                if parsed is not None:
                    return parsed
        limit = _safe_get(record, "limit")
        if isinstance(limit, dict):
            for key in _LIMIT_CONTEXT_KEYS:
                if _safe_has(limit, key):
                    parsed = _as_number(_safe_get(limit, key))
                    if parsed is not None:
                        return parsed
        elif limit is not None:
            parsed = _as_number(limit)
            if parsed is not None:
                return parsed
    return None


def _total_cost(candidate):
    """Combined input-plus-output cost (model_score, with a small fallback).

    The delegated result goes through ``_as_number``: a cost source that
    returns NaN, a non-number or an unconvertible value falls through to the
    local fallback instead of poisoning the max-cost comparison.
    """
    if _model_score is not None:
        try:
            parsed = _as_number(_model_score.cost(candidate))
        except Exception:  # noqa: BLE001
            parsed = None
        if parsed is not None:
            return parsed
    for record in _candidate_dicts(candidate):
        cost = _safe_get(record, "cost")
        if isinstance(cost, dict):
            total = 0.0
            for key in ("input", "output"):
                parsed = _as_number(_safe_get(cost, key))
                if parsed is not None:
                    total += parsed
            # inf + -inf components sum to NaN; an unreadable cost is
            # unbounded, not zero, so it cannot slip under a budget.
            return float("inf") if math.isnan(total) else total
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
        _safe_has(record, key) and _safe_get(record, key) is not None
        for record in dicts
        for key in _COST_KEYS
    )
    if not has_cost:
        for record in dicts:
            for key in ("is_free", "free", "free_model"):
                value = _safe_get(record, key)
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
        # A task-kind score mapping (``scores``/``task_scores``/...) wins
        # over the single top-level score, as the delegated scorer did. A
        # mapping value is only a score when it is a plain number, never a
        # nested dict/list; an unhashable task_kind must not crash the walk.
        if task_kind is not None:
            for field in _SCORE_MAPPING_FIELDS:
                mapping = _safe_get(record, field)
                if not isinstance(mapping, dict):
                    continue
                try:
                    value = mapping.get(task_kind)
                except Exception:  # noqa: BLE001 - unhashable/evil task kind
                    continue
                if value is not None and not isinstance(value, (dict, list)):
                    parsed = _as_number(value)
                    if parsed is not None:
                        return parsed
        parsed = _as_number(_safe_get(record, "score"))
        if parsed is not None:
            return parsed
    return None


def _as_list(candidates):
    """Normalize the candidates argument to a list without reordering it.

    A generic iterable that raises part-way through yields the items read
    so far instead of aborting the whole filter run.
    """
    if candidates is None:
        return []
    if isinstance(candidates, dict):
        looks_like_candidate = any(
            _safe_has(candidates, key)
            for key in ("id", "name", "score", "cost", "modalities",
                        "context_limit", "task_kind")
        )
        if not looks_like_candidate:
            for key in ("candidates", "models", "items", "data", "results",
                        "matched", "scored", "records"):
                value = _safe_get(candidates, key)
                if isinstance(value, (list, tuple)):
                    try:
                        return list(value)
                    except Exception:  # noqa: BLE001
                        return []
        return [candidates]
    if isinstance(candidates, (list, tuple)):
        try:
            return list(candidates)
        except Exception:  # noqa: BLE001
            return []
    if not isinstance(candidates, (str, bytes)):
        try:
            is_iterable = hasattr(candidates, "__iter__")
        except Exception:  # noqa: BLE001
            is_iterable = False
        if is_iterable:
            collected = []
            try:
                for item in candidates:
                    collected.append(item)
            except Exception:  # noqa: BLE001
                pass
            return collected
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


def _first_active_constraint(required_modalities, min_context, max_cost,
                             free_only, min_score):
    """First constraint that is actually set, in ``_first_failure`` order."""
    if required_modalities:
        return "modality"
    if min_context is not None:
        return "context_limit"
    if max_cost is not None:
        return "cost"
    if free_only:
        return "free_only"
    if min_score is not None:
        return "min_score"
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
    try:
        free_only_value = bool(free_only)
    except Exception:  # noqa: BLE001 - a raising __bool__ sets no constraint
        free_only_value = False

    kept = []
    rejected = []
    for candidate in _as_list(candidates):
        try:
            failure = _first_failure(
                candidate,
                task_kind=task_kind,
                required_modalities=required,
                min_context=min_context_value,
                max_cost=max_cost_value,
                free_only=free_only_value,
                min_score=min_score_value,
            )
        except Exception:  # noqa: BLE001
            # Last resort for a candidate that defeats every accessor above:
            # reject it under the first set constraint instead of aborting
            # the whole run; with no constraint set there is nothing to fail.
            constraint = _first_active_constraint(
                required, min_context_value, max_cost_value,
                free_only_value, min_score_value,
            )
            failure = None if constraint is None else (
                constraint, "%s: candidate could not be checked" % constraint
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
