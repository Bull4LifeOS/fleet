"""superleader.aider_adapter - headless adapter for the Aider CLI.

Builds an Aider command line from one row (or a prompt string), runs it through
the shared agent_adapter runner with a timeout, and reports a done / blocked /
failed result, so a free seat can drive Aider on one row without a person.
"""

_aa = None
try:
    from . import agent_adapter as _aa
except ImportError:  # pragma: no cover - dependency may not be installed yet
    try:
        import agent_adapter as _aa
    except ImportError:
        _aa = None


def _agent_adapter():
    """Return the shared agent adapter module, importing it lazily."""
    global _aa
    if _aa is not None:
        return _aa
    try:
        from . import agent_adapter as m
    except ImportError:
        import agent_adapter as m
    _aa = m
    return m


def _prompt(target):
    if isinstance(target, str):
        return target
    if isinstance(target, dict):
        if target.get("prompt") is not None:
            return str(target.get("prompt"))
        parts = []
        title = target.get("title")
        body = target.get("body")
        if title is not None and str(title).strip() != "":
            parts.append(str(title).strip())
        if body is not None and str(body).strip() != "":
            parts.append(str(body).strip())
        if parts:
            return "\n\n".join(parts)
        if target.get("id") is not None:
            return str(target.get("id"))
        return str(target)
    return str(target)


def build_command(target, executable="aider", extra_args=()):
    prompt = _prompt(target)
    argv = [executable, "--message", prompt, "--yes"]
    if extra_args:
        argv = argv + list(extra_args)
    return argv


def run(target, executable="aider", timeout=None, cwd=None, env=None, extra_args=()):
    argv = build_command(target, executable=executable, extra_args=extra_args)
    return _agent_adapter().run_command(argv, timeout=timeout, cwd=cwd, env=env)
