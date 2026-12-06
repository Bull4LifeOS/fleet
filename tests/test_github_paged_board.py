"""Tests for the paged GitHub issues board (fake transport only, no network)."""

import json
import urllib.parse

import pytest

from superleader.github_board import GithubBoard
from superleader.github_paged_board import PagedGithubBoard

TOKEN = "test-token"


def make_issue(number, status="open", assignee=None):
    """Build one raw issue dict as the issues API would return it."""
    issue = {
        "number": number,
        "title": "issue %d" % number,
        "body": "body %d" % number,
        "state": "open",
        "labels": [{"name": status}],
    }
    if assignee is not None:
        issue["assignee"] = {"login": assignee}
    return issue


def make_issues(count, claimed_ids=(), assignee_ids=()):
    """Build ``count`` issues, marking the given numbers claimed/assigned."""
    issues = []
    for number in range(1, count + 1):
        status = "claimed" if number in claimed_ids else "open"
        assignee = "builder" if number in assignee_ids else None
        issues.append(make_issue(number, status=status, assignee=assignee))
    return issues


class FakeTransport:
    """Fake transport that honours ``per_page``/``page`` like the real API."""

    def __init__(self, issues):
        self.issues = list(issues)
        self.pages = []
        self.per_pages = []

    def __call__(self, method, url, headers, body_bytes):
        assert method == "GET"
        query = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)
        per_page = int(query.get("per_page", ["100"])[0])
        page = int(query.get("page", ["1"])[0])
        self.pages.append(page)
        self.per_pages.append(per_page)
        start = (page - 1) * per_page
        chunk = self.issues[start:start + per_page]
        return 200, json.dumps(chunk).encode("utf-8"), {}


def make_board(transport, **kwargs):
    """Build a paged board wired to ``transport``."""
    return PagedGithubBoard(
        "owner", "repo", TOKEN,
        transport=transport, base_url="https://api.github.com", **kwargs,
    )


def test_paged_board_is_github_board_subclass():
    assert issubclass(PagedGithubBoard, GithubBoard)


def test_rows_returns_250_across_pages_1_2_3():
    transport = FakeTransport(make_issues(250))
    rows = make_board(transport).rows()
    assert len(rows) == 250
    assert [row["id"] for row in rows] == list(range(1, 251))
    assert transport.pages == [1, 2, 3]
    assert transport.per_pages == [100, 100, 100]


def test_rows_status_claimed_gathered_across_pages():
    claimed = {50, 100, 150, 200, 250}
    transport = FakeTransport(make_issues(250, claimed_ids=claimed))
    rows = make_board(transport).rows(status="claimed")
    assert [row["id"] for row in rows] == sorted(claimed)
    assert all(row["status"] == "claimed" for row in rows)
    assert transport.pages == [1, 2, 3]


def test_rows_assignee_filter_gathered_across_pages():
    assigned = {99, 101, 250}
    transport = FakeTransport(make_issues(250, assignee_ids=assigned))
    rows = make_board(transport).rows(assignee="builder")
    assert [row["id"] for row in rows] == sorted(assigned)
    assert transport.pages == [1, 2, 3]


def test_rows_exactly_100_stops_on_empty_next_page():
    transport = FakeTransport(make_issues(100))
    rows = make_board(transport).rows()
    assert len(rows) == 100
    assert [row["id"] for row in rows] == list(range(1, 101))
    assert transport.pages == [1, 2]


def test_rows_empty_board_makes_one_request():
    transport = FakeTransport([])
    assert make_board(transport).rows() == []
    assert transport.pages == [1]


def test_rows_custom_per_page_from_constructor():
    transport = FakeTransport(make_issues(25))
    rows = make_board(transport, per_page=10).rows()
    assert len(rows) == 25
    assert transport.pages == [1, 2, 3]
    assert transport.per_pages == [10, 10, 10]


def test_rows_custom_per_page_argument():
    transport = FakeTransport(make_issues(25))
    rows = make_board(transport).rows(per_page=10)
    assert len(rows) == 25
    assert transport.pages == [1, 2, 3]
    assert transport.per_pages == [10, 10, 10]
