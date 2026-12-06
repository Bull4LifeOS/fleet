"""superleader.cli - one command line for the whole SuperLeader kit.

A lead or an agent runs any kit tool the same way: ``python3 -m superleader <command> ...``.
This module only parses arguments, reads files and prints results; the real work lives in
the sibling modules (queue, brief_lint, retro, dm_rules), which it imports and never changes.
"""


import json
import sys

import time

from superleader import __version__
from superleader import brief_lint
from superleader import config as _config
from superleader import dm_rules
from superleader import queue
from superleader import retro
from superleader import status


def _err(message):
    """Write one line to stderr."""
    sys.stderr.write(str(message).rstrip("\n") + "\n")


def _read_json(path):
    with open(path, "r", encoding="utf-8", newline=None) as handle:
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
    try:
        ranked = queue.rank(items)
    except (TypeError, ValueError, AttributeError):
        _err("error: cannot read %s" % path)
        return 2
    for item in ranked:
        print("%s %s" % (item.get("id"), queue.value(item)))
    return 0


def _cmd_lint(argv):
    if len(argv) != 1:
        _err("usage: superleader lint FILE")
        return 2
    path = argv[0]
    try:
        with open(path, "r", encoding="utf-8", newline=None) as handle:
            text = handle.read()
    except FileNotFoundError:
        _err("error: file not found: %s" % path)
        return 2
    except (OSError, ValueError):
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
    try:
        chosen = retro.top(records, 3)
    except (TypeError, ValueError, AttributeError, KeyError):
        _err("error: cannot read %s" % path)
        return 2
    for c in chosen:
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


def _cmd_status(argv):
    rows_path = None
    board_mode = False
    config_path = None
    now = None
    agents = []
    i = 0
    n = len(argv)
    while i < n:
        arg = argv[i]
        if arg == "--rows":
            if i + 1 >= n:
                _err("usage: superleader status (--rows FILE | --board) [--now EPOCH] [--agents a,b] [--config PATH]")
                return 2
            rows_path = argv[i + 1]
            i += 2
            continue
        if arg == "--board":
            board_mode = True
            i += 1
            continue
        if arg == "--config":
            if i + 1 >= n:
                _err("usage: superleader status (--rows FILE | --board) [--now EPOCH] [--agents a,b] [--config PATH]")
                return 2
            config_path = argv[i + 1]
            i += 2
            continue
        if arg == "--now":
            if i + 1 >= n:
                _err("usage: superleader status (--rows FILE | --board) [--now EPOCH] [--agents a,b] [--config PATH]")
                return 2
            try:
                now = float(argv[i + 1])
            except (TypeError, ValueError):
                _err("error: bad now: %s" % argv[i + 1])
                return 2
            i += 2
            continue
        if arg == "--agents":
            if i + 1 >= n:
                _err("usage: superleader status (--rows FILE | --board) [--now EPOCH] [--agents a,b] [--config PATH]")
                return 2
            agents = [a.strip() for a in argv[i + 1].split(",") if a.strip()]
            i += 2
            continue
        _err("error: unknown option: %s" % arg)
        return 2
    if board_mode and rows_path is not None:
        _err("usage: superleader status (--rows FILE | --board) [--now EPOCH] [--agents a,b] [--config PATH]")
        return 2
    if not board_mode and not rows_path:
        _err("usage: superleader status (--rows FILE | --board) [--now EPOCH] [--agents a,b] [--config PATH]")
        return 2

    if board_mode:
        try:
            settings = _config.load(path=config_path)
        except _config.ConfigError as exc:
            _err("error: %s" % exc)
            return 2
        try:
            b = _config.board_from(settings)
        except _config.ConfigError as exc:
            _err("error: %s" % exc)
            return 2
        try:
            rows = b.rows()
        except Exception as exc:  # noqa: BLE001 - report any board failure as usage/runtime error
            _err("error: %s" % exc)
            return 2
        if not isinstance(rows, list):
            if isinstance(rows, dict):
                rows = rows.get("tasks", rows.get("rows", []))
            else:
                rows = []
        rep = status.report(rows, time.time(), agents=agents)
        print(status.text(rep))
        return 0

    try:
        rows = _read_json(rows_path)
    except FileNotFoundError:
        _err("error: file not found: %s" % rows_path)
        return 2
    except (OSError, ValueError):
        _err("error: cannot read %s" % rows_path)
        return 2
    if not isinstance(rows, list):
        # Accept {"tasks": [...]} style payloads too.
        if isinstance(rows, dict):
            rows = rows.get("tasks", rows.get("rows", []))
        else:
            rows = []
    if now is None:
        now = time.time()
    rep = status.report(rows, now, agents=agents)
    print(status.text(rep))
    return 0


def main(argv=None):
    """Run the command line; return the exit code (never call sys.exit)."""
    if argv is None:
        argv = sys.argv[1:]
    argv = list(argv)
    if not argv:
        _err("usage: superleader COMMAND [ARGS]: rank, lint, retro, dm, status")
        return 2
    cmd = argv[0]
    rest = argv[1:]
    if cmd == "--version":
        print(__version__)
        return 0
    if cmd in ("--help", "-h"):
        for name in ("rank", "lint", "retro", "dm", "status"):
            print(name)
        return 0
    if cmd == "rank":
        return _cmd_rank(rest)
    if cmd == "lint":
        return _cmd_lint(rest)
    if cmd == "retro":
        return _cmd_retro(rest)
    if cmd == "dm":
        return _cmd_dm(rest)
    if cmd == "status":
        return _cmd_status(rest)
    _err("usage: superleader COMMAND [ARGS]")
    return 2
