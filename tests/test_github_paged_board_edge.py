"""Edge-case tests for ``superleader.github_paged_board`` (fake transport only).

These pin how the paged board survives messy real input: empty or malformed
payloads, wrong types, unicode, Windows-style separators in owner/repo, and
transports that fail or never stop paging.

Every fake transport here carries a *call budget*: past the budget it raises
instead of answering. The parent board surfaces that as ``BoardError``, so if
``rows()`` ever regresses into paging forever, the test fails fast. A fake
without a budget once let this suite hang until the 600 s lander timeout, so
no transport in this file may answer unboundedly.
"""

import json
import urllib.parse

import pytest

from superleader.github_board import BoardError
from superleader.github_paged_board import MAX_PAGES, PagedGithubBoard


def make_issue(number, **extra):
    """Build one raw issue dict, with optional overriding fields."""
    issue = {"number": number, "title": "issue %d" % number, "labels": []}
    issue.update(extra)
    return issue


class ScriptedTransport:
    """Fake transport replaying scripted payloads in call order.

    A payload may be a JSON-able value, raw ``bytes`` (returned as the body),
    a ``(status, body, headers)`` tuple (returned as-is), or an exception
    instance (raised). Past the last payload the last one repeats, but only
    until ``max_calls`` is exceeded, when ``AssertionError`` is raised so a
    paging loop fails the test instead of hanging the suite.
    """

    def __init__(self, payloads, max_calls=10):
        self.payloads = list(payloads)
        self.max_calls = max_calls
        self.urls = []

    def __call__(self, method, url, headers, body_bytes):
        self.urls.append(url)
        if len(self.urls) > self.max_calls:
            raise AssertionError("rows() paged past the fake's call budget")
        payload = self.payloads[min(len(self.urls) - 1, len(self.payloads) - 1)]
        if isinstance(payload, Exception):
            raise payload
        if isinstance(payload, tuple):
            return payload
        if isinstance(payload, bytes):
            return 200, payload, {}
        return 200, json.dumps(payload).encode("utf-8"), {}


def make_board(transport, **kwargs):
    """Build a paged board wired to ``transport`` with no real network."""
    return PagedGithubBoard(
        "owner", "repo", "test-token",
        transport=transport, base_url="https://api.github.com", **kwargs,
    )


def pages_requested(transport):
    """Return the ``page`` values the fake transport was asked for."""
    pages = []
    for url in transport.urls:
        query = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)
        pages.append(int(query["page"][0]))
    return pages


@pytest.mark.parametrize("payload", [
    [],
    {},
    None,
    "oops",
    42,
    {"total": 3},
])
def test_empty_and_shapeless_payloads_return_no_rows(payload):
    """Empty, missing-key and scalar payloads yield ``[]`` in one request."""
    transport = ScriptedTransport([payload])
    assert make_board(transport).rows() == []
    assert pages_requested(transport) == [1]


@pytest.mark.parametrize("body", [b"", b"null", b"\xff\xfe not json"])
def test_empty_or_invalid_body_returns_no_rows(body):
    """An empty or non-JSON body is an empty board, not a crash."""
    transport = ScriptedTransport([body])
    assert make_board(transport).rows() == []
    assert len(transport.urls) == 1


@pytest.mark.parametrize("payload", [
    {"issues": "bad"},
    {"issues": 123},
    {"items": {"number": 1}},
])
def test_dict_payload_with_nonlist_issues_returns_no_rows(payload):
    """A dict wrapping a non-list ``issues``/``items`` yields ``[]``."""
    transport = ScriptedTransport([payload])
    assert make_board(transport).rows() == []


def test_non_dict_entries_are_skipped_and_good_ones_kept():
    """Junk entries in an otherwise good page do not lose the good rows."""
    payload = [make_issue(1), "junk", None, 7, make_issue(2)]
    transport = ScriptedTransport([payload])
    rows = make_board(transport).rows()
    assert [row["id"] for row in rows] == [1, 2]


@pytest.mark.parametrize("labels", [123, 1.5, True])
def test_malformed_labels_do_not_crash_rows(labels):
    """Bug found: non-list ``labels`` crashed ``_issue_to_row`` with
    ``TypeError: 'int' object is not iterable``, losing the whole board.
    The row is now kept with no labels instead of crashing ``rows()``.
    """
    transport = ScriptedTransport([[make_issue(1, labels=labels)]])
    rows = make_board(transport).rows()
    assert [row["id"] for row in rows] == [1]
    assert rows[0]["labels"] == []
    assert rows[0]["status"] == "open"


def test_string_label_is_one_label_not_its_characters():
    """Bug found: ``labels="claimed"`` was split into single-character
    labels, so the row came back ``open`` with labels ``['c', 'l', ...]``.
    A bare string is now one label.
    """
    transport = ScriptedTransport([[make_issue(1, labels="claimed")]])
    rows = make_board(transport).rows()
    assert rows[0]["labels"] == ["claimed"]
    assert rows[0]["status"] == "claimed"


@pytest.mark.parametrize("assignees,expected", [
    (123, None),
    (True, None),
    ({"login": "bob"}, "bob"),
    ("bob", "bob"),
])
def test_malformed_assignees_do_not_crash_or_garble_assignee(assignees, expected):
    """Bug found: ``assignees=123`` crashed with ``TypeError``,
    ``assignees={"login": ...}`` crashed with ``KeyError: 0``, and
    ``assignees="bob"`` produced the assignee ``"b"`` (its first character).
    Malformed shapes are now normalised or dropped, never fatal.
    """
    transport = ScriptedTransport([[make_issue(1, assignees=assignees)]])
    rows = make_board(transport).rows()
    assert [row["id"] for row in rows] == [1]
    assert rows[0]["assignee"] == expected
    assert rows[0]["claimed_by"] == expected


def test_repeated_full_page_stops_without_duplicates():
    """Bug found: a server that ignores ``page`` and returns the same full
    page forever looped ``rows()`` forever -- this is what made the merged
    suite run past the 600 s lander timeout. The repeated page is now
    detected, not appended again, and paging stops. The fake's call budget
    (5) guarantees a regression fails fast here instead of hanging again.
    """
    page = [make_issue(1), make_issue(2)]
    transport = ScriptedTransport([page], max_calls=5)
    rows = make_board(transport, per_page=2).rows()
    assert [row["id"] for row in rows] == [1, 2]
    assert pages_requested(transport) == [1, 2]


def test_endless_distinct_full_pages_raise_instead_of_looping_forever():
    """Bug found: a server returning a fresh full page for every ``page``
    number also looped forever. Paging now stops at ``MAX_PAGES`` with a
    ``BoardError`` instead of silently looping (or truncating). The fake
    budget sits just past that bound so a regression fails, not hangs.
    """
    calls = []

    def endless(method, url, headers, body_bytes):
        calls.append(url)
        if len(calls) > MAX_PAGES + 1000:
            raise RuntimeError("fake budget exhausted: rows() kept paging")
        query = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)
        page = int(query["page"][0])
        chunk = [make_issue((page - 1) * 2 + i + 1) for i in range(2)]
        return 200, json.dumps(chunk).encode("utf-8"), {}

    board = make_board(endless, per_page=2)
    with pytest.raises(BoardError) as excinfo:
        board.rows()
    assert "too many pages" in str(excinfo.value)
    assert len(calls) <= MAX_PAGES + 1


def test_transport_failure_on_first_page_propagates_as_board_error():
    """A transport that raises on page 1 surfaces as ``BoardError``."""
    transport = ScriptedTransport([ConnectionError("down")])
    with pytest.raises(BoardError):
        make_board(transport).rows()
    assert len(transport.urls) == 1


def test_http_failure_on_second_page_propagates_with_no_partial_rows():
    """An HTTP 500 on page 2 raises instead of returning page 1 rows."""
    transport = ScriptedTransport([
        [make_issue(1), make_issue(2)],
        (500, b'{"message": "boom"}', {}),
    ])
    with pytest.raises(BoardError) as excinfo:
        make_board(transport, per_page=2).rows()
    assert excinfo.value.status == 500
    assert "boom" in str(excinfo.value)
    assert pages_requested(transport) == [1, 2]


@pytest.mark.parametrize("value", [
    0, -1, "abc", "10.5", [], {}, 2.9, float("inf"), float("nan"), True, False,
])
def test_invalid_per_page_values_raise_value_error_at_construction(value):
    """Bug found: ``per_page=inf`` raised ``OverflowError`` instead of
    ``ValueError``, ``2.9`` was silently truncated to ``2``, and ``True``
    was accepted as ``1``. All invalid page sizes now raise ``ValueError``
    before any parent construction or I/O happens.
    """
    with pytest.raises(ValueError):
        PagedGithubBoard("o", "r", "tok", transport=lambda *a: None,
                         per_page=value)


@pytest.mark.parametrize("value", [0, -3, "abc", 2.9, float("inf"), True])
def test_invalid_per_page_argument_to_rows_raises_before_requesting(value):
    """Bug found: the same ``per_page`` flaws applied per-call in ``rows()``.
    An invalid override raises ``ValueError`` and makes no request at all.
    """
    transport = ScriptedTransport([[make_issue(1)]])
    board = make_board(transport)
    with pytest.raises(ValueError):
        board.rows(per_page=value)
    assert transport.urls == []


def test_per_page_mutated_to_garbage_after_construction_raises():
    """A ``per_page`` overwritten with garbage is re-validated per call."""
    transport = ScriptedTransport([[make_issue(1)]])
    board = make_board(transport)
    board.per_page = 0
    with pytest.raises(ValueError):
        board.rows()
    assert transport.urls == []


@pytest.mark.parametrize("per_page", ["10", 10.0, 10])
def test_numeric_string_and_integral_float_per_page_are_accepted(per_page):
    """Tolerant conversions that already worked stay working: ``"10"`` and
    ``10.0`` page exactly like ``10``.
    """
    issues = [make_issue(n) for n in range(1, 26)]
    pages = [issues[:10], issues[10:20], issues[20:]]
    transport = ScriptedTransport(pages)
    rows = make_board(transport, per_page=per_page).rows()
    assert [row["id"] for row in rows] == list(range(1, 26))
    assert pages_requested(transport) == [1, 2, 3]
    for url in transport.urls:
        query = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)
        assert query["per_page"] == ["10"]


def test_per_page_one_walks_every_issue_and_probes_empty_page():
    """Boundary: page size 1 costs one extra request returning ``[]``."""
    transport = ScriptedTransport([
        [make_issue(1)], [make_issue(2)], [make_issue(3)], [],
    ])
    rows = make_board(transport, per_page=1).rows()
    assert [row["id"] for row in rows] == [1, 2, 3]
    assert pages_requested(transport) == [1, 2, 3, 4]


def test_per_page_over_the_api_cap_is_refused():
    """Boundary: a page size over 100 is refused before any request.

    Bug found: ``per_page=10 ** 6`` reached the transport, where the issues
    API answers with an error that names no setting, so the bad page size
    surfaced as a failed first request instead of a clear ``ValueError``. The
    API serves at most 100 items per page, so anything above that is now
    refused at construction and no request is made.
    """
    transport = ScriptedTransport([[make_issue(1), make_issue(2)]])
    with pytest.raises(ValueError, match="at most 100"):
        make_board(transport, per_page=10 ** 6)
    assert transport.urls == []


def test_unicode_and_very_long_title_survives():
    """Unicode and a 100k-character title round-trip untouched."""
    title = "caf\u00e9-\U0001f600-" * 10000
    transport = ScriptedTransport([[make_issue(1, title=title)]])
    rows = make_board(transport).rows()
    assert rows[0]["title"] == title


def test_unicode_and_windows_style_owner_repo_are_quoted_in_url():
    """Backslashes, spaces and unicode in owner/repo are percent-quoted in
    the API path, so a Windows-style ``my\\org`` can never leak a raw
    backslash (or a path separator) into the request URL.
    """
    transport = ScriptedTransport([[make_issue(1)]])
    board = PagedGithubBoard(
        owner="my org\\snow", repo="r\u00e9po/\U0001f600", token="tok",
        transport=transport, base_url="https://api.github.com",
    )
    assert [row["id"] for row in board.rows()] == [1]
    url = transport.urls[0]
    path = urllib.parse.urlparse(url).path
    assert "\\" not in path
    assert "/repos/my%20org%5Csnow/r%C3%A9po%2F%F0%9F%98%80/issues" in path


@pytest.mark.parametrize("kwargs", [
    {"assignee": 123},
    {"assignee": ["bob"]},
    {"assignee": {"login": "bob"}},
    {"status": 123},
    {"status": ["open"]},
])
def test_wrong_type_filters_match_nothing_without_crashing(kwargs):
    """Non-string filter values simply match nothing; they never crash,
    even when unhashable (comparison, not hashing, does the filtering).
    """
    payload = [make_issue(1, assignee={"login": "bob"})]
    transport = ScriptedTransport([payload])
    assert make_board(transport).rows(**kwargs) == []


def test_missing_owner_and_repo_still_reads_empty_board():
    """Missing input: a board built with no owner/repo reads an empty
    board from the transport instead of crashing locally.
    """
    transport = ScriptedTransport([[]])
    board = PagedGithubBoard(transport=transport,
                             base_url="https://api.github.com")
    assert board.rows() == []
    assert len(transport.urls) == 1
