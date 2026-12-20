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
from superleader.sqlite_board import SqliteBoard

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


@pytest.fixture(params=["sqlite"], ids=["sqlite"])
def contract_board(request, tmp_path):
    """Yield one owned backend per parameter, plus its observable test surface."""
    if request.param == "sqlite":
        board = SqliteBoard(tmp_path / "board.db")
        try:
            yield SimpleNamespace(board=board, fake=None, backend="sqlite")
        finally:
            board.close()


def test_create_returns_id_title_and_open_status(contract_board):
    """Create returns a row id with the given title and status ``open``."""
    board = contract_board.board
    assert isinstance(board, BoardBackend)

    created = _create_row(board, "contract alpha", assignee="agent-a")

    assert created["id"]
    assert created["title"] == "contract alpha"
    assert created["status"] == "open"


def test_rows_filter_by_assignee_and_status(contract_board):
    """``rows`` filters by assignee and by status."""
    board = contract_board.board
    _create_row(board, "contract alpha", assignee="agent-a")
    _create_row(board, "contract beta", assignee="agent-b")

    assert [row["title"] for row in board.rows(assignee="agent-a")] == ["contract alpha"]
    assert [row["title"] for row in board.rows(assignee="agent-b")] == ["contract beta"]
    assert {row["title"] for row in board.rows(status="open")} == {
        "contract alpha",
        "contract beta",
    }
    assert [row["title"] for row in board.rows(assignee="agent-a", status="open")] == [
        "contract alpha"
    ]
    assert board.rows(status="claimed") == []


def test_row_round_trips_title(contract_board):
    """``row(id)`` returns the row created earlier, with its title intact."""
    board = contract_board.board
    created = _create_row(board, "contract alpha", assignee="agent-a")

    fetched = board.row(created["id"])

    assert fetched["id"] == created["id"]
    assert fetched["title"] == "contract alpha"


def test_claim_makes_row_report_claimed(contract_board):
    """After ``claim``, the row reports status ``claimed``."""
    board = contract_board.board
    created = _create_row(board, "contract alpha", assignee="agent-a")

    claimed = _created_row(board.claim(created["id"]))

    assert claimed["status"] == "claimed"
    assert board.row(created["id"])["status"] == "claimed"
    assert [row["title"] for row in board.rows(status="claimed")] == ["contract alpha"]


def test_row_for_missing_id_raises_board_error(contract_board):
    """``row`` for a missing id raises ``BoardError``."""
    with pytest.raises(BoardError):
        contract_board.board.row(MISSING_ID)


def test_note_is_observable_for_backend(contract_board):
    """A posted note is observable on the row notes."""
    board = contract_board.board
    created = _create_row(board, "contract alpha", assignee="agent-a")

    board.note(created["id"], NOTE_TEXT)

    _assert_note_observable(contract_board, created["id"], NOTE_TEXT)


def test_five_call_scenario_create_rows_row_claim_note(contract_board):
    """Run create, rows, row, claim, then note as one scenario.

    Why one end-to-end scenario alongside the focused tests: the fleet drives
    the backend through exactly this sequence, so the sequence itself must
    hold together, not only each call in isolation.
    """
    board = contract_board.board

    created = _create_row(board, "contract alpha", assignee="agent-a")
    assert created["id"]
    assert created["status"] == "open"

    listed = board.rows(assignee="agent-a", status="open")
    assert [row["title"] for row in listed] == ["contract alpha"]

    fetched = board.row(created["id"])
    assert fetched["title"] == "contract alpha"

    board.claim(created["id"])
    assert board.row(created["id"])["status"] == "claimed"

    board.note(created["id"], NOTE_TEXT)
    _assert_note_observable(contract_board, created["id"], NOTE_TEXT)
