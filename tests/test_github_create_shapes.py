"""Tests for GithubBoard.create accepting every row shape.

The GitHub board must accept the same row shapes the SQLite board accepts - a
row mapping, a title string, or keyword arguments - and build the issue title,
body, assignee and status labels from them. These tests run against the
stateful fake transport in ``tests.test_board_contract`` (no network).
"""

import pytest

from superleader.board_backend import BoardError
from superleader.github_board import GithubBoard
from tests.test_board_contract import FakeGithubTransport


TOKEN = ""


def make_board():
    fake = FakeGithubTransport()
    board = GithubBoard(
        owner="owner",
        repo="repo",
        token=TOKEN,
        transport=fake,
        base_url="https://api.github.com",
    )
    return board, fake


def test_create_from_mapping_reaches_payload_and_row():
    board, fake = make_board()
    created = board.create(
        {"title": "map title", "body": "map body", "assignee": "alice",
         "status": "claimed", "labels": ["bug", "claimed"]}
    )

    issue = fake.issues[1]
    assert issue["title"] == "map title"
    assert issue["body"] == "map body"
    assert issue["assignee"] == {"login": "alice"}
    assert [label["name"] for label in issue["labels"]] == ["bug", "claimed"]

    assert created["id"] == 1
    assert created["title"] == "map title"
    assert created["body"] == "map body"
    assert created["assignee"] == "alice"
    assert created["status"] == "claimed"
    assert created["labels"] == ["bug", "claimed"]

    fetched = board.row(created["id"])
    assert fetched["title"] == "map title"
    assert fetched["body"] == "map body"
    assert fetched["assignee"] == "alice"
    assert fetched["status"] == "claimed"
    assert fetched["labels"] == ["bug", "claimed"]

    assert [row["title"] for row in board.rows(status="claimed")] == ["map title"]


def test_create_from_title_string():
    board, fake = make_board()
    created = board.create("string title", "bob", "claimed")

    issue = fake.issues[1]
    assert issue["title"] == "string title"
    assert issue["assignee"] == {"login": "bob"}
    assert [label["name"] for label in issue["labels"]] == ["claimed"]

    assert created["title"] == "string title"
    assert created["assignee"] == "bob"
    assert created["status"] == "claimed"


def test_create_from_keyword_arguments():
    board, fake = make_board()
    created = board.create(
        title="kw title", body="kw body", assignee="carol",
        status="open", labels=["enhancement"],
    )

    issue = fake.issues[1]
    assert issue["title"] == "kw title"
    assert issue["body"] == "kw body"
    assert issue["assignee"] == {"login": "carol"}
    assert [label["name"] for label in issue["labels"]] == ["enhancement"]

    assert created["title"] == "kw title"
    assert created["body"] == "kw body"
    assert created["assignee"] == "carol"
    assert created["status"] == "open"
    assert created["labels"] == ["enhancement"]


def test_create_no_title_raises_before_request():
    board, fake = make_board()
    with pytest.raises(BoardError):
        board.create()
    assert fake.issues == {}


def test_create_non_mapping_non_string_first_arg_raises_before_request():
    board, fake = make_board()
    for bad in (123, [1, 2], (3,), object()):
        with pytest.raises(BoardError):
            board.create(bad)
    assert fake.issues == {}