"""superleader.codex_adapter - headless adapter for the Codex CLI."""

import os
from collections.abc import Mapping

try:
    from . import agent_adapter
except ImportError:  # pragma: no cover
    try:
        import agent_adapter
    except ImportError:
        agent_adapter = None


def _try_str(value):
    """Return ``str(value)``, or ``None`` when that conversion fails.

    Row-like objects come from user repositories, so a broken ``__str__``
    must not crash command building; bytes are decoded leniently instead
    of leaking their ``b'...'`` repr into a prompt or an argv element.
    """
    if isinstance(value, (bytes, bytearray)):
        return bytes(value).decode("utf-8", "replace")
    try:
        return str(value)
    except Exception:
        return None


def _safe_str(value):
    """Return ``str(value)`` where ``None`` and unstringifiable values are ``""``."""
    if value is None:
        return ""
    text = _try_str(value)
    return "" if text is None else text


def _coerce_text(value):
    """Return a stripped field value, or ``""`` for missing/callable/bad values.

    The callable guard matters: ``bytes.title`` is a method, so without it a
    bytes target produced a bound-method repr as its prompt.
    """
    if value is None or callable(value):
        return ""
    return _safe_str(value).strip()


def _safe_getattr(target, name):
    """Return ``getattr(target, name, None)`` even if a property raises."""
    try:
        return getattr(target, name, None)
    except Exception:
        return None


def _safe_get(target, key):
    """Return ``target.get(key)`` even if a mapping-like ``get`` raises."""
    try:
        return target.get(key)
    except Exception:
        return None


def _prompt_field(prompt):
    """Return the explicit ``prompt`` field, or ``None`` when it is absent.

    A present-but-empty prompt stays ``""`` (the historical behaviour);
    a callable or unstringifiable prompt degrades to ``""`` rather than
    crashing or leaking a repr into the command.
    """
    if prompt is None or callable(prompt):
        return None if prompt is None else ""
    return _safe_str(prompt)


def _prompt_from_target(target):
    """Build the prompt string for ``target``.

    A string is used verbatim and bytes are decoded.  Mappings and
    attribute objects contribute ``title``/``body``, then ``id``, then an
    explicit ``prompt``; anything else falls back to its string form.
    Missing or empty input yields ``""`` instead of the old ``"None"`` /
    ``"{}"`` repr prompts, and bad attribute or ``__str__`` implementations
    degrade to ``""`` instead of raising.
    """
    if isinstance(target, str):
        return target
    if isinstance(target, (bytes, bytearray)):
        return bytes(target).decode("utf-8", "replace")
    if target is None:
        return ""
    if isinstance(target, Mapping) or callable(_safe_getattr(target, "get")):
        title = _coerce_text(_safe_get(target, "title"))
        body = _coerce_text(_safe_get(target, "body"))
        if title and body:
            return "%s\n\n%s" % (title, body)
        if title:
            return title
        if body:
            return body
        row_id = _coerce_text(_safe_get(target, "id"))
        if row_id:
            return row_id
        prompt = _prompt_field(_safe_get(target, "prompt"))
        return "" if prompt is None else prompt
    title = _coerce_text(_safe_getattr(target, "title"))
    body = _coerce_text(_safe_getattr(target, "body"))
    if title and body:
        return "%s\n\n%s" % (title, body)
    if title:
        return title
    if body:
        return body
    row_id = _coerce_text(_safe_getattr(target, "id"))
    if row_id:
        return row_id
    prompt = _prompt_field(_safe_getattr(target, "prompt"))
    if prompt is not None:
        return prompt
    return _safe_str(target)


def _coerce_executable(executable):
    """Return a usable argv[0] string, defaulting to ``"codex"``.

    ``None``, empty, callable, path-like and bytes executables are the
    messy inputs a user's config may hold; argv[0] must be a plain string
    (a Windows path such as ``C:\\tools\\codex.exe`` is kept verbatim).
    """
    if executable is None or callable(executable):
        return "codex"
    if isinstance(executable, os.PathLike):
        try:
            text = _try_str(os.fspath(executable))
        except Exception:
            return "codex"
    else:
        text = _try_str(executable)
    if text is None:
        return "codex"
    return text.strip() or "codex"


def _coerce_arg(item):
    """Return one argv element as a string, or ``None`` to skip the item.

    ``None`` and callable items are skipped and unstringifiable items are
    skipped, because any of them in argv would crash the subprocess call.
    """
    if item is None or callable(item):
        return None
    if isinstance(item, str):
        return item
    if isinstance(item, (bytes, bytearray)):
        return bytes(item).decode("utf-8", "replace")
    if isinstance(item, os.PathLike):
        try:
            return _try_str(os.fspath(item))
        except Exception:
            return None
    return _try_str(item)


def _coerce_extra_args(extra_args):
    """Normalise ``extra_args`` into a list of argv strings.

    A bare string/bytes/path is a single argument -- the old code did
    ``list(extra_args)`` and split ``"--verbose"`` into single characters.
    A non-iterable is a single argument too; ``None`` and bad items are
    dropped (see :func:`_coerce_arg`), and an iterator that raises part
    way through keeps the arguments collected so far.
    """
    if extra_args is None:
        return []
    if isinstance(extra_args, (str, bytes, bytearray, os.PathLike)):
        text = _coerce_arg(extra_args)
        return [] if text is None else [text]
    try:
        iterator = iter(extra_args)
    except Exception:
        text = _coerce_arg(extra_args)
        return [] if text is None else [text]
    args = []
    try:
        for item in iterator:
            text = _coerce_arg(item)
            if text is not None:
                args.append(text)
    except Exception:
        return args
    return args


def build_command(target, executable="codex", extra_args=()):
    """Build the argv list for one Codex invocation.

    The shape is ``[executable, "exec", prompt]`` with ``extra_args``
    appended.  Messy executable/extra-args values are normalised to
    strings (see :func:`_coerce_executable` and :func:`_coerce_extra_args`)
    so the result is always safe to hand to a subprocess runner.
    """
    argv = [_coerce_executable(executable), "exec", _prompt_from_target(target)]
    argv.extend(_coerce_extra_args(extra_args))
    return argv


def run(target, executable="codex", timeout=None, cwd=None, env=None, extra_args=()):
    """Run Codex headless on ``target`` through the shared agent adapter.

    Raises ``RuntimeError`` with an actionable message when the shared
    runner is not installed, instead of the old confusing
    ``ModuleNotFoundError: No module named 'agent_adapter'``.  Failures
    raised by the runner itself (subprocess, I/O) propagate unchanged,
    matching the other adapters: the runner already turns ordinary
    process failures into a failed result.
    """
    adapter = agent_adapter
    if adapter is None:
        try:
            from . import agent_adapter as adapter
        except Exception:
            try:
                import agent_adapter as adapter
            except Exception as exc:
                raise RuntimeError(
                    "superleader.agent_adapter is required to run codex_adapter"
                ) from exc
    argv = build_command(target, executable=executable, extra_args=extra_args)
    return adapter.run_command(argv, timeout=timeout, cwd=cwd, env=env)
