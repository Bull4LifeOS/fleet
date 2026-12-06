"""superleader.board_transfer - export and import board rows as JSON.

A user who owns a board wants a backup, or wants to move rows between the
local SQLite board and the GitHub Issues board, without hand-writing a script
against whichever backend they happen to have. This module is that move, in
one place: :func:`export_rows` writes ``board.rows()`` to a JSON file (a
top-level list), and :func:`import_rows` reads such a file back, recreating
every row through the target board's ``create`` call -- so the target backend
generates fresh ids -- and then replays each row's note texts through its
``note`` call, because notes do not travel inside a created row on every
backend (on the GitHub backend they are comments on the new issue).

Only the five board calls are used (``rows`` for export, ``create`` and
``note`` for import), so any backend offering that interface works. The
hosted client has no ``create`` call, so it is out of scope as an import
target until it gains one.
"""

import json
from pathlib import Path

# Keys stripped from a row before it is recreated on the target board: the
# source backend's identity and locator must never be reused, because the
# target generates fresh ids (and its own URLs/state derived from status).
_SOURCE_ONLY_KEYS = ("id", "number", "url", "html_url", "state")

# Row keys whose values carry note texts to replay after creation. Notes are
# popped from the create payload so they are not stored twice -- once inside
# the row on backends that accept them, and again through ``note``.
_NOTE_KEYS = ("notes", "note", "comments")

# Fields that may hold a note's text inside a stored note entry, in the order
# backends tend to use them (SQLite stores both "note" and "text").
_NOTE_TEXT_KEYS = ("text", "note", "body", "message", "content", "comment")


def _note_text(entry):
    """Return the text of one stored note entry, or ``None`` if it has none.

    Entries arrive in several shapes: a plain string, or a dict carrying the
    text under ``text``/``note``/``body``/``message``. Anything else is
    stringified, so a note is never silently dropped for its shape alone.
    """
    if entry is None:
        return None
    if isinstance(entry, dict):
        for key in _NOTE_TEXT_KEYS:
            value = entry.get(key)
            if value is not None and value != "":
                return value if isinstance(value, str) else str(value)
        return None
    return entry if isinstance(entry, str) else str(entry)


def _note_texts(row):
    """Collect a row's note texts, in order, from its notes-bearing keys.

    ``notes``/``comments`` may be a list of entries or a single entry, and a
    singular ``note`` string or entry is honoured too, so hand-written export
    files work as well as files this module wrote.
    """
    texts = []
    for key in _NOTE_KEYS:
        if key not in row:
            continue
        value = row[key]
        entries = value if isinstance(value, list) else [value]
        for entry in entries:
            text = _note_text(entry)
            if text:
                texts.append(text)
    return texts


def _created_id(created):
    """Return the new row's id from a ``create`` result.

    Backends wrap the created row differently (the SQLite board also nests it
    under ``task``; the GitHub board reports the issue ``number``), so the id
    is looked up at the top level first, then inside those wrappers.
    """
    if isinstance(created, (str, int)):
        return created
    if isinstance(created, dict):
        for key in ("id", "number"):
            if created.get(key) is not None:
                return created[key]
        for wrapper in ("task", "issue", "row"):
            nested = created.get(wrapper)
            if isinstance(nested, dict):
                for key in ("id", "number"):
                    if nested.get(key) is not None:
                        return nested[key]
    raise RuntimeError("board create() did not return a row id: %r" % (created,))


def _import_payload(item):
    """Split one export item into a create payload and its note texts.

    The payload drops the source-only keys (fresh ids on the target) and the
    notes (replayed separately through ``note``). Labels given as dicts with a
    ``name`` -- the raw issue shape -- are flattened to plain names, which is
    what the GitHub backend's ``create`` expects.
    """
    payload = dict(item)
    nested = payload.pop("task", None)
    if isinstance(nested, dict) and "title" not in payload:
        merged = dict(nested)
        merged.update(payload)
        payload = merged
    note_texts = _note_texts(payload)
    for key in _SOURCE_ONLY_KEYS + _NOTE_KEYS:
        payload.pop(key, None)
    labels = payload.get("labels")
    if isinstance(labels, list):
        payload["labels"] = [
            label.get("name") if isinstance(label, dict) else label
            for label in labels
            if label is not None and (not isinstance(label, dict) or label.get("name"))
        ]
    return payload, note_texts


def export_rows(board, path):
    """Write every row on ``board`` to ``path`` as a JSON list; return the count.

    Parent folders of ``path`` are created when needed, so a nested backup
    path works without ceremony. Rows are written as the backend reports
    them, notes included, which is exactly the list :func:`import_rows`
    reads back.
    """
    rows = board.rows() or []
    exported = [dict(row) if isinstance(row, dict) else row for row in rows]
    destination = Path(path)
    parent = destination.parent
    if str(parent) not in ("", "."):
        parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(
        json.dumps(exported, ensure_ascii=False, indent=2, default=str) + "\n",
        encoding="utf-8",
    )
    return len(exported)


def import_rows(board, path):
    """Recreate the rows in the JSON file at ``path`` on ``board``.

    The file must hold a top-level JSON list of row objects, each with a
    non-empty ``title``; anything else raises :exc:`ValueError` before a
    single row is created. Each row is recreated through ``board.create``
    without its source id, so the target backend generates fresh ids, and its
    note texts are then replayed through ``board.note`` on the new row.
    Returns the new row ids, in file order.
    """
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise ValueError("board export must be a JSON list of rows")

    # Validate everything up front, so a malformed file creates nothing.
    prepared = []
    for index, item in enumerate(data):
        if not isinstance(item, dict):
            raise ValueError("row %d is not a JSON object" % index)
        candidate = item
        nested = item.get("task")
        if isinstance(nested, dict) and "title" not in candidate:
            candidate = nested
        title = candidate.get("title")
        if not isinstance(title, str) or not title.strip():
            raise ValueError("row %d has no title" % index)
        prepared.append(_import_payload(item))

    new_ids = []
    for payload, note_texts in prepared:
        created = board.create(**payload)
        new_id = _created_id(created)
        for text in note_texts:
            board.note(new_id, text)
        new_ids.append(new_id)
    return new_ids


__all__ = ["export_rows", "import_rows"]
