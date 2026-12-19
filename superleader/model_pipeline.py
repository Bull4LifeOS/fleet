"""superleader.model_pipeline - chain public model data into per-task picks.

One call, :func:`assign`, wires together the five landed steps so a lead
does not have to hand-wire them:

1. ``models_dev.read`` flattens a models.dev ``api.json`` source,
2. ``leaderboard.parse`` turns a leaderboard source into
   ``{model: {task_kind: score}}``,
3. ``model_match.match`` joins models to leaderboard scores (unmatched
   models are kept, flagged by the absence of a match),
4. ``model_score.score_models`` values each matched model per task kind
   by score per cost (a free model's value is internally infinite),
5. ``model_pick.pick`` chooses one winner per task kind, and
6. when a task kind has a constraint, ``model_filter.filter_candidates``
   drops the candidates that fail it before step 5 picks.

The public result is deliberately plain and JSON-safe: assignments are
model id strings (or ``None`` when no candidate covers a task kind), never
the picked model dicts, whose score-per-cost would be ``inf`` for a free
winner and would break ``json.dumps(..., allow_nan=False)``.
"""

from collections.abc import Mapping

try:
    from . import (
        harness_profile,
        leaderboard,
        model_filter,
        model_match,
        model_pick,
        model_score,
        models_dev,
    )
except ImportError:  # pragma: no cover - direct module use
    try:
        import harness_profile
    except Exception:  # pragma: no cover
        harness_profile = None
    import leaderboard
    import model_filter
    import model_match
    import model_pick
    import model_score
    import models_dev

__all__ = ["assign", "run", "assign_models"]


def _hp():
    """Return the harness_profile module, importing lazily if needed."""
    global harness_profile
    if harness_profile is None:
        try:
            from . import harness_profile as _mod
        except Exception:  # pragma: no cover - direct module use
            try:
                import harness_profile as _mod
            except Exception:
                _mod = None
        harness_profile = _mod
    return harness_profile


# The only per-task-kind constraint keys assign forwards to model_filter.
_CONSTRAINT_KEYS = (
    "require_modality",
    "min_context",
    "max_cost",
    "free_only",
    "min_score",
)

# Score-mapping keys attached by model_match (in preference order). The
# "leaderboard" alias model_match also attaches is intentionally not used
# here: it holds the raw entry (id/name included), not just scores.
_SCORE_KEYS = (
    "scores",
    "task_scores",
    "leaderboard_scores",
    "scores_by_task",
    "score_by_task",
    "per_task",
)

_ID_KEYS = ("model_id", "id", "canonical_id", "model", "name")


def _model_id(model):
    """Return the model's id string, or None when it has no usable id."""
    if not isinstance(model, dict):
        return None
    for key in _ID_KEYS:
        try:
            value = model.get(key)
            if value is not None and value != "":
                return str(value)
        except Exception:
            # A hostile id value (raising __eq__/__str__) is skipped,
            # not allowed to crash the whole pipeline.
            continue
    return None


def _is_numeric(value):
    """True when *value* can be read as a number (bool does not count)."""
    if isinstance(value, bool):
        return False
    if isinstance(value, (int, float)):
        try:
            float(value)
        except (OverflowError, TypeError, ValueError):
            # e.g. 10**400: a number in name, but float() downstream
            # would raise OverflowError, so it is not usable here.
            return False
        return True
    if isinstance(value, str):
        try:
            float(value)
        except (OverflowError, TypeError, ValueError):
            return False
        return True
    return False


def _safe_str(value):
    """Return str(*value*), or None when that conversion itself fails."""
    try:
        return str(value)
    except Exception:
        return None


def _scores_mapping(model):
    """Return the per-task score mapping on *model*, or None."""
    if not isinstance(model, dict):
        return None
    for key in _SCORE_KEYS:
        value = model.get(key)
        if isinstance(value, dict):
            return value
    return None


def _has_task_score(candidate, task_kind):
    """True when *candidate* really carries a score for *task_kind*.

    Scoring falls back to a lone overall score when a task kind is absent,
    so presence in the score mapping is the authoritative check; the
    fallback is only used when there is no mapping at all.
    """
    if not isinstance(candidate, dict):
        return False
    mapping = _scores_mapping(candidate)
    if mapping is not None:
        try:
            return task_kind in mapping and _is_numeric(mapping.get(task_kind))
        except Exception:
            # e.g. an unhashable task_kind; no usable score, not a crash.
            return False
    return candidate.get("raw_score") is not None


def _dedupe(ids):
    """De-duplicate ids preserving order, dropping None entries."""
    seen = set()
    out = []
    for value in ids or []:
        if value is None:
            continue
        try:
            if value in seen:
                continue
            seen.add(value)
        except TypeError:
            # Unhashable values cannot go in the set; fall back to a
            # linear scan of what has been kept so far.
            try:
                if value in out:
                    continue
            except Exception:
                pass
        except Exception:
            continue
        out.append(value)
    return out


def _sanitised_board(board):
    """Copy *board* without scores ``float()`` cannot handle.

    The matcher converts scores with ``float()``; a huge int such as
    ``10**400`` would raise OverflowError there and lose every other
    assignment. Dropping just that score leaves its task unassigned.
    """
    cleaned = {}
    for model_id, scores in board.items():
        if isinstance(scores, dict):
            cleaned[model_id] = {
                task: score
                for task, score in scores.items()
                if _is_numeric(score)
            }
        else:
            cleaned[model_id] = scores
    return cleaned


def _constraints_by_kind(constraints):
    """Validate *constraints* and key it by task kind.

    An unknown constraint key or a per-kind value that is not a mapping is a
    caller error, so it raises ``ValueError`` naming the task kind and the
    bad key before the pipeline reads or picks anything.
    """
    if constraints is None:
        return {}
    if not isinstance(constraints, Mapping):
        raise ValueError("constraints must map task kinds to constraint mappings")
    table = {}
    for task_kind, rule in constraints.items():
        task_key = _safe_str(task_kind)
        if not isinstance(rule, Mapping):
            raise ValueError(
                "constraints[%r]: task kind must map to a constraint mapping"
                % (task_key,)
            )
        checked = {}
        for key, value in rule.items():
            if key not in _CONSTRAINT_KEYS:
                raise ValueError(
                    "constraints[%r]: unknown constraint key %r"
                    % (task_key, key)
                )
            checked[key] = value
        table[task_key] = checked
    return table


def assign(models_source=None, leaderboard_source=None, *args, constraints=None,
           harness=None, **kwargs):
    """Assign one model per task kind from public model/leaderboard data.

    Args:
        models_source: a models.dev ``api.json`` source -- a parsed dict,
            a path, a JSON string, or a file-like object.
        leaderboard_source: a leaderboard source in any shape
            ``leaderboard.parse`` accepts.
        constraints: an optional mapping of task kind to a mapping with any
            of ``require_modality``, ``min_context``, ``max_cost``,
            ``free_only`` and ``min_score``. A constrained task kind drops
            the scored candidates that fail it before ``model_pick.pick``.

    Returns:
        ``{"assignments": {task_kind: model_id or None},
           "diagnostics": {...}}`` where diagnostics names the models
        that matched no leaderboard entry under ``unmatched_models``
        (also exposed as ``unmatched_model_ids`` / ``unmatched``) and each
        dropped candidate under ``rejected``. The whole result serialises
        with ``json.dumps(result, allow_nan=False)`` even when a free model
        wins, because assignments hold plain ids, not picked dicts.
    """
    constraint_table = _constraints_by_kind(constraints)

    # Accept a few natural keyword aliases without changing the
    # documented positional signature.
    if models_source is None:
        for key in ("models", "model_source", "records", "data"):
            if kwargs.get(key) is not None:
                models_source = kwargs.pop(key)
                break
    if leaderboard_source is None:
        for key in ("leaderboard", "board", "scores", "entries"):
            if kwargs.get(key) is not None:
                leaderboard_source = kwargs.pop(key)
                break
    if leaderboard_source is None and args:
        leaderboard_source = args[0]

    hp_mod = _hp()
    _fields = getattr(hp_mod, "FIELDS", ("tools_n", "compaction_trigger", "token_cap", "stop_rule", "subagents")) if hp_mod is not None else ("tools_n", "compaction_trigger", "token_cap", "stop_rule", "subagents")

    # Build a harness profile when the caller passes the five fields (either
    # as a mapping under ``harness`` or as keyword arguments) or a profile
    # already built by harness_profile.profile. A bare key string is also
    # accepted and used for filtering without stamping.
    harness_fields = {}
    for _f in _fields:
        if _f in kwargs:
            harness_fields[_f] = kwargs.pop(_f)
    prof = None
    key = None
    if hp_mod is not None:
        if len(harness_fields) == len(_fields):
            try:
                prof = hp_mod.profile(**harness_fields)
            except Exception:
                prof = None
        if prof is None and harness is not None:
            if isinstance(harness, str):
                text = harness.strip()
                key = text if text else None
            elif isinstance(harness, dict):
                if all(f in harness for f in _fields):
                    # Prefer a profile the caller already built (identity
                    # preserved for stamping) when it carries a valid key;
                    # otherwise rebuild it from the five fields.
                    if isinstance(harness.get("key"), str) and harness.get("key").strip():
                        prof = harness
                    else:
                        try:
                            prof = hp_mod.profile(**{f: harness[f] for f in _fields})
                        except Exception:
                            prof = None
                elif isinstance(harness.get("harness"), dict):
                    nested = harness["harness"]
                    if all(f in nested for f in _fields):
                        if isinstance(nested.get("key"), str) and nested.get("key").strip():
                            prof = nested
                        else:
                            try:
                                prof = hp_mod.profile(**{f: nested[f] for f in _fields})
                            except Exception:
                                prof = None
                    elif isinstance(nested.get("key"), str) and nested.get("key").strip():
                        prof = nested
                if prof is None and isinstance(harness.get("key"), str) and harness.get("key").strip():
                    prof = harness
        if prof is not None:
            try:
                key = prof.get("key") if isinstance(prof, dict) else None
                if isinstance(key, str):
                    key = key.strip() or None
            except Exception:
                key = None

    # Each delegated step is guarded separately: a failing step (a
    # directory passed as a file, non-UTF-8 bytes, a file-like whose
    # read() raises, a self-referential board, ...) degrades to "no
    # data from that step" instead of crashing the whole pipeline.
    try:
        records = models_dev.read(models_source)
    except Exception:
        records = []
    if records is None:
        records = []
    elif isinstance(records, dict):
        records = [records]
    elif isinstance(records, (list, tuple)):
        records = list(records)
    else:
        records = []

    try:
        board = leaderboard.parse(leaderboard_source)
    except Exception:
        board = {}
    if not isinstance(board, dict):
        board = {}

    try:
        matched = model_match.match(records, _sanitised_board(board))
    except Exception:
        # Matching failed: keep the models as unmatched so diagnostics
        # still name them, rather than losing them entirely.
        matched = []
        for record in records:
            if isinstance(record, dict):
                matched.append(dict(record))
            elif record is not None:
                matched.append({"id": record})
    if isinstance(matched, dict):
        matched = [matched]
    elif isinstance(matched, (list, tuple)):
        matched = list(matched)
    else:
        matched = []

    # Promote a harness stamp carried by the original record or the matched
    # leaderboard entry onto the matched model, so the pick chain can see it.
    for model in matched:
        if isinstance(model, dict) and model.get("harness") is None:
            raw = model.get("_raw")
            if isinstance(raw, dict) and raw.get("harness") is not None:
                model["harness"] = raw["harness"]
            else:
                for _entry_key in ("leaderboard_entry", "entry", "leaderboard"):
                    ent = model.get(_entry_key)
                    if isinstance(ent, dict) and ent.get("harness") is not None:
                        model["harness"] = ent["harness"]
                        break

    matched_models = []
    unmatched_ids = []
    matched_ids = []
    for model in matched:
        model_id = _model_id(model)
        if isinstance(model, dict) and model.get("matched"):
            matched_models.append(model)
            matched_ids.append(model_id)
        else:
            unmatched_ids.append(model_id)
    unmatched_ids = _dedupe(unmatched_ids)
    matched_ids = _dedupe(matched_ids)

    # Every task kind the leaderboard publishes gets an assignment slot,
    # even when no model covers it (its value is then None).
    task_kinds = set()
    if isinstance(board, dict):
        for scores in board.values():
            if isinstance(scores, dict):
                for task in scores:
                    text = _safe_str(task)
                    if text is not None:
                        task_kinds.add(text)
    for model in matched_models:
        mapping = _scores_mapping(model)
        if mapping is not None:
            for task in mapping:
                text = _safe_str(task)
                if text is not None:
                    task_kinds.add(text)
    ordered_kinds = sorted(task_kinds)

    assignments = {}
    rejected_candidates = []
    for task_kind in ordered_kinds:
        # Scoring/picking are per-task-kind: a failure for one kind
        # (e.g. a cost float() cannot handle) leaves only that kind
        # unassigned instead of losing the other assignments.
        try:
            scored = model_score.score_models(matched_models, task_kind)
        except Exception:
            scored = []
        if isinstance(scored, dict):
            scored = [scored]
        elif isinstance(scored, (list, tuple)):
            scored = list(scored)
        else:
            scored = []
        candidates = [c for c in scored if _has_task_score(c, task_kind)]

        # Harness handling for this task kind.
        task_key = key
        task_prof = prof
        disagreement = False
        hp_mod_local = _hp()
        if hp_mod_local is not None:
            # When no harness was given, derive a single shared key from any
            # stamps already present on the candidates.
            if task_prof is None and task_key is None:
                present_keys = set()
                for c in candidates:
                    try:
                        ck = hp_mod_local.key_of(c)
                    except Exception:
                        ck = None
                    if ck is not None:
                        present_keys.add(ck)
                if len(present_keys) == 1:
                    task_key = next(iter(present_keys))
                elif len(present_keys) > 1:
                    disagreement = True
            # Stamp unstamped candidates when a profile is available.
            if task_prof is not None:
                stamped = []
                for c in candidates:
                    try:
                        if hp_mod_local.key_of(c) is None:
                            stamped.append(hp_mod_local.stamp(c, task_prof))
                        else:
                            stamped.append(c)
                    except Exception:
                        stamped.append(c)
                candidates = stamped

        if disagreement:
            # Refuse to invent a winner across disagreeing harness keys.
            for c in candidates:
                rejected_candidates.append({
                    "model_id": _model_id(c),
                    "task_kind": task_kind,
                    "constraint": "harness_profile",
                    "reason": "harness_key_disagreement",
                })
            assignments[task_kind] = None
            continue

        # Manual harness filtering for diagnostics, mirroring model_pick's
        # filter so dropped candidates are named in rejected. The actual
        # filtering (and counter increment) happens in model_pick.pick via
        # the harness= argument below.
        if task_key is not None and hp_mod_local is not None and candidates:
            try:
                matching = [c for c in candidates if hp_mod_local.key_of(c) == task_key]
                if matching:
                    kept_ids = {id(c) for c in matching}
                else:
                    kept_ids = {id(c) for c in candidates if hp_mod_local.key_of(c) is None}
                dropped = [c for c in candidates if id(c) not in kept_ids]
            except Exception:
                dropped = []
            for c in dropped:
                ck = None
                try:
                    ck = hp_mod_local.key_of(c)
                except Exception:
                    ck = None
                reason = "cross_profile" if ck is not None and ck != task_key else "unstamped"
                rejected_candidates.append({
                    "model_id": _model_id(c),
                    "task_kind": task_kind,
                    "constraint": "harness_profile",
                    "reason": reason,
                })

        # Count unstamped candidates for the single-key derived case.
        if task_prof is None and task_key is not None and hp_mod_local is not None and key is None:
            unstamped_n = sum(1 for c in candidates if hp_mod_local.key_of(c) is None)
            # Only count if there are stamped candidates too (derived key).
            stamped_n = sum(1 for c in candidates if hp_mod_local.key_of(c) is not None)
            if stamped_n > 0 and unstamped_n > 0:
                try:
                    hp_mod_local.counters["unstamped_seen"] += unstamped_n
                except Exception:
                    pass

        rule = constraint_table.get(task_kind)
        if rule:
            kept, rejected = model_filter.filter_candidates(
                candidates, task_kind=task_kind, **rule
            )
            candidates = kept
            for entry in rejected:
                rejected_candidates.append({
                    "model_id": _model_id(entry.get("candidate")),
                    "task_kind": task_kind,
                    "constraint": _safe_str(entry.get("constraint")),
                    "reason": _safe_str(entry.get("reason")),
                })

        try:
            if candidates and task_key is not None:
                picked = model_pick.pick(candidates, task_kind, harness=task_key)
            else:
                picked = model_pick.pick(candidates, task_kind) if candidates else None
        except Exception:
            picked = None
        picked_id = _model_id(picked) if isinstance(picked, dict) else None
        assignments[task_kind] = picked_id

    diagnostics = {
        "unmatched_models": unmatched_ids,
        "unmatched_model_ids": unmatched_ids,
        "unmatched": unmatched_ids,
        "matched_models": matched_ids,
        "task_kinds": ordered_kinds,
        "model_count": len(matched),
        "matched_count": len(matched_ids),
        "unmatched_count": len(unmatched_ids),
        "rejected": rejected_candidates,
    }
    return {"assignments": assignments, "diagnostics": diagnostics}


# Natural aliases for callers that reach for a verb other than "assign".
run = assign
assign_models = assign
