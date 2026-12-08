"""Edge-case tests for superleader.config with messy real-world input.

Categories pinned here: empty and missing input, wrong types, unicode and
very long strings, Windows-style paths, injected I/O failures (faked, no
network), and boundary values. A test that found a bug says so in its
docstring and pins the fixed behaviour.
"""

import builtins
import json

import pytest

from superleader import board, config


def _write(tmp_path, content, name="cfg.json"):
    path = tmp_path / name
    if isinstance(content, bytes):
        path.write_bytes(content)
    else:
        path.write_text(content, encoding="utf-8")
    return path


def _valid():
    return {"board_url": "http://example.com", "agent": "agent-a"}


def test_missing_file_raises_config_error_with_path(tmp_path):
    path = tmp_path / "missing.json"
    with pytest.raises(config.ConfigError) as exc_info:
        config.load(environ={}, path=str(path))
    assert "not found" in str(exc_info.value)
    assert str(path) in str(exc_info.value)


def test_empty_whitespace_and_null_files(tmp_path):
    # An empty or whitespace-only file is invalid JSON; "{}" and "null"
    # contain no settings, so the required board_url is reported missing.
    empty = _write(tmp_path, "", "empty.json")
    with pytest.raises(config.ConfigError) as exc_info:
        config.load(environ={}, path=str(empty))
    assert "invalid JSON" in str(exc_info.value)

    blank = _write(tmp_path, "  \n\t  ", "blank.json")
    with pytest.raises(config.ConfigError) as exc_info:
        config.load(environ={}, path=str(blank))
    assert "invalid JSON" in str(exc_info.value)

    for name, text in (("obj.json", "{}"), ("null.json", "null")):
        path = _write(tmp_path, text, name)
        with pytest.raises(config.ConfigError) as exc_info:
            config.load(environ={}, path=str(path))
        assert "board_url" in str(exc_info.value)


def test_non_object_json_rejected(tmp_path):
    for index, text in enumerate(("[1, 2]", '"text"', "42", "true")):
        path = _write(tmp_path, text, "value%d.json" % index)
        with pytest.raises(config.ConfigError) as exc_info:
            config.load(environ={}, path=str(path))
        assert "JSON object" in str(exc_info.value)


def test_invalid_utf8_raises_config_error(tmp_path):
    """Bug found: bytes that are not UTF-8 raised UnicodeDecodeError from
    the read, instead of the documented ConfigError."""
    path = _write(tmp_path, b'\xff\xfe{"board_url": 1}', "bad.json")
    with pytest.raises(config.ConfigError) as exc_info:
        config.load(environ={}, path=str(path))
    assert "UTF-8" in str(exc_info.value)
    assert str(path) in str(exc_info.value)


def test_bom_prefixed_file_loads(tmp_path):
    """Bug found: a UTF-8 BOM (common from Windows editors) was rejected
    as invalid JSON instead of being tolerated."""
    path = _write(
        tmp_path,
        json.dumps(_valid()).encode("utf-8-sig"),
        "bom.json",
    )
    settings = config.load(environ={}, path=str(path))
    assert settings.board_url == "http://example.com"
    assert settings.agent == "agent-a"


def test_deeply_nested_json_raises_config_error(tmp_path):
    """Bug found: extremely deeply nested JSON raised RecursionError from
    the parser instead of ConfigError."""
    path = _write(tmp_path, "[" * 1000000 + "]" * 1000000, "deep.json")
    with pytest.raises(config.ConfigError) as exc_info:
        config.load(environ={}, path=str(path))
    assert "invalid JSON" in str(exc_info.value)


def test_wrong_typed_file_values_rejected_by_name(tmp_path):
    """Bug found: numbers, lists and booleans in the JSON file were stored
    verbatim (e.g. an int board_url later crashed the board builder)."""
    cases = (
        ({"board_url": 123}, "board_url"),
        ({"board_url": True}, "board_url"),
        ({"agent": 123}, "agent"),
        ({"agent": ["agent-a"]}, "agent"),
        ({"token_env": 123}, "token_env"),
        ({"token_env": ["TOK"]}, "token_env"),
        ({"backend": 123}, "backend"),
        ({"backend": ["sqlite"]}, "backend"),
        ({"events_path": 123}, "events_path"),
        ({"db_path": {"nested": 1}}, "db_path"),
        ({"repo": 123}, "repo"),
        ({"owner": False}, "owner"),
    )
    for index, (override, setting) in enumerate(cases):
        data = dict(_valid())
        data.update(override)
        path = _write(tmp_path, json.dumps(data), "case%d.json" % index)
        with pytest.raises(config.ConfigError) as exc_info:
            config.load(environ={}, path=str(path))
        assert setting in str(exc_info.value)


def test_wrong_typed_environ_values_rejected_by_name():
    """Bug found: wrong-typed environ values were stored verbatim or
    coerced with str(), hiding the mistake until much later."""
    base = {
        "SUPERLEADER_BOARD_URL": "http://example.com",
        "SUPERLEADER_AGENT": "agent-a",
    }
    cases = (
        ({"SUPERLEADER_BOARD_URL": 123}, "board_url"),
        ({"SUPERLEADER_AGENT": ["agent-a"]}, "agent"),
        ({"SUPERLEADER_TOKEN_ENV": {"name": "TOK"}}, "token_env"),
        ({"SUPERLEADER_BACKEND": []}, "backend"),
        ({"SUPERLEADER_EVENTS": 123}, "events_path"),
        ({"SUPERLEADER_DB_PATH": ["board.db"]}, "db_path"),
        ({"SUPERLEADER_REPO": 123}, "repo"),
        ({"SUPERLEADER_OWNER": [123]}, "owner"),
    )
    for override, setting in cases:
        env = dict(base)
        env.update(override)
        with pytest.raises(config.ConfigError) as exc_info:
            config.load(environ=env)
        assert setting in str(exc_info.value)


def test_whitespace_only_required_values_are_missing(tmp_path):
    """Bug found: a board_url/agent of only whitespace counted as present
    and was handed to the board builder unchanged."""
    with pytest.raises(config.ConfigError) as exc_info:
        config.load(
            environ={
                "SUPERLEADER_BOARD_URL": "   ",
                "SUPERLEADER_AGENT": "agent-a",
            }
        )
    assert "board_url" in str(exc_info.value)

    path = _write(
        tmp_path,
        json.dumps({"board_url": "http://example.com", "agent": " \t\n"}),
    )
    with pytest.raises(config.ConfigError) as exc_info:
        config.load(environ={}, path=str(path))
    assert "agent" in str(exc_info.value)


def test_padded_scalar_values_are_stripped():
    settings = config.load(
        environ={
            "SUPERLEADER_BOARD_URL": "  http://example.com  ",
            "SUPERLEADER_AGENT": "  agent-a  ",
            "SUPERLEADER_TOKEN_ENV": "  TOK  ",
        }
    )
    assert settings.board_url == "http://example.com"
    assert settings.agent == "agent-a"
    assert settings.token_env == "TOK"


def test_unicode_and_very_long_values_preserved(tmp_path):
    long_url = "http://example.com/" + "a" * 100000
    path = _write(
        tmp_path,
        json.dumps(
            {
                "board_url": long_url,
                "agent": "agent-\U0001f600-\u00fc-\u4e2d",
            },
            ensure_ascii=False,
        ),
    )
    settings = config.load(environ={}, path=str(path))
    assert settings.board_url == long_url
    assert len(settings.board_url) == 100019
    assert settings.agent == "agent-\U0001f600-\u00fc-\u4e2d"


def test_windows_style_paths_preserved(tmp_path):
    path = _write(
        tmp_path,
        json.dumps(
            {
                **_valid(),
                "db_path": r"C:\data\board.db",
                "events_path": r"D:\data\events.json",
            }
        ),
    )
    settings = config.load(environ={}, path=str(path))
    assert settings.db_path == r"C:\data\board.db"
    assert settings.sqlite_path == r"C:\data\board.db"
    assert settings.events_path == r"D:\data\events.json"

    settings = config.load(
        environ={
            "SUPERLEADER_BACKEND": "sqlite",
            "SUPERLEADER_DB_PATH": r"E:\data\board.db",
            "SUPERLEADER_EVENTS": r"E:\data\events.json",
        }
    )
    assert settings.db_path == r"E:\data\board.db"
    assert settings.events_path == r"E:\data\events.json"


def test_windows_style_missing_path_reported_verbatim():
    with pytest.raises(config.ConfigError) as exc_info:
        config.load(environ={}, path=r"C:\data\missing.json")
    assert r"C:\data\missing.json" in str(exc_info.value)


def test_injected_open_failure_becomes_config_error(monkeypatch, tmp_path):
    target = _write(tmp_path, json.dumps(_valid()))
    real_open = builtins.open

    def fake_open(file, *args, **kwargs):
        if str(file) == str(target):
            raise OSError("simulated disk failure")
        return real_open(file, *args, **kwargs)

    monkeypatch.setattr(builtins, "open", fake_open)
    with pytest.raises(config.ConfigError) as exc_info:
        config.load(environ={}, path=str(target))
    assert str(target) in str(exc_info.value)


def test_directory_as_config_path_raises_config_error(tmp_path):
    with pytest.raises(config.ConfigError):
        config.load(environ={}, path=str(tmp_path))


def test_wrong_typed_paths_rejected():
    """Bug found: an int/bool path was passed to open() and treated as a
    file descriptor; other wrong types crashed or were silently ignored."""
    env = {
        "SUPERLEADER_BOARD_URL": "http://example.com",
        "SUPERLEADER_AGENT": "agent-a",
    }
    for bad_path in (123, 1, True, False, 0, ["cfg.json"], {"cfg": 1}):
        with pytest.raises(config.ConfigError) as exc_info:
            config.load(environ=dict(env), path=bad_path)
        assert "path" in str(exc_info.value)


def test_wrong_typed_config_env_value_rejected():
    """Bug found: a non-path SUPERLEADER_CONFIG value reached open()."""
    with pytest.raises(config.ConfigError) as exc_info:
        config.load(
            environ={
                "SUPERLEADER_CONFIG": 123,
                "SUPERLEADER_BOARD_URL": "http://example.com",
                "SUPERLEADER_AGENT": "agent-a",
            }
        )
    assert "path" in str(exc_info.value)


def test_path_with_null_byte_raises_config_error():
    """Bug found: an embedded null byte raised ValueError from open()
    instead of ConfigError."""
    with pytest.raises(config.ConfigError) as exc_info:
        config.load(environ={}, path="bad\x00cfg.json")
    assert "cannot read config file" in str(exc_info.value)


def test_empty_string_path_means_no_file():
    settings = config.load(
        environ={
            "SUPERLEADER_BOARD_URL": "http://example.com",
            "SUPERLEADER_AGENT": "agent-a",
            "SUPERLEADER_CONFIG": "",
        },
        path="",
    )
    assert settings.agent == "agent-a"


def test_wrong_typed_environ_does_not_crash_load():
    """Bug found: a non-mapping environ raised AttributeError from .get
    instead of the documented ConfigError for the missing setting."""
    for bad_env in (123, "SUPERLEADER_BOARD_URL=http://example.com", [], ["X"], object()):
        with pytest.raises(config.ConfigError) as exc_info:
            config.load(environ=bad_env)
        assert "board_url" in str(exc_info.value)


def test_load_accepts_mapping_without_get():
    """Bug found: a mapping with __getitem__/__contains__ but no .get
    crashed load() with AttributeError."""

    class GetItemOnly:
        def __init__(self, values):
            self._values = values

        def __contains__(self, key):
            return key in self._values

        def __getitem__(self, key):
            return self._values[key]

    env = GetItemOnly(
        {
            "SUPERLEADER_BOARD_URL": "http://example.com",
            "SUPERLEADER_AGENT": "agent-a",
        }
    )
    settings = config.load(environ=env)
    assert settings.board_url == "http://example.com"
    assert settings.agent == "agent-a"


def test_load_present_none_environ_values():
    with pytest.raises(config.ConfigError) as exc_info:
        config.load(
            environ={
                "SUPERLEADER_BOARD_URL": None,
                "SUPERLEADER_AGENT": "agent-a",
            }
        )
    assert "board_url" in str(exc_info.value)

    settings = config.load(
        environ={
            "SUPERLEADER_BOARD_URL": "http://example.com",
            "SUPERLEADER_AGENT": "agent-a",
            "SUPERLEADER_TOKEN_ENV": None,
        }
    )
    assert settings.token_env == "SUPERLEADER_TOKEN"


def test_token_unset_name_falls_back_to_default():
    """Bug found: token_env of None/"" looked up that empty key (or
    crashed for a missing settings object) instead of using the default
    variable name that load() documents."""
    env = {"SUPERLEADER_TOKEN": "tok-value"}
    assert config.token(config.Settings(token_env=None), environ=dict(env)) == "tok-value"
    assert config.token(config.Settings(token_env=""), environ=dict(env)) == "tok-value"
    assert config.token(config.Settings(token_env="   "), environ=dict(env)) == "tok-value"
    assert config.token(None, environ=dict(env)) == "tok-value"


def test_token_name_whitespace_is_stripped():
    """Bug found: a padded token_env name missed the real variable."""
    settings = config.Settings(token_env="  TOK  ")
    assert config.token(settings, environ={"TOK": "tok-value"}) == "tok-value"


def test_token_wrong_typed_name_raises_config_error():
    """Bug found: an unhashable token_env ([], {}) crashed token() with
    TypeError instead of ConfigError."""
    for bad_name in (123, True, [], {}, ["TOK"]):
        with pytest.raises(config.ConfigError) as exc_info:
            config.token(config.Settings(token_env=bad_name), environ={})
        assert "token_env" in str(exc_info.value)


def test_token_wrong_typed_or_failing_environ_raises_config_error():
    """Bug found: an environ whose .get raises propagated that failure
    raw instead of the documented ConfigError naming the variable."""
    settings = config.Settings(token_env="TOK")
    for bad_env in (123, "TOK=tok-value", [], object()):
        with pytest.raises(config.ConfigError) as exc_info:
            config.token(settings, environ=bad_env)
        assert "TOK" in str(exc_info.value)

    class RaisingGet(dict):
        def get(self, key, default=None):
            raise RuntimeError("simulated environ failure")

    with pytest.raises(config.ConfigError) as exc_info:
        config.token(settings, environ=RaisingGet(TOK="tok-value"))
    assert "TOK" in str(exc_info.value)


def test_token_missing_or_empty_names_variable():
    settings = config.Settings(token_env="MY_TOKEN")
    for env in ({}, {"MY_TOKEN": ""}, {"MY_TOKEN": None}):
        with pytest.raises(config.ConfigError) as exc_info:
            config.token(settings, environ=env)
        assert "MY_TOKEN" in str(exc_info.value)


def test_backend_boundary_values(tmp_path):
    # Case/whitespace are normalised; sqlite needs no hosted settings.
    settings = config.load(environ={"SUPERLEADER_BACKEND": " SQLITE "})
    assert settings.backend == "sqlite"
    assert settings.board_url == ""

    # An empty backend behaves as hosted (the previous default branch).
    settings = config.load(
        environ={
            "SUPERLEADER_BACKEND": "",
            "SUPERLEADER_BOARD_URL": "http://example.com",
            "SUPERLEADER_AGENT": "agent-a",
        }
    )
    assert settings.backend == ""

    path = _write(tmp_path, json.dumps({**_valid(), "backend": None}))
    assert config.load(environ={}, path=str(path)).backend == "hosted"

    path = _write(
        tmp_path,
        json.dumps({**_valid(), "backend": "unknown-backend"}),
        "unknown.json",
    )
    assert config.load(environ={}, path=str(path)).backend == "unknown-backend"


def test_board_from_wrong_environ_and_fake_transport():
    settings = config.Settings(
        board_url="http://example.com", agent="agent-a", token_env="TOK"
    )
    # A wrong-typed environ must not crash board construction.
    built = config.board_from(settings, environ=123)
    assert isinstance(built, board.Board)
    assert built.base_url == "http://example.com"
    assert built.agent == "agent-a"

    def fake_transport(method, url, headers, body):
        raise AssertionError("transport must not be called during construction")

    built = config.board_from(
        settings, environ={"TOK": "tok-value"}, transport=fake_transport
    )
    assert built.transport is fake_transport
