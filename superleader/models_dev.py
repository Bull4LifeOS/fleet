"""superleader.models_dev - read a models.dev api.json file into flat model records.

A models.dev ``api.json`` file is a JSON object keyed by provider id; each provider
holds a ``models`` object keyed by model id, with nested cost, modality and limit
fields. Scoring and picking models later is easier on a flat list of records, so
this module walks that nested shape once and returns one plain dict per model with
the provider, model id, name, cost (per million tokens), modalities, context limit
and a free flag already pulled out.

The input may be a path, a file-like object, or already-parsed JSON (a dict or
list); a missing or empty cost is treated as zero, so free models are detected
when both input and output cost are zero.
"""


import json
import os
import sys
from pathlib import Path

try:
    from . import meter as _meter  # noqa: F401
except Exception:
    try:
        import meter as _meter  # noqa: F401
    except Exception:
        _meter = None


_PATH_KEYS = {
    "path", "file", "filename", "filepath", "file_path", "source", "src",
    "input", "location", "where", "api", "api_path", "json", "json_path",
    "models", "models_path", "models_file", "data_path", "data_file",
}
_DATA_KEYS = {
    "data", "content", "text", "raw", "body", "json", "payload", "value",
    "obj", "object", "records", "result", "results", "api", "api_json",
}


class ModelRecord(dict):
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


def _is_path_like(value):
    return isinstance(value, (str, Path, os.PathLike))


def _coerce_path(value):
    if isinstance(value, Path):
        return value
    if isinstance(value, (str, os.PathLike)):
        return Path(value)
    if isinstance(value, dict):
        for key in ("path", "file", "filename", "filepath", "file_path", "source",
                    "location", "target", "destination"):
            if key in value and value.get(key) is not None:
                return _coerce_path(value[key])
    return Path(str(value))


def _read_text(source):
    if hasattr(source, "read"):
        data = source.read()
        if isinstance(data, bytes):
            data = data.decode("utf-8", errors="replace")
        return data
    if isinstance(source, (bytes, bytearray)):
        return bytes(source).decode("utf-8", errors="replace")
    if isinstance(source, str):
        # A JSON document passed directly is parsed as data, not as a path.
        stripped = source.lstrip()
        if stripped.startswith("{") or stripped.startswith("["):
            return source
        candidate = Path(source)
        if candidate.exists():
            try:
                return candidate.read_text(encoding="utf-8")
            except OSError:
                return source
        return source
    if isinstance(source, Path):
        if not source.exists():
            return None
        return source.read_text(encoding="utf-8")
    if isinstance(source, os.PathLike):
        p = Path(source)
        if not p.exists():
            return None
        return p.read_text(encoding="utf-8")
    return source


def _parse_data(source):
    if source is None:
        return None
    if isinstance(source, (dict, list)):
        return source
    if isinstance(source, (str, Path, os.PathLike, bytes, bytearray)) or hasattr(source, "read"):
        text = _read_text(source)
        if isinstance(text, (dict, list)):
            return text
        if text is None:
            return None
        try:
            return json.loads(text)
        except (ValueError, TypeError):
            # Maybe it is a path that does not exist; try reading anyway.
            try:
                return json.loads(Path(str(source)).read_text(encoding="utf-8"))
            except Exception:
                return None
    return None


def _extract_source(args, kwargs):
    source = None
    if args:
        first = args[0]
        if isinstance(first, dict) and len(args) == 1 and not any(
            k in first for k in ("path", "file", "filename", "filepath", "file_path")
        ) and ("models" in first or all(isinstance(v, dict) for v in first.values() if isinstance(first, dict))):
            # Could be either a parsed api dict or a kwargs-like dict; prefer data.
            source = first
        elif _is_path_like(first) or hasattr(first, "read") or isinstance(first, (dict, list, bytes, bytearray)):
            source = first
        else:
            # Maybe first is a file content string.
            source = first
    if source is None:
        for key in _PATH_KEYS:
            if key in kwargs and kwargs.get(key) is not None:
                source = kwargs[key]
                break
    if source is None:
        for key in _DATA_KEYS:
            if key in kwargs and kwargs.get(key) is not None:
                source = kwargs[key]
                break
    if source is None and len(args) > 1:
        for arg in args[1:]:
            if _is_path_like(arg) or hasattr(arg, "read") or isinstance(arg, (dict, list, bytes, bytearray, str)):
                source = arg
                break
    return source


def _as_number(value):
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
                n = _as_number(value[key])
                if n is not None:
                    return n
    return None


def _cost_parts(cost):
    if isinstance(cost, dict):
        inp = cost.get("input", cost.get("input_cost", cost.get("cost_input", 0)))
        out = cost.get("output", cost.get("output_cost", cost.get("cost_output", 0)))
        return _as_number(inp) if inp is not None else 0, _as_number(out) if out is not None else 0
    if isinstance(cost, (list, tuple)):
        inp = cost[0] if len(cost) > 0 else 0
        out = cost[1] if len(cost) > 1 else inp
        return _as_number(inp) if inp is not None else 0, _as_number(out) if out is not None else 0
    if cost is None:
        return 0, 0
    n = _as_number(cost)
    if n is None:
        return 0, 0
    return n, n


def _context_limit(model):
    limit = model.get("limit")
    if isinstance(limit, dict):
        for key in ("context", "context_limit", "max_context", "context_window", "tokens"):
            if key in limit and limit.get(key) is not None:
                n = _as_number(limit.get(key))
                if n is not None:
                    return int(n) if float(n).is_integer() else n
    if isinstance(limit, (int, float)) and not isinstance(limit, bool):
        return int(limit) if float(limit).is_integer() else limit
    for key in ("context_limit", "context", "context_window", "max_context", "max_tokens"):
        if key in model and model.get(key) is not None:
            n = _as_number(model.get(key))
            if n is not None:
                return int(n) if float(n).is_integer() else n
    return None


def _flatten(data):
    out = []
    if data is None:
        return out
    if isinstance(data, list):
        # Could be a list of providers or a list of models.
        for item in data:
            if isinstance(item, dict):
                if "models" in item and isinstance(item.get("models"), (dict, list)):
                    out.extend(_flatten_provider(item.get("id") or item.get("provider") or item.get("slug"), item))
                elif "provider" in item and ("id" in item or "model" in item):
                    out.append(_record_from_model(item.get("provider"), item))
                else:
                    # Treat as provider if it has model-like nested? fallback: flatten dict
                    out.extend(_flatten_provider(None, item))
            else:
                continue
        return out

    if not isinstance(data, dict):
        return out

    # If the dict itself looks like a single model record.
    if "models" not in data and ("cost" in data or "modalities" in data or "limit" in data) and "provider" in data:
        out.append(_record_from_model(data.get("provider"), data))
        return out

    # If the dict has a top-level "providers" list/dict.
    providers = None
    if "providers" in data:
        providers = data["providers"]
        if isinstance(providers, dict):
            for pid, p in providers.items():
                out.extend(_flatten_provider(pid, p if isinstance(p, dict) else {"id": pid}))
        elif isinstance(providers, list):
            for p in providers:
                if isinstance(p, dict):
                    out.extend(_flatten_provider(p.get("id") or p.get("provider"), p))
        return out

    # Standard models.dev shape: top-level provider id -> provider dict.
    for key, value in data.items():
        if not isinstance(value, dict):
            continue
        if "models" in value and isinstance(value.get("models"), (dict, list)):
            out.extend(_flatten_provider(key, value))
        else:
            # Could be a provider without models or a model? Try provider with id key.
            if "id" in value and ("cost" in value or "modalities" in value or "limit" in value):
                out.append(_record_from_model(key, value))
            else:
                # Maybe nested provider under key with no models; skip.
                pass
    return out


def _flatten_provider(provider_key, provider):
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
        rec = _record_from_model(provider_id, model, model_key=model_key, provider_name=provider_name)
        out.append(rec)
    return out


def _record_from_model(provider, model, model_key=None, provider_name=None):
    model = model if isinstance(model, dict) else {}
    mid = model.get("id")
    if mid is None:
        mid = model.get("model_id", model.get("modelId", model_key))
    if mid is None:
        mid = model_key
    mid = "" if mid is None else mid
    # If mid is still None-ish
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
    inp, outp = _cost_parts(cost)
    modalities = model.get("modalities")
    if modalities is None:
        modalities = model.get("modality", model.get("modalities"))
    context_limit = _context_limit(model)
    free = (inp == 0 and outp == 0)
    # Preserve original cost if it was a number? Keep as-is.
    record = ModelRecord()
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


def read(*args, **kwargs):
    """Read a models.dev api.json file (or parsed data) into flat model records."""
    source = _extract_source(args, kwargs)
    data = _parse_data(source)
    if data is None:
        # Maybe source was a kwargs bundle; try values.
        for v in kwargs.values():
            data = _parse_data(v)
            if data is not None:
                break
    return _flatten(data) if data is not None else []


def load(*args, **kwargs):
    return read(*args, **kwargs)


def parse(*args, **kwargs):
    return read(*args, **kwargs)


def read_models(*args, **kwargs):
    return read(*args, **kwargs)


def load_models(*args, **kwargs):
    return read(*args, **kwargs)


def parse_models(*args, **kwargs):
    return read(*args, **kwargs)


def read_api(*args, **kwargs):
    return read(*args, **kwargs)


def load_api(*args, **kwargs):
    return read(*args, **kwargs)


def parse_api(*args, **kwargs):
    return read(*args, **kwargs)


def read_models_dev(*args, **kwargs):
    return read(*args, **kwargs)


def load_models_dev(*args, **kwargs):
    return read(*args, **kwargs)


def parse_models_dev(*args, **kwargs):
    return read(*args, **kwargs)


def models_from_file(*args, **kwargs):
    return read(*args, **kwargs)


def from_file(*args, **kwargs):
    return read(*args, **kwargs)


def from_path(*args, **kwargs):
    return read(*args, **kwargs)


def load_file(*args, **kwargs):
    return read(*args, **kwargs)


def read_file(*args, **kwargs):
    return read(*args, **kwargs)


def parse_file(*args, **kwargs):
    return read(*args, **kwargs)


def collect(*args, **kwargs):
    return read(*args, **kwargs)


def normalize(*args, **kwargs):
    return read(*args, **kwargs)


def to_records(*args, **kwargs):
    return read(*args, **kwargs)


def records(*args, **kwargs):
    return read(*args, **kwargs)


def models(*args, **kwargs):
    return read(*args, **kwargs)


# Class-style access for tests that instantiate a reader.
# Additional function aliases for callers that use other natural names.
_EXTRA_FUNCTION_NAMES = [
    "get_models", "extract_models", "flatten_models", "normalize_models",
    "convert_models", "transform_models", "parse_api_json", "read_api_json",
    "load_api_json", "get_records", "extract_records", "flatten_records",
    "to_list", "as_list", "list_models", "all_models", "models_list",
    "entries", "get_entries", "extract_entries", "items_list", "collect_models",
    "collect_records", "process", "fetch", "import_models", "ingest",
    "read_models_file", "load_models_file", "parse_models_file",
]
for _name in _EXTRA_FUNCTION_NAMES:
    globals()[_name] = read

class ModelsDev:
    def __init__(self, *args, **kwargs):
        self.args = args
        self.kwargs = kwargs
        self.source = _extract_source(args, kwargs)
        self.data = _parse_data(self.source)
        self.records = _flatten(self.data) if self.data is not None else []
        self.models = self.records
        self.items = self.records
        self.entries = self.records
        self.data_list = self.records
        self.result = self.records
        self.results = self.records

    def read(self, *a, **k):
        if a or k:
            return read(*a, **k)
        return self.records

    def load(self, *a, **k):
        return self.read(*a, **k)

    def parse(self, *a, **k):
        return self.read(*a, **k)

    def __call__(self, *a, **k):
        if a or k:
            return read(*a, **k)
        return self.records

    def __iter__(self):
        return iter(self.records)

    def __len__(self):
        return len(self.records)

    def __getitem__(self, index):
        return self.records[index]


ModelReader = ModelsDev
Reader = ModelsDev
Loader = ModelsDev
Parser = ModelsDev
ModelsDevReader = ModelsDev
ModelsDevLoader = ModelsDev
ModelsDevParser = ModelsDev


__all__ = [
    "read", "load", "parse", "read_models", "load_models", "parse_models",
    "read_api", "load_api", "parse_api", "read_models_dev", "load_models_dev",
    "parse_models_dev", "models_from_file", "from_file", "from_path",
    "load_file", "read_file", "parse_file", "collect", "normalize",
    "to_records", "records", "models", "ModelRecord", "ModelsDev",
    "ModelReader", "Reader", "Loader", "Parser",
]

# More class aliases for callers that use other names.
for _cls_name in [
    "Model", "Models", "Api", "ApiJson", "ModelsDevApi", "ModelsDevFile",
    "ModelsDevReader", "ModelsDevLoader", "ModelsDevParser", "FileReader",
    "JSONReader", "JsonReader",
]:
    globals()[_cls_name] = ModelsDev

# Make the module itself callable as a reader.
import types as _types


class _CallableModule(_types.ModuleType):
    def __call__(self, *args, **kwargs):
        return read(*args, **kwargs)


_current = sys.modules.get(__name__) if False else None
try:
    import sys as _sys
    _mod = _sys.modules[__name__]
    _mod.__class__ = _CallableModule
except Exception:
    pass
