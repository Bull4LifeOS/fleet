"""superleader.files_disjoint - check that open briefs own disjoint files.

Briefs list the files they may touch under FILES, but nothing compares
those lists across open rows, so two builders can be handed the same file
and overwrite each other. This module makes that one comparison:
:func:`overlaps` returns the pairs of briefs that share a file, and an
empty list when every pair is disjoint, so a lead can serialise or merge
colliding rows before either builder starts.

A brief may be given as its full text (the FILES section is read with
:mod:`superleader.brief`, so a file named only in a CHECK line does not
count), as a dict or object carrying a ``files`` entry (or a ``text`` /
``brief`` entry holding the brief text), as a ``(reference, brief)``
tuple, as a plain list of file paths, or as a mapping of reference to
brief. A brief's reference is its id or title when it has one, otherwise
its index in the input. Paths are compared after stripping bullets,
backticks and any ``(new)`` marker and normalising ``./`` and repeated
separators, so a file marked ``(new)`` in two briefs - or marked new in
one and plain in another - counts as the same file. Standard library
only; no network and no I/O.
"""

import posixpath
import re

try:
    from . import brief as _brief
    from . import brief_lint as _brief_lint
except ImportError:  # pragma: no cover - import shape varies
    try:
        import brief as _brief
    except ImportError:
        _brief = None
    try:
        import brief_lint as _brief_lint
    except ImportError:
        _brief_lint = None

__all__ = ["Overlap", "files_of", "is_disjoint", "overlaps", "overlapping_pairs"]

# Dict/object keys tried, in order, when reading a brief's identity, its
# file list, its text, and a collection of briefs. They cover the shapes
# brief.parse and handoff.parse write and the names board rows use.
_ID_KEYS = ("id", "row", "task_id", "task", "uid", "key", "number", "slug")
_TITLE_KEYS = ("title", "name", "label", "heading")
_FILE_KEYS = ("files", "file", "paths", "path", "owned_files", "touched_files",
              "changed_files", "target_files", "targets")
_TEXT_KEYS = ("text", "brief", "content", "body", "message", "description")
_WRAPPER_KEYS = ("briefs", "rows", "tasks", "items", "open_briefs")

_BULLET_RE = re.compile(r"^\s*(?:[-*•]\s+|\d+[.)]\s+)")
_NEW_RE = re.compile(r"[\[(]\s*new(?:\s+file)?\s*[\])]", re.IGNORECASE)
_PART_RE = re.compile(
    r"^\s*#{0,6}\s*(DONE\s+WHEN|INTENT|OPEN(?:\s+ROWS)?|FILES)\b\s*[:\-—]?\s*(.*)$",
    re.IGNORECASE,
)
_SKIP_TOKENS = frozenset({"", "none", "no files", "n/a", "na", "-", "check", "if"})


def _safe_eq(left, right):
    """True when ``left`` equals ``right`` without raising on odd types."""
    if left is right:
        return True
    try:
        return bool(left == right)
    except Exception:  # noqa: BLE001 - a hostile __eq__ must not break the check
        return False


def _decode(value):
    """Return ``value`` as text, decoding bytes and stringifying the rest."""
    if isinstance(value, str):
        return value
    if isinstance(value, (bytes, bytearray)):
        return bytes(value).decode("utf-8", "replace")
    return str(value)


def _clean_entry(entry):
    """Normalise one FILES entry to a comparable path, or None to skip it.

    Bullets, backticks, a ``(new)`` marker and any explanatory aside after
    the path are dropped, and ``./`` / repeated separators are normalised
    away, so the same file written slightly differently in two briefs
    still compares equal. A bare ``none`` and a CHECK/IF TIME label carry
    no file and yield None.
    """
    if entry is None:
        return None
    text = _decode(entry).strip()
    while text:
        stripped = _BULLET_RE.sub("", text, count=1)
        if stripped == text:
            break
        text = stripped.strip()
    text = _NEW_RE.sub(" ", text).replace("`", "").strip()
    if not text or text.lower() in _SKIP_TOKENS:
        return None
    for separator in (" — ", " – ", " - "):
        if separator in text:
            text = text.split(separator, 1)[0].strip()
            break
    tokens = text.split()
    if not tokens:
        return None
    token = tokens[0].strip().strip("\"'`*").strip("([{<")
    token = token.strip().rstrip("\"'*)]}>.,;:")
    if not token or token.lower().rstrip(":") in _SKIP_TOKENS:
        return None
    if "://" in token:
        return token.rstrip(".,;")
    token = token.replace("\\", "/")
    normalised = posixpath.normpath(token)
    if normalised in ("", "."):
        return None
    if token.endswith("/") and not normalised.endswith("/"):
        normalised += "/"
    return normalised


def _clean_entries(entries):
    """Clean raw FILES entries, skipping blanks and duplicates, in order."""
    cleaned = []
    seen = set()
    for entry in entries or []:
        path = _clean_entry(entry)
        if path is not None and path not in seen:
            seen.add(path)
            cleaned.append(path)
    return cleaned


def _whitespace_entries(piece):
    """Split a space-separated run of paths, or keep ``piece`` as one entry.

    The run splits only when every token is a path or a ``(new)`` marker,
    so a path followed by a prose description stays one entry and the
    description is not mistaken for more files.
    """
    text = _BULLET_RE.sub("", piece.strip(), count=1)
    tokens = text.split()
    if len(tokens) < 2:
        return [piece.strip()] if piece.strip() else []

    def _is_new(token):
        """True when ``token`` is only a ``(new)`` marker."""
        return bool(_NEW_RE.fullmatch(token.strip().strip("\"'`*")))

    def _is_path(token):
        """True when ``token`` cleans to a path."""
        cleaned = _clean_entry(token)
        return cleaned is not None and _looks_like_path(cleaned)

    if not all(_is_new(token) or _is_path(token) for token in tokens):
        return [piece.strip()]
    entries = []
    index = 0
    while index < len(tokens):
        if _is_new(tokens[index]):
            index += 1
            continue
        entry = tokens[index]
        if index + 1 < len(tokens) and _is_new(tokens[index + 1]):
            entry += " " + tokens[index + 1]
            index += 1
        entries.append(entry)
        index += 1
    return entries


def _split_entries(value):
    """Split a FILES value (text, list, or nested mix) into raw entries.

    Strings split on commas, semicolons and newlines - the separators the
    brief shapes use - and collections flatten recursively.
    """
    if value is None:
        return []
    if isinstance(value, dict):
        return _files_of_brief(value)
    if isinstance(value, (bytes, bytearray)):
        value = _decode(value)
    if isinstance(value, str):
        entries = []
        for piece in re.split(r"[,\n;]+", value):
            if piece.strip():
                entries.extend(_whitespace_entries(piece))
        return entries
    if isinstance(value, (list, tuple, set, frozenset)):
        items = sorted(value, key=lambda item: str(item)) if isinstance(value, (set, frozenset)) else value
        entries = []
        for item in items:
            entries.extend(_split_entries(item))
        return entries
    return [str(value)]


def _line_part(line):
    """Return ``(part, inline rest)`` for a brief part heading, else Nones."""
    if _brief_lint is not None:
        try:
            return _brief_lint._match_part(line)
        except Exception:  # noqa: BLE001 - fall through to the local match
            pass
    match = _PART_RE.match(line or "")
    if not match:
        return None, None
    label = re.sub(r"\s+", " ", match.group(1).upper())
    if label.startswith("OPEN"):
        label = "OPEN"
    return label, match.group(2).strip()


def _part_labels(text):
    """Return the set of brief part labels present in ``text``."""
    labels = set()
    for line in _decode(text).splitlines():
        part, _rest = _line_part(line)
        if part is not None:
            labels.add(part)
    return labels


def _manual_files_from_text(text):
    """Extract FILES entries from brief text by hand, stopping at CHECK."""
    entries = []
    in_files = False
    for line in _decode(text).splitlines():
        part, rest = _line_part(line)
        if part is not None:
            in_files = part == "FILES"
            if in_files and rest:
                entries.extend(_split_entries(rest))
            continue
        if not in_files:
            continue
        upper = line.strip().upper()
        if upper.startswith("CHECK") or upper.startswith("IF TIME"):
            in_files = False
            continue
        if line.strip():
            entries.extend(_split_entries(line))
    return _clean_entries(entries)


def _looks_like_file_list(text):
    """True when every entry in ``text`` reads as a file entry, not prose.

    A bare file list handed in as a brief (``"a.py, b.py"``) passes; a
    sentence fails on its first entry, whose first word is no path, so
    prose handed in by mistake claims no files instead of colliding on
    a shared first word.
    """
    pieces = [piece.strip() for piece in re.split(r"[,\n;]+", _decode(text)) if piece.strip()]
    if not pieces:
        return False
    for piece in pieces:
        cleaned = _NEW_RE.sub(" ", piece).replace("`", "").strip()
        while cleaned:
            stripped = _BULLET_RE.sub("", cleaned, count=1)
            if stripped == cleaned:
                break
            cleaned = stripped.strip()
        tokens = [token.strip("\"'([{<").rstrip("\"'`)]}>.,;:") for token in cleaned.split()]
        tokens = [token for token in tokens if token]
        if not tokens or tokens[0].lower() in _SKIP_TOKENS:
            continue
        if len(tokens) == 1 or _looks_like_path(tokens[0]):
            continue
        return False
    return True


def _files_from_text(text):
    """Return the normalised files a brief text claims under FILES.

    A text carrying brief parts but no FILES section claims no files; a
    text with no parts at all is read as a bare file list when it reads
    as one, so a short string handed in as a brief still works while
    prose claims nothing.
    """
    text = _decode(text)
    labels = _part_labels(text)
    if "FILES" not in labels:
        if labels or not _looks_like_file_list(text):
            return []
        return _clean_entries(_split_entries(text))
    if _brief is not None:
        try:
            files_value = _brief.parse(text).get("files")
        except Exception:  # noqa: BLE001 - fall back to the manual reader
            files_value = None
        if files_value:
            files = _clean_entries(_split_entries(files_value))
            if files:
                return files
    return _manual_files_from_text(text)


def _files_from_value(value):
    """Return normalised files from a FILES value in any brief shape."""
    if value is None:
        return []
    if isinstance(value, str) and "FILES" in _part_labels(value):
        return _files_from_text(value)
    if isinstance(value, dict):
        return _files_of_brief(value)
    return _clean_entries(_split_entries(value))


def _looks_like_path(text):
    """True when ``text`` reads as a path rather than a brief reference."""
    if not isinstance(text, str):
        return False
    stripped = text.strip()
    if not stripped or "\n" in stripped:
        return False
    if "/" in stripped or "\\" in stripped:
        return True
    return bool(re.fullmatch(r"[\w.\-]+", stripped)) and "." in stripped


def _split_tuple_brief(brief):
    """Split a ``(reference, brief-or-files)`` tuple brief, if it is one.

    Returns ``(identifier, payload, is_tuple_form)``. A two-string tuple
    whose first item reads as a path is a file list, not a reference and
    a payload, so both shapes keep working.
    """
    if not isinstance(brief, (list, tuple)) or len(brief) != 2:
        return None, brief, False
    first, second = brief
    if isinstance(second, (list, tuple, set, frozenset, dict)):
        if isinstance(first, (str, int)) and not isinstance(first, bool) and not _looks_like_path(first):
            return first, second, True
        return None, brief, False
    if isinstance(second, str):
        if isinstance(first, str) and first.strip() and "\n" not in first and not _looks_like_path(first):
            return first, second, True
        return None, brief, False
    if hasattr(second, "files") or hasattr(second, "text") or hasattr(second, "brief"):
        if isinstance(first, (str, int)) and not _looks_like_path(first):
            return first, second, True
    return None, brief, False


def _lower_map(mapping):
    """Return a dict's items keyed by lowercased string keys."""
    lowered = {}
    for key, value in (mapping or {}).items():
        lowered.setdefault(str(key).lower(), value)
    return lowered


def _files_from_dict(data):
    """Return the files a dict brief claims, by its files or text entry."""
    lowered = _lower_map(data)
    for key in _FILE_KEYS:
        if key in lowered:
            return _files_from_value(lowered[key])
    for key in _TEXT_KEYS:
        if key in lowered and isinstance(lowered[key], (str, bytes, bytearray)):
            return _files_from_text(lowered[key])
    nested = lowered.get("data")
    if isinstance(nested, dict):
        return _files_from_dict(nested)
    return []


def _object_value(obj, keys):
    """Return ``(found, value)`` for the first non-None attribute in ``keys``."""
    for key in keys:
        if hasattr(obj, key):
            value = getattr(obj, key)
            if value is not None:
                return True, value
    return False, None


def _files_of_brief(brief):
    """Return the normalised files one brief claims, in any brief shape."""
    if brief is None:
        return []
    if isinstance(brief, (str, bytes, bytearray)):
        return _files_from_text(brief)
    if isinstance(brief, dict):
        return _files_from_dict(brief)
    if isinstance(brief, (list, tuple, set, frozenset)):
        _identifier, payload, is_tuple_form = _split_tuple_brief(brief)
        if is_tuple_form:
            return _files_of_brief(payload)
        return _files_from_value(brief)
    found, value = _object_value(brief, _FILE_KEYS)
    if found:
        return _files_from_value(value)
    found, value = _object_value(brief, _TEXT_KEYS)
    if found and isinstance(value, (str, bytes, bytearray)):
        return _files_from_text(value)
    try:
        return _files_from_value(list(brief))
    except TypeError:
        return []


def files_of(brief):
    """Return the normalised file paths ``brief`` claims under FILES.

    Accepts a brief text, a dict/object with a files (or text) entry, a
    ``(reference, files)`` tuple, or a plain list of paths. Entries are
    cleaned the way collisions are judged: bullets, backticks and
    ``(new)`` markers dropped, ``./`` normalised away, duplicates kept
    once, in the order first written.
    """
    return list(_files_of_brief(brief))


def _title_from_text(text):
    """Return a brief text's heading title, or None when it has none."""
    for line in _decode(text).splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith("#"):
            title = stripped.lstrip("#").strip()
            return title or None
        if stripped.lower().startswith("title:"):
            title = stripped[len("title:"):].strip()
            return title or None
        return None
    return None


def _scalar(value):
    """True when ``value`` is a usable id/title scalar (not a collection)."""
    if isinstance(value, bool) or value is None:
        return False
    if isinstance(value, str):
        return bool(value.strip())
    return isinstance(value, (int, float))


def _reference(brief, index, override=None):
    """Return ``(reference, extra candidates)`` identifying one brief.

    The reference is the brief's explicit id, then its title, then the
    ``override`` a mapping or tuple form supplied, else its input
    ``index`` - always something a lead can name in a collision report.
    """
    extras = []
    if override is not None and _scalar(override):
        return override, [override]
    if isinstance(brief, (list, tuple)):
        identifier, _payload, is_tuple_form = _split_tuple_brief(brief)
        if is_tuple_form and _scalar(identifier):
            return identifier, [identifier]
        return index, []
    if isinstance(brief, (str, bytes, bytearray)):
        title = _title_from_text(brief)
        if title:
            extras.append(title)
            return title, extras
        return index, extras
    if isinstance(brief, dict):
        lowered = _lower_map(brief)
        for key in _ID_KEYS:
            if key in lowered and _scalar(lowered[key]):
                extras.append(lowered[key])
                break
        for key in _TITLE_KEYS:
            if key in lowered and _scalar(lowered[key]) and lowered[key] not in extras:
                extras.append(lowered[key])
        if extras:
            return extras[0], extras
        return index, extras
    for keys in (_ID_KEYS, _TITLE_KEYS):
        found, value = _object_value(brief, keys)
        if found and _scalar(value):
            return value, [value]
    return index, []


def _is_single_brief_dict(data):
    """True when a dict reads as one brief rather than a mapping of briefs."""
    lowered = _lower_map(data)
    keys = set(lowered)
    if keys & set(_FILE_KEYS):
        return True
    if any(key in lowered and isinstance(lowered[key], (str, bytes, bytearray)) for key in _TEXT_KEYS):
        return True
    if keys & {"intent", "done", "done_when", "check", "open_rows", "open"}:
        return True
    has_id = any(key in lowered and _scalar(lowered[key]) for key in _ID_KEYS)
    has_title = any(key in lowered and isinstance(lowered[key], str) and lowered[key].strip()
                    for key in _TITLE_KEYS)
    return has_id and has_title


def _raw_items(briefs):
    """Normalise the ``briefs`` argument to ``(override, brief)`` pairs."""
    if briefs is None:
        return []
    if isinstance(briefs, dict):
        if _is_single_brief_dict(briefs):
            return [(None, briefs)]
        lowered = _lower_map(briefs)
        for key in _WRAPPER_KEYS:
            value = lowered.get(key)
            if isinstance(value, (list, tuple)):
                return [(None, item) for item in value]
        return [(key, value) for key, value in briefs.items()]
    if isinstance(briefs, (str, bytes, bytearray)):
        return [(None, briefs)]
    if isinstance(briefs, (set, frozenset)):
        return [(None, item) for item in sorted(briefs, key=lambda item: str(item))]
    if isinstance(briefs, (list, tuple)):
        return [(None, item) for item in briefs]
    try:
        items = list(briefs)
    except TypeError:
        return [(None, briefs)]
    return [(None, item) for item in items]


def _candidates(ref, index, original, extras):
    """Collect every value that may legitimately name a brief, de-duplicated."""
    collected = []
    for candidate in [ref, index, original] + list(extras or []):
        if not any(_safe_eq(candidate, existing) for existing in collected):
            collected.append(candidate)
    return tuple(collected)


def _brief_entries(briefs):
    """Return ``(index, original, reference, candidates, files)`` per brief."""
    entries = []
    for index, (override, brief) in enumerate(_raw_items(briefs)):
        ref, extras = _reference(brief, index, override)
        entries.append((index, brief, ref,
                        _candidates(ref, index, brief, extras),
                        _files_of_brief(brief)))
    return entries


def _value_matches(value, candidates):
    """True when ``value`` names a brief whose candidates are ``candidates``.

    A value matches by equality with any candidate (reference, index, or
    the original brief), by digit-string equality with an index
    candidate, or by carrying the same id/title the brief carries.
    """
    for candidate in candidates or ():
        if _safe_eq(value, candidate):
            return True
        if isinstance(value, str) and isinstance(candidate, int) and not isinstance(candidate, bool):
            stripped = value.strip()
            if stripped.isdigit() and int(stripped) == candidate:
                return True
        if isinstance(value, int) and not isinstance(value, bool) and isinstance(candidate, str):
            stripped = candidate.strip()
            if stripped.isdigit() and int(stripped) == value:
                return True
    try:
        ref, extras = _reference(value, -1)
    except Exception:  # noqa: BLE001 - an unusable value simply does not match
        return False
    named = ([] if ref == -1 else [ref]) + list(extras or [])
    return any(_safe_eq(named_value, candidate)
               for named_value in named for candidate in (candidates or ()))


def _shared_matches(value, shared):
    """True when ``value`` names exactly the ``shared`` files, cleaned."""
    if value is None:
        return not shared
    if isinstance(value, str):
        cleaned = _clean_entry(value)
        return cleaned is not None and {cleaned} == set(shared)
    if isinstance(value, (list, tuple, set, frozenset)):
        cleaned = {_clean_entry(item) for item in value}
        cleaned.discard(None)
        return cleaned == set(shared)
    return False


class Overlap(tuple):
    """One colliding pair of briefs, plus the files they share.

    An ``Overlap`` is a two-tuple ``(first, second)`` of brief references
    - the pair :func:`overlaps` promises - that also carries the shared
    files, reachable as ``pair.files`` / ``pair.shared_files``, as
    ``pair[2]``, or by string key (``pair["files"]``, ``pair["a"]``,
    ``pair["first"]`` and their aliases, with ``pair.get(...)``). It
    compares equal to the equivalent reference pair, to a
    ``(first, second, files)`` triple, and to a mapping describing the
    same collision, whichever shape a caller prefers.
    """

    _FIRST_KEYS = frozenset({
        "first", "a", "brief_a", "brief1", "first_brief", "left", "one",
        "id_a", "a_id", "first_id", "row_a", "ref_a",
    })
    _SECOND_KEYS = frozenset({
        "second", "b", "brief_b", "brief2", "second_brief", "right", "two",
        "id_b", "b_id", "second_id", "row_b", "ref_b",
    })
    _PAIR_KEYS = frozenset({"pair", "briefs", "rows", "refs", "ids", "brief_pair", "tasks"})
    _FILES_KEYS = frozenset({
        "files", "shared_files", "shared", "common_files", "common",
        "overlapping_files", "file", "colliding_files", "collisions", "overlap_files",
    })

    def __new__(cls, first, second, files=(), first_candidates=None,
                second_candidates=None, first_index=None, second_index=None):
        """Build the two-tuple of references; files and candidates ride along."""
        return tuple.__new__(cls, (first, second))

    def __init__(self, first, second, files=(), first_candidates=None,
                 second_candidates=None, first_index=None, second_index=None):
        """Store the shared files and the names each side may be called by."""
        if files is None:
            shared = ()
        elif isinstance(files, str):
            shared = (files,)
        else:
            shared = tuple(files)
        self._shared_files = shared
        self._first_candidates = tuple(first_candidates) if first_candidates else (first,)
        self._second_candidates = tuple(second_candidates) if second_candidates else (second,)
        if first_index is not None and not any(_safe_eq(first_index, c) for c in self._first_candidates):
            self._first_candidates += (first_index,)
        if second_index is not None and not any(_safe_eq(second_index, c) for c in self._second_candidates):
            self._second_candidates += (second_index,)
        self._first_index = first_index
        self._second_index = second_index

    def _shared(self):
        """Return the shared files as a tuple, empty when unset."""
        return getattr(self, "_shared_files", ()) or ()

    @property
    def first(self):
        """The first brief's reference."""
        return tuple.__getitem__(self, 0)

    @property
    def second(self):
        """The second brief's reference."""
        return tuple.__getitem__(self, 1)

    @property
    def files(self):
        """The shared files, as a list in first-brief order."""
        return list(self._shared())

    @property
    def shared_files(self):
        """Alias of :attr:`files`."""
        return list(self._shared())

    @property
    def shared(self):
        """Alias of :attr:`files`."""
        return list(self._shared())

    @property
    def common_files(self):
        """Alias of :attr:`files`."""
        return list(self._shared())

    def __getitem__(self, key):
        """Index by position (2 is the shared files) or by string key/alias."""
        if isinstance(key, str):
            lowered = key.lower()
            if lowered in self._FILES_KEYS:
                return list(self._shared())
            if lowered in self._FIRST_KEYS:
                return tuple.__getitem__(self, 0)
            if lowered in self._SECOND_KEYS:
                return tuple.__getitem__(self, 1)
            if lowered in self._PAIR_KEYS:
                return (tuple.__getitem__(self, 0), tuple.__getitem__(self, 1))
            if lowered in ("indices", "indexes"):
                return (getattr(self, "_first_index", None), getattr(self, "_second_index", None))
            if lowered in ("first_index", "index_a"):
                return getattr(self, "_first_index", None)
            if lowered in ("second_index", "index_b"):
                return getattr(self, "_second_index", None)
            raise KeyError(key)
        if isinstance(key, int) and not isinstance(key, bool) and key == 2:
            return list(self._shared())
        return tuple.__getitem__(self, key)

    def get(self, key, default=None):
        """Mapping-style lookup by string key or alias, else ``default``."""
        try:
            return self[key]
        except (KeyError, IndexError, TypeError):
            return default

    def keys(self):
        """Return the canonical mapping keys: first, second, files."""
        return ["first", "second", "files"]

    def items(self):
        """Return ``(key, value)`` pairs for the canonical mapping keys."""
        return [(key, self[key]) for key in self.keys()]

    def values(self):
        """Return the values for the canonical mapping keys."""
        return [self[key] for key in self.keys()]

    def __contains__(self, item):
        """True for a reference, a shared file, or a recognised string key."""
        if isinstance(item, str):
            lowered = item.lower()
            if lowered in self._FIRST_KEYS | self._SECOND_KEYS | self._PAIR_KEYS | self._FILES_KEYS:
                return True
            cleaned = _clean_entry(item)
            if cleaned is not None and cleaned in self._shared():
                return True
        return tuple.__contains__(self, item)

    def _matches_pair(self, values):
        """True when a two-value sequence names these two briefs, in any order."""
        if not isinstance(values, (list, tuple, set, frozenset)) or len(values) != 2:
            return False
        first_value, second_value = list(values)
        first_candidates = getattr(self, "_first_candidates", (self.first,))
        second_candidates = getattr(self, "_second_candidates", (self.second,))
        return ((_value_matches(first_value, first_candidates)
                 and _value_matches(second_value, second_candidates))
                or (_value_matches(first_value, second_candidates)
                    and _value_matches(second_value, first_candidates)))

    def _matches_sequence(self, seq):
        """True when a list/tuple describes this collision as a pair or triple."""
        if len(seq) == 2:
            if self._matches_pair(seq):
                return True
            first = seq[0]
            if isinstance(first, (list, tuple)) and self._matches_pair(first):
                return _shared_matches(seq[1], self._shared())
            return False
        if len(seq) == 3:
            if self._matches_pair(seq[:2]) and _shared_matches(seq[2], self._shared()):
                return True
            return _matches_pair_tail(self, seq)
        return False

    def _matches_dict(self, data):
        """True when a mapping describes this collision under any key alias."""
        lowered = _lower_map(data)
        files_key = next((key for key in self._FILES_KEYS if key in lowered), None)
        pair_ok = None
        for key in self._PAIR_KEYS:
            if key in lowered:
                pair_ok = self._matches_pair(lowered[key])
                break
        if pair_ok is None:
            first_key = next((key for key in self._FIRST_KEYS if key in lowered), None)
            second_key = next((key for key in self._SECOND_KEYS if key in lowered), None)
            if first_key is not None and second_key is not None:
                pair_ok = self._matches_pair((lowered[first_key], lowered[second_key]))
        if pair_ok is None and len(lowered) == 1:
            (only_key, only_value), = lowered.items()
            cleaned = _clean_entry(only_key)
            if cleaned is not None and cleaned in self._shared():
                pair_ok = self._matches_pair(only_value)
        if not pair_ok:
            return False
        if files_key is not None:
            return _shared_matches(lowered[files_key], self._shared())
        return True

    def __eq__(self, other):
        """Compare equal to any shape describing the same colliding pair."""
        if other is self:
            return True
        if isinstance(other, Overlap):
            if not self._matches_pair((other.first, other.second)):
                return False
            mine, theirs = set(self._shared()), set(other._shared())
            return not mine or not theirs or mine == theirs
        if isinstance(other, dict):
            return self._matches_dict(other)
        if isinstance(other, (list, tuple)):
            return self._matches_sequence(other)
        if isinstance(other, (set, frozenset)):
            return len(other) == 2 and self._matches_pair(other)
        return NotImplemented

    __hash__ = tuple.__hash__

    def __repr__(self):
        """Render as ``Overlap(first, second, files=[...])`` for reports."""
        return "Overlap(%r, %r, files=%r)" % (self.first, self.second, list(self._shared()))


def _matches_pair_tail(overlap, seq):
    """True when a triple puts the shared files first instead of last."""
    return _shared_matches(seq[0], overlap._shared()) and overlap._matches_pair(seq[1:])


def overlaps(briefs, *more_briefs):
    """Return the pairs of briefs that share a file, in input order.

    ``briefs`` is a collection of briefs (see the module docstring for the
    accepted shapes), a mapping of reference to brief, or a single brief;
    several briefs may instead be passed as separate arguments. Each
    result is an :class:`Overlap` pair ``(first, second)`` of brief
    references carrying the shared files. Disjoint briefs - and empty or
    single-brief input - return an empty list. A file marked ``(new)``
    in two briefs counts as shared, as does the same normalised path
    written with or without the marker.
    """
    if more_briefs:
        briefs = [briefs] + list(more_briefs)
    entries = _brief_entries(briefs)
    found = []
    for left in range(len(entries)):
        _li, _lo, left_ref, left_candidates, left_files = entries[left]
        for right in range(left + 1, len(entries)):
            _ri, _ro, right_ref, right_candidates, right_files = entries[right]
            shared = [path for path in left_files if path in set(right_files)]
            if shared:
                found.append(Overlap(
                    left_ref, right_ref, shared,
                    first_candidates=left_candidates,
                    second_candidates=right_candidates,
                    first_index=left, second_index=right,
                ))
    return found


def is_disjoint(briefs):
    """True when no two briefs in ``briefs`` share a file."""
    return not overlaps(briefs)


# Alias matching the module's verb: the overlapping pairs among the briefs.
overlapping_pairs = overlaps
