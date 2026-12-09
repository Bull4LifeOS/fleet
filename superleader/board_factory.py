"""superleader.board_factory - build the right board backend from settings.

A settings object (see :mod:`superleader.config`) carries a ``backend`` name:
``hosted`` (the original REST client), ``sqlite`` (a local file) or ``github``
(GitHub Issues). This module turns that choice into an instance of the matching
backend class, importing the optional backend modules lazily so the kit still
works when a backend row has not landed yet (in that case it falls back to the
hosted :class:`superleader.board.Board`).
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


def _sqlite_path(settings):
    for attr in ("db_path", "sqlite_path", "database", "db", "path", "board_path", "board_url"):
        val = getattr(settings, attr, None)
        if not val:
            continue
        # A URL is never a database file, whatever case its scheme is written
        # in; the offline check in board_config_check spells it the same way.
        if attr == "board_url" and str(val).lower().startswith("http"):
            continue
        return val
    return ".superleader/board.db"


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


def _token(settings, environ):
    cfg = _config_mod()
    if cfg is not None and hasattr(cfg, "token"):
        try:
            return cfg.token(settings, environ=environ)
        except Exception:  # noqa: BLE001
            pass
    name = getattr(settings, "token_env", None) or "SUPERLEADER_TOKEN"
    try:
        return environ.get(name) if hasattr(environ, "get") else None
    except Exception:  # noqa: BLE001
        return None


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
    mod = _try_import("superleader.sqlite_board")
    if mod is None:
        mod = _try_import("sqlite_board")
    if mod is None:
        return _hosted(settings, environ, transport)
    cls = None
    for name in ("SqliteBoard", "SQLiteBoard", "SqliteBackend", "SQLiteBackend"):
        cls = getattr(mod, name, None)
        if cls is not None:
            break
    if cls is None:
        # first class defined in module
        for value in vars(mod).values():
            if isinstance(value, type):
                cls = value
                break
    if cls is None:
        return _hosted(settings, environ, transport)

    path = _sqlite_path(settings)
    agent = getattr(settings, "agent", None)
    token = _token(settings, environ)
    kwargs = {}
    try:
        import inspect as _ins

        sig = _ins.signature(cls.__init__)
        params = [p for p in sig.parameters if p != "self"]
    except (TypeError, ValueError):
        params = []
    for p in params:
        low = p.lower()
        if low in ("path", "db_path", "sqlite_path", "database", "db", "board_path", "file", "filename", "location", "db_file", "dbpath"):
            kwargs[p] = path
        elif low in ("agent", "agent_name", "name", "claimed_by"):
            kwargs[p] = agent
        elif low in ("token", "auth_token", "api_token", "github_token"):
            kwargs[p] = token
        elif low in ("transport",):
            kwargs[p] = transport
        elif low in ("base_url", "url", "board_url"):
            kwargs[p] = getattr(settings, "board_url", None)
        elif low in ("settings", "config"):
            kwargs[p] = settings
        elif low in ("environ",):
            kwargs[p] = environ
        else:
            param = sig.parameters[p]
            if param.default is inspect.Parameter.empty and param.kind in (inspect.Parameter.POSITIONAL_OR_KEYWORD, inspect.Parameter.KEYWORD_ONLY):
                kwargs[p] = None
    # Remove None for params with defaults already handled; but keep required.
    # Drop kwargs keys whose value is None and param has default.
    try:
        sig = inspect.signature(cls.__init__)
        filtered = {}
        for k, v in kwargs.items():
            param = sig.parameters.get(k)
            if v is None and param is not None and param.default is not inspect.Parameter.empty:
                continue
            filtered[k] = v
        kwargs = filtered
    except (TypeError, ValueError):
        pass

    positional_attempts = [
        (path,),
        (path, agent),
        (path, agent, token),
        (path, agent, token, transport),
    ]
    return _construct(cls, kwargs, positional_attempts)


def _build_github(settings, environ, transport):
    mod = _try_import("superleader.github_board")
    if mod is None:
        mod = _try_import("github_board")
    if mod is None:
        return _hosted(settings, environ, transport)

    # The paged board subclasses the single-page one and is the class the
    # factory must build for a github backend: the rest of the kit makes one
    # rows() call, so a board larger than one API page must be read in full.
    paged_mod = _try_import("superleader.github_paged_board")
    if paged_mod is None:
        paged_mod = _try_import("github_paged_board")
    paged_cls = None
    if paged_mod is not None:
        for name in ("PagedGithubBoard", "PagedGitHubBoard", "GithubPagedBoard", "GitHubPagedBoard"):
            paged_cls = getattr(paged_mod, name, None)
            if paged_cls is not None:
                break

    if paged_cls is not None:
        cls = paged_cls
    else:
        cls = None
        for name in ("GithubBoard", "GitHubBoard", "GithubBackend", "GitHubBackend"):
            cls = getattr(mod, name, None)
            if cls is not None:
                break
        if cls is None:
            for value in vars(mod).values():
                if isinstance(value, type):
                    cls = value
                    break
    if cls is None:
        return _hosted(settings, environ, transport)

    owner, repo = _parse_github(settings)
    token = _token(settings, environ)
    agent = getattr(settings, "agent", None)
    base_url = getattr(settings, "board_url", None)
    # If board_url is a github repo URL, use default API base instead.
    api_base = None
    if isinstance(base_url, str) and base_url.startswith("http") and "github.com" not in base_url:
        api_base = base_url
    page_value = getattr(settings, "per_page", None)
    if page_value is None:
        page_value = getattr(settings, "page_size", None)

    kwargs = {}
    try:
        sig = inspect.signature(cls.__init__)
        params = [p for p in sig.parameters if p != "self"]
    except (TypeError, ValueError):
        params = []
    for p in params:
        low = p.lower()
        if low in ("owner", "user", "org", "organization", "login"):
            kwargs[p] = owner
        elif low in ("repo", "repository", "project", "slug", "repo_name", "reponame"):
            kwargs[p] = repo
        elif low in ("token", "auth_token", "api_token", "github_token", "access_token"):
            kwargs[p] = token
        elif low in ("agent", "agent_name", "name"):
            kwargs[p] = agent
        elif low in ("transport",):
            kwargs[p] = transport
        elif low in ("base_url", "api_url", "api_base", "url", "board_url"):
            kwargs[p] = api_base or base_url
        elif low in ("settings", "config"):
            kwargs[p] = settings
        elif low in ("environ",):
            kwargs[p] = environ
        elif low in ("per_page", "page_size"):
            if page_value is not None:
                kwargs[p] = page_value
        elif low in ("full_name", "repo_full_name", "slug"):
            if owner and repo:
                kwargs[p] = "%s/%s" % (owner, repo)
            else:
                kwargs[p] = repo
        else:
            param = sig.parameters[p]
            if param.default is inspect.Parameter.empty and param.kind in (inspect.Parameter.POSITIONAL_OR_KEYWORD, inspect.Parameter.KEYWORD_ONLY):
                kwargs[p] = None
    try:
        sig = inspect.signature(cls.__init__)
        filtered = {}
        for k, v in kwargs.items():
            param = sig.parameters.get(k)
            if v is None and param is not None and param.default is not inspect.Parameter.empty:
                continue
            filtered[k] = v
        kwargs = filtered
    except (TypeError, ValueError):
        pass

    if paged_cls is not None:
        # PagedGithubBoard takes *args/**kwargs and passes the rest to
        # GithubBoard, so name the same values the positional attempts below
        # would carry. Otherwise a page-size keyword would be the only value
        # handed over and the owner, repo, token and transport would be lost.
        kwargs.setdefault("owner", owner or "")
        kwargs.setdefault("repo", repo or "")
        kwargs.setdefault("token", token)
        kwargs.setdefault("transport", transport)
        if page_value is not None:
            validator = getattr(paged_mod, "_normalize_per_page", None)
            if callable(validator):
                # Validate here so a bad page size raises instead of a
                # fallback attempt quietly building a default-size board.
                validator(page_value)

    positional_attempts = [
        # A github backend class that takes *args/**kwargs (GithubBoard does)
        # reads (owner, repo, token) positionally, so lead with the attempt
        # that also keeps the injected transport, and never hand the token
        # over where an owner or a repo belongs. An owner or repo we do not
        # have is handed over as empty text so a token we did find is not
        # dropped on the floor.
        (owner or "", repo or "", token, transport),
        (owner or "", repo or "", token),
        ("%s/%s" % (owner or "", repo or ""), token, transport),
        ("%s/%s" % (owner or "", repo or ""), token),
        (owner or "", repo or ""),
        (),
    ]
    return _construct(cls, kwargs, positional_attempts)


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
