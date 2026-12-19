"""superleader.board_factory - build the right board backend from settings.

A settings object (see :mod:`superleader.config`) carries a ``backend`` name:
``hosted`` (the original REST client) or ``sqlite`` (a local file). This module
turns that choice into an instance of the matching backend class, importing the
optional backend modules lazily so the kit still works when a backend row has
not landed yet (in that case it falls back to the hosted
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


def build(settings, environ=None, transport=None):
    """Build a board backend instance from ``settings``."""
    if environ is None:
        environ = os.environ
    name = _backend_name(settings)
    if name in _HOSTED_ALIASES:
        return _hosted(settings, environ, transport)
    if name in _SQLITE_ALIASES:
        return _build_sqlite(settings, environ, transport)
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
