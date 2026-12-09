"""Tests that the board factory builds the paged GitHub board from settings.

A repository with more issues than one API page must not lose rows at the
single call the rest of the kit makes. These tests pin the factory's choice:
``github`` settings build a ``PagedGithubBoard`` (also a ``GithubBoard``) wired
to an injected fake transport, honour the page size settings, and reject a
page size that cannot work. Every transport here is a fake with a finite
board, so no test touches the network.
"""

import json
import urllib.parse

import pytest

from superleader import board, board_factory, config, github_board, sqlite_board
from superleader.github_paged_board import DEFAULT_PER_PAGE, PagedGithubBoard

TOKEN_ENV = "SUPERLEADER_TEST_TOKEN"
TOKEN = "sentinel-token-value-do-not-leak"


def make_issue(number):
    """Build one raw issue dict as the issues API would return it."""
    return {
        "number": number,
        "title": "issue %d" % number,
        "body": "body %d" % number,
        "state": "open",
        "labels": [{"name": "open"}],
    }


def make_issues(count):
    """Build ``count`` issue dicts numbered from one."""
    return [make_issue(number) for number in range(1, count + 1)]


def github_settings(**overrides):
    """Build github settings, allowing per_page/page_size stand-ins.

    The real settings type has no page-size field yet; a test sets one on the
    instance so the factory's settings read is exercised, not bypassed.
    """
    settings = config.Settings(
        backend="github",
        owner="own",
        repo="rep",
        agent="agent-a",
        token_env=TOKEN_ENV,
    )
    for name, value in overrides.items():
        setattr(settings, name, value)
    return settings


class PagingTransport:
    """Fake transport that pages a finite issue list like the real API."""

    def __init__(self, issues):
        """Keep the issue list and remember every page/per_page requested."""
        self.issues = list(issues)
        self.pages = []
        self.per_pages = []

    def __call__(self, method, url, headers, body_bytes):
        """Return one page of issues, recording which page was asked for."""
        assert method == "GET"
        query = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)
        per_page = int(query.get("per_page", [str(DEFAULT_PER_PAGE)])[0])
        page = int(query.get("page", ["1"])[0])
        self.pages.append(page)
        self.per_pages.append(per_page)
        start = (page - 1) * per_page
        chunk = self.issues[start:start + per_page]
        return 200, json.dumps(chunk).encode("utf-8"), {}


def build(settings, transport):
    """Build the board the factory picks, with a fake transport and token."""
    return board_factory.build(
        settings, environ={TOKEN_ENV: TOKEN}, transport=transport
    )


def test_factory_builds_a_paged_github_board():
    settings = github_settings(per_page=2)
    built = build(settings, PagingTransport(make_issues(5)))
    assert isinstance(built, PagedGithubBoard)
    assert isinstance(built, github_board.GithubBoard)


def test_factory_built_board_reads_every_page_and_requests_page_two():
    transport = PagingTransport(make_issues(5))
    rows = build(github_settings(per_page=2), transport).rows()
    assert [row["id"] for row in rows] == [1, 2, 3, 4, 5]
    assert transport.pages == [1, 2, 3]
    assert 2 in transport.pages


def test_page_size_defaults_to_the_api_largest_page():
    transport = PagingTransport(make_issues(5))
    built = build(github_settings(), transport)
    assert built.per_page == DEFAULT_PER_PAGE
    built.rows()
    assert transport.per_pages == [DEFAULT_PER_PAGE]


@pytest.mark.parametrize("name", ["per_page", "page_size"])
def test_page_size_setting_is_honoured(name):
    transport = PagingTransport(make_issues(5))
    built = build(github_settings(**{name: 2}), transport)
    assert built.per_page == 2
    built.rows()
    assert transport.per_pages == [2, 2, 2]


@pytest.mark.parametrize("value", [0, -1, "abc", 2.5])
def test_unusable_page_size_raises_the_paged_board_error(value):
    with pytest.raises(ValueError, match="positive integer"):
        build(github_settings(per_page=value), PagingTransport(make_issues(5)))


def test_sqlite_settings_still_build_the_sqlite_backend(tmp_path):
    settings = config.Settings(
        backend="sqlite",
        agent="agent-a",
        db_path=str(tmp_path / "board.db"),
    )
    assert isinstance(board_factory.build(settings, environ={}), sqlite_board.SqliteBoard)


def test_hosted_settings_still_build_the_hosted_backend():
    settings = config.Settings(
        board_url="http://board.example/api",
        agent="agent-a",
        token_env=TOKEN_ENV,
    )
    built = board_factory.build(settings, environ={TOKEN_ENV: TOKEN})
    assert isinstance(built, board.Board)
