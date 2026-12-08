"""superleader.claude_adapter - headless adapter for the Claude Code CLI.

A free seat drives Claude Code on one row by building a command line from the
row, running it through :mod:`superleader.agent_adapter` with a timeout and
reading the resulting done / blocked / failed status. This module only knows how
to turn a row (or a prompt string) into ``claude -p <prompt>``; all process
handling lives in the shared runner.
"""

import os
import sys

try:
    from . import agent_adapter as _aa
except ImportError:
    try:
        import agent_adapter as _aa
    except ImportError:
        _aa = None

_MISSING = object()


def _safe_str(value):
    """Return ``str(value)``, or ``""`` when that conversion itself fails.

    Messy rows can carry values whose ``__str__`` raises; a prompt builder
    must not crash on them just while stringifying a fallback.
    """
    try:
        return str(value)
    except Exception:
        return ""


def _clean_text(text):
    """Make ``text`` safe to hand to a subprocess as one argv element.

    Embedded NUL characters make the OS process APIs raise, and lone
    surrogates cannot be encoded for a child process on every platform, so
    both are removed / replaced. Ordinary unicode is preserved verbatim.
    """
    if "\x00" in text:
        text = text.replace("\x00", "")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        text = text.encode("utf-8", "replace").decode("utf-8", "replace")
    return text


def _argv_token(value):
    """Coerce one argv element to text, without stripping whitespace.

    ``None`` becomes ``""`` (callers decide whether that means skip or a
    default); bytes are decoded as UTF-8 with replacement, path-like
    values go through :func:`os.fspath` so Windows-style paths survive as
    a single string, and anything else is stringified safely.
    """
    if value is None:
        return ""
    if isinstance(value, (bytes, bytearray)):
        return _clean_text(bytes(value).decode("utf-8", "replace"))
    if isinstance(value, os.PathLike):
        try:
            raw = os.fspath(value)
        except Exception:
            raw = _safe_str(value)
        if isinstance(raw, (bytes, bytearray)):
            return _clean_text(bytes(raw).decode("utf-8", "replace"))
        return _clean_text(raw if isinstance(raw, str) else _safe_str(raw))
    if isinstance(value, str):
        return _clean_text(value)
    return _clean_text(_safe_str(value))


def _coerce_text(value):
    """Turn a possibly-None value into a stripped string."""
    if value is None:
        return ""
    return _argv_token(value).strip()


def _safe_getattr(target, name, default=None):
    """Get attribute ``name`` from ``target``, returning ``default`` if reading it fails.

    A property that raises (other than ``AttributeError``) propagates out
    of a plain ``getattr``/``hasattr`` pair; messy row objects must not be
    able to crash prompt building that way.
    """
    try:
        return getattr(target, name)
    except Exception:
        return default


def _mapping_getter(target):
    """Return a ``getter(key, default)`` for a dict-like or attribute ``target``.

    The ``.get`` method is tried first (with a one-argument fallback),
    then an attribute, then item access, so non-callable ``get``
    attributes, one-argument ``get`` methods and getters that raise all
    degrade to the next shape instead of crashing.
    """

    def getter(key, default=None):
        get = _safe_getattr(target, "get", None)
        if callable(get):
            try:
                return get(key, default)
            except TypeError:
                try:
                    return get(key)
                except Exception:
                    pass
            except Exception:
                pass
        value = _safe_getattr(target, key, _MISSING)
        if value is not _MISSING:
            return value
        try:
            return target[key]
        except Exception:
            return default

    return getter


def _prompt_from_mapping(target):
    """Build a prompt from a mapping describing a row.

    An explicit ``prompt`` (or a few common aliases) wins. Otherwise the title
    and body are combined, since both carry the work to do; an id alone is kept
    as a fallback so a minimal row still yields something runnable.
    """
    getter = _mapping_getter(target)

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
    return _coerce_text(target)


def _prompt(target):
    """Return the prompt string for ``target``.

    ``target`` may be a prompt string or a mapping (dict-like or attribute
    object) carrying ``id``, ``title`` and ``body``.
    """
    if isinstance(target, str):
        return _clean_text(target)
    if isinstance(target, (bytes, bytearray)):
        return _clean_text(bytes(target).decode("utf-8", "replace"))
    if (
        _safe_getattr(target, "get", _MISSING) is not _MISSING
        or _safe_getattr(target, "title", _MISSING) is not _MISSING
        or _safe_getattr(target, "body", _MISSING) is not _MISSING
        or _safe_getattr(target, "id", _MISSING) is not _MISSING
    ):
        return _prompt_from_mapping(target)
    return _coerce_text(target)


def _executable_token(executable):
    """Coerce ``executable`` to one argv[0] string, defaulting to ``claude``.

    ``None``, empty and whitespace-only values (the shapes a missing
    config entry takes) fall back to the default rather than putting
    ``None`` or ``""`` into argv. Bytes and path-like values become
    strings -- a Windows path with spaces stays one argv element -- and a
    one-element list/tuple wrapping the executable is unwrapped.
    """
    value = executable
    while isinstance(value, (list, tuple)):
        if not value:
            value = None
            break
        value = value[0]
    token = _argv_token(value).strip()
    if not token:
        return "claude"
    return token


def _extra_args_tokens(extra_args, _depth=0):
    """Coerce ``extra_args`` to a list of argv strings.

    A single string or bytes value is one argument, not an iterable of
    characters / byte values. Other non-iterable scalars (numbers,
    paths) become one argument; iterables contribute one token per
    element (``None`` elements are skipped, nested lists/tuples are
    flattened a few levels), and an iterable that raises mid-way keeps
    the tokens collected so far instead of crashing the caller.
    """
    if extra_args is None:
        return []
    if isinstance(extra_args, (str, bytes, bytearray, os.PathLike)):
        return [_argv_token(extra_args)]
    try:
        iterator = iter(extra_args)
    except Exception:
        token = _argv_token(extra_args)
        return [token] if token else []
    tokens = []
    try:
        for item in iterator:
            if item is None:
                continue
            if isinstance(item, (list, tuple)) and _depth < 3:
                tokens.extend(_extra_args_tokens(item, _depth + 1))
            else:
                tokens.append(_argv_token(item))
    except Exception:
        pass
    return tokens


def _runner():
    """Return the shared runner module, importing it lazily if needed.

    The module is captured at import time when available (the historical
    behaviour); when it was not importable then, a later registration in
    ``sys.modules`` or a now-importable module is still picked up, so a
    runner that lands after this adapter was imported is not missed
    forever. Returns ``None`` when no runner is available.
    """
    global _aa
    if _aa is not None:
        return _aa
    module = sys.modules.get("superleader.agent_adapter")
    if module is None:
        module = sys.modules.get("agent_adapter")
    if module is None:
        try:
            from . import agent_adapter as module
        except Exception:
            try:
                import agent_adapter as module
            except Exception:
                return None
    _aa = module
    return _aa


def build_command(target, executable="claude", extra_args=()):
    """Build the argv list for one Claude Code invocation.

    The default shape is ``[executable, "-p", prompt]`` with ``extra_args``
    appended verbatim. ``target`` may be a prompt string or a row mapping.
    """
    prompt = _prompt(target)
    command = [_executable_token(executable), "-p", prompt]
    command.extend(_extra_args_tokens(extra_args))
    return command


def run(target, executable="claude", timeout=300, cwd=None, env=None, extra_args=()):
    """Run Claude Code headless on ``target`` and return an ``AgentResult``.

    The command is built with :func:`build_command` and executed through the
    shared runner, which enforces ``timeout``, captures output and derives the
    done / blocked / failed status.
    """
    runner = _runner()
    run_command = _safe_getattr(runner, "run_command", None) if runner is not None else None
    if not callable(run_command):
        raise RuntimeError("superleader.agent_adapter is required to run claude_adapter")
    command = build_command(target, executable=executable, extra_args=extra_args)
    return run_command(command, timeout=timeout, cwd=cwd, env=env)
