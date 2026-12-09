"""superleader.agent_preflight - say an agent executable is missing before a run.

Starting an adapter whose executable is not installed ends in a raw
``OSError`` from deep inside the process layer. A lead asks this module
first instead: it resolves the executable a named adapter would start and
reports whether ``PATH`` can find it, without starting any process.
"""

import shutil

from . import agent_registry

__all__ = ["check", "preflight", "resolve"]


def resolve(name, executable=None):
    """Return the executable ``name`` would start, without starting it.

    The adapter's own ``build_command`` supplies its default executable, so
    the preflight check and the eventual run cannot drift apart. An explicit
    ``executable`` overrides that default. An unknown adapter name raises the
    registry's ``ValueError`` before anything else is touched.
    """
    if executable is None:
        argv = agent_registry.build_command(name, "")
    else:
        argv = agent_registry.build_command(name, "", executable=executable)
    return argv[0] if argv else ""


def preflight(name, executable=None):
    """Report whether ``name``'s executable is installed, without running it.

    Returns a mapping with ``ok`` (whether ``PATH`` found it), ``name``,
    ``executable`` (the resolved name), ``path`` (the found path or None)
    and ``why`` (empty when ok, else one sentence naming what is missing).
    An unknown adapter name raises the registry's ``ValueError``, so a typo
    is reported as a bad name rather than as a missing executable.
    """
    command = resolve(name, executable=executable)
    found = shutil.which(command) if command else None
    if found is not None:
        why = ""
    elif command:
        why = "agent %r: executable %r is not on PATH" % (name, command)
    else:
        why = "agent %r resolves to no executable" % (name,)
    return {
        "ok": found is not None,
        "name": name,
        "executable": command,
        "path": found,
        "why": why,
    }


#: Short alias matching how the other check modules name their entry point.
check = preflight
