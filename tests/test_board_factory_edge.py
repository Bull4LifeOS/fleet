"""Edge-case tests for :mod:`superleader.board_factory`.

A new user writes messy settings: an empty board, no file at all, unicode
titles and paths, Windows paths, numbers where text belongs, and a backend
module that will not import. These tests pin what the factory does with that
input so a lead agent running the kit never crashes on a user's repository.

No test here touches the network: every backend the factory builds is handed
an injected transport (or none at all), and the I/O, import and database
failures are injected with fakes.
"""

import importlib
import os
import subprocess
import sys
import types
import urllib.request

import pytest

from superleader import board, board_factory, config

UNICODE = "\u00fcn\u00efc\u00f8d\u00e9-\u65e5\u672c\u8a9e-\U0001f680"
LONG = "x" * 5000
DEFAULT_DB = ".superleader/board.db"
# The env var name a settings file points at, and a stand-in value for the
# token it holds: never a real one.
TOKEN_ENV = "SUPERLEADER_TEST_TOKEN"
TOKEN = "sentinel-token-value-do-not-leak"


class Settings:
    """A settings stand-in: a test sets only the attributes it cares about.

    The real :class:`superleader.config.Settings` always carries every field,
    so a hand-built object like this stands in for a half-written one and
    keeps the tests honest about which attributes the factory really reads.
    """

    def __init__(self, **attrs):
        for name, value in attrs.items():
            setattr(self, name, value)


class RaisingEnv:
    """An environment whose every lookup fails, as a broken OS one might."""

    def get(self, name):
        raise OSError("environment unavailable")


class NoGetEnv:
    """An environment object with no ``get`` at all."""


class Exploding:
    """A board class that cannot be built, for the fallback tests."""

    def __init__(self, *args, **kwargs):
        raise RuntimeError("this backend refuses to be built")


class RecordingBoard:
    """A ``*args``/``**kwargs`` backend that records what it was handed."""

    def __init__(self, *args, **kwargs):
        self.args = args
        self.kwargs = kwargs


def fake_module(name, **attrs):
    """Build a throwaway module object holding ``attrs``."""
    mod = types.ModuleType(name)
    for attr_name, value in attrs.items():
        setattr(mod, attr_name, value)
    return mod


def caught_transport(*args, **kwargs):
    """A transport that must never run: building a board talks to nobody."""
    raise AssertionError("the factory must not touch the network")


# -- backend name ---------------------------------------------------------


def test_backend_name_missing_settings_is_hosted():
    assert board_factory._backend_name(None) == "hosted"
    assert board_factory._backend_name(object()) == "hosted"
    assert board_factory._backend_name(Settings()) == "hosted"


def test_backend_name_normalises_case_and_surrounding_space():
    assert board_factory._backend_name(Settings(backend="  SQLite \n")) == "sqlite"
    assert board_factory._backend_name(Settings(backend="GitHub")) == "github"
    # An explicitly empty name stays empty; build() reads that as hosted.
    assert board_factory._backend_name(Settings(backend="")) == ""
    assert board_factory._backend_name(Settings(backend=None)) == "hosted"


def test_backend_name_reads_the_alternate_spellings():
    assert board_factory._backend_name(Settings(boardBackend="sqlite")) == "sqlite"
    assert board_factory._backend_name(Settings(backend_name="github")) == "github"
    assert board_factory._backend_name(Settings(board_backend="  Db ")) == "db"


@pytest.mark.parametrize("raw", [["sqlite"], {"backend": "sqlite"}, b"sqlite", 7, 3.5, ()])
def test_backend_name_of_a_wrong_type_falls_back_to_hosted(raw):
    # A number, a list, a dict or bytes is not a backend name: the factory
    # turns it into an unknown name and so builds the hosted board instead of
    # raising.
    name = board_factory._backend_name(Settings(backend=raw))
    assert isinstance(name, str)
    built = board_factory.build(Settings(backend=raw, board_url="http://board.example/api", agent="a"), environ={})
    assert isinstance(built, board.Board)


def test_backend_name_of_unicode_and_very_long_values_does_not_crash():
    assert board_factory._backend_name(Settings(backend=UNICODE)) == UNICODE.lower()
    name = board_factory._backend_name(Settings(backend=LONG))
    assert len(name) == len(LONG)
    built = board_factory.build(
        Settings(backend=UNICODE, board_url="http://board.example/" + UNICODE, agent=UNICODE), environ={}
    )
    assert isinstance(built, board.Board)
    assert built.base_url == "http://board.example/" + UNICODE


# -- github owner/repo parsing --------------------------------------------


def test_parse_github_with_no_settings_has_no_owner_and_no_repo():
    assert board_factory._parse_github(None) == (None, None)
    assert board_factory._parse_github(Settings()) == (None, None)


@pytest.mark.parametrize(
    "url, expected",
    [
        ("https://github.com/own/rep", ("own", "rep")),
        ("https://github.com/own/rep/", ("own", "rep")),
        ("https://github.com/own/rep.git", ("own", "rep.git")),
        ("https://github.com/own/rep/issues", ("own", "rep")),
        ("https://github.com", (None, None)),
        ("github.com/own/rep", ("own", "rep")),
        ("own/rep", ("own", "rep")),
        ("", (None, None)),
    ],
)
def test_parse_github_reads_owner_and_repo_from_a_url(url, expected):
    assert board_factory._parse_github(Settings(board_url=url)) == expected


def test_parse_github_splits_a_repo_given_as_owner_repo():
    assert board_factory._parse_github(Settings(repo="own/rep")) == ("own", "rep")
    # Only the part before the first slash is the owner; nothing invents one.
    assert board_factory._parse_github(Settings(repo="own/")) == ("own", "")
    assert board_factory._parse_github(Settings(repo="rep")) == (None, "rep")


def test_parse_github_ignores_a_windows_path():
    assert board_factory._parse_github(Settings(board_url=r"C:\repos\own\rep")) == (None, None)
    # A unix-style path is indistinguishable from the owner/repo shorthand the
    # parser also accepts, so it is read as one: best effort, never a crash.
    assert board_factory._parse_github(Settings(board_url="/srv/board.db")) == ("srv", "board.db")


def test_parse_github_keeps_unicode_and_very_long_names():
    assert board_factory._parse_github(Settings(owner=UNICODE, repo=UNICODE)) == (UNICODE, UNICODE)
    owner, repo = board_factory._parse_github(Settings(board_url="https://github.com/%s/%s" % (UNICODE, LONG)))
    assert owner == UNICODE
    assert repo == LONG


# -- hosted ---------------------------------------------------------------


def test_hosted_is_the_default_backend():
    built = board_factory.build(Settings(board_url="http://board.example/api", agent="a"), environ={})
    assert isinstance(built, board.Board)
    assert built.base_url == "http://board.example/api"
    assert built.agent == "a"


def test_hosted_board_url_of_a_wrong_type_is_turned_into_text():
    """Found a bug: a ``board_url`` that is not text crashed the factory.

    A JSON settings file can hold a number or a list under ``board_url``, and
    the hosted board client raised AttributeError on it instead of building a
    board.
    """
    built = board_factory.build(Settings(board_url=42, agent="a"), environ={})
    assert isinstance(built, board.Board)
    assert built.base_url == "42"
    built = board_factory.build(Settings(board_url=["http://board.example/api"], agent="a"), environ={})
    assert isinstance(built, board.Board)
    assert isinstance(built.base_url, str)


def test_hosted_build_tolerates_a_missing_url_and_agent():
    built = board_factory.build(Settings(), environ={})
    assert isinstance(built, board.Board)
    assert built.base_url == ""
    assert built.agent is None


def test_hosted_build_keeps_the_injected_transport():
    seen = []

    def transport(method, url, headers, body):
        seen.append((method, url))
        return 200, b'{"tasks": []}', {}

    built = board_factory.build(
        Settings(board_url="http://board.example/api", agent="a"), environ={}, transport=transport
    )
    assert built.transport is transport
    # The wired transport is really the one the board calls: no network here.
    assert built.rows() == []
    assert seen and seen[0][0] == "GET"


def test_hosted_build_calls_nothing_at_build_time():
    built = board_factory.build(
        Settings(board_url="http://board.example/api", agent="a"), environ={}, transport=caught_transport
    )
    assert isinstance(built, board.Board)


def test_hosted_token_comes_from_the_named_environment_variable():
    settings = Settings(board_url="http://board.example/api", agent="a", token_env=TOKEN_ENV)
    assert board_factory.build(settings, environ={TOKEN_ENV: TOKEN}).token == TOKEN
    # A missing or misnamed variable leaves the board without a token.
    assert board_factory.build(settings, environ={}).token is None


def test_build_tolerates_an_environment_of_the_wrong_shape():
    settings = Settings(board_url="http://board.example/api", agent="a", token_env=TOKEN_ENV)
    for environ in ({}, RaisingEnv(), NoGetEnv(), "not-a-mapping", 42):
        built = board_factory.build(settings, environ=environ)
        assert isinstance(built, board.Board)
        assert built.token is None
    # Leaving the environment out entirely is allowed too.
    assert isinstance(board_factory.build(settings), board.Board)


# -- github build ---------------------------------------------------------


@pytest.mark.parametrize("alias", ["github", "gh", "issues", "github_issues", "github-issues", "GitHub"])
def test_every_github_alias_builds_the_hosted_board(alias):
    """The GitHub board was retired (row t_26122004400040480d): the aliases fall back to the hosted board."""
    built = board_factory.build(
        Settings(backend=alias, board_url="http://board.example/api", agent="a", owner="own", repo="rep"), environ={}
    )
    assert isinstance(built, board.Board)
    assert built.base_url == "http://board.example/api"


@pytest.mark.parametrize("alias", ["sqlite", "sqlite3", "local", "file", "db", "database", "SQLite"])
def test_every_sqlite_alias_builds_the_hosted_board(alias):
    """The sqlite board was retired (row t_261221110618d35259): the aliases fall back to the hosted board.

    superleader.sqlite_board is deleted (tests/retired_modules.txt), so every
    sqlite alias builds the hosted board from the same settings -- red if a
    sqlite branch that does not fall back is ever re-added.
    """
    built = board_factory.build(
        Settings(backend=alias, db_path="board.db", agent="a", board_url="http://board.example/api"), environ={}
    )
    assert isinstance(built, board.Board)
    assert built.base_url == "http://board.example/api"


def test_github_build_calls_nothing_at_build_time():
    built = board_factory.build(
        Settings(backend="github", owner="own", repo="rep", board_url="http://board.example/api"),
        environ={},
        transport=caught_transport,
    )
    assert isinstance(built, board.Board)


# -- unknown backends and the aliases -------------------------------------


def test_unknown_backend_module_is_imported_and_its_class_built(monkeypatch):
    monkeypatch.setitem(
        sys.modules, "superleader.zztop_board", fake_module("superleader.zztop_board", ZzBoard=RecordingBoard)
    )
    built = board_factory.build(
        Settings(backend="zztop", board_url="http://board.example/api", agent="a"), environ={}
    )
    assert type(built) is RecordingBoard


def test_unknown_backend_falls_back_to_hosted_when_its_class_cannot_be_built(monkeypatch):
    monkeypatch.setitem(
        sys.modules, "superleader.zztop_board", fake_module("superleader.zztop_board", ZzBoard=Exploding)
    )
    built = board_factory.build(
        Settings(backend="zztop", board_url="http://board.example/api", agent="a"), environ={}
    )
    assert isinstance(built, board.Board)


def test_unknown_backend_name_falls_back_to_hosted():
    for name in ("nope", "my backend!", LONG, "os", "superleader.retired_board"):
        built = board_factory.build(
            Settings(backend=name, board_url="http://board.example/api", agent="a"), environ={}
        )
        assert isinstance(built, board.Board)


def test_every_convenience_alias_is_the_same_build_function():
    for alias in (
        "board_from",
        "make",
        "make_board",
        "create",
        "get_board",
        "factory",
        "for_settings",
    ):
        assert getattr(board_factory, alias) is board_factory.build
    # config.board_from still routes through the same factory.
    settings = config.Settings(board_url="http://board.example/api", agent="a", token_env=TOKEN_ENV)
    built = config.board_from(settings, environ={TOKEN_ENV: TOKEN})
    assert isinstance(built, board.Board)
    assert built.token == TOKEN


# -- wrong types, very long values, empty everything ----------------------


@pytest.mark.parametrize("settings", [None, {}, [], 42, "settings", object()])
def test_build_with_a_settings_object_of_the_wrong_type_does_not_crash(settings):
    built = board_factory.build(settings, environ={})
    assert isinstance(built, board.Board)


def test_build_with_very_long_values_does_not_crash(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    built = board_factory.build(
        Settings(
            backend=LONG,
            board_url="http://board.example/" + LONG,
            agent=LONG,
            db_path=str(tmp_path / (LONG + ".db")),
        ),
        environ={},
    )
    assert isinstance(built, board.Board)
    assert built.base_url.endswith(LONG)


def test_build_of_every_empty_string_setting_is_hosted(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    built = board_factory.build(Settings(backend="", board_url="", agent="", db_path=""), environ={})
    assert isinstance(built, board.Board)
    assert not (tmp_path / DEFAULT_DB).exists()


def test_build_never_spawns_a_subprocess(monkeypatch):
    # Building a backend is pure Python: no shell, no subprocess, for any of
    # the three backends.
    def no_subprocess(*args, **kwargs):
        raise AssertionError("the factory must not spawn a subprocess")

    monkeypatch.setattr(subprocess, "Popen", no_subprocess)
    monkeypatch.setattr(subprocess, "run", no_subprocess)
    monkeypatch.setattr(os, "system", no_subprocess)
    for settings in (
        Settings(board_url="http://board.example/api", agent="a"),
        Settings(backend="sqlite", db_path=":memory:"),
        Settings(backend="github", owner="own", repo="rep"),
    ):
        built = board_factory.build(settings, environ={})
        assert built is not None


def test_build_never_opens_a_network_connection(monkeypatch):
    # Choosing a backend talks to nobody: the network is only ever touched
    # through an injected transport, and building never calls one.
    def no_network(*args, **kwargs):
        raise AssertionError("the factory must not open a connection")

    monkeypatch.setattr(urllib.request, "urlopen", no_network)
    for settings in (
        Settings(board_url="http://board.example/api", agent="a"),
        Settings(backend="sqlite", db_path=":memory:"),
        Settings(backend="github", owner="own", repo="rep"),
    ):
        built = board_factory.build(settings, environ={}, transport=caught_transport)
        assert built is not None