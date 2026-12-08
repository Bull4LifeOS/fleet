"""Edge tests for superleader.github_board against messy real-world input.

Every board here is wired to a fake transport (or a faked ``urlopen``), so
no test can touch the network or wait on a real timeout: an earlier round
timed out in the lander because a board with the default transport could
block for a long time on a real request. Missing ids are also rejected
before any transport call for the same reason.
"""

import io
import json
import urllib.error
import urllib.request
from types import SimpleNamespace

import pytest

from superleader import github_board
from superleader.github_board import GithubBoard, _issue_to_row, _status_from_labels

TOKEN = "secret-token-for-test"


def make_board(transport, **kwargs):
    """Build a board with a fake transport; never the real network."""
    kwargs.setdefault("owner", "owner")
    kwargs.setdefault("repo", "repo")
    kwargs.setdefault("token", TOKEN)
    kwargs.setdefault("base_url", "https://api.github.com")
    return GithubBoard(transport=transport, **kwargs)


def json_transport(payload, status=200):
    """Return a fake transport that always answers with ``payload`` as JSON."""
    def transport(method, url, headers, body_bytes):
        return status, json.dumps(payload).encode("utf-8"), {}

    return transport


def recording_transport(result):
    """Return (transport, calls) where the transport records and returns result."""
    calls = []

    def transport(method, url, headers, body_bytes):
        calls.append((method, url, headers, body_bytes))
        return result

    return transport, calls


# --- labels and status ----------------------------------------------------


def test_labels_string_and_bad_types_do_not_split_or_crash():
    """Bug found: a string label was split into characters (``['o','p',...]``)
    and a non-iterable labels value crashed with TypeError."""
    row = _issue_to_row({"number": 1, "labels": "claimed"})
    assert row["labels"] == ["claimed"]
    assert row["status"] == "claimed"

    row = _issue_to_row({"number": 1, "labels": 123})
    assert row["labels"] == []
    assert row["status"] == "open"

    row = _issue_to_row({"number": 1, "labels": {"name": "done"}})
    assert row["labels"] == ["done"]
    assert row["status"] == "done"

    row = _issue_to_row({"number": 1, "labels": {"unexpected": "open"}})
    assert row["labels"] == []

    row = _issue_to_row({"number": 1, "labels": [None, {"name": "open"}, b"claimed", 7]})
    assert row["labels"] == ["open", "claimed", "7"]


def test_status_from_labels_handles_string_bytes_whitespace_and_dicts():
    """Bug found: bare/bytes/dict/whitespace labels all mapped to "open"."""
    assert _status_from_labels("claimed") == "claimed"
    assert _status_from_labels([" Claimed "]) == "claimed"
    assert _status_from_labels([b"closed"]) == "done"
    assert _status_from_labels([{"name": "IN-PROGRESS"}]) == "claimed"
    assert _status_from_labels([{"name": "in_progress"}]) == "claimed"
    assert _status_from_labels(None) == "open"
    assert _status_from_labels(123) == "open"
    assert _status_from_labels([]) == "open"


def test_issue_assignees_wrong_types_do_not_crash_or_truncate():
    """Bug found: assignees="alice" truncated to "a", a dict assignees
    crashed with KeyError, and an int assignees crashed with TypeError."""
    assert _issue_to_row({"number": 1, "assignees": "alice"})["assignee"] == "alice"
    assert _issue_to_row({"number": 1, "assignees": {"login": "bob"}})["assignee"] == "bob"
    assert _issue_to_row({"number": 1, "assignees": {"name": "carol"}})["assignee"] == "carol"
    assert _issue_to_row({"number": 1, "assignees": 123})["assignee"] == "123"
    assert _issue_to_row({"number": 1, "assignees": None})["assignee"] is None
    assert _issue_to_row({"number": 1, "assignees": [None, {"login": "dave"}]})["assignee"] == "dave"
    # The singular field keeps winning over the plural one.
    row = _issue_to_row({"number": 1, "assignee": {"login": "erin"}, "assignees": "alice"})
    assert row["assignee"] == "erin"
    assert row["claimed_by"] == "erin"


# --- rows() payload shapes -------------------------------------------------


def test_rows_tolerates_bad_issues_payload_shapes():
    """Bug found: {"issues": 123} crashed rows() with TypeError, and a
    single-issue dict payload was silently dropped to []."""
    board = make_board(json_transport({"issues": 123}))
    assert board.rows() == []

    board = make_board(json_transport({"issues": {"number": 1, "title": "a", "labels": []}}))
    rows = board.rows()
    assert [r["id"] for r in rows] == [1]

    board = make_board(json_transport({"items": "nope"}))
    assert board.rows() == []

    board = make_board(json_transport(None))
    assert board.rows() == []

    def plain(method, url, headers, body_bytes):
        return 200, b"not json at all", {}

    assert make_board(plain).rows() == []


def test_rows_filters_accept_messy_case_bytes_and_synonyms():
    """Bug found: rows(status="CLAIMED") matched nothing even though the
    stored status is canonical lowercase; bytes filters never matched."""
    payload = [
        {"number": 1, "title": "a", "labels": [{"name": "claimed"}], "assignee": {"login": "alice"}},
        {"number": 2, "title": "b", "labels": [{"name": "closed"}], "assignee": {"login": "bob"}},
        {"number": 3, "title": "c", "labels": [{"name": "open"}]},
    ]
    board = make_board(json_transport(payload))
    assert [r["id"] for r in board.rows(status=" Claimed ")] == [1]
    assert [r["id"] for r in board.rows(status=b"claimed")] == [1]
    assert [r["id"] for r in board.rows(status="closed")] == [2]
    assert [r["id"] for r in board.rows(status="in-progress")] == [1]
    assert [r["id"] for r in board.rows(assignee=b"alice")] == [1]
    assert board.rows(status="no-such-status") == []


def test_empty_responses_and_boundary_status_codes():
    """Boundary values: empty/non-JSON success bodies give [], status 399
    succeeds, and 400 (int or text) raises BoardError with that status."""
    def empty(method, url, headers, body_bytes):
        return 204, b"", {}

    assert make_board(empty).rows() == []

    board = make_board(json_transport([], status=399))
    assert board.rows() == []

    with pytest.raises(github_board.BoardError) as excinfo:
        make_board(json_transport([], status=400)).rows()
    assert excinfo.value.status == 400

    def text_status(method, url, headers, body_bytes):
        return "404", b'{"message": "missing"}', {}

    with pytest.raises(github_board.BoardError) as excinfo:
        make_board(text_status).rows()
    assert excinfo.value.status == 404


# --- transport result shapes and failures ----------------------------------


def test_transport_result_shapes_string_status_list_and_decoded_bodies():
    """Bug found: a "200" string status crashed with TypeError, a list
    transport result was treated as a network error, and an already-decoded
    dict body was discarded as {}."""
    board = make_board(lambda *a: ("200", b'[{"number": 1, "labels": []}]', {}))
    assert [r["id"] for r in board.rows()] == [1]

    board = make_board(lambda *a: [200, b"[]", {}])
    assert board.rows() == []

    board = make_board(lambda *a: (200, '[{"number": 2, "labels": []}]', {}))
    assert [r["id"] for r in board.rows()] == [2]

    board = make_board(lambda *a: (200, {"issues": [{"number": 3, "labels": []}]}, {}))
    assert [r["id"] for r in board.rows()] == [3]

    board = make_board(lambda *a: (200, b"plain text", {}))
    assert board.row(1) == "plain text"


def test_missing_status_error_redacts_token():
    """Bug found: a transport result with status None leaked the token
    verbatim into the BoardError message."""
    def transport(method, url, headers, body_bytes):
        return None, ("failed " + TOKEN + " here").encode("utf-8"), {}

    with pytest.raises(github_board.BoardError) as excinfo:
        make_board(transport).rows()
    assert TOKEN not in str(excinfo.value)
    assert "[redacted]" in str(excinfo.value)


def test_transport_exception_with_text_body_becomes_redacted_board_error():
    """Bug found: an exception carrying a string status/body lost its
    message in bytes-only decoding instead of becoming a clean BoardError."""
    class Boom(Exception):
        status = "503"
        body = "down " + TOKEN

    def transport(method, url, headers, body_bytes):
        raise Boom("boom")

    with pytest.raises(github_board.BoardError) as excinfo:
        make_board(transport).rows()
    assert excinfo.value.status == 503
    assert "down" in str(excinfo.value)
    assert TOKEN not in str(excinfo.value)
    assert "[redacted]" in str(excinfo.value)


# --- missing ids (must not reach the transport / network) ------------------


def test_missing_id_raises_board_error_without_calling_transport():
    """Bug found: row(None)/claim(None)/note("") requested ``.../issues/None``
    (a real network round-trip in production); id 0 is a real boundary id."""
    transport, calls = recording_transport((200, b'{"number": 0, "labels": []}', {}))
    board = make_board(transport)
    for call in (
        lambda: board.row(None),
        lambda: board.row(""),
        lambda: board.row("   "),
        lambda: board.claim(None),
        lambda: board.note(None, "hello"),
        lambda: board.note("", "hello"),
    ):
        with pytest.raises(github_board.BoardError):
            call()
    assert calls == []

    row = board.row(0)
    assert row["id"] == 0
    assert calls[0][1].endswith("/issues/0")


# --- create() and note() payload hygiene -----------------------------------


def test_create_labels_string_is_one_label_and_bad_labels_fall_back():
    """Bug found: create(labels="open") sent ["o","p","e","n"] and
    create(labels=123) crashed with TypeError."""
    seen = []

    def transport(method, url, headers, body_bytes):
        seen.append(json.loads(body_bytes))
        return 201, b'{"number": 1, "title": "t", "labels": []}', {}

    board = make_board(transport)
    board.create(title="t", labels="bug")
    assert seen[-1]["labels"] == ["bug"]

    board.create(title="t", labels=123)
    assert seen[-1]["labels"] == ["open"]

    board.create(title="t", labels=["a", {"name": "b"}, b"c", None])
    assert seen[-1]["labels"] == ["a", "b", "c"]

    board.create(title="t", labels=[])
    assert seen[-1]["labels"] == []

    board.create(title="t", labels="", status="claimed")
    assert seen[-1]["labels"] == ["claimed"]


def test_create_assignee_shapes_are_flat():
    """Bug found: create(assignee=["a","b"]) sent nested [["a","b"]]."""
    seen = []

    def transport(method, url, headers, body_bytes):
        seen.append(json.loads(body_bytes))
        return 201, b'{"number": 1, "title": "t", "labels": []}', {}

    board = make_board(transport)
    board.create(title="t", assignee=["a", "b"])
    assert seen[-1]["assignees"] == ["a", "b"]

    board.create(title="t", assignee={"login": "alice"})
    assert seen[-1]["assignees"] == ["alice"]

    board.create(title="t", assignee=b"bob")
    assert seen[-1]["assignees"] == ["bob"]


def test_create_and_note_bytes_payloads_are_decoded_not_crashing():
    """Bug found: bytes title/note crashed json.dumps with TypeError
    ("Object of type bytes is not JSON serializable")."""
    seen = []

    def transport(method, url, headers, body_bytes):
        seen.append(json.loads(body_bytes))
        return 201, b'{"number": 1, "title": "t", "labels": []}', {}

    board = make_board(transport)
    board.create(title="héllo".encode("utf-8"), body=b"body text")
    assert seen[-1]["title"] == "héllo"
    assert seen[-1]["body"] == "body text"

    board.note(7, "héllo".encode("utf-8"))
    assert seen[-1] == {"body": "héllo"}


# --- constructor: empty, wrong-typed and Windows-style input ---------------


def test_constructor_empty_and_missing_input_uses_defaults():
    """Bug found: base_url="" produced relative request URLs; a bare
    GithubBoard() must still construct and call the fake transport."""
    transport, calls = recording_transport((200, b"[]", {}))
    board = GithubBoard(transport=transport)
    assert board.owner == ""
    assert board.repo == ""
    assert board.base_url == "https://api.github.com"
    assert board.rows() == []
    assert calls[0][1].startswith("https://api.github.com/repos//")

    for empty in ("", "   ", None):
        board = GithubBoard("o", "r", "t", transport=transport, base_url=empty)
        assert board.base_url == "https://api.github.com"


def test_constructor_wrong_types_are_coerced_not_dropped():
    """Bug found: int positional owner/repo/token were silently dropped and
    bytes owner/repo/token produced ``b'owner'`` URL/header artefacts."""
    transport, calls = recording_transport((200, b"[]", {}))
    board = GithubBoard(123, 456, 789, transport=transport)
    assert (board.owner, board.repo, board.token) == ("123", "456", "789")
    board.rows()
    assert "/repos/123/456/issues" in calls[-1][1]

    board = GithubBoard(owner=b"own\xc3\xa9r", repo=b"repo", token=b"tok", transport=transport)
    assert board.owner == "ownér"
    assert board.repo == "repo"
    assert board.token == "tok"
    board.rows()
    assert board._headers()["Authorization"] == "Bearer tok"
    assert "b'" not in calls[-1][1]


def test_constructor_dict_settings_and_bad_environ(monkeypatch):
    """Bug found: dict settings were dropped (owner/repo became "") and a
    non-mapping environ value could crash token lookup."""
    monkeypatch.delenv("SUPERLEADER_TOKEN", raising=False)
    board = GithubBoard(
        {"owner": "o2", "repo": "r2", "agent": "agent-a"},
        transport=lambda *a: (200, b"[]", {}),
        environ={},
    )
    assert (board.owner, board.repo, board.agent) == ("o2", "r2", "agent-a")
    assert board.token == ""

    board = GithubBoard("o", "r", transport=lambda *a: (200, b"[]", {}), environ=[])
    assert board.token == ""


def test_constructor_settings_with_missing_token_env_still_parses_repo(monkeypatch):
    """Missing input: a settings object naming a missing token env var must
    not crash construction, and its github.com board_url still yields the
    owner/repo slug."""
    monkeypatch.delenv("SUPERLEADER_TOKEN", raising=False)
    monkeypatch.delenv("DEFINITELY_MISSING_TOKEN_ENV", raising=False)
    settings = SimpleNamespace(
        board_url="https://github.com/owner/repo",
        token_env="DEFINITELY_MISSING_TOKEN_ENV",
    )
    board = GithubBoard(
        settings=settings,
        transport=lambda *a: (200, b"[]", {}),
        environ={},
    )
    assert (board.owner, board.repo) == ("owner", "repo")
    assert board.token == ""


def test_windows_style_slug_separators():
    """Bug found: slugs with '\\' separators (r"owner\\repo") parsed to
    owner="" repo="" because only '/' was recognised."""
    fake = lambda *a: (200, b"[]", {})  # noqa: E731 - tiny fake transport

    board = GithubBoard(full_name=r"owner\repo", transport=fake)
    assert (board.owner, board.repo) == ("owner", "repo")

    board = GithubBoard(repo=r"owner\repo", transport=fake)
    assert (board.owner, board.repo) == ("owner", "repo")

    transport, calls = recording_transport((200, b"[]", {}))
    board = GithubBoard(r"owner\repo", transport=transport)
    assert (board.owner, board.repo) == ("owner", "repo")
    board.rows()
    assert "/repos/owner/repo/issues" in calls[0][1]

    settings = SimpleNamespace(board_url=r"C:\work\owner\repo")
    board = GithubBoard(settings=settings, transport=fake, environ={})
    assert (board.owner, board.repo) == ("owner", "repo")


# --- unicode, very long strings, surrogates --------------------------------


def test_unicode_and_very_long_strings_round_trip():
    """Unicode owner/repo/id are percent-quoted, a very long unicode title
    survives JSON encoding intact, and a very long id is quoted as-is."""
    seen = []

    def transport(method, url, headers, body_bytes):
        seen.append((url, body_bytes))
        return 201, b'{"number": 1, "title": "t", "labels": []}', {}

    board = GithubBoard("café-☃", "répo☃", TOKEN, transport=transport)
    long_title = "é☃" * 3000
    board.create(title=long_title, body=long_title)
    requests_url, body_bytes = seen[-1]
    assert "café" not in requests_url.split("/repos/")[1]
    assert "%E2%98%83" in requests_url
    payload = json.loads(body_bytes)
    assert payload["title"] == long_title
    assert payload["body"] == long_title

    transport2, calls2 = recording_transport((200, b'{"number": 1, "labels": []}', {}))
    board2 = make_board(transport2)
    board2.row("café/☃ 1")
    assert "%2F" in calls2[0][1]
    assert "%20" in calls2[0][1]

    long_id = "9" * 4000
    board2.row(long_id)
    assert calls2[-1][1].endswith("/issues/" + long_id)


def test_lone_surrogate_in_owner_does_not_crash_path_quoting():
    """Bug found: urllib.parse.quote raised UnicodeEncodeError on a lone
    surrogate in the owner, crashing every request for that board."""
    transport, calls = recording_transport((200, b"[]", {}))
    board = GithubBoard("\ud800-owner", "repo", TOKEN, transport=transport)
    assert board.rows() == []
    assert "\ud800" not in calls[0][1]
    assert "%3F-owner" in calls[0][1]


# --- injected I/O failures of the default transport ------------------------


def test_default_transport_urlerror_becomes_board_error_fast(monkeypatch):
    """Injected I/O failure: urlopen raising URLError immediately (faked,
    so no real network and no waiting) must surface as BoardError, still
    honouring the 60 s timeout passed to urlopen."""
    captured = {}

    def fake_urlopen(req, timeout=None):
        captured["timeout"] = timeout
        raise urllib.error.URLError("no network in tests")

    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)
    board = GithubBoard("o", "r", TOKEN, transport=None)
    with pytest.raises(github_board.BoardError):
        board.rows()
    assert captured["timeout"] == 60


def test_default_transport_http_error_body_is_redacted(monkeypatch):
    """Injected I/O failure: an HTTPError from the default transport is
    returned as a status/body pair and redacted like any other error."""
    def fake_urlopen(req, timeout=None):
        raise urllib.error.HTTPError(
            req.full_url,
            503,
            "down",
            hdrs=None,
            fp=io.BytesIO(("oops " + TOKEN).encode("utf-8")),
        )

    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)
    board = GithubBoard("o", "r", TOKEN, transport=None)
    with pytest.raises(github_board.BoardError) as excinfo:
        board.rows()
    assert excinfo.value.status == 503
    assert TOKEN not in str(excinfo.value)
    assert "[redacted]" in str(excinfo.value)
