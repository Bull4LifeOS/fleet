"""superleader.cli - one command line for the whole SuperLeader kit.

A lead or an agent runs any kit tool the same way: ``python3 -m superleader <command> ...``.
This module only parses arguments, reads files and prints results; the real work lives in
the sibling modules (queue, brief_lint, retro, dm_rules), which it imports and never changes.
"""


import json
import sys

from superleader import __version__
from superleader import brief_lint
from superleader import dm_rules
from superleader import queue
from superleader import retro


def _err(message):
    """Write one line to stderr."""
    sys.stderr.write(str(message).rstrip("\n") + "\n")


def _read_json(path):
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def _cmd_rank(argv):
    if len(argv) != 1:
        _err("usage: superleader rank FILE")
        return 2
    path = argv[0]
    try:
        items = _read_json(path)
    except FileNotFoundError:
        _err("error: file not found: %s" % path)
        return 2
    except (OSError, ValueError):
        _err("error: cannot read %s" % path)
        return 2
    for item in queue.rank(items):
        print("%s %s" % (item.get("id"), queue.value(item)))
    return 0


def _cmd_lint(argv):
    if len(argv) != 1:
        _err("usage: superleader lint FILE")
        return 2
    path = argv[0]
    try:
        with open(path, "r", encoding="utf-8") as handle:
            text = handle.read()
    except FileNotFoundError:
        _err("error: file not found: %s" % path)
        return 2
    except OSError:
        _err("error: cannot read %s" % path)
        return 2
    problems = brief_lint.lint(text)
    for problem in problems:
        print(problem)
    return 1 if problems else 0


def _cmd_retro(argv):
    if len(argv) != 1:
        _err("usage: superleader retro FILE")
        return 2
    path = argv[0]
    try:
        records = _read_json(path)
    except FileNotFoundError:
        _err("error: file not found: %s" % path)
        return 2
    except (OSError, ValueError):
        _err("error: cannot read %s" % path)
        return 2
    for c in retro.top(records, 3):
        print("%s %s %s" % (c["action"], c["minutes"], c["rule"]))
    return 0


def _cmd_dm(argv):
    if not argv:
        _err("usage: superleader dm TEXT")
        return 2
    text = " ".join(argv)
    result = dm_rules.classify(text)
    print(json.dumps(result))
    return 0 if result.get("ok") else 1


def main(argv=None):
    """Run the command line; return the exit code (never call sys.exit)."""
    if argv is None:
        argv = sys.argv[1:]
    argv = list(argv)
    if not argv:
        _err("usage: superleader COMMAND [ARGS]")
        return 2
    cmd = argv[0]
    rest = argv[1:]
    if cmd == "--version":
        print(__version__)
        return 0
    if cmd == "rank":
        return _cmd_rank(rest)
    if cmd == "lint":
        return _cmd_lint(rest)
    if cmd == "retro":
        return _cmd_retro(rest)
    if cmd == "dm":
        return _cmd_dm(rest)
    _err("error: unknown command: %s" % cmd)
    return 2
