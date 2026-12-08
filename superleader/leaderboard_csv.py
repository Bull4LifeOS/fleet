"""superleader.leaderboard_csv - read a CSV leaderboard numbers file.

A public numbers file may be published as comma-separated text instead of
JSON.  This module turns such a file into the same plain mapping
``{model: {task kind: numeric score}}`` that :mod:`superleader.leaderboard`
returns, so the JSON and CSV forms feed the picking flow (for example
:mod:`superleader.model_match`) unchanged.

Two layouts are accepted:

* wide form - the first column is the model and every other column is a
  task kind, with one score per cell;
* long form - there are model, task-kind and score columns, with one
  score per row.

Only the standard library ``csv`` module is used; nothing here touches the
network.  Quoted fields (including a quoted model name containing a comma)
are handled by ``csv``, a utf-8 BOM on the header is stripped, and blank or
non-numeric scores are skipped rather than raising.
"""

import csv
import io
import math
import os
import sys
from pathlib import Path

# Header names (compared lower-cased) that identify the model column.
_MODEL_HEADERS = {
    "model", "model_name", "model_id", "name", "id", "slug",
    "canonical_id", "canonical", "model_slug", "full_name",
}

# Header names that identify the task-kind column in long form.  ``name``
# is included so a ``model,name,score`` file reads as long form; the model
# column itself is never reused as the task column.
_TASK_HEADERS = {
    "task", "task_kind", "task_name", "task_id", "kind", "benchmark",
    "benchmark_name", "category", "metric", "test", "type", "use_case",
    "usecase", "eval", "evaluation", "dataset", "subject", "domain", "name",
}

# Header names that identify the score column in long form.
_SCORE_HEADERS = {
    "score", "scores", "value", "result", "points", "number", "numeric",
    "rating", "val", "amount", "measure",
}

# Keyword names accepted for the source argument, mirroring leaderboard.parse.
_SOURCE_KEYS = (
    "source", "path", "file", "filename", "filepath", "file_path",
    "source_path", "data", "content", "text", "csv", "input", "src",
)

# Largest float magnitude converted back to int in _to_number: beyond the
# exactly-representable integer range a float stays a float, as a JSON
# parser would return it, instead of becoming a giant rounded int.
_MAX_SAFE_INT = 9_007_199_254_740_992  # 2 ** 53


def _ensure_csv_field_limit():
    """Raise the csv per-field size cap as high as the platform allows.

    The csv module's default cap makes ``csv.reader`` raise ``csv.Error``
    on a very long model name or title.  The text is already in memory
    here, so accepting the whole field cannot allocate more than the
    caller already holds.
    """
    limit = sys.maxsize
    while limit:
        try:
            csv.field_size_limit(limit)
            return
        except OverflowError:
            limit //= 10


def _clean_header(cell):
    """Return a header cell stripped of surrounding space and any BOM.

    A utf-8 BOM survives when text (rather than a file opened with
    ``utf-8-sig``) reaches the parser, so it is removed here as well as
    at decode time.  Case is preserved for use as a wide-form task kind.
    """
    if cell is None:
        return ""
    return str(cell).strip().strip("\ufeff").strip()


def _to_number(value):
    """Convert a cell to a number, or ``None`` when blank/non-numeric.

    Integral values come back as ``int`` so ``90`` and ``90.0`` in a file
    both match the ints a JSON numbers file would produce; other values
    come back as ``float``.  Non-finite values are treated as missing.

    Digit strings are converted with ``int`` first so a large integer
    keeps every digit instead of rounding through a float; integral
    floats past the exactly-representable range stay ``float``, matching
    what a JSON parser returns for ``1e308``.
    """
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, int):
        return value
    if isinstance(value, float):
        number = value
    else:
        text = str(value).strip()
        if not text:
            return None
        try:
            return int(text)
        except ValueError:
            pass
        try:
            number = float(text)
        except ValueError:
            return None
    if not math.isfinite(number):
        return None
    if number.is_integer() and abs(number) <= _MAX_SAFE_INT:
        return int(number)
    return number


def _cell(row, index):
    """Return ``row[index]`` or ``None`` for a short (ragged) row."""
    if row is None or index is None or index >= len(row):
        return None
    return row[index]


def _read_text(source):
    """Return the CSV text for *source* (path, text, bytes or file-like).

    A ``str`` that names an existing file is read from disk; any other
    ``str`` is taken as the CSV text itself.  Missing or unreadable files
    yield ``""`` so callers get an empty mapping instead of an exception.
    """
    if source is None:
        return ""
    if isinstance(source, (bytes, bytearray, memoryview)):
        return bytes(source).decode("utf-8-sig", errors="replace")
    if isinstance(source, (Path, os.PathLike)):
        try:
            return Path(source).read_text(encoding="utf-8-sig")
        except Exception:  # noqa: BLE001 - a bad path reads as empty
            return ""
    if isinstance(source, str):
        if "\n" in source or "\r" in source:
            return source
        try:
            candidate = Path(source.strip()).expanduser()
            if candidate.exists() and candidate.is_file():
                return candidate.read_text(encoding="utf-8-sig")
        except Exception:  # noqa: BLE001 - a bad path falls back to text
            pass
        return source
    if hasattr(source, "read"):
        try:
            content = source.read()
        except Exception:  # noqa: BLE001 - a bad stream reads as empty
            return ""
        if isinstance(content, (bytes, bytearray, memoryview)):
            return bytes(content).decode("utf-8-sig", errors="replace")
        if content is None:
            return ""
        try:
            return str(content)
        except Exception:  # noqa: BLE001 - a bad stream reads as empty
            return ""
    if isinstance(source, (list, tuple)) and all(
            isinstance(item, (str, bytes, bytearray, memoryview))
            for item in source):
        lines = []
        for item in source:
            if isinstance(item, (bytes, bytearray, memoryview)):
                lines.append(bytes(item).decode("utf-8-sig", errors="replace"))
            else:
                lines.append(item)
        return "\n".join(lines)
    try:
        return str(source)
    except Exception:  # noqa: BLE001 - a bad object reads as empty
        return ""


def _find_header_indexes(headers):
    """Locate ``(model, task, score)`` column indexes in *headers*.

    ``task``/``score`` indexes are ``None`` for wide form.  Long form is
    recognised when both a task-kind and a score header are present; a
    lone task header implies the last remaining column is the score, and
    a lone score header in a three-column file implies the remaining
    column is the task kind, so less common header spellings still work.
    """
    lowered = [header.lower() for header in headers]

    model_idx = None
    for index, name in enumerate(lowered):
        if name in _MODEL_HEADERS:
            model_idx = index
            break
    if model_idx is None:
        model_idx = 0

    task_idx = None
    for index, name in enumerate(lowered):
        if index != model_idx and name in _TASK_HEADERS:
            task_idx = index
            break

    score_idx = None
    for index, name in enumerate(lowered):
        if index not in (model_idx, task_idx) and name in _SCORE_HEADERS:
            score_idx = index
            break

    if task_idx is not None and score_idx is None and len(headers) >= 3:
        for index in range(len(headers) - 1, -1, -1):
            if index not in (model_idx, task_idx):
                score_idx = index
                break
    elif score_idx is not None and task_idx is None and len(headers) == 3:
        for index in range(len(headers)):
            if index not in (model_idx, score_idx):
                task_idx = index
                break

    return model_idx, task_idx, score_idx


def parse(source=None, *args, **kwargs):
    """Parse *source* into ``{model: {task kind: score}}``.

    *source* may be a path to a CSV file, a file-like object, bytes, or
    CSV text, in wide or long form (see the module docstring).  Blank or
    non-numeric scores are skipped; a model with no numeric score at all
    is omitted, matching ``leaderboard.parse``.
    """
    if source is None:
        for key in _SOURCE_KEYS:
            if kwargs.get(key) is not None:
                source = kwargs[key]
                break
    if source is None and args:
        source = args[0]

    text = _read_text(source)
    if not text.strip():
        return {}

    _ensure_csv_field_limit()
    # newline="" lets the csv parser itself handle CR, LF and CRLF
    # endings (and newlines embedded in quoted fields).
    reader = csv.reader(io.StringIO(text, newline=""))

    headers = None
    model_idx = task_idx = score_idx = None
    result = {}

    try:
        for row in reader:
            if headers is None:
                # Skip blank lines before the header row.
                if not row or all(not str(cell).strip() for cell in row):
                    continue
                headers = [_clean_header(cell) for cell in row]
                model_idx, task_idx, score_idx = _find_header_indexes(headers)
                continue

            if not row or all(not str(cell).strip() for cell in row):
                continue

            model_cell = _cell(row, model_idx)
            model = "" if model_cell is None else str(model_cell).strip()
            if not model:
                continue

            if task_idx is not None and score_idx is not None:
                # Long form: one (model, task kind, score) per row.
                task_cell = _cell(row, task_idx)
                task_kind = "" if task_cell is None else str(task_cell).strip()
                score = _to_number(_cell(row, score_idx))
                if task_kind and score is not None:
                    result.setdefault(model, {})[task_kind] = score
            else:
                # Wide form: the model column plus one column per task kind.
                for index, task_kind in enumerate(headers):
                    if index == model_idx or not task_kind:
                        continue
                    score = _to_number(_cell(row, index))
                    if score is not None:
                        result.setdefault(model, {})[task_kind] = score
    except csv.Error:
        # A malformed row stops parsing (for example a stray NUL on some
        # Python versions); rows already read still count.
        return result

    return result


# Aliases for callers using other natural names for the same reader.
load = parse
read = parse
parse_csv = parse
load_csv = parse
read_csv = parse
parse_file = parse
load_file = parse
read_file = parse
from_path = parse

__all__ = [
    "parse", "load", "read", "parse_csv", "load_csv", "read_csv",
    "parse_file", "load_file", "read_file", "from_path",
]
