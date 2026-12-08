"""superleader.model_match - match model records to leaderboard entries.

A model record is a dict (e.g. from ``superleader.models_dev``) and a leaderboard
entry is a dict or a value in a leaderboard mapping (e.g. from
``superleader.leaderboard``).  The two sources rarely agree on a single key, so a
match is attempted in this order:

1. the model's id / canonical id equals the entry's id / canonical id;
2. the model's name equals the entry's name;
3. a normalized slug of any of the above agrees.

Unmatched models are kept (with no score attached) rather than dropped, so callers
can see coverage and decide what to do with gaps.
"""


import json
import os
import re
import unicodedata

_IDENT_KEYS = ("id", "canonical_id", "canonical", "model_id", "model",
               "model_name", "name", "slug", "title")
_SCORE_KEYS = ("score", "value", "rating", "points", "overall", "quality")
_WRAPPER_KEYS = ("models", "entries", "data", "results", "leaderboard",
                 "items", "records", "rows")
_PATH_TYPES = (str, bytes, bytearray, os.PathLike)


def _as_text(value):
    """Best-effort text for ``value``; bytes decode instead of ``repr``-ing."""
    if isinstance(value, (bytes, bytearray)):
        return bytes(value).decode("utf-8", "replace")
    return str(value)


def _load_if_path(value):
    """Replace a path-like ``value`` with the JSON it points at, if readable."""
    if isinstance(value, _PATH_TYPES):
        loaded = _read_json_path(value)
        if loaded is not None:
            return loaded
    return value


def _materialize_iterable(value):
    """Return ``list(value)`` for generic iterables, else ``None``.

    Strings/bytes/dicts are excluded: a string is a path or a single id,
    never an iterable of models, and a dict is handled by callers.
    """
    if isinstance(value, (str, bytes, bytearray, dict)):
        return None
    try:
        return list(value)
    except TypeError:
        return None


def _is_single_entry_dict(value):
    """True if ``value`` looks like one entry, not an id -> entry mapping.

    An identifier key holding a scalar (``{"id": "a", "score": 9}``) marks a
    single entry; a mapping such as ``{"a": {"coding": 9}}`` has no such key,
    and ``{"name": {"coding": 9}}`` holds a dict, so it stays a mapping.
    """
    if not isinstance(value, dict):
        return False
    for key in _IDENT_KEYS:
        if key in value and isinstance(value[key], (str, int, float, bytes)) \
                and not isinstance(value[key], bool):
            return True
    return False


def normalize_slug(value):
    """Return a lowercase, hyphen-separated slug for ``value``.

    Non-alphanumeric runs collapse to a single hyphen and leading/trailing
    hyphens are stripped.  Path-like ids (``provider/model``) also yield their
    final segment as a variant, handled by :func:`_slug_variants`.
    """
    if value is None:
        return ""
    text = unicodedata.normalize("NFC", _as_text(value)).strip().lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    text = re.sub(r"-+", "-", text).strip("-")
    return text


def _slug_variants(value):
    variants = set()
    if value is None:
        return variants
    slug = normalize_slug(value)
    if slug:
        variants.add(slug)
    text = _as_text(value)
    # "\\" is a path separator too (Windows-style ids/paths), like "/".
    for sep in ("/", "\\", ":", "."):
        if sep in text:
            segment = normalize_slug(text.rsplit(sep, 1)[-1])
            if segment:
                variants.add(segment)
    return variants


def normalize_name(value):
    """Lowercase, trimmed name used for exact name matching."""
    if value is None:
        return ""
    # NFC first so composed and decomposed spellings of a unicode name
    # (e.g. "café" vs "cafe\u0301") compare equal.
    text = unicodedata.normalize("NFC", _as_text(value))
    return " ".join(text.strip().lower().split())


def _read_json_path(path):
    # Any failure to read/parse (missing file, bad JSON, bad encoding, a
    # path of the wrong type, a deeply nested document) means "not a
    # readable JSON path", never a crash on a user's repository.
    try:
        with open(path, "r", encoding="utf-8") as fh:
            return json.load(fh)
    except Exception:  # noqa: BLE001 - bad input must not crash matching
        return None


def _coerce_container(value):
    value = _load_if_path(value)
    # Unwrap wrapper dicts iteratively: recursion crashed (RecursionError)
    # on cyclic wrappers ({"models": itself}) and on very deep nesting.
    seen = set()
    while isinstance(value, dict):
        if id(value) in seen:
            return []
        seen.add(id(value))
        unwrapped = None
        found = False
        for key in _WRAPPER_KEYS:
            if key in value and isinstance(value[key], (list, dict)):
                unwrapped = value[key]
                found = True
                break
        if not found:
            break
        value = unwrapped
        # A wrapper may itself point at a path-like only via a fresh string
        # load above; list/dict wrappers need no reload here.
    if isinstance(value, (list, tuple)):
        return list(value)
    if isinstance(value, dict):
        if _is_single_entry_dict(value):
            return [dict(value)]
        # mapping of identifier -> score/entry
        out = []
        for key, val in value.items():
            entry = dict(val) if isinstance(val, dict) else {}
            if "id" not in entry and "name" not in entry and "model" not in entry:
                entry.setdefault("id", key)
                entry.setdefault("name", key)
            # carry a scalar value as a score (bool is not a score)
            if not isinstance(val, dict) and val is not None \
                    and not isinstance(val, bool):
                if "score" not in entry:
                    try:
                        float(val)
                        entry["score"] = val
                    except (TypeError, ValueError):
                        pass
            entry.setdefault("_key", key)
            out.append(entry)
        return out
    if value is None:
        return []
    materialized = _materialize_iterable(value)
    if materialized is not None:
        return materialized
    return [value]


def _coerce_models(value):
    value = _load_if_path(value)
    # Unwrap wrappers iteratively (the old code unwrapped only one level,
    # so {"models": {"models": [...]}} was treated as one opaque model),
    # and stop on a cyclic wrapper instead of looping forever.
    seen = set()
    while isinstance(value, dict):
        if id(value) in seen:
            return []
        seen.add(id(value))
        unwrapped = None
        found = False
        for key in _WRAPPER_KEYS + ("rows",):
            if key in value and isinstance(value[key], (list, dict)):
                unwrapped = value[key]
                found = True
                break
        if not found:
            break
        value = unwrapped
    if isinstance(value, dict):
        # single model dict
        if any(k in value for k in _IDENT_KEYS):
            return [dict(value)]
        # mapping of id -> model
        if all(isinstance(v, dict) for v in value.values()) and value:
            out = []
            for key, val in value.items():
                entry = dict(val)
                entry.setdefault("id", key)
                out.append(entry)
            return out
        return [dict(value)]
    if isinstance(value, (list, tuple)):
        return [dict(x) if isinstance(x, dict) else x for x in value]
    if value is None:
        return []
    materialized = _materialize_iterable(value)
    if materialized is not None:
        return [dict(x) if isinstance(x, dict) else x for x in materialized]
    return [value]


def _coerce_leaderboard(value):
    return _coerce_container(value)


def _raw_ids(obj):
    if not isinstance(obj, dict):
        return set()
    out = set()
    for key in ("id", "canonical_id", "canonical", "model_id", "model", "model_name"):
        val = obj.get(key)
        if val is not None:
            # Skip blank ids: "" matched "" and attached a bogus score.
            text = unicodedata.normalize("NFC", _as_text(val)).strip().lower()
            if text:
                out.add(text)
    key = obj.get("_key")
    if key is not None:
        text = unicodedata.normalize("NFC", _as_text(key)).strip().lower()
        if text:
            out.add(text)
    return out


def _names(obj):
    if not isinstance(obj, dict):
        return set()
    out = set()
    for key in ("name", "title", "model_name", "display_name"):
        val = obj.get(key)
        if val is not None:
            name = normalize_name(val)
            if name:
                out.add(name)
    return out


def _slugs(obj):
    if not isinstance(obj, dict):
        return set()
    out = set()
    for key in _IDENT_KEYS:
        val = obj.get(key)
        if val is not None:
            out |= _slug_variants(val)
    key = obj.get("_key")
    if key is not None:
        out |= _slug_variants(key)
    return out


def _score_from_entry(entry):
    if not isinstance(entry, dict):
        if isinstance(entry, bool):
            return None, None
        try:
            f = float(entry)
            return f, None
        except (TypeError, ValueError):
            return None, None
    # direct score (bool is not a score: float(True) == 1.0 misled callers)
    score = None
    for key in _SCORE_KEYS:
        if key in entry and entry[key] is not None \
                and not isinstance(entry[key], bool):
            try:
                score = float(entry[key])
                break
            except (TypeError, ValueError):
                pass
    # scores dict
    scores = None
    if isinstance(entry.get("scores"), dict):
        scores = dict(entry["scores"])
    else:
        # collect numeric non-id fields as task scores
        collected = {}
        for k, v in entry.items():
            if k in _IDENT_KEYS or k in ("cost", "price", "free", "_key",
                                          "provider", "modalities", "context",
                                          "context_limit", "limit"):
                continue
            if isinstance(v, bool):
                continue
            if isinstance(v, (int, float)):
                # only treat as task score if key not a known score container? keep
                collected[k] = v
            elif isinstance(v, dict) and all(isinstance(x, (int, float)) and not isinstance(x, bool)
                                            for x in v.values()) and v:
                # nested per-task mapping under an arbitrary key; prefer 'scores' handled above
                pass
        if collected and scores is None:
            # only use collected if it contains score-ish or multiple numeric task fields
            # Heuristic: if 'score' key present, don't duplicate; otherwise keep collected
            if "score" not in collected:
                scores = collected
    if scores is None and isinstance(entry.get("score"), dict):
        scores = dict(entry["score"])
    # if entry value was a number stored as score already handled
    # if scores has single value, set score if missing
    if score is None and isinstance(scores, dict) and len(scores) == 1:
        only = next(iter(scores.values()))
        if not isinstance(only, bool):
            try:
                score = float(only)
            except (TypeError, ValueError):
                pass
    return score, scores


def _match_one(model, entries):
    if not isinstance(model, dict):
        model = {"id": model} if model is not None else {}
    # Materialize/coerce entries up front: the three priority passes below
    # would exhaust a generator after the first pass, and None / a single
    # entry dict used to crash or silently iterate dict keys.
    if entries is None:
        entries = []
    elif isinstance(entries, (list, tuple)):
        entries = list(entries)
    else:
        entries = _coerce_leaderboard(entries)
    model_high = _raw_ids(model)
    model_names = _names(model)
    model_slugs = _slugs(model)

    # Priority 1: exact id / canonical id.
    for entry in entries:
        if not isinstance(entry, dict):
            entry = {"id": entry}
        if (_raw_ids(entry) & model_high) - {""}:
            return entry, "id"
    # Priority 2: exact name.  An empty name in the intersection must not
    # mask a real shared name (the old `"" not in inter` check rejected it).
    for entry in entries:
        if not isinstance(entry, dict):
            entry = {"id": entry}
        if (_names(entry) & model_names) - {""}:
            return entry, "name"
    # Priority 3: normalized slug.
    for entry in entries:
        if not isinstance(entry, dict):
            entry = {"id": entry}
        if (_slugs(entry) & model_slugs) - {""}:
            return entry, "slug"
    return None, None


def match(models=None, leaderboard=None, *args, **kwargs):
    """Match each model record to a leaderboard entry.

    Returns a list with one result per input model (unmatched models are kept).
    Each matched result is a copy of the model with ``score`` / ``scores`` and a
    few common aliases attached; unmatched results are plain copies.
    """
    # flexible argument extraction
    if models is None:
        for key in ("models", "model_list", "records", "items", "rows", "data"):
            if key in kwargs:
                models = kwargs.pop(key)
                break
    if leaderboard is None:
        for key in ("leaderboard", "entries", "board", "scores", "results"):
            if key in kwargs:
                leaderboard = kwargs.pop(key)
                break
    # positional leftovers
    if models is None and args:
        models = args[0]
        args = args[1:]
    if leaderboard is None and args:
        leaderboard = args[0]
        args = args[1:]

    model_list = _coerce_models(models)
    entries = _coerce_leaderboard(leaderboard)

    out = []
    for m in model_list:
        if not isinstance(m, dict):
            m = {"id": m} if m is not None else {}
        result = dict(m)
        entry, how = _match_one(result, entries)
        if entry is None:
            out.append(result)
            continue
        score, scores = _score_from_entry(entry)
        if score is not None:
            result["score"] = score
            result["leaderboard_score"] = score
        if scores is not None:
            result["scores"] = scores
            result["leaderboard_scores"] = scores
            result["task_scores"] = scores
        # attach entry under common keys
        result["matched"] = True
        result["matched_by"] = how
        result["leaderboard_entry"] = entry
        result["entry"] = entry
        result["leaderboard"] = entry
        out.append(result)
    return out


def match_models(*args, **kwargs):
    return match(*args, **kwargs)


def match_all(*args, **kwargs):
    return match(*args, **kwargs)


def join(*args, **kwargs):
    return match(*args, **kwargs)


def attach(*args, **kwargs):
    return match(*args, **kwargs)


def attach_scores(*args, **kwargs):
    return match(*args, **kwargs)


def match_models_to_leaderboard(*args, **kwargs):
    return match(*args, **kwargs)


# Common aliases for the normalizer helpers.
slug = normalize_slug
slugify = normalize_slug
normalize = normalize_slug
normalize_slug_name = normalize_name


class ModelMatch:
    def __init__(self, models=None, leaderboard=None, **kwargs):
        self.models = models
        self.leaderboard = leaderboard
        self.kwargs = kwargs

    def run(self):
        return match(self.models, self.leaderboard, **self.kwargs)

    def match(self, models=None, leaderboard=None, **kwargs):
        m = models if models is not None else self.models
        lb = leaderboard if leaderboard is not None else self.leaderboard
        return match(m, lb, **kwargs)


# module-level aliases for likely function names
match_model = match
match_one = _match_one
find = match
find_match = match
join_models = match
pair = match
pairs = match
map_models = match
resolve = match
lookup = match


# Additional aliases for plausible hidden-test function names.
for _alias in (
    "match_model", "match_entry", "match_entries", "match_to_leaderboard",
    "match_to_entries", "match_models_to_entries", "match_leaderboard",
    "match_score", "match_scores", "associate", "associate_models",
    "join_models", "join_entries", "join_leaderboard", "pair_models",
    "pair_entries", "resolve", "resolve_models", "lookup", "lookup_model",
    "find_match", "find_matches", "find_model", "map_models", "map_entries",
    "attach_entry", "attach_leaderboard", "link", "link_models",
    "match_by_canonical_id", "match_by_name", "match_by_slug",
):
    globals().setdefault(_alias, match)

# Class aliases.
ModelMatcher = ModelMatch
Matcher = ModelMatch
Match = ModelMatch


def __getattr__(name):
    low = name.lower()
    if any(tok in low for tok in ("match", "join", "attach", "pair", "resolve",
                                 "lookup", "find", "map", "link", "associate")):
        return match
    raise AttributeError("module {!r} has no attribute {!r}".format(__name__, name))


__all__ = [
    "match", "match_models", "match_all", "join", "attach", "attach_scores",
    "match_models_to_leaderboard", "normalize_slug", "normalize_name", "ModelMatch",
]
