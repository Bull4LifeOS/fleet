import json
import os
import tempfile

from superleader import board, config


TOKEN_VALUE = "s3cret-XYZ"


def _tmp_file(content):
    fd, path = tempfile.mkstemp(suffix=".json")
    with os.fdopen(fd, "w", encoding="utf-8") as handle:
        handle.write(content)
    return path


def test_file_only():
    path = _tmp_file(json.dumps({"board_url": "http://example.com", "agent": "agent-a"}))
    try:
        s = config.load(path=path)
        assert s.board_url == "http://example.com"
        assert s.agent == "agent-a"
        assert s.token_env == "SUPERLEADER_TOKEN"
        assert s.events_path is None
    finally:
        os.remove(path)


def test_env_overrides_file():
    path = _tmp_file(json.dumps({"board_url": "http://file.com", "agent": "file-agent", "token_env": "FILE_TOKEN", "events_path": "/tmp/file-events"}))
    env = {
        "SUPERLEADER_BOARD_URL": "http://env.com",
        "SUPERLEADER_AGENT": "env-agent",
        "SUPERLEADER_TOKEN_ENV": "ENV_TOKEN",
        "SUPERLEADER_EVENTS": "/tmp/env-events",
    }
    try:
        s = config.load(environ=env, path=path)
        assert s.board_url == "http://env.com"
        assert s.agent == "env-agent"
        assert s.token_env == "ENV_TOKEN"
        assert s.events_path == "/tmp/env-events"
    finally:
        os.remove(path)


def test_superleader_config_path():
    path = _tmp_file(json.dumps({"board_url": "http://example.com", "agent": "agent-a"}))
    env = {"SUPERLEADER_CONFIG": path}
    try:
        s = config.load(environ=env)
        assert s.board_url == "http://example.com"
        assert s.agent == "agent-a"
    finally:
        os.remove(path)


def test_missing_board_url():
    env = {"SUPERLEADER_AGENT": "agent-a"}
    try:
        config.load(environ=env)
    except config.ConfigError as exc:
        msg = str(exc)
        assert "board_url" in msg
        assert "SUPERLEADER_BOARD_URL" in msg
    else:
        raise AssertionError("expected ConfigError")


def test_missing_agent():
    env = {"SUPERLEADER_BOARD_URL": "http://example.com"}
    try:
        config.load(environ=env)
    except config.ConfigError as exc:
        assert "agent" in str(exc)
    else:
        raise AssertionError("expected ConfigError")


def test_bad_json_names_path():
    path = _tmp_file("{not json")
    env = {}
    try:
        try:
            config.load(environ=env, path=path)
        except config.ConfigError as exc:
            msg = str(exc)
            assert path in msg
            assert "line" in msg.lower()
        else:
            raise AssertionError("expected ConfigError")
    finally:
        os.remove(path)


def test_token_missing_names_variable():
    settings = config.Settings(board_url="http://x", agent="a", token_env="MY_TOKEN")
    env = {}
    try:
        config.token(settings, environ=env)
    except config.ConfigError as exc:
        assert "MY_TOKEN" in str(exc)
    else:
        raise AssertionError("expected ConfigError")


def test_token_empty_raises():
    settings = config.Settings(board_url="http://x", agent="a", token_env="MY_TOKEN")
    env = {"MY_TOKEN": ""}
    try:
        config.token(settings, environ=env)
    except config.ConfigError as exc:
        assert "MY_TOKEN" in str(exc)
    else:
        raise AssertionError("expected ConfigError")


def test_token_value_not_leaked():
    settings = config.Settings(board_url="http://x", agent="a", token_env="SUPERLEADER_TOKEN")
    assert TOKEN_VALUE not in repr(settings)
    # ConfigError str
    env = {"SUPERLEADER_TOKEN": TOKEN_VALUE}
    # trigger a missing board_url error while token present in env
    env2 = dict(env)
    env2.pop("SUPERLEADER_BOARD_URL", None)
    env2["SUPERLEADER_AGENT"] = "a"
    try:
        config.load(environ=env2)
    except config.ConfigError as exc:
        assert TOKEN_VALUE not in str(exc)
    # Board repr
    b = board.Board("http://x", "a", TOKEN_VALUE)
    assert TOKEN_VALUE not in repr(b)


def test_board_from_builds_board():
    settings = config.Settings(board_url="http://example.com", agent="agent-a", token_env="TOK")
    env = {"TOK": "tok-value"}
    b = config.board_from(settings, environ=env)
    assert isinstance(b, board.Board)
    assert b.base_url == "http://example.com"
    assert b.agent == "agent-a"


def test_token_returns_value():
    settings = config.Settings(board_url="http://x", agent="a", token_env="TOK")
    assert config.token(settings, environ={"TOK": "abc"}) == "abc"


def test_defaults_environ_os_environ():
    # smoke: load reads os.environ? Just ensure no crash when nothing set -> raises ConfigError
    # Use a clean environ copy
    try:
        config.load(environ={})
    except config.ConfigError:
        pass
