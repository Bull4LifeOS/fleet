"""Tests for the page-size bound of the paged GitHub issues board.

The issues API serves at most 100 items per page, so a larger ``per_page``
(a configured 500, say) makes the first request fail with an API error that
names no setting. These tests pin the bound: a page size the API cannot serve
raises one ``ValueError`` from the board's validation path before any
transport call, while 100 -- the largest page the API serves -- and 1 keep
working and reach the transport.

Every transport here is a fake that records its calls and never touches the
network.
"""

import json
import urllib.parse

import pytest

from superleader.github_paged_board import DEFAULT_PER_PAGE, PagedGithubBoard

TOKEN = "test-token"


class RecordingTransport:
    """Fake transport that records every call and answers one page.

    A transport that answers unconditionally would hide a bound that let a
    request through, so it also carries a call budget: past it the fake
    raises, and the test fails instead of silently paging.
    """

    def __init__(self, issues=(), max_calls=10):
        self.issues = list(issues)
        self.max_calls = max_calls
        self.urls = []
        self.per_pages = []

    def __call__(self, method, url, headers, body_bytes):
        self.urls.append(url)
        if len(self.urls) > self.max_calls:
            raise AssertionError("paged past the fake's call budget")
        query = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)
        per_page = int(query["per_page"][0])
        self.per_pages.append(per_page)
        start = (int(query["page"][0]) - 1) * per_page
        chunk = self.issues[start:start + per_page]
        return 200, json.dumps(chunk).encode("utf-8"), {}


def make_issue(number):
    """Build one raw issue dict as the issues API would return it."""
    return {"number": number, "title": "issue %d" % number, "labels": []}


def make_board(transport, **kwargs):
    """Build a paged board wired to ``transport`` with no real network."""
    return PagedGithubBoard(
        "owner", "repo", TOKEN,
        transport=transport, base_url="https://api.github.com", **kwargs,
    )


@pytest.mark.parametrize("per_page", [101, 200, 500, 1000, 10 ** 6])
def test_per_page_over_the_api_cap_is_refused(per_page):
    """Bug found: a page size over 100 reached the transport, where the
    issues API answers with an error that names no setting. It is now refused
    by ``ValueError`` at construction, before any request is made.
    """
    transport = RecordingTransport([make_issue(1)])
    with pytest.raises(ValueError, match="per_page"):
        make_board(transport, per_page=per_page)
    assert transport.urls == []


@pytest.mark.parametrize("name", ["per_page", "page_size"])
def test_over_cap_page_size_name_also_refused(name):
    """Both spellings of the page size carry the same bound."""
    transport = RecordingTransport([make_issue(1)])
    with pytest.raises(ValueError):
        make_board(transport, **{name: 500})
    assert transport.urls == []


def test_over_cap_page_size_error_names_the_bound():
    """The refusal names the setting and the bound it broke, so a user
    owning a large board learns which setting to change.
    """
    with pytest.raises(ValueError) as excinfo:
        make_board(RecordingTransport(), per_page=500)
    message = str(excinfo.value)
    assert "per_page" in message
    assert "100" in message


def test_rows_per_page_over_the_api_cap_raises_before_any_request():
    """A per-call override the API cannot serve is refused before the first
    request, so no page is fetched and wasted.
    """
    transport = RecordingTransport([make_issue(1)])
    board = make_board(transport)
    with pytest.raises(ValueError):
        board.rows(per_page=500)
    assert transport.urls == []


def test_default_page_size_is_the_largest_page_the_api_serves():
    """No page size configured still asks for the cap-sized page."""
    transport = RecordingTransport([make_issue(1)])
    board = make_board(transport)
    assert board.per_page == DEFAULT_PER_PAGE == 100
    board.rows()
    assert transport.per_pages == [100]


@pytest.mark.parametrize("per_page,expected", [(100, [100]), (1, [1, 1])])
def test_api_servable_page_size_reaches_the_transport(per_page, expected):
    """The bound itself and the smallest page are still accepted, and the
    page size actually travels to the transport. Page size 1 asks twice
    because one issue fills a page of one, so the walk probes page 2 to see
    the board end.
    """
    transport = RecordingTransport([make_issue(1)])
    rows = make_board(transport, per_page=per_page).rows()
    assert [row["id"] for row in rows] == [1]
    assert transport.per_pages == expected
    assert "per_page=%d" % per_page in transport.urls[0]


@pytest.mark.parametrize("value,expected", [("100", 100), ("500", None)])
def test_page_size_given_as_text_is_bounded_too(value, expected):
    """A configured page size arriving as text is bounded the same way: the
    API cannot serve it just because it came from a config file.
    """
    transport = RecordingTransport([make_issue(1)])
    if expected is None:
        with pytest.raises(ValueError):
            make_board(transport, per_page=value)
        assert transport.urls == []
    else:
        built = make_board(transport, per_page=value)
        assert built.per_page == expected
        built.rows()
        assert transport.per_pages == [100]
