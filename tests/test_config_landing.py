import json
import os
import tempfile

from superleader import config


def _tmp_file(content):
    fd, path = tempfile.mkstemp(suffix=".json")
    with os.fdopen(fd, "w", encoding="utf-8") as handle:
        handle.write(content)
    return path


def test_landing_settings_from_file():
    path = _tmp_file(json.dumps({
        "board_url": "http://example.com",
        "agent": "agent-a",
        "landing_queue_path": "/tmp/queue.json",
        "main_branch": "develop",
        "test_timeout": 120,
    }))
    try:
        s = config.load(environ={}, path=path)
        assert s.landing_queue_path == "/tmp/queue.json"
        assert s.main_branch == "develop"
        assert s.test_timeout == 120.0
    finally:
        os.remove(path)


def test_landing_queue_alias_key():
    path = _tmp_file(json.dumps({
        "board_url": "http://example.com",
        "agent": "agent-a",
        "landing_queue": "/tmp/q2.json",
    }))
    try:
        s = config.load(environ={}, path=path)
        assert s.landing_queue_path == "/tmp/q2.json"
    finally:
        os.remove(path)


def test_env_overrides_file():
    path = _tmp_file(json.dumps({
        "board_url": "http://example.com",
        "agent": "agent-a",
        "landing_queue_path": "/tmp/file-q.json",
        "main_branch": "file-main",
        "test_timeout": 10,
    }))
    env = {
        "SUPERLEADER_BOARD_URL": "http://example.com",
        "SUPERLEADER_AGENT": "agent-a",
        "SUPERLEADER_LANDING_QUEUE": "/tmp/env-q.json",
        "SUPERLEADER_MAIN_BRANCH": "env-main",
        "SUPERLEADER_TEST_TIMEOUT": "20",
    }
    try:
        s = config.load(environ=env, path=path)
        assert s.landing_queue_path == "/tmp/env-q.json"
        assert s.main_branch == "env-main"
        assert s.test_timeout == 20.0
    finally:
        os.remove(path)


def test_non_numeric_test_timeout_raises():
    env = {
        "SUPERLEADER_BOARD_URL": "http://example.com",
        "SUPERLEADER_AGENT": "agent-a",
        "SUPERLEADER_TEST_TIMEOUT": "not-a-number",
    }
    try:
        config.load(environ=env)
    except config.ConfigError as exc:
        assert "SUPERLEADER_TEST_TIMEOUT" in str(exc)
    else:
        raise AssertionError("expected ConfigError")


def test_defaults_absent():
    s = config.load(environ={
        "SUPERLEADER_BOARD_URL": "http://example.com",
        "SUPERLEADER_AGENT": "agent-a",
    })
    assert s.landing_queue_path is None
    assert s.main_branch == "main"
    assert s.test_timeout == 300.0


def test_settings_defaults():
    s = config.Settings()
    assert s.landing_queue_path is None
    assert s.main_branch == "main"
    assert s.test_timeout == 300.0
