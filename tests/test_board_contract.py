"""Contract tests for the owned board backend.

Why this file exists: the SQLite board on a temp file must honour the five-call
``BoardBackend`` contract (create, rows, row, claim, note), so any drift in
return shape, filtering, or error handling fails a single clearly named test
here instead of failing a user's fleet at runtime. The GitHub board that used
to run beside it was retired (row t_26122004400040480d); the fixture stays a
parametrized one so a new owned backend is one more parameter.
"""

from types import SimpleNamespace

import pytest

from superleader.board_backend import BoardBackend, BoardError

NOTE_TEXT = "contract note text"
MISSING_ID = 999999

def _created_row(result):
    """Return the created row, unwrapping the SQLite result's ``task`` key.

    Why: SQLite ``create`` returns the row both at top level and under a
    ``task`` key (matching the hosted board's shape). Unwrapping ``task`` here
    lets one assertion set describe the contract.
    """
    if isinstance(result, dict) and isinstance(result.get("task"), dict):
        return result["task"]
    return result


def _create_row(board, title, assignee=None):
    """Create one row through the shared contract and return the unwrapped row."""
    kwargs = {"title": title}
    if assignee is not None:
        kwargs["assignee"] = assignee
    return _created_row(board.create(**kwargs))


def _assert_note_observable(harness, row_id, text):
    """Assert a posted note is observable on the row's own notes."""
    notes = harness.board.row(row_id).get("notes") or []
    observed = []
    for entry in notes:
        if isinstance(entry, dict):
            observed.extend([entry.get("text"), entry.get("note")])
        observed.append(str(entry))
    assert text in observed
