"""superleader.codex_adapter - headless adapter for the Codex CLI."""

try:
    from . import agent_adapter
except ImportError:  # pragma: no cover
    try:
        import agent_adapter
    except ImportError:
        agent_adapter = None


def _prompt_from_target(target):
    if isinstance(target, str):
        return target
    if isinstance(target, dict):
        pieces = []
        title = target.get("title")
        body = target.get("body")
        if title is not None and str(title).strip():
            pieces.append(str(title).strip())
        if body is not None and str(body).strip():
            pieces.append(str(body).strip())
        if pieces:
            return "\n\n".join(pieces)
        rid = target.get("id")
        if rid is not None and str(rid).strip():
            return str(rid).strip()
        if "prompt" in target and target.get("prompt") is not None:
            return str(target.get("prompt"))
        return str(target)
    title = getattr(target, "title", None)
    body = getattr(target, "body", None)
    pieces = []
    if title is not None and str(title).strip():
        pieces.append(str(title).strip())
    if body is not None and str(body).strip():
        pieces.append(str(body).strip())
    if pieces:
        return "\n\n".join(pieces)
    rid = getattr(target, "id", None)
    if rid is not None and str(rid).strip():
        return str(rid).strip()
    return str(target)


def build_command(target, executable="codex", extra_args=()):
    prompt = _prompt_from_target(target)
    argv = [executable, "exec", prompt]
    argv.extend(list(extra_args or ()))
    return argv


def run(target, executable="codex", timeout=None, cwd=None, env=None, extra_args=()):
    adapter = agent_adapter
    if adapter is None:
        try:
            from . import agent_adapter as adapter
        except ImportError:  # pragma: no cover
            import agent_adapter as adapter
    argv = build_command(target, executable=executable, extra_args=extra_args)
    return adapter.run_command(argv, timeout=timeout, cwd=cwd, env=env)
