"""superleader.shell_adapter - headless adapter for a plain shell command.

A free seat drives a plain shell command on one row: the row (or a prompt
string) becomes one shell command, which runs through the shared
:mod:`superleader.agent_adapter` with a timeout, and its done / blocked /
failed status is read back exactly like the CLI adapters' status. This
module only knows how to turn a row or a prompt into a command line; all
process handling lives in the shared runner.

No ``RESULT:`` instruction is appended to the command, unlike a prompt an
agent reads: a shell has to parse it, so prose after ``make test`` would be
a syntax error, and a command that exits zero is already done.
"""

import os
import re
import sys

try:
    from . import agent_adapter as _aa
except ImportError:  # pragma: no cover - only when run as a plain script
    try:
        import agent_adapter as _aa
    except ImportError:
        _aa = None

_DEFAULT_SHELL = "sh"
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

    Valid unicode is returned untouched. NUL characters are removed and lone
    surrogates (which fail UTF-8 encoding when a subprocess is started) are
    replaced, so messy text cannot crash the runner on encoding grounds.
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

    ``None`` is returned for ``None`` itself and for values that cannot be
    turned into text (a ``__str__``/``__fspath__`` that raises), so callers
    can treat such a value as missing instead of crashing on a caller's
    broken object. Bytes-like values are decoded (never their ``repr``) and
    path-like values go through ``os.fspath``.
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

    Un-coercible values become ``""`` rather than raising out of a broken
    ``__str__``; bytes-like values are decoded as UTF-8 text.
    """
    text = _raw_text(value)
    if text is None:
        return ""
    return text.strip()


def _coerce_arg(value):
    """Turn one shell fragment into text, without stripping it.

    Returns ``None`` for ``None`` and for un-coercible values, meaning
    "skip this fragment"; an explicitly given empty string stays ``""``.
    """
    if value is None:
        return None
    return _raw_text(value)


def _safe_hasattr(value, name):
    """``hasattr`` that treats a raising property/descriptor as absent."""
    try:
        return hasattr(value, name)
    except Exception:
        return False


def _safe_getattr(target, name, default=None):
    """``getattr`` that treats a raising property/descriptor as missing."""
    try:
        return getattr(target, name, default)
    except Exception:
        return default


def _normalise_extra_args(extra_args):
    """Return ``extra_args`` as a list of command fragments.

    A single string/bytes/path-like/scalar value is one fragment (never
    split into characters); ``None`` means no fragments. Elements are
    coerced with :func:`_coerce_arg`. A failure while iterating a
    caller-supplied iterable (e.g. a generator) is not swallowed: it
    propagates rather than running with a silently partial command.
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
            # Not iterable at all -> one scalar fragment. A ``TypeError``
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


def _prompt_from_mapping(target):
    """Build a command from a mapping describing a row.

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
        # leaking the object's repr as the command.
        return ""
    return _coerce_text(target)


def _prompt(target):
    """Return the shell command string for ``target``.

    ``target`` may be a command string or a mapping (dict-like or attribute
    object) carrying ``id``, ``title`` and ``body`` (or a prompt alias),
    matching what the CLI adapters read from a row so the five adapters
    stay interchangeable to their callers.
    """
    if isinstance(target, str):
        return _clean_text(target)
    if isinstance(target, (bytes, bytearray, memoryview)):
        return _clean_text(_decode_bytes(target))
    if any(_safe_hasattr(target, name) for name in _PROMPT_ATTRS):
        return _prompt_from_mapping(target)
    return _coerce_text(target)


def _shell_command(target, extra_args=()):
    """Return the one command string the shell will run for ``target``.

    Extra args are joined onto the command so they are parsed as part of the
    command line, which is what a lead adding flags to a plain command
    means.
    """
    prompt = _prompt(target)
    fragments = _normalise_extra_args(extra_args)
    if not fragments:
        return prompt
    if not prompt.strip():
        # No command yet: the fragments are the command, so joining would
        # only leave a blank the shell has to skip before the first word.
        return " ".join(fragments)
    return " ".join([prompt] + fragments)


def _shell_executable(executable):
    """Return the shell to name as argv[0], defaulting to ``sh``.

    A missing, blank or un-coercible executable means the platform default
    rather than ``None``/``""`` in argv; a Windows-style path string is
    kept verbatim.

    shortcut: ``sh`` is the POSIX shell, which is what the runner's own
    ``shell=True`` spawn uses; a lead whose shell lives elsewhere passes
    ``executable``, and a non-POSIX platform upgrades this to look the
    shell up itself.
    """
    return _coerce_text(executable) or _DEFAULT_SHELL


def _runner():
    """Return the shared runner module, importing it lazily if needed.

    The module is captured at import time when it is available there; when
    it was not -- its own row may still be open in this fleet -- a module
    registered in ``sys.modules`` later, or one that has become importable,
    is still picked up, so a runner that lands after this adapter is not
    missed forever. Returns ``None`` when no runner is available.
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


def build_command(target, executable=None, extra_args=()):
    """Build the argv list for one plain shell command.

    The shape is ``[shell, "-c", command]``, the same list-of-strings shape
    the CLI adapters return, so a lead reads the line that will run. The
    shared runner executes the command through the platform shell, so
    ``executable`` names the shell in this reported line (a lead whose shell
    lives elsewhere says so); the command itself is built by
    :func:`_shell_command` and is what :func:`run` hands to the runner.
    """
    return [_shell_executable(executable), "-c", _shell_command(target, extra_args)]


def run(target, executable=None, timeout=None, cwd=None, env=None, extra_args=()):
    """Run a plain shell command on ``target`` and return an ``AgentResult``.

    The command is built by :func:`_shell_command` and executed through the
    shared runner's ``run_shell``, which enforces ``timeout``, captures the
    two streams and derives the done / blocked / failed status. ``timeout``
    is ``None`` to keep the runner's own default; ``cwd`` and ``env`` are
    forwarded unchanged. ``executable`` only names the shell in the argv
    :func:`build_command` reports, because the runner spawns the command
    with the platform shell. Raises one clear ``RuntimeError`` when the
    shared runner is not installed.
    """
    runner = _runner()
    run_shell = (
        _safe_getattr(runner, "run_shell", None) if runner is not None else None
    )
    if not callable(run_shell):
        raise RuntimeError(
            "superleader.agent_adapter.run_shell is required to run shell_adapter"
        )
    command = _shell_command(target, extra_args)
    return run_shell(command, timeout=timeout, cwd=cwd, env=env)