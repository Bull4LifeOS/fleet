"""superleader.board_factory - build the right board backend from settings.

A settings object (see :mod:`superleader.config`) carries a ``backend`` name:
``hosted`` (the original REST client) or ``sqlite`` (a local file, retired).
This module turns that choice into an instance of the matching backend class,
importing the optional backend modules lazily so the kit still works when a
backend row has not landed yet (in that case it falls back to the hosted
:class:`superleader.board.Board`).
"""

import inspect
import os


def _try_import(name):
    """Import ``name`` if available, else return None (never raise)."""
    try:
        import importlib

        return importlib.import_module(name)
    except Exception:  # noqa: BLE001 - optional dependency
        return None


def _config_mod():
    try:
        from . import config as _c

        return _c
    except Exception:  # noqa: BLE001
        try:
            import config as _c  # type: ignore

            return _c
        except Exception:  # noqa: BLE001
            return None


def _board_mod():
    try:
        from . import board as _b

        return _b
    except Exception:  # noqa: BLE001
        try:
            import board as _b  # type: ignore

            return _b
        except Exception:  # noqa: BLE001
            return None


def _hosted(settings, environ, transport):
    cfg = _config_mod()
    board = _board_mod()
    Board = getattr(board, "Board", None) if board is not None else None
    token = None
    if cfg is not None and hasattr(cfg, "token"):
        try:
            token = cfg.token(settings, environ=environ)
        except Exception:  # noqa: BLE001 - fall back to env lookup
            token = None
    if token is None:
        name = getattr(settings, "token_env", None) or "SUPERLEADER_TOKEN"
        try:
            token = environ.get(name) if hasattr(environ, "get") else None
        except Exception:  # noqa: BLE001
            token = None
    if Board is None:
        raise RuntimeError("superleader.board is unavailable")
    board_url = getattr(settings, "board_url", None)
    if board_url is not None and not isinstance(board_url, str):
        # A settings file can hand us a number or a list; the board client
        # only ever wants text, and str() never raises where .rstrip() would.
        board_url = str(board_url)
    return Board(board_url, getattr(settings, "agent", None), token, transport=transport)


def _backend_name(settings):
    raw = getattr(settings, "backend", None)
    if raw is None:
        cfg = _config_mod()
        # Some settings may store under a different attribute.
        for attr in ("board_backend", "boardBackend", "backend_name"):
            val = getattr(settings, attr, None)
            if val is not None:
                raw = val
                break
    if raw is None:
        raw = "hosted"
    return str(raw).strip().lower()


_HOSTED_ALIASES = {"", "hosted", "host", "http", "https", "remote", "board", "default", "api"}
_SQLITE_ALIASES = {"sqlite", "sqlite3", "local", "file", "db", "database"}
_GITHUB_ALIASES = {"github", "gh", "issues", "github_issues", "github-issues"}


def _parse_github(settings):
    """Return (owner, repo) best-effort from settings."""
    owner = None
    repo = None
    for attr in ("owner", "github_owner", "githubOwner"):
        val = getattr(settings, attr, None)
        if val:
            owner = val
            break
    for attr in ("repo", "repository", "github_repo", "githubRepo", "slug", "project"):
        val = getattr(settings, attr, None)
        if val:
            repo = val
            break
    # Fall back to board_url parsing.
    url = getattr(settings, "board_url", None)
    if (owner is None or repo is None) and url:
        text = str(url).strip()
        if "github.com" in text:
            # strip scheme/host
            part = text.split("github.com", 1)[-1].strip("/ ")
            pieces = [p for p in part.split("/") if p]
            if len(pieces) >= 2:
                if owner is None:
                    owner = pieces[0]
                if repo is None:
                    repo = pieces[1]
        elif "/" in text and not text.startswith("http"):
            pieces = [p for p in text.split("/") if p]
            if len(pieces) >= 2:
                if owner is None:
                    owner = pieces[0]
                if repo is None:
                    repo = pieces[1]
            elif len(pieces) == 1 and repo is None:
                repo = pieces[0]
    # If repo still contains owner/repo, split.
    if isinstance(repo, str) and "/" in repo and owner is None:
        o, _, r = repo.partition("/")
        owner = o
        repo = r
    return owner, repo


def _construct(cls, kwargs, positional_attempts):
    """Try kwargs first, then positional attempts, then no-arg.

    An empty ``kwargs`` call is only made once the positional attempts have
    failed: a backend class that takes ``*args``/``**kwargs`` exposes no named
    parameters to match against, so ``cls(**{})`` would quietly build a
    default instance and drop the path, owner, repo and token we worked out.
    """
    # kwargs (only when we actually have named values to hand over)
    if kwargs:
        try:
            return cls(**kwargs)
        except Exception:  # noqa: BLE001
            pass
    for args in positional_attempts:
        try:
            return cls(*args)
        except Exception:  # noqa: BLE001
            continue
    try:
        return cls()
    except Exception:  # noqa: BLE001
        raise


def _build_sqlite(settings, environ, transport):
    """The sqlite backend is retired (row t_261221110618d35259).

    superleader.sqlite_board has been deleted, so building with
    ``backend="sqlite"`` no longer loads a local SQLite board. Instead this
    falls back to the hosted board, so existing settings that name sqlite keep
    working against the hosted backend.
    """
    return _hosted(settings, environ, transport)


def _build_github(settings, environ, transport):
    """The github backend is retired (SL-B, row t_26122004400040480d): GitHub is not a board for this kit any more, so
    every github alias builds the hosted board, the same fallback this function always took when the github modules
    could not be imported. _parse_github stays for board_config_check's owner/repo reading."""
    return _hosted(settings, environ, transport)


def build(settings, environ=None, transport=None):
    """Build a board backend instance from ``settings``."""
    if environ is None:
        environ = os.environ
    name = _backend_name(settings)
    if name in _HOSTED_ALIASES:
        return _hosted(settings, environ, transport)
    if name in _SQLITE_ALIASES:
        return _build_sqlite(settings, environ, transport)
    if name in _GITHUB_ALIASES:
        return _build_github(settings, environ, transport)
    # Unknown backend: try a module named after it, else hosted.
    mod = _try_import("superleader.%s_board" % name)
    if mod is None:
        mod = _try_import("%s_board" % name)
    if mod is not None:
        # find a class
        cls = None
        for value in vars(mod).values():
            if isinstance(value, type):
                cls = value
                break
        if cls is not None:
            try:
                return cls()
            except Exception:  # noqa: BLE001
                pass
    return _hosted(settings, environ, transport)


# Convenient aliases.
board_from = build
make = build
make_board = build
create = build
get_board = build
factory = build
for_settings = build
