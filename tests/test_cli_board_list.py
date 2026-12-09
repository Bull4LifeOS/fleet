"""Tests for ``superleader board list``.

The command builds the board the settings name and prints one line per row, so
a user can inspect a backend without writing Python. The sqlite tests use a
real database file on disk; no test touches the network.
"""

import json
import sqlite3

from superleader import cli
from superleader.sqlite_board import SqliteBoard


def _sqlite_config(tmp_path, db_path):
    """Write the smallest sqlite settings file and return its path."""
    path = tmp_path / "config.json"
    path.write_text(
        json.dumps(
            {"backend": "sqlite", "agent": "agent-a", "db_path": str(db_path)}
        ),
        encoding="utf-8",
    )
    return path


def test_one_line_per_row_from_a_sqlite_backend(tmp_path, capsys):
    """Two stored rows print as two lines, each the whole row object."""
    db_path = tmp_path / "board.db"
    board = SqliteBoard(str(db_path), agent="agent-a")
    board.create(title="first", assignee="agent-a", score=3, cost=1)
    board.create(title="second", assignee="agent-b", score=1, cost=2)
    board.close()

    cfg = _sqlite_config(tmp_path, db_path)
    rc = cli.main(["board", "list", "--config", str(cfg)])
    out = capsys.readouterr()

    assert rc == 0
    assert out.err == ""
    lines = out.out.splitlines()
    assert len(lines) == 2
    rows = [json.loads(line) for line in lines]
    assert [row["title"] for row in rows] == ["first", "second"]
    assert rows[0]["assignee"] == "agent-a"
    assert rows[0]["score"] == 3
    assert rows[0]["status"] == "open"
    assert all(row["id"] for row in rows)


def test_an_empty_board_prints_nothing(tmp_path, capsys):
    """A board with no rows exits 0 and prints no lines."""
    db_path = tmp_path / "board.db"
    SqliteBoard(str(db_path), agent="agent-a").close()

    cfg = _sqlite_config(tmp_path, db_path)
    rc = cli.main(["board", "list", "--config", str(cfg)])
    out = capsys.readouterr()

    assert rc == 0
    assert out.out == ""
    assert out.err == ""


def test_the_config_written_by_board_init_is_found(tmp_path, monkeypatch, capsys):
    """After board init in the working folder, board list needs no --config."""
    monkeypatch.chdir(tmp_path)
    assert cli.main(["board", "init", "--backend", "sqlite", "--agent", "agent-a"]) == 0
    capsys.readouterr()

    board = SqliteBoard(str(tmp_path / ".superleader" / "board.db"), agent="agent-a")
    board.create(title="from init")
    board.close()

    rc = cli.main(["board", "list"])
    out = capsys.readouterr()

    assert rc == 0
    assert out.err == ""
    rows = [json.loads(line) for line in out.out.splitlines()]
    assert [row["title"] for row in rows] == ["from init"]


def test_unknown_option_exits_two(tmp_path, capsys):
    """An option the command does not know is usage, not a run."""
    cfg = _sqlite_config(tmp_path, tmp_path / "board.db")
    rc = cli.main(["board", "list", "--nope", str(cfg)])
    out = capsys.readouterr()

    assert rc == 2
    assert out.err.strip() != ""
    assert out.err.count("\n") == 1
    assert "unknown option" in out.err


def test_config_flag_without_a_value_exits_two(capsys):
    """A dangling --config is usage, not a missing-file crash."""
    rc = cli.main(["board", "list", "--config"])
    out = capsys.readouterr()

    assert rc == 2
    assert out.err.strip() != ""
    assert out.err.count("\n") == 1
    assert "board list" in out.err


def test_a_missing_config_file_exits_two(tmp_path, capsys):
    """A --config path that is not there names the path on one stderr line."""
    rc = cli.main(["board", "list", "--config", str(tmp_path / "nope.json")])
    out = capsys.readouterr()

    assert rc == 2
    assert out.err.strip() != ""
    assert out.err.count("\n") == 1
    assert "nope.json" in out.err


def test_no_settings_at_all_exits_two(tmp_path, monkeypatch, capsys):
    """No config file and no settings names the missing setting on one line."""
    monkeypatch.chdir(tmp_path)
    for name in (
        "SUPERLEADER_CONFIG",
        "SUPERLEADER_BOARD_URL",
        "SUPERLEADER_AGENT",
        "SUPERLEADER_BACKEND",
        "SUPERLEADER_DB_PATH",
    ):
        monkeypatch.delenv(name, raising=False)

    rc = cli.main(["board", "list"])
    out = capsys.readouterr()

    assert rc == 2
    assert out.err.strip() != ""
    assert out.err.count("\n") == 1
    assert "board_url" in out.err


def test_a_board_that_cannot_be_read_exits_two(tmp_path, monkeypatch, capsys):
    """A configured board that refuses the read is one error line, not a traceback.

    The settings name a real SQLite file whose ``rows`` table lacks the
    ``data`` column, so the backend opens but the read fails: the failure is
    real and offline.
    """
    monkeypatch.chdir(tmp_path)
    bad_db = tmp_path / "bad-board.db"
    conn = sqlite3.connect(str(bad_db))
    try:
        conn.execute("CREATE TABLE rows (id TEXT PRIMARY KEY)")
        conn.commit()
    finally:
        conn.close()
    cfg = tmp_path / "config.json"
    cfg.write_text(
        json.dumps(
            {
                "backend": "sqlite",
                "agent": "agent-a",
                "db_path": str(bad_db),
            }
        ),
        encoding="utf-8",
    )

    rc = cli.main(["board", "list", "--config", str(cfg)])
    out = capsys.readouterr()

    assert rc == 2
    assert out.out == ""
    assert out.err.strip() != ""
    assert out.err.count("\n") == 1
    assert "Traceback" not in out.err