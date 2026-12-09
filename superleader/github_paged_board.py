"""superleader.github_paged_board - GitHub issues board that follows paging.

The landed :class:`superleader.github_board.GithubBoard` fetches a single
issues page, so a board holding more issues than one API page silently drops
every row beyond the first page. :class:`PagedGithubBoard` subclasses it and
overrides only ``rows()``: it requests ``per_page``/``page`` pages until a
short page comes back, so every issue is returned. Filtering by assignee and
status and the issue-to-row mapping are kept exactly as the parent does them.
"""

import urllib.parse

try:
    from .github_board import BoardError, GithubBoard, _issue_to_row
except Exception:  # noqa: BLE001 - allow direct (non-package) imports too
    from github_board import BoardError, GithubBoard, _issue_to_row  # type: ignore

DEFAULT_PER_PAGE = 100

# Largest page the issues API serves. A configured ``per_page`` above this
# bound is refused by ``_normalize_per_page``: the API answers such a request
# with an error that names no setting, so the user learns the bad page size
# only after a failed round trip instead of before any request.
MAX_PER_PAGE = 100

# Safety bound on pages walked by one ``rows()`` call. At the default page
# size this still covers a million-issue board; past it, the server is not
# honouring paging (see ``rows()``) and looping would never terminate.
MAX_PAGES = 10000


def _normalize_per_page(value):
    """Return ``value`` as a page size the issues API can serve.

    A page size of zero or less would make the short-page test meaningless
    (every page would look full, or no row could ever be fetched), so it is
    rejected instead of looping forever. A page size above ``MAX_PER_PAGE``
    is rejected too: the issues API caps a page at 100 items, so such a
    setting fails the first request with an API error that names no setting,
    and the owner of a large board should hear about it from this
    ``ValueError`` before any request is sent.
    """
    if value is None:
        return DEFAULT_PER_PAGE
    if isinstance(value, bool):
        # bool is an int subclass, but True/False is never a page size.
        raise ValueError("per_page must be a positive integer")
    if isinstance(value, float) and not value.is_integer():
        # Reject 2.9 instead of truncating it; this also turns inf/nan into
        # a ValueError instead of the OverflowError int() raises for inf.
        raise ValueError("per_page must be a positive integer")
    try:
        per_page = int(value)
    except (TypeError, ValueError, OverflowError):
        raise ValueError("per_page must be a positive integer") from None
    if per_page < 1:
        raise ValueError("per_page must be a positive integer")
    if per_page > MAX_PER_PAGE:
        raise ValueError(
            "per_page must be at most %d: the issues API serves pages of at "
            "most %d items" % (MAX_PER_PAGE, MAX_PER_PAGE)
        )
    return per_page


def _sanitize_issue(issue):
    """Return ``issue`` with ``labels``/``assignees`` in list shape.

    The parent's ``_issue_to_row`` expects both fields to be lists: a
    non-list ``labels`` (``123``, ``True``) makes it raise ``TypeError``
    while iterating, a dict ``assignees`` raises ``KeyError``, and a bare
    string is mangled (labels split into characters, assignee truncated to
    its first character). Normalising those shapes here -- on a copy, only
    when something actually changes -- keeps one malformed issue from
    losing the whole board.
    """
    labels = issue.get("labels")
    clean_labels = labels
    if isinstance(labels, str):
        clean_labels = [labels]
    elif labels is not None and not isinstance(labels, (list, tuple, dict)):
        clean_labels = []
    assignees = issue.get("assignees")
    clean_assignees = assignees
    if isinstance(assignees, str):
        clean_assignees = [{"login": assignees}]
    elif isinstance(assignees, dict):
        clean_assignees = [assignees]
    elif assignees is not None and not isinstance(assignees, (list, tuple)):
        clean_assignees = []
    if clean_labels is labels and clean_assignees is assignees:
        return issue
    cleaned = dict(issue)
    cleaned["labels"] = clean_labels
    cleaned["assignees"] = clean_assignees
    return cleaned


def _page_signature(issues):
    """Identify a page by its issues' numbers and titles.

    Used to spot a server that ignores the ``page`` parameter and returns
    the same full page again: issue numbers are unique on a real board, so
    two consecutive identical pages can only mean paging is not advancing.
    Non-dict junk entries contribute their (truncated) repr. Only called
    for full pages, the only ones that can keep the caller looping.
    """
    signature = []
    for issue in issues:
        if isinstance(issue, dict):
            signature.append(
                repr((issue.get("number", issue.get("id")), issue.get("title")))
            )
        else:
            signature.append(repr(issue)[:200])
    return tuple(signature)


class PagedGithubBoard(GithubBoard):
    """A ``GithubBoard`` whose ``rows()`` walks every page of issues.

    ``per_page`` (also accepted as ``page_size``) sets the requested page
    size for this board; it defaults to 100, the largest page the issues API
    serves, so a 250-issue board is fetched in three pages. All other
    construction arguments are passed straight to ``GithubBoard``.
    """

    def __init__(self, *args, per_page=None, page_size=None, **kwargs):
        """Store the page size, then build the parent board unchanged."""
        if per_page is None:
            per_page = page_size
        if per_page is None:
            per_page = kwargs.pop("per_page", None)
        if per_page is None:
            per_page = kwargs.pop("page_size", None)
        self.per_page = _normalize_per_page(per_page)
        self.page_size = self.per_page
        super().__init__(*args, **kwargs)

    def __repr__(self):
        """Show the board as a paged board for this owner/repo."""
        return "PagedGithubBoard(owner=%r, repo=%r)" % (self.owner, self.repo)

    def rows(self, assignee=None, status=None, per_page=None, page_size=None):
        """Return every issue row, following pages until a short page.

        Pages are requested as ``?per_page=<n>&page=<k>`` starting at page 1.
        A page with fewer than ``per_page`` issues is the last one; a board
        whose size is an exact multiple of the page size therefore costs one
        extra request that returns the empty page proving the board ended.
        ``per_page``/``page_size`` override the board's page size for this
        call only. Assignee and status filtering and the issue-to-row mapping
        are the parent board's, applied to the gathered rows.

        A server that keeps returning the same full page (ignoring
        ``page``) stops the walk instead of looping forever, and a server
        that returns a fresh full page every time raises ``BoardError``
        after ``MAX_PAGES`` pages rather than paging without end.
        """
        if per_page is None:
            per_page = page_size
        if per_page is not None:
            page_size_value = _normalize_per_page(per_page)
        else:
            page_size_value = _normalize_per_page(getattr(self, "per_page", None))
        collected = []
        page = 1
        previous_signature = None
        while True:
            query = urllib.parse.urlencode(
                {"per_page": page_size_value, "page": page}
            )
            path = "%s?%s" % (self._api_path("/issues"), query)
            data = self._request("GET", path)
            if isinstance(data, list):
                issues = data
            elif isinstance(data, dict):
                issues = data.get("issues") or data.get("items") or []
            else:
                issues = []
            if not isinstance(issues, (list, tuple)):
                issues = []
            if len(issues) >= page_size_value:
                # A full page that repeats the previous one means the
                # server ignored ``page``; stop instead of looping forever
                # appending the same rows.
                signature = _page_signature(issues)
                if signature == previous_signature:
                    break
                previous_signature = signature
            for issue in issues:
                if not isinstance(issue, dict):
                    continue
                try:
                    collected.append(_issue_to_row(_sanitize_issue(issue)))
                except Exception:  # noqa: BLE001 - one bad issue, not the board
                    continue
            if len(issues) < page_size_value:
                break
            page += 1
            if page > MAX_PAGES:
                raise BoardError(
                    None,
                    "too many pages: board did not end after %d pages; "
                    "the server may be ignoring paging" % MAX_PAGES,
                )
        if assignee is not None:
            collected = [
                row for row in collected
                if row.get("assignee") == assignee or row.get("claimed_by") == assignee
            ]
        if status is not None:
            collected = [row for row in collected if row.get("status") == status]
        return collected


PagedGitHubBoard = PagedGithubBoard
GithubPagedBoard = PagedGithubBoard
GitHubPagedBoard = PagedGithubBoard

__all__ = [
    "PagedGithubBoard",
    "PagedGitHubBoard",
    "GithubPagedBoard",
    "GitHubPagedBoard",
    "DEFAULT_PER_PAGE",
    "MAX_PER_PAGE",
]
