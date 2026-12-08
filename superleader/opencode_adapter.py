"""superleader.opencode_adapter - headless adapter for the OpenCode CLI.

A free seat drives OpenCode on one row by building a command line from the
row, running it through :mod:`superleader.agent_adapter` with a timeout and
reading the resulting done / blocked / failed status. This module only knows how
to turn a row (or a prompt string) into ``opencode run <prompt>``; all process
handling lives in the shared runner.
"""

import os
import re

try:
    from . import agent_adapter as _aa
except ImportError:  # pragma: no cover - exercised only when run as a script
    try:
        import agent_adapter as _aa
    except ImportError:
        _aa = None

_DEFAULT_EXECUTABLE = "opencode"
_SURROGATE_RE = re.compile(r"[\ud800-\udfff]")
# Attribute names that mark an object as a row/prompt carrier (see _prompt).
_PROMPT_ATTRS = (
    "get",
    "title",
    "body",
    "id",
    "prompt",
    "message",
    "text",
    "instruction",
    "instructions",
)
# The prompt-carrying fields among those (all but ``get``).
_FIELD_ATTRS = _PROMPT_ATTRS[1:]


def _clean_text(text):
    """Make ``text`` safe to carry in an argv string.

    Valid unicode is returned untouched. NUL characters are removed and
    lone surrogates (which fail UTF-8 encoding when a subprocess is
    started) are replaced, so messy text cannot crash the runner on
    encoding grounds.
    """
    if "\x00" in text:
        text = text.replace("\x00", "")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        text = _SURROGATE_RE.sub("\ufffd", text)
    return text


def _decode_bytes(value):
    """Decode bytes-like ``value`` as UTF-8, replacing bad sequences."""
    try:
        return bytes(value).decode("utf-8", "replace")
    except Exception:
        return ""


def _raw_text(value):
    """Return the best-effort text for ``value``, or ``None``.

    ``None`` is returned for ``None`` itself and for values that cannot
    be turned into text (a ``__str__``/``__fspath__`` that raises), so
    callers can treat such a value as missing instead of crashing on
    a caller's broken object. Bytes-like values are decoded (never
    their ``repr``) and path-like values go through ``os.fspath``.
    """
    if value is None:
        return None
    if isinstance(value, (bytes, bytearray, memoryview)):
        return _clean_text(_decode_bytes(value))
    if isinstance(value, os.PathLike):
        try:
            path = os.fspath(value)
        except Exception:
            return None
        if isinstance(path, bytes):
            return _clean_text(_decode_bytes(path))
        if isinstance(path, str):
            return _clean_text(path)
        return None
    if isinstance(value, str):
        return _clean_text(value)
    try:
        return _clean_text(str(value))
    except Exception:
        return None


def _coerce_text(value):
    """Turn a possibly-None value into a stripped string.

    Un-coercible values become ``""`` rather than raising out of a
    broken ``__str__``; bytes-like values are decoded as UTF-8 text.
    """
    text = _raw_text(value)
    if text is None:
        return ""
    return text.strip()


def _coerce_arg(value):
    """Turn one argv element into text, without stripping it.

    Returns ``None`` for ``None`` and for un-coercible values, meaning
    "skip this element"; an explicitly given empty string stays ``""``.
    """
    if value is None:
        return None
    return _raw_text(value)


def _executable_value(executable):
    """Return a usable executable string, defaulting when given none.

    A missing, blank or un-coercible executable means the adapter's
    default, rather than putting ``None``/``""``/a non-string into
    argv[0]; a Windows-style path string is kept verbatim.
    """
    return _coerce_text(executable) or _DEFAULT_EXECUTABLE


def _normalise_extra_args(extra_args):
    """Return ``extra_args`` as a list of argv strings.

    A single string/bytes/path-like/scalar value is one argument (never
    split into characters); ``None`` means no arguments. Elements are
    coerced with :func:`_coerce_arg`. A failure while iterating a
    caller-supplied iterable (e.g. a generator) is not swallowed: it
    propagates rather than running with a silently partial argv.
    """
    if extra_args is None:
        return []
    if isinstance(extra_args, (str, bytes, bytearray, memoryview)) or isinstance(
        extra_args, os.PathLike
    ):
        items = [extra_args]
    else:
        try:
            iterator = iter(extra_args)
        except TypeError:
            # Not iterable at all -> one scalar argument. A ``TypeError``
            # from an object that does define ``__iter__`` is that
            # iterable's own failure and must surface, not be wrapped.
            if _safe_hasattr(extra_args, "__iter__"):
                raise
            items = [extra_args]
        else:
            items = list(iterator)
    result = []
    for item in items:
        text = _coerce_arg(item)
        if text is not None:
            result.append(text)
    return result


def _safe_hasattr(value, name):
    """``hasattr`` that treats a raising property/descriptor as absent."""
    try:
        return hasattr(value, name)
    except Exception:
        return False


def _prompt_from_mapping(target):
    """Build a prompt from a mapping describing a row.

    An explicit ``prompt`` (or a few common aliases) wins. Otherwise the title
    and body are combined, since both carry the work to do; an id alone is kept
    as a fallback so a minimal row still yields something runnable. A field
    that cannot be read (a raising ``.get``, property or ``__str__``) counts
    as missing, and a row carrying none of these fields (or only blank
    ones) yields ``""`` rather than its repr.
    """
    try:
        get_method = getattr(target, "get", None)
    except Exception:
        get_method = None

    def getter(key, default=None):
        if callable(get_method):
            try:
                return get_method(key, default)
            except TypeError:
                # A minimal dict-like may accept only the key.
                try:
                    return get_method(key)
                except Exception:
                    return default
            except Exception:
                return default
        try:
            return getattr(target, key, default)
        except Exception:
            return default

    for key in ("prompt", "message", "text", "instruction", "instructions"):
        value = getter(key, None)
        text = _coerce_text(value)
        if text:
            return text

    title = _coerce_text(getter("title", None))
    body = _coerce_text(getter("body", None))
    if title and body:
        return "%s\n\n%s" % (title, body)
    if title:
        return title
    if body:
        return body

    row_id = _coerce_text(getter("id", None))
    if row_id:
        return row_id
    if isinstance(target, dict):
        return ""
    if any(_safe_hasattr(target, name) for name in _FIELD_ATTRS):
        # A row whose recognised fields are all blank: "" rather than
        # leaking the object's repr as the prompt.
        return ""
    return _coerce_text(target)


def _prompt(target):
    """Return the prompt string for ``target``.

    ``target`` may be a prompt string or a mapping (dict-like or attribute
    object) carrying ``id``, ``title`` and ``body`` (or a prompt alias).
    """
    if isinstance(target, str):
        return _clean_text(target)
    if isinstance(target, (bytes, bytearray, memoryview)):
        return _clean_text(_decode_bytes(target))
    if any(_safe_hasattr(target, name) for name in _PROMPT_ATTRS):
        return _prompt_from_mapping(target)
    return _coerce_text(target)


def build_command(target, executable="opencode", extra_args=()):
    """Build the argv list for one OpenCode invocation.

    The default shape is ``[executable, "run", prompt]`` with ``extra_args``
    appended. ``target`` may be a prompt string or a row mapping. Messy
    values are coerced so every element of the result is a string: a
    missing/blank ``executable`` uses the default, and a single-value
    ``extra_args`` is one argument rather than an iterable of characters.
    """
    prompt = _prompt(target)
    command = [_executable_value(executable), "run", prompt]
    command.extend(_normalise_extra_args(extra_args))
    return command


def run(target, executable="opencode", timeout=300, cwd=None, env=None, extra_args=()):
    """Run OpenCode headless on ``target`` and return an ``AgentResult``.

    The command is built with :func:`build_command` and executed through the
    shared runner, which enforces ``timeout``, captures output and derives the
    done / blocked / failed status. ``timeout``, ``cwd`` and ``env`` are
    passed to the runner unchanged, and a failure raised by the runner
    itself propagates unchanged.
    """
    if _aa is None:
        raise RuntimeError(
            "superleader.agent_adapter is required to run opencode_adapter"
        )
    command = build_command(target, executable=executable, extra_args=extra_args)
    return _aa.run_command(command, timeout=timeout, cwd=cwd, env=env)