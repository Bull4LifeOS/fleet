"""superleader.board_config_check - offline problems with board backend settings.

A user runs :func:`problems` right after writing their settings (for example
after board init) to learn about a typo before the first wake instead of from
a silent fallback or a failed backend call. The check is purely offline: it
reads settings and the given environment mapping, stats the SQLite path and
asks the kernel about its parent folder's permissions, writes no files, and
never puts a token value in a problem string.
"""

import os
from pathlib import Path


# Backend names already accepted by superleader.config.load and
# superleader.config.board_from; keep these spellings in sync with them.
# (superleader.board_factory retired 2026-12-20; the spelling sets now
# live in superleader/config.py.)
_HOSTED_ALIASES = {"", "hosted", "host", "http", "https", "remote", "board", "default", "api"}
_SQLITE_ALIASES = {"sqlite", "sqlite3", "local", "file", "db", "database"}
_GITHUB_ALIASES = {"github", "gh", "issues", "github_issues", "github-issues"}

__all__ = ["problems"]


def _text(value):
    """Return ``value`` as stripped text, or ``""`` for ``None``.

    Bytes (as from ``os.environb`` or a hand-built settings object) are
    decoded with the filesystem encoding instead of keeping their ``b''``
    repr, and a value whose ``__str__`` raises counts as empty: messy
    input must name a missing setting, never crash the check.
    """
    if value is None:
        return ""
    if isinstance(value, (bytes, bytearray)):
        value = os.fsdecode(bytes(value))
    try:
        return str(value).strip()
    except Exception:  # noqa: BLE001 - un-stringifiable counts as missing
        return ""


def _get(settings, attr):
    """Return ``settings`` attribute ``attr``, or ``None`` if unavailable.

    ``getattr`` with a default only suppresses ``AttributeError``; a
    property or ``__getattr__`` raising anything else counts as the
    attribute being missing rather than crashing the check.
    """
    try:
        return getattr(settings, attr, None)
    except Exception:  # noqa: BLE001 - broken settings count as missing
        return None


def _first(settings, attrs):
    """Return the first non-empty setting among ``attrs`` as stripped text.

    ``Settings`` may be built by hand with only one of several synced fields
    set (for example ``repo`` but not ``github_repo``), so look at every
    spelling the config loader and board factory accept.
    """
    for attr in attrs:
        text = _text(_get(settings, attr))
        if text:
            return text
    return ""


def _backend_name(settings):
    """Return the settings backend name normalised the way the factory does."""
    raw = _get(settings, "backend")
    if raw is None:
        raw = _first(settings, ("board_backend", "boardBackend", "backend_name"))
    return _text(raw).lower()


def _owner_repo(settings):
    """Return ``(owner, repo)`` for a github selection, each stripped or ``""``.

    A repo given as ``owner/repo`` counts as both parts, mirroring the board
    factory; a ``board_url`` naming a github repo is used only to fill a
    part that is otherwise missing.
    """
    owner = _first(settings, ("owner", "github_owner", "githubOwner"))
    repo = _first(settings, ("repo", "repository", "github_repo", "githubRepo", "slug", "project"))
    if "/" in repo:
        left, _, right = repo.partition("/")
        if left.strip() and not owner:
            owner = left.strip()
        # The part after the first slash is the repo name; a leading slash
        # leaves the owner empty here so it is reported as missing below.
        repo = right.strip()
    if owner and repo:
        return owner, repo
    url = _text(_get(settings, "board_url"))
    if url:
        pieces = []
        if "github.com" in url:
            pieces = [p for p in url.split("github.com", 1)[-1].strip("/ ").split("/") if p]
        elif "/" in url and not url.lower().startswith("http"):
            pieces = [p for p in url.split("/") if p]
        if len(pieces) >= 2:
            if not owner:
                owner = pieces[0].strip()
            if not repo:
                repo = pieces[1].strip()
        elif len(pieces) == 1 and not repo:
            repo = pieces[0].strip()
    return owner, repo


def _sqlite_path(settings):
    """Return the configured sqlite file path as text, or ``""`` for the default."""
    path = _first(settings, ("db_path", "sqlite_path", "database", "db", "path", "board_path"))
    if path:
        return path
    # Mirror the board factory, which also accepts a non-URL board_url path.
    url = _text(_get(settings, "board_url"))
    if url and not url.lower().startswith("http"):
        return url
    return ""


def _folder_writable(folder):
    """Return whether the current user can create a file in ``folder``.

    ``os.access`` only asks the kernel about the mode bits, so nothing is
    opened, written or changed. When the kernel cannot answer, the answer
    counts as writable and the verdict is left to the backend, which already
    reports a folder it cannot write.
    """
    try:
        return os.access(folder, os.W_OK)
    except Exception:  # noqa: BLE001 - an unanswerable check stays silent
        return True


def _sqlite_problem(path_text):
    """Return one problem for an unusable sqlite ``db_path``, or ``None``.

    The file itself may not exist yet (the backend creates it), but the path
    must not already be a directory, no existing parent may be a file, and
    the nearest existing parent folder must be writable: the backend creates
    the database file (and any missing folder) there, so a folder the user
    cannot write fails the first wake with a database error rather than
    naming the setting.
    """
    if not path_text or path_text == ":memory:":
        return None
    if "\x00" in path_text:
        # No file can be opened under a name holding a NUL byte, and
        # pathlib reports such a path as simply missing, so name it here.
        return (
            "sqlite backend: db_path %r holds a NUL byte and cannot be "
            "a file path; set db_path to the sqlite database file path"
            % path_text
        )
    try:
        path = Path(path_text).expanduser()
        if path.is_dir():
            return (
                "sqlite backend: db_path %r is a directory, not a file; "
                "set db_path to the sqlite database file path" % path_text
            )
        if path.exists() and not path.is_file():
            return (
                "sqlite backend: db_path %r exists but is not a regular file; "
                "set db_path to the sqlite database file path" % path_text
            )
        for ancestor in path.parents:
            if not ancestor.exists():
                # A folder the backend would create; the nearest existing
                # parent below decides whether it can be created there.
                continue
            if not ancestor.is_dir():
                return (
                    "sqlite backend: db_path %r sits under a file "
                    "(%s), which is not a directory; set db_path to a path "
                    "whose parent folders can be created" % (path_text, ancestor)
                )
            if not _folder_writable(ancestor):
                return (
                    "sqlite backend: db_path %r sits in a folder the current "
                    "user cannot write (%s); set db_path to a folder the user "
                    "running the kit can write" % (path_text, ancestor)
                )
            # The database file is created in the nearest existing parent,
            # so a writable one settles the question.
            break
    except (OSError, RuntimeError, ValueError):
        # An un-stat-able path is left for the backend to report; the
        # offline check only names problems it can prove locally.
        return None
    return None


def _token_problem(settings, environ):
    """Return the github token problem for ``settings``, or ``None``.

    Only the name of the environment variable (``token_env``) is reported,
    never its value, so a problem string can never leak a token.
    """
    token_env = _text(_get(settings, "token_env"))
    if not token_env:
        return (
            "github backend: token_env is missing or empty; set token_env "
            "to name the environment variable that holds the token"
        )
    try:
        value = environ.get(token_env)
    except Exception:  # noqa: BLE001 - fall back to item access below
        try:
            value = environ[token_env]
        except Exception:  # noqa: BLE001 - unreadable environ counts as missing
            value = None
    if not _text(value):
        return (
            "github backend: token_env %r names environment variable %s, "
            "which is missing or empty; set %s to the token value"
            % (token_env, token_env, token_env)
        )
    return None


def problems(settings, environ=None):
    """Return plain-string problems with a board backend selection.

    ``settings`` is a :class:`superleader.config.Settings` (any object with
    the same fields works). ``environ`` defaults to ``os.environ`` and is
    only consulted for the github token variable name. An empty list means
    the selection looks usable: a known backend with its required settings
    present and, for sqlite, a ``db_path`` a database file can be created at.
    """
    if environ is None:
        environ = os.environ
    backend = _backend_name(settings)

    if backend in _HOSTED_ALIASES:
        found = []
        if not _text(_get(settings, "board_url")):
            found.append(
                "hosted backend: board_url is missing or empty; "
                "set board_url (or SUPERLEADER_BOARD_URL)"
            )
        if not _text(_get(settings, "agent")):
            found.append(
                "hosted backend: agent is missing or empty; "
                "set agent (or SUPERLEADER_AGENT)"
            )
        return found

    if backend in _SQLITE_ALIASES:
        problem = _sqlite_problem(_sqlite_path(settings))
        return [problem] if problem else []

    if backend in _GITHUB_ALIASES:
        found = []
        owner, repo = _owner_repo(settings)
        if not owner:
            found.append(
                "github backend: owner is missing or empty; "
                "set owner, or give repo in owner/repo form"
            )
        if not repo:
            found.append(
                "github backend: repo is missing or empty; "
                "set repo, or give repo in owner/repo form"
            )
        token_problem = _token_problem(settings, environ)
        if token_problem:
            found.append(token_problem)
        return found

    return [
        "backend: unknown backend %r; set backend to one of "
        "'hosted', 'sqlite' or 'github'" % backend
    ]
