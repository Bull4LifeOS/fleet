"""superleader.notice_config - offline problems with outbound notice settings.

A user runs :func:`problems` before the first send to learn about a typo in
the webhook URL or notice file path instead of from a failed wake. The check
is purely offline: it parses the webhook URL and stats at most the notice
file path, writes nothing, and never puts a webhook URL value in a problem
string (a URL path may carry a secret), following the pattern of
:mod:`superleader.config`, which names settings and variables, never values.
"""

import os
from pathlib import Path
from urllib.parse import urlparse


__all__ = ["problems"]


def _text(value):
    """Return ``value`` as stripped text, or ``""`` for ``None``."""
    if value is None:
        return ""
    return str(value).strip()


def _environ_get(environ, name):
    """Return ``environ[name]`` tolerating mappings without ``.get``."""
    try:
        return environ.get(name)
    except AttributeError:
        try:
            return environ[name]
        except (KeyError, TypeError):
            return None


def _resolve(environ, explicit, variable):
    """Return the explicit value if given, else the environment value.

    An explicit argument wins even when it is an empty string; an empty
    (or whitespace-only) resolved value counts as missing either way.
    """
    if explicit is not None:
        return _text(explicit)
    return _text(_environ_get(environ, variable))


def _webhook_problem(text):
    """Return one problem for an unusable webhook URL, or ``None``.

    The URL value itself is never included: problem strings name only the
    ``webhook_url`` setting and the ``SUPERLEADER_WEBHOOK_URL`` variable.
    """
    prefix = "webhook_url (SUPERLEADER_WEBHOOK_URL)"
    if any(char.isspace() for char in text):
        return (
            "%s contains whitespace; set webhook_url to an http:// or "
            "https:// webhook URL without spaces" % prefix
        )
    try:
        parsed = urlparse(text)
    except ValueError:
        return "%s is not a valid URL; set webhook_url to an http:// or https:// webhook URL" % prefix
    scheme = parsed.scheme.lower()
    if not scheme:
        return (
            "%s has no scheme; set webhook_url to an http:// or https:// "
            "webhook URL" % prefix
        )
    if scheme not in ("http", "https"):
        return (
            "%s uses an unsupported scheme; only http:// and https:// "
            "webhook URLs are supported" % prefix
        )
    try:
        host = parsed.hostname
        # Accessing .port raises ValueError for an out-of-range or
        # non-numeric port, which urlparse otherwise accepts silently.
        parsed.port
    except ValueError:
        return (
            "%s has an invalid host or port; set webhook_url to an http:// "
            "or https:// webhook URL with a valid host and port" % prefix
        )
    if not host:
        return (
            "%s has no host; set webhook_url to an http:// or https:// "
            "webhook URL with a host" % prefix
        )
    return None


def _file_problem(text):
    """Return one problem for an unusable notice ``file_path``, or ``None``.

    The file itself may not exist yet (the notice writer creates it and its
    parent folders), but the path must not already be a directory and no
    existing parent may be a file, because then the file can never be
    created under it.
    """
    prefix = "file_path (SUPERLEADER_NOTICE_FILE)"
    path = Path(text).expanduser()
    try:
        if path.is_dir():
            return (
                "%s %r is a directory, not a file; set file_path to the "
                "notice file path" % (prefix, text)
            )
        if path.exists() and not path.is_file():
            return (
                "%s %r exists but is not a regular file; set file_path to "
                "the notice file path" % (prefix, text)
            )
        for ancestor in path.parents:
            if ancestor.exists() and not ancestor.is_dir():
                return (
                    "%s %r sits under a file (%s), which is not a "
                    "directory; set file_path to a path whose parent "
                    "folders can be created" % (prefix, text, ancestor)
                )
    except OSError:
        # An un-stat-able path is left for the writer to report; the
        # offline check only names problems it can prove locally.
        return None
    return None


def problems(environ=None, webhook_url=None, file_path=None):
    """Return plain-string problems with the outbound notice settings.

    Explicit ``webhook_url`` / ``file_path`` arguments win; otherwise the
    ``SUPERLEADER_WEBHOOK_URL`` and ``SUPERLEADER_NOTICE_FILE`` variables in
    ``environ`` (default ``os.environ``) are read. An empty string counts as
    missing.

    Either sink alone is enough to send notices (a webhook URL or a notice
    file), so a single missing setting is not a problem. When both are
    missing, one problem per setting is returned, naming the setting and
    its environment variable. Problem strings never echo a webhook URL
    value. An empty list means every configured sink looks usable.
    """
    if environ is None:
        environ = os.environ

    webhook_text = _resolve(environ, webhook_url, "SUPERLEADER_WEBHOOK_URL")
    file_text = _resolve(environ, file_path, "SUPERLEADER_NOTICE_FILE")

    if not webhook_text and not file_text:
        return [
            "webhook_url (SUPERLEADER_WEBHOOK_URL) is missing or empty; "
            "set webhook_url or SUPERLEADER_WEBHOOK_URL to an http:// or "
            "https:// webhook URL",
            "file_path (SUPERLEADER_NOTICE_FILE) is missing or empty; "
            "set file_path or SUPERLEADER_NOTICE_FILE to the notice file path",
        ]

    found = []
    if webhook_text:
        problem = _webhook_problem(webhook_text)
        if problem:
            found.append(problem)
    if file_text:
        problem = _file_problem(file_text)
        if problem:
            found.append(problem)
    return found
