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
    from .github_board import GithubBoard, _issue_to_row
except Exception:  # noqa: BLE001 - allow direct (non-package) imports too
    from github_board import GithubBoard, _issue_to_row  # type: ignore

DEFAULT_PER_PAGE = 100


def _normalize_per_page(value):
    """Return ``value`` as a positive page size, defaulting when given None.

    A page size of zero or less would make the short-page test meaningless
    (every page would look full, or no row could ever be fetched), so it is
    rejected instead of looping forever.
    """
    if value is None:
        return DEFAULT_PER_PAGE
    try:
        per_page = int(value)
    except (TypeError, ValueError):
        raise ValueError("per_page must be a positive integer") from None
    if per_page < 1:
        raise ValueError("per_page must be a positive integer")
    return per_page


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
        """
        if per_page is None:
            per_page = page_size
        if per_page is not None:
            page_size_value = _normalize_per_page(per_page)
        else:
            page_size_value = _normalize_per_page(getattr(self, "per_page", None))
        collected = []
        page = 1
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
            collected.extend(
                _issue_to_row(issue) for issue in issues if isinstance(issue, dict)
            )
            if len(issues) < page_size_value:
                break
            page += 1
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
]
