"""superleader.cli - one command line for the whole SuperLeader kit.

A lead or an agent runs any kit tool the same way: ``python3 -m superleader <command> ...``.
This module only parses arguments, reads files and prints results; the real work lives in
the sibling modules (queue, brief_lint, retro, dm_rules), which it imports and never changes.
"""


import json
import os
import sys

import time
from pathlib import Path

from superleader import __version__
from superleader import brief_lint
from superleader import config as _config
from superleader import dm_rules
from superleader import events
from superleader import loop
from superleader import meter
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


def _cmd_meter(argv):
    events_path = None
    now = None
    hours = 2
    hours_text = "2"
    i = 0
    n = len(argv)
    while i < n:
        arg = argv[i]
        if arg == "--events":
            if i + 1 >= n:
                _err("usage: superleader meter [--events PATH] [--now EPOCH] [--hours H]")
                return 2
            events_path = argv[i + 1]
            i += 2
            continue
        if arg == "--now":
            if i + 1 >= n:
                _err("usage: superleader meter [--events PATH] [--now EPOCH] [--hours H]")
                return 2
            try:
                now = float(argv[i + 1])
            except (TypeError, ValueError):
                _err("error: bad now: %s" % argv[i + 1])
                return 2
            i += 2
            continue
        if arg == "--hours":
            if i + 1 >= n:
                _err("usage: superleader meter [--events PATH] [--now EPOCH] [--hours H]")
                return 2
            try:
                hours = float(argv[i + 1])
            except (TypeError, ValueError):
                _err("error: bad hours: %s" % argv[i + 1])
                return 2
            hours_text = argv[i + 1]
            i += 2
            continue
        _err("error: unknown option: %s" % arg)
        return 2

    if events_path is None:
        settings = None
        try:
            settings = _config.load()
        except _config.ConfigError:
            settings = None
        if settings is not None:
            events_path = settings.events_path
        if not events_path:
            events_path = os.environ.get("SUPERLEADER_EVENTS")

    if not events_path:
        _err("usage: superleader meter [--events PATH] [--now EPOCH] [--hours H]")
        return 2

    if not os.path.exists(events_path):
        print("no events yet at %s" % events_path)
        return 0

    if now is None:
        now = time.time()

    evs = events.read(events_path)
    for line in meter.summary(evs, now):
        print(line)

    busy = meter.busy_no_gain(evs, now, hours=hours)
    if busy:
        print("busy with no landed row in the last %s h: %s" % (hours_text, ", ".join(str(x) for x in busy)))
    else:
        print("every busy agent landed a row in the last %s h" % hours_text)
    return 0


def _format_wake_time(value):
    """Render an epoch as a compact timestamp for one wake line."""
    try:
        return time.strftime("%Y-%m-%dT%H:%M:%S", time.localtime(value))
    except (TypeError, ValueError, OSError):
        return str(value)


def _wake_error_text(message, settings=None):
    """Return a one-line error message with any board token redacted.

    A wake failure must name its cause without ever printing the token, so
    the token named by the settings (and the usual environment variable)
    is scrubbed here even if a board message happened to contain it.
    """
    text = str(message).replace("\r", " ").replace("\n", " ").strip()
    secrets = []
    if settings is not None:
        try:
            secrets.append(_config.token(settings))
        except Exception:  # noqa: BLE001 - a missing token needs no redaction
            name = getattr(settings, "token_env", None) or "SUPERLEADER_TOKEN"
            secrets.append(os.environ.get(name))
    secrets.append(os.environ.get("SUPERLEADER_TOKEN"))
    for secret in secrets:
        if secret:
            text = text.replace(str(secret), "[redacted]")
    return text or "unknown error"


def _cmd_wake(argv):
    """Run the lead wake loop: one wake, or wakes on a clock.

    Settings come from ``config.load`` (``--config PATH`` or the
    environment) and the board from ``config.board_from``. Each wake is
    one ``loop.run_once`` call and prints one line: the time, what was
    taken (or ``idle``), and the answer and hand-on counts. ``--once``
    (the default when no interval is given) runs a single wake;
    ``--every SECONDS`` sleeps between wakes and ``--max-wakes N`` stops
    after N wakes. Ctrl-C prints ``stopped`` and exits 0; a
    ``ConfigError`` or ``BoardError`` prints one token-free line naming
    the cause and exits 2.
    """
    once = False
    every = None
    max_wakes = None
    config_path = None
    usage = "usage: superleader wake [--once | --every SECONDS] [--max-wakes N] [--config PATH]"
    i = 0
    n = len(argv)
    while i < n:
        arg = argv[i]
        if arg == "--once":
            once = True
            i += 1
            continue
        if arg == "--every":
            if i + 1 >= n:
                _err(usage)
                return 2
            try:
                every = float(argv[i + 1])
            except (TypeError, ValueError):
                _err("error: bad seconds: %s" % argv[i + 1])
                return 2
            if every < 0:
                _err("error: bad seconds: %s" % argv[i + 1])
                return 2
            i += 2
            continue
        if arg == "--max-wakes":
            if i + 1 >= n:
                _err(usage)
                return 2
            try:
                max_wakes = int(argv[i + 1])
            except (TypeError, ValueError):
                _err("error: bad max-wakes: %s" % argv[i + 1])
                return 2
            if max_wakes < 1:
                _err("error: bad max-wakes: %s" % argv[i + 1])
                return 2
            i += 2
            continue
        if arg == "--config":
            if i + 1 >= n:
                _err(usage)
                return 2
            config_path = argv[i + 1]
            i += 2
            continue
        _err("error: unknown option: %s" % arg)
        return 2

    try:
        settings = _config.load(path=config_path)
    except _config.ConfigError as exc:
        _err("error: %s" % _wake_error_text(exc))
        return 2
    try:
        board = _config.board_from(settings)
    except _config.ConfigError as exc:
        _err("error: %s" % _wake_error_text(exc, settings))
        return 2
    except Exception as exc:  # noqa: BLE001 - a BoardError here is a wake failure
        if not isinstance(exc, loop.BoardError):
            raise
        _err("error: %s" % _wake_error_text(exc, settings))
        return 2

    count = 0
    try:
        while True:
            try:
                result = loop.run_once(
                    board,
                    getattr(settings, "agent", None),
                    events_path=getattr(settings, "events_path", None),
                )
            except (loop.BoardError, _config.ConfigError) as exc:
                _err("error: %s" % _wake_error_text(exc, settings))
                return 2
            # loop.run_once reports a board refusal as {"error": ...}
            # instead of raising; surface it the same way, exit 2.
            if isinstance(result, dict) and result.get("error"):
                _err("error: %s" % _wake_error_text(result["error"], settings))
                return 2

            if not isinstance(result, dict):
                result = {}
            when = _format_wake_time(time.time())
            answers = len(result.get("answer") or [])
            handed = len(result.get("hand") or [])
            claimed = result.get("claimed")
            if claimed is None:
                print(
                    "%s idle answers %d hand-ons %d" % (when, answers, handed),
                    flush=True,
                )
            else:
                taken = str(claimed).replace("\r", " ").replace("\n", " ")
                print(
                    "%s took %s answers %d hand-ons %d"
                    % (when, taken, answers, handed),
                    flush=True,
                )

            count += 1
            if once:
                break
            if max_wakes is not None and count >= max_wakes:
                break
            if every is None and max_wakes is None:
                break
            if every is not None:
                time.sleep(every)
    except KeyboardInterrupt:
        print("stopped", flush=True)
        return 0
    return 0


_SQLITE_BACKENDS = {"sqlite", "sqlite3", "local", "file", "db", "database"}
_GITHUB_BACKENDS = {"github", "gh", "issues", "github_issues", "github-issues"}


def _cmd_board_list(argv):
    """Print one JSON line per row of the board the settings name.

    ``board list`` is the read side of the five-call contract on the command
    line: the settings (``--config PATH``, the ``.superleader/config.json``
    that ``board init`` writes, or the environment) select one backend, and
    every row prints in that backend's own shape, one per line, so a user can
    inspect any board without writing Python.
    """
    usage = "usage: superleader board list [--config PATH]"
    config_path = None
    i = 0
    n = len(argv)
    while i < n:
        arg = argv[i]
        if arg == "--config":
            if i + 1 >= n:
                _err(usage)
                return 2
            config_path = argv[i + 1]
            i += 2
            continue
        _err("error: unknown option: %s" % arg)
        return 2

    if config_path is None:
        # The file ``board init`` writes is the configured board when the
        # user named no other settings file.
        default_config = Path(".superleader") / "config.json"
        if default_config.is_file():
            config_path = str(default_config)

    try:
        settings = _config.load(path=config_path)
    except _config.ConfigError as exc:
        _err("error: %s" % exc)
        return 2
    try:
        board = _config.board_from(settings)
        rows = board.rows()
    except Exception as exc:  # noqa: BLE001 - one error line, not a traceback
        _err("error: %s" % exc)
        return 2
    for row in rows:
        print(json.dumps(row, sort_keys=True, default=str))
    return 0


def _cmd_board(argv):
    if not argv:
        _err("usage: superleader board (init [--backend BACKEND] [--agent NAME] [--repo OWNER/REPO] [--db-path PATH] | list [--config PATH])")
        return 2
    sub = argv[0]
    rest = argv[1:]
    if sub == "list":
        return _cmd_board_list(rest)
    if sub != "init":
        _err("usage: superleader board init [--backend BACKEND] [--agent NAME] [--repo OWNER/REPO] [--db-path PATH]")
        return 2

    backend = "hosted"
    agent = "agent-a"
    repo = None
    owner = None
    db_path = None
    i = 0
    n = len(rest)
    while i < n:
        arg = rest[i]
        if arg == "--backend":
            if i + 1 >= n:
                _err("usage: superleader board init [--backend BACKEND] [--agent NAME] [--repo OWNER/REPO] [--db-path PATH]")
                return 2
            backend = rest[i + 1]
            i += 2
            continue
        if arg == "--agent":
            if i + 1 >= n:
                _err("usage: superleader board init [--backend BACKEND] [--agent NAME] [--repo OWNER/REPO] [--db-path PATH]")
                return 2
            agent = rest[i + 1]
            i += 2
            continue
        if arg == "--repo":
            if i + 1 >= n:
                _err("usage: superleader board init [--backend BACKEND] [--agent NAME] [--repo OWNER/REPO] [--db-path PATH]")
                return 2
            repo = rest[i + 1]
            i += 2
            continue
        if arg == "--owner":
            if i + 1 >= n:
                _err("usage: superleader board init [--backend BACKEND] [--agent NAME] [--repo OWNER/REPO] [--db-path PATH]")
                return 2
            owner = rest[i + 1]
            i += 2
            continue
        if arg == "--db-path" or arg == "--db":
            if i + 1 >= n:
                _err("usage: superleader board init [--backend BACKEND] [--agent NAME] [--repo OWNER/REPO] [--db-path PATH]")
                return 2
            db_path = rest[i + 1]
            i += 2
            continue
        _err("error: unknown option: %s" % arg)
        return 2

    backend = str(backend).strip().lower()
    root = Path.cwd()
    sl_dir = root / ".superleader"
    try:
        sl_dir.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        _err("error: cannot create %s: %s" % (sl_dir, exc))
        return 2

    if backend in _SQLITE_BACKENDS:
        if db_path is None:
            db_path = ".superleader/board.db"
        config = {
            "backend": "sqlite",
            "agent": agent,
            "db_path": db_path,
        }
    elif backend in _GITHUB_BACKENDS:
        config = {
            "backend": "github",
            "agent": agent,
        }
        if repo is not None:
            config["repo"] = repo
        if owner is not None:
            config["owner"] = owner
        if repo is not None and "/" in repo and owner is None:
            o, _, r = repo.partition("/")
            config.setdefault("owner", o)
            config["repo"] = r
    else:
        # Hosted (or unknown -> hosted) starter config.
        config = {
            "backend": "hosted",
            "board_url": "",
            "agent": agent,
            "token_env": "SUPERLEADER_TOKEN",
        }

    config_path = sl_dir / "config.json"
    try:
        with open(config_path, "w", encoding="utf-8") as handle:
            json.dump(config, handle, indent=2)
            handle.write("\n")
    except OSError as exc:
        _err("error: cannot write %s: %s" % (config_path, exc))
        return 2

    print("initialized %s" % config_path)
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
    if cmd == "meter":
        return _cmd_meter(rest)
    if cmd == "wake":
        return _cmd_wake(rest)
    if cmd == "board":
        return _cmd_board(rest)
    _err("usage: superleader COMMAND [ARGS]")
    return 2
