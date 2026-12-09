"""superleader.agent_registry - name every agent adapter in one registry.

A lead selects an agent by a config or command-line name instead of
importing an adapter module directly. This registry maps the landed
adapter names (``opencode``, ``claude``, ``codex``, ``aider`` and
``shell``) to their adapter modules and passes ``build_command`` and
``run`` calls through to the selected adapter, so naming an agent in
one place is enough to build its command line or run it.
"""

import math
import os
import unicodedata

from . import (
    aider_adapter,
    claude_adapter,
    codex_adapter,
    opencode_adapter,
    shell_adapter,
)

__all__ = ["ADAPTERS", "build_command", "get_adapter", "list_names", "run"]

_NAMES = ("opencode", "claude", "codex", "aider", "shell")

#: The canonical name of each landed adapter, in registry order, mapped
#: to that adapter's module.
ADAPTERS = {
    "opencode": opencode_adapter,
    "claude": claude_adapter,
    "codex": codex_adapter,
    "aider": aider_adapter,
    "shell": shell_adapter,
}

# Lookup keys have hyphens treated as underscores (see ``_lookup_key``)
# and then separators removed, so ``open-code``/``open_code`` both key
# as ``opencode`` and ``claude-code``/``claude_code`` as ``claudecode``,
# alongside the plain canonical names. ``shell-command``/``shell_command``
# key as ``shellcommand``, the shell adapter's alias.
_LOOKUP = {
    "opencode": opencode_adapter,
    "claude": claude_adapter,
    "claudecode": claude_adapter,
    "codex": codex_adapter,
    "aider": aider_adapter,
    "shell": shell_adapter,
    "shellcommand": shell_adapter,
}


def _lookup_key(name):
    """Return the lookup key for a supplied ``name``.

    Names are matched stripped and case-insensitively, with hyphens
    treated as underscores; separators are then dropped for the lookup
    so the ``-code`` aliases resolve to the canonical adapter.
    """
    normalized = name.strip().lower().replace("-", "_")
    return normalized.replace("_", "")


def _unknown_error(name):
    """Build the ``ValueError`` for an unknown agent ``name``.

    The message names the bad name and lists every known name, so a
    config typo is fixable from the error alone.
    """
    return ValueError(
        "unknown agent %r: known agents are %s" % (name, ", ".join(_NAMES))
    )


def list_names():
    """Return the known adapter names, in registry order.

    A fresh list is returned each time so callers cannot mutate the
    registry by editing the result.
    """
    return list(_NAMES)


def get_adapter(name):
    """Return the adapter module named ``name``.

    Matching is stripped and case-insensitive, with hyphens treated as
    underscores, so ``claude-code`` and ``open-code`` are aliases for
    ``claude`` and ``opencode``, and ``shell-command`` is an alias for
    ``shell``. An unknown name raises ``ValueError`` naming the bad name
    and every known name.
    """
    if isinstance(name, str):
        module = _LOOKUP.get(_lookup_key(name))
        if module is not None:
            return module
    raise _unknown_error(name)


def build_command(name, target, executable=None, extra_args=()):
    """Build the argv for agent ``name`` on ``target``, via its adapter.

    A ``None`` executable is omitted so the adapter's own default
    executable applies, rather than putting ``None`` into argv.
    ``extra_args`` is passed through to the adapter unchanged.
    """
    adapter = get_adapter(name)
    if executable is None:
        return adapter.build_command(target, extra_args=extra_args)
    return adapter.build_command(target, executable=executable, extra_args=extra_args)


def run(name, target, executable=None, timeout=None, cwd=None, env=None, extra_args=()):
    """Run agent ``name`` on ``target`` through its adapter and return its result.

    ``executable``, ``timeout``, ``cwd``, ``env`` and ``extra_args`` are
    passed through to the adapter's ``run``. A ``None`` executable or
    timeout is omitted so the adapter's defaults apply, rather than
    putting ``None`` into argv.
    """
    adapter = get_adapter(name)
    kwargs = {"cwd": cwd, "env": env, "extra_args": extra_args}
    if executable is not None:
        kwargs["executable"] = executable
    if timeout is not None:
        kwargs["timeout"] = timeout
    return adapter.run(target, **kwargs)
