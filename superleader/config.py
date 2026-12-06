"""superleader.config - load kit settings from one file or a few environment variables.

A new user points the kit at their board by writing a small JSON file (or by setting
``SUPERLEADER_BOARD_URL`` and friends). The board token is never stored here: settings
only name the environment variable that holds it, so a settings file, a log or an error
message can never leak the token.
"""
import json
import os
from dataclasses import dataclass
from typing import Any, Dict, Optional

from superleader import board as _board


class ConfigError(Exception):
    """Raised when kit settings cannot be loaded or a required value is missing."""


@dataclass
class Settings:
    """Kit settings.

    ``token_env`` names the environment variable that holds the board token; the token
    itself is never stored on this object, so its ``repr`` cannot leak it.
    """

    board_url: str
    agent: str
    token_env: str = "SUPERLEADER_TOKEN"
    events_path: Optional[str] = None


def _read_file(path):
    try:
        with open(path, "r", encoding="utf-8", newline=None) as handle:
            raw = handle.read()
    except FileNotFoundError:
        raise ConfigError("config file not found: %s" % path)
    except OSError as exc:
        raise ConfigError("cannot read config file %s: %s" % (path, exc))
    try:
        parsed = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise ConfigError(
            "invalid JSON in %s: %s (line %d)" % (path, exc.msg, exc.lineno)
        )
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
        file_path = environ.get("SUPERLEADER_CONFIG")

    data: Dict[str, Any] = {}
    if file_path:
        data = _read_file(file_path)

    # File values (support a couple of common key spellings).
    board_url = _pick(data, "board_url", "boardUrl", "base_url", "url")
    agent = _pick(data, "agent")
    token_env = _pick(data, "token_env", "tokenEnv")
    events_path = _pick(data, "events_path", "eventsPath", "events")

    # Environment overrides.
    if "SUPERLEADER_BOARD_URL" in environ:
        board_url = environ.get("SUPERLEADER_BOARD_URL")
    if "SUPERLEADER_AGENT" in environ:
        agent = environ.get("SUPERLEADER_AGENT")
    if "SUPERLEADER_TOKEN_ENV" in environ:
        token_env = environ.get("SUPERLEADER_TOKEN_ENV")
    if "SUPERLEADER_EVENTS" in environ:
        events_path = environ.get("SUPERLEADER_EVENTS")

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
        board_url=board_url,
        agent=agent,
        token_env=token_env,
        events_path=events_path,
    )


def token(settings, environ=None):
    """Return the board token named by ``settings.token_env``.

    Missing or empty values raise :class:`ConfigError` naming the variable, never its
    value.
    """
    if environ is None:
        environ = os.environ
    name = settings.token_env
    try:
        value = environ.get(name)
    except AttributeError:
        try:
            value = environ[name]
        except (KeyError, TypeError):
            value = None
    if not value:
        raise ConfigError("missing or empty environment variable %s" % name)
    return value


def board_from(settings, environ=None, transport=None):
    """Build a :class:`superleader.board.Board` from settings."""
    if environ is None:
        environ = os.environ
    return _board.Board(
        settings.board_url, settings.agent, token(settings, environ=environ), transport=transport
    )
