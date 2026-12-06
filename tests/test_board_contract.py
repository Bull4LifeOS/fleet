"""Contract tests for the owned board backends.

Why this file exists: the SQLite board on a temp file and the GitHub board
behind a stateful fake transport must honour the same five-call
``BoardBackend`` contract (create, rows, row, claim, note). Running one
parametrized scenario against both makes any drift in return shape,
filtering, or error handling fail a single clearly named test here instead
of failing a user's fleet at runtime. No network is used: the GitHub board
only ever talks to the in-memory fake defined below.
"""

import json
import urllib.parse
from types import SimpleNamespace

import pytest

from superleader.board_backend import BoardBackend, BoardError
from superleader.github_board import GithubBoard
from superleader.sqlite_board import SqliteBoard

NOTE_TEXT = "contract note text"
MISSING_ID = 999999

# Labels that describe a row's status. A row carries at most one of them, so
# claiming a row replaces the previous status label rather than adding to it.
_STATUS_LABELS = {"open", "claimed", "done", "closed", "in-progress", "in_progress"}


def _respond(status, payload):
    """Encode ``payload`` as a fake-transport response tuple."""
    return status, json.dumps(payload).encode("utf-8"), {}


class FakeGithubTransport:
    """Stateful in-memory fake for the GitHub Issues endpoints used by the board.

    Why stateful: a canned-response fake cannot prove the contract, because
    ``row`` after ``claim`` and ``rows`` filtering must observe mutations made
    by earlier calls. This fake therefore stores issues it creates, applies
    label claims to the stored issue, and records every comment body posted
    to it, so tests can assert on the observable effects of each board call.
    """

    def __init__(self):
        """Start empty: no issues, no comments, numbering from one."""
        self.issues = {}
        self.comment_bodies = []
        self.comments = []
        self._next_number = 1
        self._next_comment_id = 1

    def __call__(self, method, url, headers, body_bytes):
        """Handle one fake HTTP request and return (status, body, headers).

        Implements issue create, list, get, label claim, and comment posts --
        exactly the endpoints ``GithubBoard`` calls -- and answers 404 for
        missing issues and unknown routes.
        """
        del headers  # The fake ignores auth/content headers; the contract is in the paths.
        method = method.upper()
        path = urllib.parse.urlparse(url).path
        parts = [part for part in path.split("/") if part]
        if "issues" not in parts:
            return _respond(404, {"message": "Not Found"})
        rest = parts[parts.index("issues") + 1:]
        payload = json.loads(body_bytes.decode("utf-8")) if body_bytes else {}

        if method == "POST" and not rest:
            return self._create_issue(payload)
        if method == "GET" and not rest:
            return _respond(200, [self.issues[n] for n in sorted(self.issues)])
        if not rest:
            return _respond(404, {"message": "Not Found"})

        try:
            number = int(rest[0])
        except ValueError:
            return _respond(404, {"message": "Not Found"})
        issue = self.issues.get(number)
        if issue is None:
            return _respond(404, {"message": "Not Found"})

        if method == "GET" and len(rest) == 1:
            return _respond(200, issue)
        if method == "POST" and rest[1:] == ["labels"]:
            return self._apply_labels(issue, payload)
        if method == "POST" and rest[1:] == ["comments"]:
            return self._add_comment(payload)
        return _respond(404, {"message": "Not Found"})

    def _create_issue(self, payload):
        """Store a new issue from a create payload and return it with 201."""
        number = self._next_number
        self._next_number += 1
        labels = []
        for name in payload.get("labels") or ["open"]:
            if name not in labels:
                labels.append(name)
        assignees = [{"login": str(login)} for login in payload.get("assignees") or []]
        issue = {
            "number": number,
            "title": payload.get("title"),
            "body": payload.get("body"),
            "state": "open",
            "labels": [{"name": name} for name in labels],
            "assignee": assignees[0] if assignees else None,
            "assignees": assignees,
        }
        self.issues[number] = issue
        return _respond(201, issue)

    def _apply_labels(self, issue, payload):
        """Apply a label claim to a stored issue and return the updated issue.

        Status labels are mutually exclusive: adding one (such as ``claimed``)
        removes the previous status label, mirroring how the board reads the
        labels back as a single status.
        """
        names = [label.get("name") for label in issue["labels"]]
        for name in payload.get("labels") or []:
            if name in _STATUS_LABELS:
                names = [current for current in names if current not in _STATUS_LABELS]
            if name not in names:
                names.append(name)
        issue["labels"] = [{"name": name} for name in names]
        return _respond(200, issue)

    def _add_comment(self, payload):
        """Record a comment body and return the created comment with 201."""
        body = payload.get("body")
        self.comment_bodies.append(body)
        self.comments.append({"body": body})
        comment = {"id": self._next_comment_id, "body": body}
        self._next_comment_id += 1
        return _respond(201, comment)


def _created_row(result):
    """Return the created row, unwrapping the SQLite result's ``task`` key.

    Why: SQLite ``create`` returns the row both at top level and under a
    ``task`` key (matching the hosted board's shape), while the GitHub board
    returns the row directly. Unwrapping ``task`` here lets one assertion set
    describe the shared contract on both backends.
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
    """Assert a posted note is observable through this backend's own surface.

    Why divergent: the contract promises the note is posted, but each backend
    exposes it differently -- SQLite stores it on the row's notes, while the
    GitHub board posts a comment. Checking each surface against the posted
    text is what proves the note landed on that backend.
    """
    if harness.fake is not None:
        assert harness.fake.comment_bodies.count(text) == 1
        assert harness.fake.comments[-1]["body"] == text
    else:
        notes = harness.board.row(row_id).get("notes") or []
        observed = []
        for entry in notes:
            if isinstance(entry, dict):
                observed.extend([entry.get("text"), entry.get("note")])
            observed.append(str(entry))
        assert text in observed


@pytest.fixture(params=["sqlite", "github"], ids=["sqlite", "github"])
def contract_board(request, tmp_path):
    """Yield one owned backend per parameter, plus its observable test surface.

    The SQLite board uses a file under ``tmp_path``; the GitHub board uses a
    fresh stateful fake transport. ``fake`` is ``None`` for SQLite so tests
    can branch only where the observable note surface differs.
    """
    if request.param == "sqlite":
        board = SqliteBoard(tmp_path / "board.db")
        try:
            yield SimpleNamespace(board=board, fake=None, backend="sqlite")
        finally:
            board.close()
    else:
        fake = FakeGithubTransport()
        board = GithubBoard(
            owner="owner",
            repo="repo",
            token="",
            transport=fake,
            base_url="https://api.github.com",
        )
        yield SimpleNamespace(board=board, fake=fake, backend="github")


def test_create_returns_id_title_and_open_status(contract_board):
    """Create returns a row id with the given title and status ``open`` on both."""
    board = contract_board.board
    assert isinstance(board, BoardBackend)

    created = _create_row(board, "contract alpha", assignee="agent-a")

    assert created["id"]
    assert created["title"] == "contract alpha"
    assert created["status"] == "open"


def test_rows_filter_by_assignee_and_status(contract_board):
    """``rows`` filters by assignee and by status on both backends."""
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
    """After ``claim``, the row reports status ``claimed`` on both backends."""
    board = contract_board.board
    created = _create_row(board, "contract alpha", assignee="agent-a")

    claimed = _created_row(board.claim(created["id"]))

    assert claimed["status"] == "claimed"
    assert board.row(created["id"])["status"] == "claimed"
    assert [row["title"] for row in board.rows(status="claimed")] == ["contract alpha"]


def test_row_for_missing_id_raises_board_error(contract_board):
    """``row`` for a missing id raises ``BoardError`` on both backends."""
    with pytest.raises(BoardError):
        contract_board.board.row(MISSING_ID)


def test_note_is_observable_for_backend(contract_board):
    """A posted note is observable per backend: SQLite row notes or recorded comment."""
    board = contract_board.board
    created = _create_row(board, "contract alpha", assignee="agent-a")

    board.note(created["id"], NOTE_TEXT)

    _assert_note_observable(contract_board, created["id"], NOTE_TEXT)


def test_five_call_scenario_create_rows_row_claim_note(contract_board):
    """Run create, rows, row, claim, then note as one scenario on both backends.

    Why one end-to-end scenario alongside the focused tests: the fleet drives
    the backends through exactly this sequence, so the sequence itself must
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
