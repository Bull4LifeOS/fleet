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

import codecs
import json
import math
import numbers
import os
from collections.abc import Mapping
from pathlib import Path

try:
    from . import (
        harness_profile,
        leaderboard,
        model_filter,
        model_match,
        model_pick,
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

__all__ = ["assign", "run", "assign_models"]


# --- in-module models.dev reader (retired superleader.models_dev) -----------
# Row E-model-score-retire retired the pair superleader.models_dev and
# superleader.model_score: nothing in the live harness imports them. assign()
# still needs a reader and a scorer, so both live here as this module's own
# steps (``models_dev.read`` / ``model_score.score_models``). The helpers
# below are the retired modules' logic kept verbatim (namespaced) so
# assign()'s results are unchanged.

_MD_PATH_KEYS = (
    "path", "file", "filename", "filepath", "file_path", "source", "src",
    "input", "location", "where", "api", "api_path", "json", "json_path",
    "models", "models_path", "models_file", "data_path", "data_file",
)
_MD_DATA_KEYS = (
    "data", "content", "text", "raw", "body", "json", "payload", "value",
    "obj", "object", "records", "result", "results", "api", "api_json",
)

# Byte-order marks a models.dev file can start with, longest first: the
# UTF-32 little-endian BOM begins with the UTF-16 one, so order matters.
_MD_BOM_ENCODINGS = (
    (codecs.BOM_UTF32_LE, "utf-32-le"),
    (codecs.BOM_UTF32_BE, "utf-32-be"),
    (codecs.BOM_UTF8, "utf-8"),
    (codecs.BOM_UTF16_LE, "utf-16-le"),
    (codecs.BOM_UTF16_BE, "utf-16-be"),
)


def _md_decode_bytes(data):
    """Decode raw file bytes into text, tolerating a BOM and bad bytes."""
    raw = bytes(data)
    for bom, encoding in _MD_BOM_ENCODINGS:
        if raw.startswith(bom):
            return raw[len(bom):].decode(encoding, errors="replace")
    return raw.decode("utf-8", errors="replace")


class _MDModelRecord(dict):
    """A flat model record that also allows attribute access."""

    def __getattr__(self, name):
        try:
            return self[name]
        except KeyError as exc:
            raise AttributeError(name) from exc

    def __setattr__(self, name, value):
        if name.startswith("_"):
            super().__setattr__(name, value)
        else:
            self[name] = value


def _md_is_path_like(value):
    return isinstance(value, (str, Path, os.PathLike))


def _md_coerce_path(value):
    if isinstance(value, Path):
        return value
    if isinstance(value, (str, os.PathLike)):
        return Path(value)
    if isinstance(value, dict):
        for key in ("path", "file", "filename", "filepath", "file_path", "source",
                    "location", "target", "destination"):
            if key in value and value.get(key) is not None:
                return _md_coerce_path(value[key])
    return Path(str(value))


def _md_path_candidates(path):
    """Paths to try for one caller path: the literal one first, then Windows-normal."""
    text = os.fspath(path)
    if isinstance(text, (bytes, bytearray)):
        text = os.fsdecode(bytes(text))
    candidates = [Path(text)]
    if os.name != "nt" and "\\" in text:
        normalized = text.replace("\\", "/")
        if normalized.startswith("//"):
            # UNC root: \\server\share -> server/share, relative, not absolute.
            normalized = normalized.lstrip("/")
        if normalized and normalized != text:
            candidates.append(Path(normalized))
    return candidates


def _md_read_text(source):
    """Return the text of ``source``, or None when it cannot be read.

    Every I/O failure a caller can hand over -- a file-like object that
    raises mid-read, a path that is a directory, a file with no read
    permission, bytes that are not UTF-8 -- is answered with None so the
    caller gets no records instead of a traceback.
    """
    if hasattr(source, "read"):
        try:
            data = source.read()
        except Exception:
            return None
        if data is None:
            return None
        if isinstance(data, (bytes, bytearray)):
            return _md_decode_bytes(data)
        return data
    if isinstance(source, (bytes, bytearray)):
        return _md_decode_bytes(source)
    if isinstance(source, str):
        # A JSON document passed directly is parsed as data, not as a path.
        text = source.lstrip("\ufeff")
        stripped = text.lstrip()
        if stripped.startswith("{") or stripped.startswith("["):
            return text
        for candidate in _md_path_candidates(text):
            try:
                if not candidate.exists():
                    continue
                return _md_decode_bytes(candidate.read_bytes())
            except (OSError, ValueError):
                continue
        return source
    if isinstance(source, (Path, os.PathLike)):
        path = source if isinstance(source, Path) else Path(source)
        for candidate in _md_path_candidates(path):
            try:
                return _md_decode_bytes(candidate.read_bytes())
            except (OSError, ValueError):
                continue
        return None
    return source


def _md_bundle_path(value):
    """Return the path a source-bundle dict points at, else None."""
    if not isinstance(value, dict):
        return None
    if any(isinstance(item, (dict, list)) for item in value.values()):
        return None
    for key in _MD_PATH_KEYS:
        candidate = value.get(key)
        if isinstance(candidate, (str, os.PathLike)) and candidate:
            return candidate
    return None


def _md_parse_data(source):
    if source is None:
        return None
    if isinstance(source, (dict, list)):
        bundle = _md_bundle_path(source)
        if bundle is not None:
            return _md_parse_data(bundle)
        return source
    if isinstance(source, (str, Path, os.PathLike, bytes, bytearray)) or hasattr(source, "read"):
        text = _md_read_text(source)
        if isinstance(text, (dict, list)):
            return text
        if text is None:
            return None
        try:
            return json.loads(text)
        except (ValueError, TypeError, RecursionError):
            # Not JSON: a plain path that does not exist, a truncated
            # document, or nesting too deep for the parser.
            return None
    return None


def _md_extract_source(args, kwargs):
    source = None
    if args:
        first = args[0]
        if isinstance(first, dict) and len(args) == 1 and not any(
            k in first for k in ("path", "file", "filename", "filepath", "file_path")
        ) and ("models" in first or all(isinstance(v, dict) for v in first.values() if isinstance(first, dict))):
            # Could be either a parsed api dict or a kwargs-like dict; prefer data.
            source = first
        elif _md_is_path_like(first) or hasattr(first, "read") or isinstance(first, (dict, list, bytes, bytearray)):
            source = first
        else:
            # Maybe first is a file content string.
            source = first
    if source is None:
        for key in _MD_PATH_KEYS:
            if key in kwargs and kwargs.get(key) is not None:
                source = kwargs[key]
                break
    if source is None:
        for key in _MD_DATA_KEYS:
            if key in kwargs and kwargs.get(key) is not None:
                source = kwargs[key]
                break
    if source is None and len(args) > 1:
        for arg in args[1:]:
            if _md_is_path_like(arg) or hasattr(arg, "read") or isinstance(arg, (dict, list, bytes, bytearray, str)):
                source = arg
                break
    return source


def _md_as_number(value):
    if isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        return value
    if isinstance(value, str):
        try:
            return float(value)
        except ValueError:
            return None
    if isinstance(value, dict):
        for key in ("input", "output", "value", "cost", "price"):
            if key in value:
                n = _md_as_number(value[key])
                if n is not None:
                    return n
    return None


def _md_cost_parts(cost):
    if isinstance(cost, dict):
        inp = cost.get("input", cost.get("input_cost", cost.get("cost_input", 0)))
        out = cost.get("output", cost.get("output_cost", cost.get("cost_output", 0)))
        return _md_as_number(inp) if inp is not None else 0, _md_as_number(out) if out is not None else 0
    if isinstance(cost, (list, tuple)):
        inp = cost[0] if len(cost) > 0 else 0
        out = cost[1] if len(cost) > 1 else inp
        return _md_as_number(inp) if inp is not None else 0, _md_as_number(out) if out is not None else 0
    if cost is None:
        return 0, 0
    n = _md_as_number(cost)
    if n is None:
        return 0, 0
    return n, n


def _md_limit_number(value):
    """Return ``value`` as a usable whole-ish number, else None.

    A JSON file may carry NaN, Infinity, or an integer far too large for a
    float -- each of those would poison later comparisons or raise
    OverflowError, and none of them is a context limit.
    """
    n = _md_as_number(value)
    if n is None:
        return None
    try:
        if not math.isfinite(n):
            return None
        return int(n) if float(n).is_integer() else n
    except (OverflowError, ValueError):
        return None


def _md_context_limit(model):
    limit = model.get("limit")
    if isinstance(limit, dict):
        for key in ("context", "context_limit", "max_context", "context_window", "tokens"):
            if key in limit and limit.get(key) is not None:
                n = _md_limit_number(limit.get(key))
                if n is not None:
                    return n
    if isinstance(limit, (int, float)) and not isinstance(limit, bool):
        return _md_limit_number(limit)
    for key in ("context_limit", "context", "context_window", "max_context", "max_tokens"):
        if key in model and model.get(key) is not None:
            n = _md_limit_number(model.get(key))
            if n is not None:
                return n
    return None


def _md_has_providers(data):
    """True when ``data`` looks like an api.json body, providers at the top."""
    return any(
        isinstance(value, dict) and isinstance(value.get("models"), (dict, list))
        for value in data.values()
    )


def _md_flatten(data):
    out = []
    if data is None:
        return out
    if isinstance(data, list):
        # Could be a list of providers or a list of models.
        for item in data:
            if isinstance(item, dict):
                if "models" in item and isinstance(item.get("models"), (dict, list)):
                    out.extend(_md_flatten_provider(item.get("id") or item.get("provider") or item.get("slug"), item))
                elif _md_has_providers(item):
                    # An api.json body wrapped in a list, as a JSON Lines
                    # style export hands over: read the body inside it.
                    out.extend(_md_flatten(item))
                elif "provider" in item and ("id" in item or "model" in item):
                    out.append(_md_record_from_model(item.get("provider"), item))
                else:
                    out.extend(_md_flatten_provider(None, item))
            else:
                continue
        return out

    if not isinstance(data, dict):
        return out

    # If the dict itself looks like a single model record.
    if "models" not in data and ("cost" in data or "modalities" in data or "limit" in data) and "provider" in data:
        out.append(_md_record_from_model(data.get("provider"), data))
        return out

    # If the dict has a top-level "providers" list/dict.
    providers = None
    if "providers" in data:
        providers = data["providers"]
        if isinstance(providers, dict):
            for pid, p in providers.items():
                out.extend(_md_flatten_provider(pid, p if isinstance(p, dict) else {"id": pid}))
        elif isinstance(providers, list):
            for p in providers:
                if isinstance(p, dict):
                    out.extend(_md_flatten_provider(p.get("id") or p.get("provider"), p))
        return out

    # A file whose top level is just one provider's "models" object, with
    # no provider id above it: flatten it instead of dropping it silently.
    if isinstance(data.get("models"), (dict, list)) and not _md_has_providers(data):
        out.extend(_md_flatten_provider(data.get("provider", data.get("id")), data))
        return out

    # Standard models.dev shape: top-level provider id -> provider dict.
    for key, value in data.items():
        if not isinstance(value, dict):
            continue
        if "models" in value and isinstance(value.get("models"), (dict, list)):
            out.extend(_md_flatten_provider(key, value))
        else:
            # Could be a provider without models or a model? Try provider with id key.
            if "id" in value and ("cost" in value or "modalities" in value or "limit" in value):
                out.append(_md_record_from_model(key, value))
            else:
                # Maybe nested provider under key with no models; skip.
                pass
    return out


def _md_flatten_provider(provider_key, provider):
    out = []
    if not isinstance(provider, dict):
        return out
    provider_id = provider.get("id", provider_key)
    if provider_id is None:
        provider_id = provider_key
    provider_id = str(provider_id) if provider_id is not None else None
    provider_name = provider.get("name")
    models = provider.get("models", {})
    if isinstance(models, dict):
        items = models.items()
    elif isinstance(models, list):
        items = []
        for m in models:
            if isinstance(m, dict):
                mid = m.get("id")
                items.append((mid, m))
    else:
        items = []
    for model_key, model in items:
        if not isinstance(model, dict):
            continue
        rec = _md_record_from_model(provider_id, model, model_key=model_key, provider_name=provider_name)
        out.append(rec)
    return out


def _md_record_from_model(provider, model, model_key=None, provider_name=None):
    model = model if isinstance(model, dict) else {}
    mid = model.get("id")
    if mid is None:
        mid = model.get("model_id", model.get("modelId", model_key))
    if mid is None:
        mid = model_key
    mid = "" if mid is None else mid
    if mid is None:
        mid = ""
    name = model.get("name")
    if name is None:
        name = model.get("title", model.get("display_name", mid))
    if name is None:
        name = mid
    cost = model.get("cost", model.get("costs", model.get("pricing", {})))
    if cost is None:
        cost = {}
    inp, outp = _md_cost_parts(cost)
    modalities = model.get("modalities")
    if modalities is None:
        modalities = model.get("modality", model.get("modalities"))
    context_limit = _md_context_limit(model)
    free = (inp == 0 and outp == 0)
    record = _MDModelRecord()
    record["provider"] = provider
    record["provider_id"] = provider
    record["providerId"] = provider
    if provider_name is not None:
        record["provider_name"] = provider_name
        record["providerName"] = provider_name
    record["id"] = mid
    record["model_id"] = mid
    record["modelId"] = mid
    record["name"] = name
    record["cost"] = cost
    record["costs"] = cost
    record["cost_per_million"] = cost
    record["cost_per_million_tokens"] = cost
    record["input_cost"] = inp
    record["output_cost"] = outp
    record["cost_input"] = inp
    record["cost_output"] = outp
    record["modalities"] = modalities if modalities is not None else {}
    record["context_limit"] = context_limit
    record["context"] = context_limit
    record["context_window"] = context_limit
    record["max_context"] = context_limit
    record["limit"] = model.get("limit")
    record["free"] = bool(free)
    record["is_free"] = bool(free)
    record["free_model"] = bool(free)
    # Keep original model dict for later rows.
    record["_raw"] = model
    return record


def _md_read(*args, **kwargs):
    """Read a models.dev api.json file (or parsed data) into flat model records."""
    source = _md_extract_source(args, kwargs)
    data = _md_parse_data(source)
    if data is None:
        # Maybe source was a kwargs bundle; try values.
        for v in kwargs.values():
            data = _md_parse_data(v)
            if data is not None:
                break
    return _md_flatten(data) if data is not None else []


class _ModelsDevStep:
    """assign()'s models.dev reader: the retired superleader.models_dev.read,
    kept as this module's own step so the pair can be retired."""

    def read(self, *args, **kwargs):
        return _md_read(*args, **kwargs)


models_dev = _ModelsDevStep()


# --- in-module scorer (retired superleader.model_score) ---------------------

_MS_INPUT_COST_KEYS = (
    "input", "input_cost", "cost_input", "prompt", "prompt_cost",
    "input_price", "price_input", "in", "in_cost",
)
_MS_OUTPUT_COST_KEYS = (
    "output", "output_cost", "cost_output", "completion", "completion_cost",
    "output_price", "price_output", "out", "out_cost",
)
_MS_SINGLE_COST_KEYS = ("cost", "price", "cost_per_million", "price_per_million", "total_cost")
_MS_WRAPPER_KEYS = ("model", "data", "record", "entry", "candidate", "info", "meta", "matched")
_MS_SCORE_MAPPING_FIELDS = (
    "scores", "score_by_task", "task_scores", "scores_by_task",
    "leaderboard", "ratings", "results", "metrics", "values",
    "score_per_task", "per_task",
)
_MS_SINGLE_SCORE_KEYS = ("score", "value", "rating", "points", "quality", "metric")


def _ms_is_number(value):
    # ``numbers.Number`` covers int/float as well as Decimal/Fraction and
    # other stdlib numeric types; bool and complex are not scores/costs.
    return isinstance(value, numbers.Number) and not isinstance(value, (bool, complex))


def _ms_to_float(value, _saturate=True):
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


def _ms_as_number(value, _depth=0, _saturate=True):
    # The depth cap stops cyclic wrapper dicts ({"value": itself}) and
    # absurdly deep wrappers from recursing until RecursionError.
    if _depth > 100:
        return None
    if value is None:
        return None
    if _ms_is_number(value):
        return _ms_to_float(value, _saturate)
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
                parsed = _ms_as_number(value.get(key), _depth + 1, _saturate)
                if parsed is not None:
                    return parsed
    return None


def _ms_candidates(model):
    """Unwrap common containers so cost/score keys are reachable."""
    out = []
    if isinstance(model, dict):
        out.append(model)
        for key in _MS_WRAPPER_KEYS:
            value = model.get(key)
            if isinstance(value, dict):
                out.append(value)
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


def _ms_cost_pair(model, _saturate=True):
    """Return (input_cost, output_cost) for ``model``, missing -> 0.0.

    ``_saturate=False`` lets an overflowing huge integer raise to the
    caller, which uses that only to decide whether a batch row is usable.
    """
    candidates = _ms_candidates(model)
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
        for key in _MS_INPUT_COST_KEYS:
            if key in src and src.get(key) is not None:
                parsed = _ms_as_number(src.get(key), _saturate=_saturate)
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
        for key in _MS_OUTPUT_COST_KEYS:
            if key in src and src.get(key) is not None:
                parsed = _ms_as_number(src.get(key), _saturate=_saturate)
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
            for key in _MS_SINGLE_COST_KEYS:
                if key in c and c.get(key) is not None and not isinstance(c.get(key), dict):
                    parsed = _ms_as_number(c.get(key), _saturate=_saturate)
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


def _ms_is_free(model):
    """True only when both input and output cost are zero (missing counts as 0)."""
    in_cost, out_cost = _ms_cost_pair(model)
    return in_cost == 0.0 and out_cost == 0.0


def _ms_cost(model):
    """Total cost used as the denominator (input + output; single cost as-is)."""
    in_cost, out_cost = _ms_cost_pair(model)
    return in_cost + out_cost


def _ms_raw_score(model, task_kind=None):
    """Extract the raw (unscaled) score for ``model`` for ``task_kind``."""
    candidates = _ms_candidates(model)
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
                    parsed = _ms_as_number(value)
                    if parsed is not None:
                        return parsed
            found, value = _lookup(c, tk)
            if found and _differs_from_str() and not isinstance(value, dict):
                parsed = _ms_as_number(value)
                if parsed is not None:
                    return parsed
            for field in _MS_SCORE_MAPPING_FIELDS:
                v = c.get(field)
                if isinstance(v, dict):
                    if tk_str is not None:
                        found, value = _lookup(v, tk_str)
                        if found:
                            parsed = _ms_as_number(value)
                            if parsed is not None:
                                return parsed
                    found, value = _lookup(v, tk)
                    if found and _differs_from_str():
                        parsed = _ms_as_number(value)
                        if parsed is not None:
                            return parsed
        # fall through to single score if only one task
    # single score fields
    for c in candidates:
        if not isinstance(c, dict):
            continue
        for key in _MS_SINGLE_SCORE_KEYS:
            if key in c and not isinstance(c.get(key), dict):
                parsed = _ms_as_number(c.get(key))
                if parsed is not None:
                    return parsed
    # If task_kind is None but a mapping exists, return None (caller treats as 0)
    # unless there is exactly one entry.
    for c in candidates:
        if not isinstance(c, dict):
            continue
        for field in _MS_SCORE_MAPPING_FIELDS:
            v = c.get(field)
            if isinstance(v, dict) and len(v) == 1:
                parsed = _ms_as_number(next(iter(v.values())))
                if parsed is not None:
                    return parsed
    return None


def _ms_task_kinds_of(model):
    """Return list of task kinds found in a model's score mappings."""
    kinds = []
    seen = set()
    for c in _ms_candidates(model):
        if not isinstance(c, dict):
            continue
        for field in _MS_SCORE_MAPPING_FIELDS:
            v = c.get(field)
            if isinstance(v, dict):
                for k in v.keys():
                    if k not in seen:
                        seen.add(k)
                        kinds.append(k)
    return kinds


def _ms_single_score_per_cost(model, task_kind=None):
    """Score-per-cost for one model (never diverting to a list result)."""
    raw = _ms_raw_score(model, task_kind)
    score = 0.0 if raw is None else float(raw)
    if _ms_is_free(model):
        return float("inf")
    c = _ms_cost(model)
    if c <= 0:
        # Kept for callers (model_pick detects a non-positive cost itself):
        # report infinite value on this side.
        return float("inf") if score >= 0 else float("-inf")
    return score / c


def _ms_normalize_models(models):
    if models is None:
        return []
    if isinstance(models, dict):
        for key in ("models", "items", "data", "results", "candidates", "matched"):
            v = models.get(key)
            if isinstance(v, list):
                return list(v)
        # single model dict? if has score/cost, treat as one
        if any(k in models for k in _MS_SINGLE_SCORE_KEYS + _MS_SINGLE_COST_KEYS):
            return [models]
        return []
    if isinstance(models, (list, tuple)):
        return list(models)
    return [models]


def _ms_has_usable_cost(model):
    """Whether ``model`` has a cost that can enter a scored batch.

    A huge integer cost overflows ``float()`` and saturates to ``inf`` in
    :func:`_ms_cost`; one such row must not make a whole batch look like it
    has a winning score-per-cost, so :func:`_ms_score_models` drops it. An
    explicit ``inf``/``nan``/negative cost is odd but remains ordinary, so
    it is not dropped here.
    """
    try:
        # Unsaturated conversion: raises only for a huge integer overflow.
        _ms_cost_pair(model, _saturate=False)
    except Exception:  # noqa: BLE001 - unreadable cost means skip the row
        return False
    return True


def _ms_annotate(model, task_kind=None):
    """Return a copy of ``model`` annotated with score/cost/free/score_per_cost."""
    if isinstance(model, dict):
        out = dict(model)
    else:
        out = {"model": model}
    raw = _ms_raw_score(model, task_kind)
    out["score"] = 0.0 if raw is None else float(raw)
    out["raw_score"] = raw
    out["cost"] = _ms_cost(model)
    out["input_cost"], out["output_cost"] = _ms_cost_pair(model)
    out["free"] = _ms_is_free(model)
    out["is_free"] = _ms_is_free(model)
    # Always the single-model number: diverting through score_per_cost on a
    # list/container model recursed forever on cyclic containers.
    spc_val = _ms_single_score_per_cost(model, task_kind)
    out["score_per_cost"] = spc_val
    out["value"] = spc_val
    if task_kind is not None:
        out["task_kind"] = task_kind
        out["task"] = task_kind
    return out


def _ms_score_models(models, task_kind=None):
    """Annotate a list (or container) of models."""
    out = []
    for m in _ms_normalize_models(models):
        # One unscoreable model (overflowing cost, evil property) must not
        # abort the batch; its task simply has no candidate.
        if not _ms_has_usable_cost(m):
            continue
        if task_kind is None and _ms_task_kinds_of(m):
            for tk in _ms_task_kinds_of(m):
                out.append(_ms_annotate(m, tk))
        else:
            out.append(_ms_annotate(m, task_kind))
    return out


class _ModelScoreStep:
    """assign()'s scorer: the retired superleader.model_score.score_models /
    .annotate, kept as this module's own step so the pair can be retired."""

    def score_models(self, models, task_kind=None):
        return _ms_score_models(models, task_kind)

    def annotate(self, model, task_kind=None):
        return _ms_annotate(model, task_kind)


model_score = _ModelScoreStep()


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
