"""Tests that the GitHub board keeps done rows visible beside open ones.

The GitHub issues API defaults to an open-only list, so a board that asks for
the default list loses every issue closed as done: it vanishes from ``rows()``
and from the fleet report, and a lead loses the board's history as soon as a
row lands. These tests run the board against a fake transport that mirrors the
real API's ``state`` semantics (default ``open``, ``all`` returns both), so a
board that does not ask for every state fails here. No network is used.
"""

import json
import urllib.parse

from superleader import github_board

TOKEN = "test-token"
BASE_URL = "https://api.github.com"

OPEN_ISSUE = {
    "number": 1,
    "title": "open row",
    "body": "still being worked",
    "state": "open",
    "labels": [{"name": "open"}],
}
DONE_ISSUE = {
    "number": 2,
    "title": "landed row",
    "body": "finished work",
    "state": "closed",
    "labels": [{"name": "done"}],
}


class StatefulIssuesTransport:
    """Fake issues endpoint honouring the ``state`` query like the real API.

    Issues API semantics: ``state`` defaults to ``open``; ``open``/``closed``
    filter to that state; ``all`` returns both. Every requested URL and the
    state it asked for are recorded, so tests can assert which state was sent.
    """

    def __init__(self, issues):
        self.issues = list(issues)
        self.urls = []
        self.states = []

    def __call__(self, method, url, headers, body_bytes):
        assert method == "GET"
        self.urls.append(url)
        query = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)
        state = (query.get("state") or ["open"])[0]
        self.states.append(state)
        if state == "all":
            selected = self.issues
        elif state == "closed":
            selected = [i for i in self.issues if i.get("state") == "closed"]
        else:
            selected = [i for i in self.issues if i.get("state") == "open"]
        return 200, json.dumps(selected).encode("utf-8"), {}


def make_board(transport):
    """Build a plain ``GithubBoard`` wired to ``transport`` (no network)."""
    return github_board.GithubBoard(
        "owner", "repo", TOKEN, transport=transport, base_url=BASE_URL
    )


def test_rows_returns_closed_done_row():
    transport = StatefulIssuesTransport([OPEN_ISSUE, DONE_ISSUE])
    rows = make_board(transport).rows()

    by_id = {row["id"]: row for row in rows}
    # The done row is closed on the API, yet it must still be returned, so
    # finished work stays visible beside open work.
    assert set(by_id) == {1, 2}
    assert by_id[2]["status"] == "done"
    assert by_id[2]["title"] == "landed row"
    assert by_id[1]["status"] == "open"


def test_rows_asks_for_every_state():
    transport = StatefulIssuesTransport([OPEN_ISSUE, DONE_ISSUE])
    make_board(transport).rows()

    assert transport.states == ["all"]
    query = urllib.parse.parse_qs(urllib.parse.urlparse(transport.urls[0]).query)
    assert query["state"] == ["all"]


def test_rows_status_done_returns_the_closed_row():
    transport = StatefulIssuesTransport([OPEN_ISSUE, DONE_ISSUE])
    rows = make_board(transport).rows(status="done")

    assert [row["id"] for row in rows] == [2]
    assert rows[0]["status"] == "done"


def test_rows_status_open_excludes_the_closed_row():
    transport = StatefulIssuesTransport([OPEN_ISSUE, DONE_ISSUE])
    rows = make_board(transport).rows(status="open")

    assert [row["id"] for row in rows] == [1]
    assert rows[0]["status"] == "open"
