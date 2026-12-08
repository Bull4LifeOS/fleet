"""superleader.notice_redact - scrub labelled secrets from notice text.

An otherwise allowed ask can still carry a short labelled secret that is
below the key-like thresholds in :mod:`superleader.dm_rules`. This module
replaces such values with ``[redacted]`` before a notice reaches a file
sink, while leaving key names and the rest of the sentence intact. It
only imports the standard library ``re`` module and performs no I/O.
"""

import re

_REDACTED = "[redacted]"

# A whole http(s) URL; the callback decides whether its path (or host)
# carries a hooks segment, so ordinary URLs pass through unchanged.
_URL_RE = re.compile(r"https?://[^\s\"'<>]+", re.IGNORECASE)

# A label is one of the listed secret names, optionally as one component
# of a compound identifier such as ``access_token`` or ``secret_key``.
_LABEL_CORE = (
    r"(?:token|password|passwd|secret|api(?:\s+|[_-])?key|authorization|auth)"
)
_LABEL = (
    r"(?:[A-Za-z][A-Za-z0-9-]*[_-])?"
    + _LABEL_CORE
    + r"s?(?:[_-][A-Za-z][A-Za-z0-9-]*)?"
)
_LABELED_RE = re.compile(
    r"(?P<label>\b" + _LABEL + r")"
    r"(?P<sep>\s*[\"']?\s*(?:=>|:=|==|[:=])\s*[\"']?)"
    # Already-redacted values (with or without a Bearer/Basic scheme)
    # must not match again, so redaction is idempotent.
    r"(?!(?:Bearer|Basic)\s+[\"']?\[redacted\]|[\"']?\[redacted\])"
    r"(?P<scheme>(?:Bearer|Basic)\s+)?"
    r"(?P<quote>[\"']?)"
    # A leading = or > here means the separator backtracked out of
    # := or => around an already-redacted value; do not re-match.
    r"(?![=>])"
    r"(?P<value>[^\s\"',;]+)",
    re.IGNORECASE,
)

_AUTH_SCHEME_RE = re.compile(
    r"(?P<scheme>\b(?:Bearer|Basic))(?P<gap>\s+)"
    r"(?![\"']?\[redacted\])(?P<quote>[\"']?)(?P<value>[^\s\"',;]+)",
    re.IGNORECASE,
)

_SK_RE = re.compile(r"\bsk[-_][A-Za-z0-9][A-Za-z0-9_-]*", re.IGNORECASE)

# 32+ hex characters are a subset of the base64 alphabet, so this single
# run covers both. ``=`` padding counts toward the 32 characters, so a
# padded value with 30 data characters plus ``==`` also qualifies.
_LONG_RUN_RE = re.compile(
    r"(?:[A-Za-z0-9+/]{32,}={0,2}"
    r"|[A-Za-z0-9+/]{30,}={2}"
    r"|[A-Za-z0-9+/]{31,}={1})"
)

_TRAILING_PUNCT = ".,;:!?)}]"


def _split_trailing(value):
    """Split sentence punctuation clinging to a matched value.

    Returns ``(core, suffix)`` so the punctuation can be put back after
    the replacement instead of being swallowed with the secret.
    """
    suffix = ""
    while value and value[-1] in _TRAILING_PUNCT:
        suffix = value[-1] + suffix
        value = value[:-1]
    return value, suffix


def _is_hooks_url(url):
    """Return True when ``url`` has a hooks host label or path segment."""
    rest = url.split("://", 1)[-1]
    end = len(rest)
    for delimiter in "/?#":
        pos = rest.find(delimiter)
        if pos != -1:
            end = min(end, pos)
    authority = rest[:end]
    remainder = rest[end:]
    hostname = authority.rsplit("@", 1)[-1].split(":", 1)[0]
    if "hooks" in hostname.lower().split("."):
        return True
    path = ""
    if remainder.startswith("/"):
        path = remainder.split("?", 1)[0].split("#", 1)[0]
    return any("hooks" in segment.lower() for segment in path.split("/"))


def _replace_url(match):
    """Replace a hooks URL whole, leaving any other URL unchanged."""
    url, suffix = _split_trailing(match.group(0))
    if not url or not _is_hooks_url(url):
        return match.group(0)
    return _REDACTED + suffix


def _replace_labeled(match):
    """Keep the label, separator and scheme; replace only the value."""
    value, suffix = _split_trailing(match.group("value"))
    if not value or value == _REDACTED:
        return match.group(0)
    scheme = match.group("scheme") or ""
    return (
        match.group("label")
        + match.group("sep")
        + scheme
        + match.group("quote")
        + _REDACTED
        + suffix
    )


def _replace_auth_scheme(match):
    """Keep a Bearer/Basic scheme word; replace only its credential."""
    value, suffix = _split_trailing(match.group("value"))
    if not value or value == _REDACTED:
        return match.group(0)
    return (
        match.group("scheme")
        + match.group("gap")
        + match.group("quote")
        + _REDACTED
        + suffix
    )


def redact_text(text=None):
    """Return ``text`` with labelled secrets replaced by ``[redacted]``.

    ``None`` becomes an empty string and any other non-string input is
    coerced with ``str`` first. The value after a labelled secret
    (token, password, secret, api_key, apikey, authorization), any
    Bearer or Basic credential, any ``sk-`` token, any run of 32 or
    more hex or base64 characters, and any whole URL whose path
    contains a hooks segment are replaced. Redacting the result again
    gives the same string.
    """
    if text is None:
        return ""
    if not isinstance(text, str):
        try:
            text = str(text)
        except Exception:
            # Unstringifiable input cannot be scrubbed, so fail closed
            # with no text rather than raise or leak it.
            return ""
    text = _URL_RE.sub(_replace_url, text)
    text = _LABELED_RE.sub(_replace_labeled, text)
    text = _AUTH_SCHEME_RE.sub(_replace_auth_scheme, text)
    text = _SK_RE.sub(_REDACTED, text)
    text = _LONG_RUN_RE.sub(_REDACTED, text)
    return text


def redact_payload(payload=None):
    """Return a new dict with every top-level string value redacted.

    Non-string values are left unchanged and the input dict is not
    mutated, so callers can safely keep using the original payload.
    ``None`` becomes an empty dict.
    """
    if payload is None:
        return {}
    if not isinstance(payload, dict):
        try:
            payload = dict(payload)
        except Exception:
            return {}
    try:
        return {
            key: (redact_text(value) if isinstance(value, str) else value)
            for key, value in payload.items()
        }
    except Exception:
        # An unreadable mapping cannot be scrubbed, so fail closed.
        return {}
