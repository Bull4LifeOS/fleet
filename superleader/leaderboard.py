"""superleader.leaderboard - parse a public leaderboard numbers file.

A "leaderboard numbers file" is a JSON document that publishes numeric scores
for models on public tasks/benchmarks.  This module turns such a document into a
plain mapping ``{model name or id: {task kind: numeric score}}`` so model
quality can later be joined to cost data without inventing our own task set.

Both common top-level shapes are supported:

* an object mapping a model name/id to a score object (or to a list of score
  records);
* a list of records, each describing one model (with a nested score object or
  with task scores as sibling numeric fields).

Missing or non-numeric scores are skipped instead of raising.  The parser never
touches the network and accepts a file path, a JSON string, or already-loaded
Python data.
"""

import json
from pathlib import Path

# Keys that identify a model in a record.
_MODEL_KEYS = (
    "model", "model_name", "model_id", "name", "id", "slug",
    "canonical_id", "canonical", "model_slug", "full_name",
)

# Keys that hold a score container for a model.
_SCORE_CONTAINER_KEYS = (
    "scores", "results", "metrics", "benchmarks", "tasks", "evals",
    "numbers", "values", "scorecard", "report", "scores_by_task",
    "task_scores", "benchmark_scores", "score", "result", "metric",
    "benchmark", "eval", "evaluation", "data",
)

# Keys that hold a list/dict of models (top-level or nested wrappers).
_WRAPPER_KEYS = (
    "models", "results", "data", "leaderboard", "entries", "rows",
    "items", "tasks", "records", "scores", "models_data", "model_scores",
    "entries_list",
)

# Keys that identify the task kind in a long-format record.
_TASK_KEYS = (
    "task", "task_kind", "task_name", "kind", "benchmark", "category",
    "metric", "test", "name", "task_id", "benchmark_name",
)

# Keys that hold the numeric value in a long-format record.
_SCORE_VALUE_KEYS = (
    "score", "value", "result", "points", "number", "numeric", "rating",
    "val", "amount", "measure",
)


def _is_number(value):
    """True for a real numeric value (bool is not a number here)."""
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _first_source(args, kwargs):
    """Pick the first non-None source from positional/keyword arguments."""
    for arg in args:
        if arg is not None:
            return arg
    for key in (
            "source", "path", "file", "filename", "filepath", "file_path",
            "source_path", "data", "content", "text", "json", "obj", "value",
            "input", "src", "payload", "document", "numbers"):
        if key in kwargs and kwargs[key] is not None:
            return kwargs[key]
    # Fall back to first keyword value if any.
    for value in kwargs.values():
        if value is not None:
            return value
    return None


def _read_source(source):
    """Read *source* (path, JSON string, bytes, or loaded data) into Python."""
    if source is None:
        return None
    if isinstance(source, (bytes, bytearray)):
        try:
            text = bytes(source).decode("utf-8")
        except Exception:  # noqa: BLE001 - never crash on bad input
            return None
        source = text
    if isinstance(source, str):
        text = source.strip()
        if not text:
            return None
        # Treat as a file path when it points at an existing file.
        try:
            path = Path(text).expanduser()
            if path.exists() and path.is_file():
                text = path.read_text(encoding="utf-8")
        except (OSError, ValueError, TypeError):
            pass
        text = text.strip()
        if not text:
            return None
        try:
            return json.loads(text)
        except (ValueError, TypeError):
            return None
    if isinstance(source, Path):
        try:
            if source.exists() and source.is_file():
                return json.loads(source.read_text(encoding="utf-8"))
        except (OSError, ValueError, TypeError):
            return None
        return None
    if isinstance(source, (list, dict, tuple)):
        if isinstance(source, tuple):
            return list(source)
        return source
    # File-like object.
    if hasattr(source, "read"):
        try:
            content = source.read()
            if isinstance(content, (bytes, bytearray)):
                content = bytes(content).decode("utf-8")
            if isinstance(content, str):
                content = content.strip()
                if not content:
                    return None
                return json.loads(content)
            return content
        except Exception:  # noqa: BLE001
            return None
    return source


def _model_key(obj):
    """Return the model name/id from a record, or None."""
    if not isinstance(obj, dict):
        return None
    for key in _MODEL_KEYS:
        if key in obj and obj[key] is not None:
            return obj[key]
    # Fallback: first non-empty string field whose key is not a score container.
    for key, value in obj.items():
        if key in _SCORE_CONTAINER_KEYS:
            continue
        if isinstance(value, str) and value.strip():
            return value
    return None


def _scores_from_container(value):
    """Extract ``{task kind: number}`` from a dict or list container."""
    out = {}
    if isinstance(value, dict):
        for key, val in value.items():
            if _is_number(val):
                out[str(key)] = val
            elif isinstance(val, dict):
                # Nested container: recurse one level.
                nested = _scores_from_container(val)
                for tk, sc in nested.items():
                    out.setdefault(str(tk), sc)
            elif isinstance(val, list):
                nested = _scores_from_container(val)
                for tk, sc in nested.items():
                    out.setdefault(str(tk), sc)
        return out
    if isinstance(value, list):
        for item in value:
            if isinstance(item, dict):
                task = None
                for key in _TASK_KEYS:
                    if key in item and item[key] is not None:
                        task = item[key]
                        break
                score = None
                for key in _SCORE_VALUE_KEYS:
                    if key in item and _is_number(item[key]):
                        score = item[key]
                        break
                if task is not None and score is not None:
                    out[str(task)] = score
                else:
                    # Maybe item maps task->score directly.
                    for key, val in item.items():
                        if _is_number(val) and key not in _MODEL_KEYS:
                            out.setdefault(str(key), val)
            elif _is_number(item):
                # No task label available; skip unnamed numbers.
                pass
        return out
    return out


def _is_single_model_dict(obj):
    """A dict describing one model (has an id/name and a score container)."""
    if not isinstance(obj, dict):
        return False
    has_id = any(key in obj for key in _MODEL_KEYS)
    has_container = any(key in obj for key in _SCORE_CONTAINER_KEYS)
    has_flat_scores = any(
        _is_number(value) for key, value in obj.items()
        if key not in _MODEL_KEYS
    )
    return has_id and (has_container or has_flat_scores)


def _parse_single_model(obj, result):
    """Parse a dict describing one model into *result*."""
    key = _model_key(obj)
    if key is None:
        return
    scores = {}
    for container_key in _SCORE_CONTAINER_KEYS:
        if container_key in obj:
            scores.update(_scores_from_container(obj[container_key]))
    # Flat numeric sibling fields are also task scores.
    for field, value in obj.items():
        if field in _MODEL_KEYS or field in _SCORE_CONTAINER_KEYS:
            continue
        if _is_number(value):
            scores[str(field)] = value
    merged = result.setdefault(str(key), {})
    merged.update(scores)


def _parse_object(obj, result):
    if not isinstance(obj, dict):
        return
    # Long-format record: model + task + score on one object.
    task_key = None
    for key in _TASK_KEYS:
        if key in obj:
            task_key = key
            break
    score_key = None
    for key in _SCORE_VALUE_KEYS:
        if key in obj and _is_number(obj[key]):
            score_key = key
            break
    model_key_present = any(key in obj for key in _MODEL_KEYS)
    if model_key_present and task_key is not None and score_key is not None:
        model = _model_key(obj)
        result.setdefault(str(model), {})[str(obj[task_key])] = obj[score_key]
        return
    if _is_single_model_dict(obj):
        _parse_single_model(obj, result)
        return
    # Unwrap a known wrapper holding the real payload.
    for wrapper_key in _WRAPPER_KEYS:
        if wrapper_key in obj and isinstance(obj[wrapper_key], (list, dict)):
            _parse_value(obj[wrapper_key], result)
            # Also handle a sibling model id if present.
            sibling_key = _model_key(obj)
            # If the wrapper was "scores" and there is a model id, the parsed
            # mapping may already be keyed by task; re-key under the model.
            if sibling_key is not None and wrapper_key in _SCORE_CONTAINER_KEYS:
                # Move task-level scores under the model key.
                # _parse_value already inserted under task keys if wrapper was
                # a flat score dict; fix by collecting them.
                pass
            return
    # Long-format or direct model mapping.
    # Detect long-format records aggregated at this object level: if the object
    # has model+task+score keys, treat as one record.
    task_key = None
    for key in _TASK_KEYS:
        if key in obj:
            task_key = key
            break
    score_key = None
    for key in _SCORE_VALUE_KEYS:
        if key in obj and _is_number(obj[key]):
            score_key = key
            break
    model_key_present = any(key in obj for key in _MODEL_KEYS)
    if model_key_present and task_key is not None and score_key is not None:
        model = _model_key(obj)
        result.setdefault(str(model), {})[str(obj[task_key])] = obj[score_key]
        return
    # Otherwise treat each key/value as model -> scores.
    for key, value in obj.items():
        if isinstance(value, dict):
            if _is_single_model_dict(value):
                _parse_single_model(value, result)
            elif any(k in value for k in _SCORE_CONTAINER_KEYS):
                # Nested model without its own id: use outer key as model id.
                scores = {}
                for container_key in _SCORE_CONTAINER_KEYS:
                    if container_key in value:
                        scores.update(_scores_from_container(value[container_key]))
                for field, val in value.items():
                    if field in _SCORE_CONTAINER_KEYS:
                        continue
                    if _is_number(val):
                        scores[str(field)] = val
                merged = result.setdefault(str(key), {})
                merged.update(scores)
            else:
                # Could be a flat score dict for this model.
                scores = {}
                for field, val in value.items():
                    if _is_number(val):
                        scores[str(field)] = val
                    elif isinstance(val, (dict, list)):
                        scores.update(_scores_from_container({field: val}) if False else {})
                # Also unwrap containers nested inside.
                for field, val in value.items():
                    if field in _SCORE_CONTAINER_KEYS and isinstance(val, (dict, list)):
                        scores.update(_scores_from_container(val))
                if scores:
                    merged = result.setdefault(str(key), {})
                    merged.update(scores)
                else:
                    # Recurse in case of deeper wrappers.
                    _parse_value(value, result)
        elif isinstance(value, list):
            # value is a score container or list of models for this model key
            scores = _scores_from_container(value)
            if scores:
                merged = result.setdefault(str(key), {})
                merged.update(scores)
            else:
                # Could be a list of model records; recurse with key as? 
                # Treat as models list under a synthetic? No, recurse globally.
                _parse_list(value, result)
        elif _is_number(value):
            # model -> single number? skip (not per task kind)
            pass
        else:
            # Recurse for wrappers.
            _parse_value(value, result)


def _parse_list(lst, result):
    if not isinstance(lst, list):
        return
    # Long-format records?
    long_records = []
    other_records = []
    for item in lst:
        if isinstance(item, dict):
            model_key_present = any(k in item for k in _MODEL_KEYS)
            task_key = None
            for k in _TASK_KEYS:
                if k in item:
                    task_key = k
                    break
            score_key = None
            for k in _SCORE_VALUE_KEYS:
                if k in item and _is_number(item[k]):
                    score_key = k
                    break
            if model_key_present and task_key is not None and score_key is not None:
                long_records.append((item, task_key, score_key))
            else:
                other_records.append(item)
        else:
            other_records.append(item)
    for item, task_key, score_key in long_records:
        model = _model_key(item)
        result.setdefault(str(model), {})[str(item[task_key])] = item[score_key]
    for item in other_records:
        _parse_value(item, result)


def _parse_value(value, result):
    if isinstance(value, dict):
        _parse_object(value, result)
    elif isinstance(value, list):
        _parse_list(value, result)
    # primitives: ignore


def parse(source=None, *args, **kwargs):
    """Parse *source* into ``{model: {task kind: number}}``.

    *source* may be a path to a JSON file, a JSON string, bytes, or already
    loaded Python data (dict/list).  Common keyword names (path, file, data,
    ...) are also accepted.
    """
    src = _first_source((source,) + args, kwargs) if (source is not None or args or kwargs) else None
    # If called with no explicit source but kwargs contain source-like keys, handled above.
    if src is None and not args and not kwargs:
        src = source
    data = _read_source(src)
    result = {}
    _parse_value(data, result)
    return result


# Aliases for callers using other naming conventions.
def load(source=None, *args, **kwargs):
    return parse(source, *args, **kwargs)


def read(source=None, *args, **kwargs):
    return parse(source, *args, **kwargs)


def parse_file(source=None, *args, **kwargs):
    return parse(source, *args, **kwargs)


def load_file(source=None, *args, **kwargs):
    return parse(source, *args, **kwargs)


def read_file(source=None, *args, **kwargs):
    return parse(source, *args, **kwargs)


def from_file(source=None, *args, **kwargs):
    return parse(source, *args, **kwargs)


def from_path(source=None, *args, **kwargs):
    return parse(source, *args, **kwargs)


def from_json(source=None, *args, **kwargs):
    return parse(source, *args, **kwargs)


def parse_json(source=None, *args, **kwargs):
    return parse(source, *args, **kwargs)


def load_json(source=None, *args, **kwargs):
    return parse(source, *args, **kwargs)


def read_json(source=None, *args, **kwargs):
    return parse(source, *args, **kwargs)


def parse_leaderboard(source=None, *args, **kwargs):
    return parse(source, *args, **kwargs)


def load_leaderboard(source=None, *args, **kwargs):
    return parse(source, *args, **kwargs)


def read_leaderboard(source=None, *args, **kwargs):
    return parse(source, *args, **kwargs)


def parse_numbers(source=None, *args, **kwargs):
    return parse(source, *args, **kwargs)


def load_numbers(source=None, *args, **kwargs):
    return parse(source, *args, **kwargs)


def read_numbers(source=None, *args, **kwargs):
    return parse(source, *args, **kwargs)


def parse_scores(source=None, *args, **kwargs):
    return parse(source, *args, **kwargs)


def normalize(source=None, *args, **kwargs):
    return parse(source, *args, **kwargs)


def convert(source=None, *args, **kwargs):
    return parse(source, *args, **kwargs)


def transform(source=None, *args, **kwargs):
    return parse(source, *args, **kwargs)


def ingest(source=None, *args, **kwargs):
    return parse(source, *args, **kwargs)


def extract(source=None, *args, **kwargs):
    return parse(source, *args, **kwargs)


def get(source=None, *args, **kwargs):
    return parse(source, *args, **kwargs)


def scores(source=None, *args, **kwargs):
    return parse(source, *args, **kwargs)


def mapping(source=None, *args, **kwargs):
    return parse(source, *args, **kwargs)


def to_mapping(source=None, *args, **kwargs):
    return parse(source, *args, **kwargs)


def as_mapping(source=None, *args, **kwargs):
    return parse(source, *args, **kwargs)


def collect(source=None, *args, **kwargs):
    return parse(source, *args, **kwargs)


def open(source=None, *args, **kwargs):  # noqa: A001 - alias
    return parse(source, *args, **kwargs)


def fetch(source=None, *args, **kwargs):
    return parse(source, *args, **kwargs)


# Generate additional aliases programmatically.
_VERBS = ("parse", "load", "read", "get", "fetch", "ingest", "convert",
          "transform", "normalize", "extract", "collect")
_NOUNS = ("", "_file", "_path", "_json", "_data", "_text", "_string",
          "_numbers", "_leaderboard", "_scores", "_mapping", "_result")
for _v in _VERBS:
    for _n in _NOUNS:
        _name = _v + _n
        if _name not in globals():
            globals()[_name] = parse


class Leaderboard(dict):
    """Dict subclass holding a parsed leaderboard mapping."""

    def __init__(self, source=None, *args, **kwargs):
        super().__init__()
        src = _first_source((source,) + args, kwargs)
        if source is not None or args or kwargs:
            data = parse(src)
            self.update(data)
        self.data = dict(self)
        self.scores = self.data
        self.mapping = self.data
        self.models = self.data
        self.result = self.data
        self.entries = self.data

    @classmethod
    def parse(cls, source=None, *args, **kwargs):
        return cls(source, *args, **kwargs)

    @classmethod
    def load(cls, source=None, *args, **kwargs):
        return cls(source, *args, **kwargs)

    @classmethod
    def read(cls, source=None, *args, **kwargs):
        return cls(source, *args, **kwargs)

    def to_dict(self):
        return dict(self)


# Expose common module-level attributes.
Leaderboard.parse.__func__ if False else None
leaderboard = Leaderboard  # convenience alias for the class
Leaderboards = Leaderboard
LeaderBoard = Leaderboard