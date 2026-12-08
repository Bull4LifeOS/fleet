"""superleader.aider_adapter - headless adapter for the Aider CLI.

Builds an Aider command line from one row (or a prompt string), runs it through
the shared agent_adapter runner with a timeout, and reports a done / blocked /
failed result, so a free seat can drive Aider on one row without a person.

Messy real input must not crash a lead agent: empty, ``None`` and wrongly
typed rows, non-string field values, unicode and very long prompts,
Windows-style paths, and a missing or failing shared runner are all coerced
to a plain all-string argv (or, for ``run``, a failed result / one clear
``RuntimeError``) instead of leaking reprs, ``None`` values or tracebacks
from deep inside ``subprocess``.
"""

import math
import os
from collections.abc import Mapping
from itertools import islice

_aa = None
try:
    from . import agent_adapter as _aa
except Exception:  # pragma: no cover - dependency may not be installed yet
    try:
        import agent_adapter as _aa
    except Exception:
        _aa = None

_MISSING = object()
_DEFAULT_EXECUTABLE = "aider"
# Hard caps so an endless iterator supplied by mistake terminates instead
# of hanging the caller forever. Real argv/env values are far below these.
_MAX_EXTRA_ARGS = 10000
_MAX_ENV_ITEMS = 10000


def _safe_str(value):
    """Return ``value`` as text without ever raising, dropping NUL bytes.

    ``None`` becomes ``""`` (never the literal prompt ``"None"``), bytes are
    decoded as UTF-8 with replacement (never a ``b'...'`` repr), paths and
    other objects go through ``str()``, and an object whose ``__str__``
    raises becomes ``""``. NUL bytes are removed because an argv element
    containing one can never be passed to ``exec``.
    """
    if value is None:
        return ""
    if isinstance(value, (bytes, bytearray)):
        try:
            return bytes(value).decode("utf-8", "replace").replace("\x00", "")
        except Exception:
            return ""
    if isinstance(value, str):
        try:
            return value.replace("\x00", "")
        except Exception:
            try:
                return str(value).replace("\x00", "")
            except Exception:
                return ""
    if isinstance(value, os.PathLike):
        try:
            path = os.fspath(value)
        except Exception:
            path = None
        # Only recurse on a plain str/bytes result: a PathLike whose
        # __fspath__ returns itself would otherwise recurse until
        # RecursionError. Anything else falls through to str() below.
        if isinstance(path, (str, bytes, bytearray)):
            return _safe_str(path)
    try:
        return str(value).replace("\x00", "")
    except Exception:
        return ""


def _safe_getattr(target, name, default=None):
    """Return ``getattr(target, name, default)`` even if a property raises."""
    try:
        return getattr(target, name, default)
    except Exception:
        return default


def _has_attr(target, name):
    """Return True when ``target`` has attribute ``name``, raising or not."""
    return _safe_getattr(target, name, _MISSING) is not _MISSING


def _mapping_get(target, key):
    """Fetch ``key`` from a mapping or row object without raising.

    Tries ``.get`` first, then item access, then an attribute, so dicts,
    mapping proxies, dict-like board rows and attribute rows all work, and a
    broken ``.get`` falls back to the other routes instead of crashing.
    """
    getter = _safe_getattr(target, "get", None)
    if callable(getter):
        try:
            return getter(key, None)
        except TypeError:
            try:
                return getter(key)
            except Exception:
                pass
        except Exception:
            pass
    try:
        return target[key]
    except Exception:
        pass
    return _safe_getattr(target, key, None)


def _has_row_key(target, key):
    """Return True when a row/mapping carries ``key`` in any of its forms."""
    try:
        if key in target:
            return True
    except Exception:
        pass
    return _has_attr(target, key)


def _prompt(target):
    """Build the prompt string for ``target`` without raising on bad input.

    A prompt string is used verbatim (minus NUL bytes); bytes are decoded.
    A mapping or attribute row prefers an explicit non-blank ``prompt``,
    then its stripped ``title`` and ``body`` joined by a blank line, then
    its ``id``. A row whose known fields are all empty yields ``""`` rather
    than the repr of the whole row. Anything else is coerced with
    :func:`_safe_str`.
    """
    if target is None:
        return ""
    if isinstance(target, str):
        return _safe_str(target)
    if isinstance(target, (bytes, bytearray)):
        return _safe_str(target)

    is_mapping = isinstance(target, Mapping) or callable(
        _safe_getattr(target, "get", None)
    )
    has_row_attr = any(
        _has_attr(target, key) for key in ("prompt", "title", "body", "id")
    )
    if not (is_mapping or has_row_attr):
        return _safe_str(target)

    prompt_value = _mapping_get(target, "prompt")
    if prompt_value is not None:
        prompt_text = _safe_str(prompt_value)
        if prompt_text.strip() != "":
            return prompt_text

    parts = []
    for key in ("title", "body"):
        value = _mapping_get(target, key)
        if value is not None:
            text = _safe_str(value).strip()
            if text != "":
                parts.append(text)
    if parts:
        return "\n\n".join(parts)

    row_id = _mapping_get(target, "id")
    if row_id is not None:
        id_text = _safe_str(row_id)
        if id_text.strip() != "":
            return id_text

    if any(_has_row_key(target, key) for key in ("prompt", "title", "body", "id")):
        return ""
    try:
        if is_mapping and len(target) == 0:
            return ""
    except Exception:
        pass
    return _safe_str(target)


def _coerce_executable(executable):
    """Return the argv[0] string, falling back to the default when unusable.

    ``None``, empty/whitespace text and values whose text form fails all
    mean "use the default executable" rather than putting ``None`` or ``""``
    into argv, where it could only fail later inside the runner. Paths
    (including Windows-style ones) and bytes are coerced to plain strings
    and otherwise preserved verbatim.
    """
    if executable is None:
        return _DEFAULT_EXECUTABLE
    text = _safe_str(executable)
    if text.strip() == "":
        return _DEFAULT_EXECUTABLE
    return text


def _coerce_extra_args(extra_args):
    """Return ``extra_args`` as a list of strings without raising.

    ``None`` means no extra args. A single string/bytes value is one whole
    arg, not an iterable of characters. Any other iterable (including a
    generator) is consumed once, with each element coerced to text; a
    non-iterable scalar becomes a single arg, and an iterator that raises
    part-way keeps the args collected so far. Consumption stops after
    ``_MAX_EXTRA_ARGS`` items so an endless iterator cannot hang the caller.
    """
    if extra_args is None:
        return []
    if isinstance(extra_args, (str, bytes, bytearray)):
        text = _safe_str(extra_args)
        return [text] if text != "" else []
    try:
        iterator = iter(extra_args)
    except TypeError:
        return [_safe_str(extra_args)]
    except Exception:
        return []
    items = []
    try:
        for item in iterator:
            if len(items) >= _MAX_EXTRA_ARGS:
                break
            items.append(_safe_str(item))
    except Exception:
        pass
    return items


def _coerce_timeout(timeout):
    """Return a usable timeout (seconds) or ``None`` for the runner default.

    A valid non-negative number (or a numeric string) is preserved, with
    ``0`` kept as ``0``. Booleans, negative/non-finite/unparseable values
    and values that cannot be converted become ``None`` so the shared
    runner applies its own default instead of crashing on a bad type.
    """
    if timeout is None or isinstance(timeout, bool):
        return None
    if isinstance(timeout, (int, float)):
        candidate = timeout
        try:
            numeric = float(candidate)
        except Exception:
            return None
    else:
        try:
            if isinstance(timeout, (str, bytes, bytearray)):
                numeric = float(_safe_str(timeout).strip())
            else:
                numeric = float(timeout)
        except Exception:
            return None
        candidate = int(numeric) if numeric.is_integer() else numeric
    if not math.isfinite(numeric) or numeric < 0:
        return None
    return candidate


def _coerce_cwd(cwd):
    """Return ``cwd`` as a string path, or ``None`` to inherit the cwd.

    ``None`` and empty text inherit; path objects are stringified, bytes
    decoded, and other values coerced to text. A Windows-style string is
    preserved verbatim: the runner/OS interprets the separators.
    """
    if cwd is None:
        return None
    text = _safe_str(cwd)
    return text if text != "" else None


def _coerce_env(env):
    """Return ``env`` as a plain ``{str: str}`` dict, or ``None`` to inherit.

    ``None`` and non-mapping values inherit the environment. A mapping is
    copied (the caller's dict is never mutated or aliased) with every key
    and value coerced to text, so a stray int/bytes value cannot crash the
    runner. An empty mapping stays ``{}``: an empty environment is not the
    same request as inheriting one.
    """
    if env is None:
        return None
    items = _safe_getattr(env, "items", None)
    if not callable(items):
        return None
    try:
        # islice caps an endless items() iterator instead of hanging.
        pairs = list(islice(items(), _MAX_ENV_ITEMS))
    except Exception:
        return None
    result = {}
    for pair in pairs:
        try:
            key, value = pair
        except Exception:
            continue
        result[_safe_str(key)] = _safe_str(value)
    return result


def _agent_adapter():
    """Return the shared agent adapter module, importing it lazily.

    Raises one clear ``RuntimeError`` naming the missing dependency when
    the module cannot be imported at all, instead of the misleading
    ``No module named 'agent_adapter'`` from the top-level fallback import.
    """
    global _aa
    if _aa is not None:
        return _aa
    try:
        from . import agent_adapter as m
    except Exception:
        try:
            import agent_adapter as m
        except Exception as exc:
            raise RuntimeError(
                "superleader.agent_adapter is required to run aider_adapter.run"
            ) from exc
    _aa = m
    return m


def _failed_result(adapter, argv, exc):
    """Build a ``failed`` result for ``exc`` if the adapter offers one.

    The shared runner normally converts subprocess failures into a failed
    result itself; this is the safety net for when it (or its import)
    raises instead. Returns ``None`` when the adapter exposes no usable
    ``AgentResult`` type, so the caller can raise a clear error instead.
    """
    if adapter is None:
        return None
    result_type = _safe_getattr(adapter, "AgentResult", None)
    if not callable(result_type):
        return None
    text = _safe_str(exc)
    message = "%s: %s" % (type(exc).__name__, text) if text else type(exc).__name__
    try:
        return result_type(
            status="failed",
            returncode=1,
            stdout="",
            stderr=message,
            command=list(argv),
            duration=0.0,
            timed_out=False,
        )
    except Exception:
        pass
    try:
        return result_type(
            "failed", 1, "", message, list(argv), 0.0, False
        )
    except Exception:
        return None


def build_command(target, executable="aider", extra_args=()):
    """Build the argv list for one Aider invocation.

    The shape is ``[executable, "--message", prompt, "--yes"]`` with any
    ``extra_args`` appended. ``target`` may be a prompt string, a row
    mapping/attribute object, or messier input, which is coerced as
    described in :func:`_prompt`; every element of the result is a string.
    """
    prompt = _prompt(target)
    argv = [_coerce_executable(executable), "--message", prompt, "--yes"]
    argv.extend(_coerce_extra_args(extra_args))
    return argv


def run(target, executable="aider", timeout=None, cwd=None, env=None, extra_args=()):
    """Run Aider headless on ``target`` and return the runner's result.

    The command is built with :func:`build_command` and executed through
    the shared runner, which enforces ``timeout``, captures output and
    derives the done / blocked / failed status. Bad ``timeout``/``cwd``/
    ``env`` values are coerced (see the ``_coerce_*`` helpers). If the
    runner is missing, one clear ``RuntimeError`` is raised; if the runner
    itself raises but exposes an ``AgentResult`` type, a ``failed`` result
    describing the error is returned instead of crashing the caller.
    """
    argv = build_command(target, executable=executable, extra_args=extra_args)
    adapter = None
    try:
        adapter = _agent_adapter()
        runner = _safe_getattr(adapter, "run_command", None)
        if not callable(runner):
            raise RuntimeError(
                "superleader.agent_adapter has no callable run_command"
            )
        return runner(
            argv,
            timeout=_coerce_timeout(timeout),
            cwd=_coerce_cwd(cwd),
            env=_coerce_env(env),
        )
    except Exception as exc:
        failed = _failed_result(adapter, argv, exc)
        if failed is not None:
            return failed
        if isinstance(exc, RuntimeError):
            raise
        text = _safe_str(exc) or type(exc).__name__
        raise RuntimeError(
            "aider_adapter could not run the agent command: %s" % text
        ) from exc
