"""superleader.config - load kit settings from one file or a few environment variables.

A new user points the kit at their board by writing a small JSON file (or by setting
``SUPERLEADER_BOARD_URL`` and friends). The board token is never stored here: settings
only name the environment variable that holds it, so a settings file, a log or an error
message can never leak the token.
"""
import json
import math
import os
from dataclasses import dataclass
from typing import Any, Dict, Optional

from superleader import board as _board


class ConfigError(Exception):
    """Raised when kit settings cannot be loaded or a required value is missing."""


# Backend-name spellings accepted by load() and board_from(). board_config_check
# keeps its own copy and must stay in sync with these.
_HOSTED_ALIASES = {"", "hosted", "host", "http", "https", "remote", "board", "default", "api"}
_SQLITE_ALIASES = {"sqlite", "sqlite3", "local", "file", "db", "database"}
_GITHUB_ALIASES = {"github", "gh", "issues", "github_issues", "github-issues"}


_MISSING = object()


def _check_file_path(path):
    """Return ``path`` if it can name a file, else raise :class:`ConfigError`.

    ``open`` would treat an int (or bool) as a file descriptor, which must
    never happen for a settings path supplied by a user.
    """
    if isinstance(path, (str, bytes, os.PathLike)):
        return path
    raise ConfigError(
        "config file path must be a string or path-like object, got %s"
        % type(path).__name__
    )


def _env_get(environ, key):
    """Return ``environ[key]``, or ``_MISSING`` when it cannot be read.

    A wrong-typed or failing environ is treated as empty rather than
    crashing the caller with AttributeError/TypeError, so the caller can
    report the real missing setting.
    """
    try:
        get = getattr(environ, "get", None)
    except Exception:  # noqa: BLE001 - a hostile/broken mapping counts as empty
        get = None
    if callable(get):
        try:
            return get(key, _MISSING)
        except TypeError:
            try:
                return get(key)
            except Exception:  # noqa: BLE001
                return _MISSING
        except Exception:  # noqa: BLE001
            return _MISSING
    try:
        return environ[key]
    except Exception:  # noqa: BLE001
        return _MISSING


def _text_value(value, setting):
    """Return ``value`` if it is None or a string, else raise ConfigError.

    Wrong-typed settings (numbers, lists, booleans from sloppy JSON or a
    fake environ) are rejected by name instead of being stored and then
    crashing a downstream board builder.
    """
    if value is None or isinstance(value, str):
        return value
    raise ConfigError(
        "setting '%s' must be a string, got %s" % (setting, type(value).__name__)
    )


def _path_value(value, setting):
    """Return an optional path setting as text, else raise ConfigError.

    Path settings keep their exact spelling (Windows paths included);
    path-like objects are normalised to text for the Settings fields.
    """
    if value is None or isinstance(value, str):
        return value
    if isinstance(value, (bytes, os.PathLike)):
        return os.fsdecode(value)
    raise ConfigError(
        "setting '%s' must be a string path, got %s" % (setting, type(value).__name__)
    )


def _parse_test_timeout(value, *, env_override=False):
    """Parse a test timeout into float seconds.

    ``None`` (and an empty/whitespace string) mean \"unset\" and become
    ``None`` so the caller can substitute the default. A value that cannot
    be interpreted as a finite number raises :class:`ConfigError`; when the
    value came from the environment the message names the environment
    variable, otherwise the setting name.
    """
    if value is None:
        return None
    setting_name = "SUPERLEADER_TEST_TIMEOUT" if env_override else "test_timeout"
    if isinstance(value, bool):
        raise ConfigError(
            "%s must be a number, got %s" % (setting_name, type(value).__name__)
        )
    if isinstance(value, (int, float)):
        try:
            result = float(value)
        except (TypeError, ValueError, OverflowError):
            raise ConfigError(
                "%s must be a number, got %r" % (setting_name, value)
            )
        if not math.isfinite(result):
            raise ConfigError(
                "%s must be a finite number, got %r" % (setting_name, value)
            )
        return result
    if isinstance(value, (bytes, bytearray)):
        try:
            value = value.decode("utf-8", "replace")
        except Exception:  # noqa: BLE001
            raise ConfigError(
                "%s must be a number, got %s" % (setting_name, type(value).__name__)
            )
    if isinstance(value, str):
        text = value.strip()
        if not text:
            return None
        try:
            result = float(text)
        except ValueError:
            raise ConfigError(
                "%s must be a number, got %r" % (setting_name, value)
            )
        if not math.isfinite(result):
            raise ConfigError(
                "%s must be a finite number, got %r" % (setting_name, value)
            )
        return result
    raise ConfigError(
        "%s must be a number, got %s" % (setting_name, type(value).__name__)
    )


@dataclass
class Settings:
    """Kit settings.

    ``token_env`` names the environment variable that holds the board token; the token
    itself is never stored on this object, so its ``repr`` cannot leak it.
    """

    board_url: str = ""
    agent: Optional[str] = None
    token_env: str = "SUPERLEADER_TOKEN"
    events_path: Optional[str] = None
    backend: str = "hosted"
    db_path: Optional[str] = None
    sqlite_path: Optional[str] = None
    database: Optional[str] = None
    path: Optional[str] = None
    board_path: Optional[str] = None
    repo: Optional[str] = None
    repository: Optional[str] = None
    github_repo: Optional[str] = None
    owner: Optional[str] = None
    landing_queue_path: Optional[str] = None
    main_branch: str = "main"
    test_timeout: float = 300.0


def _read_file(path):
    _check_file_path(path)
    try:
        # utf-8-sig reads plain UTF-8 unchanged and also tolerates the BOM
        # that Windows editors commonly prepend.
        with open(path, "r", encoding="utf-8-sig", newline=None) as handle:
            raw = handle.read()
    except FileNotFoundError:
        raise ConfigError("config file not found: %s" % path)
    except UnicodeDecodeError as exc:
        raise ConfigError("config file %s is not valid UTF-8: %s" % (path, exc))
    except OSError as exc:
        raise ConfigError("cannot read config file %s: %s" % (path, exc))
    except (TypeError, ValueError) as exc:
        # e.g. an embedded null byte in the path.
        raise ConfigError("cannot read config file %s: %s" % (path, exc))
    try:
        parsed = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise ConfigError(
            "invalid JSON in %s: %s (line %d)" % (path, exc.msg, exc.lineno)
        )
    except RecursionError:
        raise ConfigError("invalid JSON in %s: nesting is too deep" % path)
    except ValueError as exc:
        raise ConfigError("invalid JSON in %s: %s" % (path, exc))
    if parsed is None:
        parsed = {}
    if not isinstance(parsed, dict):
        raise ConfigError("config file %s must contain a JSON object" % path)
    return parsed


def _pick(data, *keys):
    for key in keys:
        if key in data and data[key] is not None:
            return data[key]
    return None


def load(environ=None, path=None):
    """Load :class:`Settings`.

    ``environ`` defaults to ``os.environ``. The JSON file at ``path`` is read, or,
    when ``path`` is not given, the file named by ``SUPERLEADER_CONFIG``. The
    ``SUPERLEADER_BOARD_URL``, ``SUPERLEADER_AGENT``, ``SUPERLEADER_TOKEN_ENV`` and
    ``SUPERLEADER_EVENTS`` environment variables then override whatever the file said.
    A missing ``board_url`` or ``agent`` raises :class:`ConfigError` naming the
    setting and both ways to provide it.
    """
    if environ is None:
        environ = os.environ

    file_path = path
    if file_path is None:
        config_value = _env_get(environ, "SUPERLEADER_CONFIG")
        file_path = None if config_value is _MISSING else config_value
    if file_path is not None:
        _check_file_path(file_path)

    data: Dict[str, Any] = {}
    if file_path:
        data = _read_file(file_path)

    # File values (support a couple of common key spellings).
    board_url = _pick(data, "board_url", "boardUrl", "base_url", "url")
    agent = _pick(data, "agent")
    token_env = _pick(data, "token_env", "tokenEnv")
    events_path = _pick(data, "events_path", "eventsPath", "events")
    backend = _pick(data, "backend", "board_backend", "boardBackend", "backend_name", "board")
    db_path = _pick(data, "db_path", "dbPath", "sqlite_path", "sqlitePath", "database", "db", "path", "board_path", "boardPath")
    repo = _pick(data, "repo", "repository", "github_repo", "githubRepo", "github", "slug")
    owner = _pick(data, "owner", "github_owner", "githubOwner")
    landing_queue_path = _pick(data, "landing_queue_path", "landing_queue")
    main_branch = _pick(data, "main_branch")
    test_timeout = _pick(data, "test_timeout")

    # Environment overrides. A present-but-empty/None value still overrides,
    # as before; a missing or unreadable environ entry does not.
    value = _env_get(environ, "SUPERLEADER_BOARD_URL")
    if value is not _MISSING:
        board_url = value
    value = _env_get(environ, "SUPERLEADER_AGENT")
    if value is not _MISSING:
        agent = value
    value = _env_get(environ, "SUPERLEADER_TOKEN_ENV")
    if value is not _MISSING:
        token_env = value
    value = _env_get(environ, "SUPERLEADER_EVENTS")
    if value is not _MISSING:
        events_path = value
    value = _env_get(environ, "SUPERLEADER_BACKEND")
    if value is not _MISSING:
        backend = value
    for env_key in ("SUPERLEADER_DB_PATH", "SUPERLEADER_SQLITE_PATH", "SUPERLEADER_DB"):
        value = _env_get(environ, env_key)
        if value is not _MISSING:
            db_path = value
            break
    for env_key in ("SUPERLEADER_REPO", "SUPERLEADER_GITHUB_REPO"):
        value = _env_get(environ, env_key)
        if value is not _MISSING:
            repo = value
            break
    for env_key in ("SUPERLEADER_OWNER", "SUPERLEADER_GITHUB_OWNER"):
        value = _env_get(environ, env_key)
        if value is not _MISSING:
            owner = value
            break

    value = _env_get(environ, "SUPERLEADER_LANDING_QUEUE")
    if value is not _MISSING:
        landing_queue_path = value
    value = _env_get(environ, "SUPERLEADER_MAIN_BRANCH")
    if value is not _MISSING:
        main_branch = value
    test_timeout_env_override = False
    value = _env_get(environ, "SUPERLEADER_TEST_TIMEOUT")
    if value is not _MISSING:
        test_timeout = value
        test_timeout_env_override = True

    # Validate the final values (after overrides, so a good env value can
    # rescue a sloppy file value). Surrounding whitespace on scalar names
    # is not meaningful and is removed; path values are kept verbatim.
    board_url = _text_value(board_url, "board_url")
    agent = _text_value(agent, "agent")
    token_env = _text_value(token_env, "token_env")
    events_path = _path_value(events_path, "events_path")
    db_path = _path_value(db_path, "db_path")
    repo = _text_value(repo, "repo")
    owner = _text_value(owner, "owner")
    backend = _text_value(backend, "backend")
    landing_queue_path = _path_value(landing_queue_path, "landing_queue_path")
    main_branch = _text_value(main_branch, "main_branch")
    test_timeout = _parse_test_timeout(
        test_timeout, env_override=test_timeout_env_override
    )
    if board_url is not None:
        board_url = board_url.strip()
    if agent is not None:
        agent = agent.strip()
    if token_env is not None:
        token_env = token_env.strip()
    if repo is not None:
        repo = repo.strip()
    if owner is not None:
        owner = owner.strip()
    if main_branch is not None:
        main_branch = main_branch.strip()
    if main_branch is None:
        main_branch = "main"
    if test_timeout is None:
        test_timeout = 300.0

    if backend is None:
        backend = "hosted"
    backend = backend.strip().lower()

    if backend in _SQLITE_ALIASES or backend in _GITHUB_ALIASES:
        # Backend-specific settings do not need a hosted board_url/agent.
        if not token_env:
            token_env = "SUPERLEADER_TOKEN"
    else:
        if not board_url:
            raise ConfigError(
                "missing required setting 'board_url': set SUPERLEADER_BOARD_URL "
                "or add \"board_url\" to the config file"
            )
        if not agent:
            raise ConfigError(
                "missing required setting 'agent': set SUPERLEADER_AGENT "
                "or add \"agent\" to the config file"
            )
        if not token_env:
            token_env = "SUPERLEADER_TOKEN"

    return Settings(
        board_url=board_url if board_url else "",
        agent=agent,
        token_env=token_env if token_env else "SUPERLEADER_TOKEN",
        events_path=events_path,
        backend=backend,
        db_path=db_path,
        sqlite_path=db_path,
        database=db_path,
        path=db_path,
        board_path=db_path,
        repo=repo,
        repository=repo,
        github_repo=repo,
        owner=owner,
        landing_queue_path=landing_queue_path,
        main_branch=main_branch,
        test_timeout=test_timeout,
    )


def token(settings, environ=None):
    """Return the board token named by ``settings.token_env``.

    Missing or empty values raise :class:`ConfigError` naming the variable, never its
    value.
    """
    if environ is None:
        environ = os.environ
    try:
        name = getattr(settings, "token_env", None)
    except Exception:  # noqa: BLE001 - fall back to the default name below
        name = None
    if name is None or (isinstance(name, str) and not name.strip()):
        # Matches load(): an unset token_env names the default variable.
        name = "SUPERLEADER_TOKEN"
    elif not isinstance(name, str):
        raise ConfigError(
            "setting 'token_env' must be a string naming an environment "
            "variable, got %s" % type(name).__name__
        )
    else:
        name = name.strip()
    value = _env_get(environ, name)
    if value is _MISSING or not value:
        raise ConfigError("missing or empty environment variable %s" % name)
    return value


def _try_import(name):
    """Import ``name`` if available, else return None (never raise)."""
    try:
        import importlib

        return importlib.import_module(name)
    except Exception:  # noqa: BLE001 - optional backend module
        return None


def _backend_name(settings):
    raw = getattr(settings, "backend", None)
    if raw is None:
        # Some settings may store the backend under a different attribute.
        for attr in ("board_backend", "boardBackend", "backend_name"):
            val = getattr(settings, attr, None)
            if val is not None:
                raw = val
                break
    if raw is None:
        raw = "hosted"
    return str(raw).strip().lower()


def _sqlite_path(settings):
    for attr in ("db_path", "sqlite_path", "database", "db", "path", "board_path", "board_url"):
        val = getattr(settings, attr, None)
        if not val:
            continue
        # A URL is never a database file, whatever case its scheme is written
        # in.
        if attr == "board_url" and str(val).lower().startswith("http"):
            continue
        return val
    return ".superleader/board.db"


def _hosted_board(settings, environ, transport):
    try:
        board_token = token(settings, environ=environ)
    except Exception:  # noqa: BLE001 - fall back to the env lookup below
        board_token = None
    if board_token is None:
        name = getattr(settings, "token_env", None) or "SUPERLEADER_TOKEN"
        try:
            board_token = environ.get(name) if hasattr(environ, "get") else None
        except Exception:  # noqa: BLE001
            board_token = None
    board_url = getattr(settings, "board_url", None)
    if board_url is not None and not isinstance(board_url, str):
        # A settings file can hand us a number or a list; the board client
        # only ever wants text, and str() never raises where .rstrip() would.
        board_url = str(board_url)
    return _board.Board(board_url, getattr(settings, "agent", None), board_token, transport=transport)


def _sqlite_board(settings, environ, transport):
    mod = _try_import("superleader.sqlite_board") or _try_import("sqlite_board")
    if mod is None:
        return _hosted_board(settings, environ, transport)
    cls = getattr(mod, "SqliteBoard", None)
    if cls is None:
        return _hosted_board(settings, environ, transport)
    path = _sqlite_path(settings)
    agent = getattr(settings, "agent", None)
    if agent is None:
        return cls(path)
    return cls(path, agent)


def board_from(settings, environ=None, transport=None):
    """Build a board backend from ``settings``.

    The ``backend`` setting selects hosted (the default, any hosted spelling),
    SQLite (the ``sqlite``/``sqlite3`` spellings) or the retired GitHub backend
    (every GitHub spelling builds the hosted board). Unavailable optional
    backends and unknown backend names both fall back to the hosted board. The
    build logic lives here because this is its only caller; it used to live in
    :mod:`superleader.board_factory`, retired 2026-12-20 (see
    tests/retired_modules.txt).
    """
    if environ is None:
        environ = os.environ
    name = _backend_name(settings)
    if name in _SQLITE_ALIASES:
        return _sqlite_board(settings, environ, transport)
    if name in _GITHUB_ALIASES:
        # GitHub is retired (SL-B, row t_26122004400040480d): every github alias
        # builds the hosted board, the same fallback board_factory always took.
        return _hosted_board(settings, environ, transport)
    if name in _HOSTED_ALIASES:
        return _hosted_board(settings, environ, transport)
    # Unknown backend: try a module named after it, else hosted.
    mod = _try_import("superleader.%s_board" % name) or _try_import("%s_board" % name)
    if mod is not None:
        cls = None
        for value in vars(mod).values():
            if isinstance(value, type):
                cls = value
                break
        if cls is not None:
            try:
                return cls()
            except Exception:  # noqa: BLE001 - fall back to hosted below
                pass
    return _hosted_board(settings, environ, transport)
