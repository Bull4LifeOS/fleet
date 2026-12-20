import json
import os
import tempfile

import pytest

from superleader import board, config


def test_hosted_default_builds_board():
    settings = config.Settings(board_url="http://example.com", agent="agent-a", token_env="TOK")
    b = config.board_from(settings, environ={"TOK": "tok-value"})
    assert isinstance(b, board.Board)
    assert b.base_url == "http://example.com"


def test_backend_sqlite_from_settings(tmp_path):
    sqlite_board = pytest.importorskip("superleader.sqlite_board")
    settings = config.Settings(
        board_url="http://example.com",
        agent="agent-a",
        backend="sqlite",
        db_path=str(tmp_path / "board.db"),
    )
    b = config.board_from(settings)
    assert isinstance(b, sqlite_board.SqliteBoard)


def test_backend_sqlite_from_file(tmp_path):
    sqlite_board = pytest.importorskip("superleader.sqlite_board")
    cfg_path = tmp_path / "config.json"
    cfg_path.write_text(json.dumps({"backend": "sqlite", "agent": "agent-a"}), encoding="utf-8")
    settings = config.load(path=str(cfg_path))
    assert settings.backend == "sqlite"
    b = config.board_from(settings)
    assert isinstance(b, sqlite_board.SqliteBoard)


def test_backend_github_is_retired_and_builds_the_hosted_board():
    # The GitHub board was retired (row t_26122004400040480d): the github aliases build the hosted board.
    settings = config.Settings(
        board_url="http://example.com",
        agent="agent-a",
        backend="github",
        repo="owner/repo",
        token_env="TOK",
    )
    b = config.board_from(settings, environ={"TOK": "tok-value"})
    assert isinstance(b, board.Board)
    assert b.base_url == "http://example.com"


def test_unknown_backend_falls_back_to_hosted():
    settings = config.Settings(board_url="http://example.com", agent="agent-a", backend="nope")
    b = config.board_from(settings, environ={"SUPERLEADER_TOKEN": "t"})
    assert isinstance(b, board.Board)