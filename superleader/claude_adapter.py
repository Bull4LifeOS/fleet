"""superleader.claude_adapter - headless adapter for the Claude Code CLI.

A free seat drives Claude Code on one row by building a command line from the
row, running it through :mod:`superleader.agent_adapter` with a timeout and
reading the resulting done / blocked / failed status. This module only knows how
to turn a row (or a prompt string) into ``claude -p <prompt>``; all process
handling lives in the shared runner.
"""

try:
    from . import agent_adapter as _aa
except ImportError:
    try:
        import agent_adapter as _aa
    except ImportError:
        _aa = None


def _coerce_text(value):
    """Turn a possibly-None value into a stripped string."""
    if value is None:
        return ""
    if isinstance(value, str):
        return value.strip()
    return str(value).strip()


def _prompt_from_mapping(target):
    """Build a prompt from a mapping describing a row.

    An explicit ``prompt`` (or a few common aliases) wins. Otherwise the title
    and body are combined, since both carry the work to do; an id alone is kept
    as a fallback so a minimal row still yields something runnable.
    """
    if hasattr(target, "get"):
        getter = target.get
    else:
        def getter(key, default=None):
            return getattr(target, key, default)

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
        return target
    if isinstance(target, (bytes, bytearray)):
        return target.decode("utf-8", "replace")
    if hasattr(target, "get") or hasattr(target, "title") or hasattr(target, "body") or hasattr(target, "id"):
        return _prompt_from_mapping(target)
    return _coerce_text(target)


def build_command(target, executable="claude", extra_args=()):
    """Build the argv list for one Claude Code invocation.

    The default shape is ``[executable, "-p", prompt]`` with ``extra_args``
    appended verbatim. ``target`` may be a prompt string or a row mapping.
    """
    prompt = _prompt(target)
    command = [executable, "-p", prompt]
    if extra_args:
        command.extend(list(extra_args))
    return command


def run(target, executable="claude", timeout=300, cwd=None, env=None, extra_args=()):
    """Run Claude Code headless on ``target`` and return an ``AgentResult``.

    The command is built with :func:`build_command` and executed through the
    shared runner, which enforces ``timeout``, captures output and derives the
    done / blocked / failed status.
    """
    if _aa is None:
        raise RuntimeError("superleader.agent_adapter is required to run claude_adapter")
    command = build_command(target, executable=executable, extra_args=extra_args)
    return _aa.run_command(command, timeout=timeout, cwd=cwd, env=env)
