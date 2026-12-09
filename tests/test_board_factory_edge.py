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
import sqlite3
import subprocess
import sys
import types
import urllib.request

import pytest

from superleader import board, board_factory, config, github_board, sqlite_board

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


# -- sqlite path ----------------------------------------------------------


def test_sqlite_path_defaults_when_nothing_is_set():
    assert board_factory._sqlite_path(None) == DEFAULT_DB
    assert board_factory._sqlite_path(Settings()) == DEFAULT_DB
    assert board_factory._sqlite_path(Settings(db_path="", path=None)) == DEFAULT_DB


def test_sqlite_path_skips_a_board_url_whatever_case_its_scheme_is_written_in():
    """Found a bug: only a lowercase "http" was treated as a URL.

    A settings file whose ``board_url`` read "HTTP://board.example/api" made
    the factory try to open a database file with that name instead of using
    the default path.
    """
    assert board_factory._sqlite_path(Settings(board_url="http://board.example/api")) == DEFAULT_DB
    assert board_factory._sqlite_path(Settings(board_url="HTTP://board.example/api")) == DEFAULT_DB
    assert board_factory._sqlite_path(Settings(board_url="Https://board.example/api")) == DEFAULT_DB
    # A plain path is still a path.
    assert board_factory._sqlite_path(Settings(board_url="/srv/board.db")) == "/srv/board.db"


def test_sqlite_path_keeps_windows_paths_intact():
    windows = r"C:\Users\me\.superleader\board.db"
    assert board_factory._sqlite_path(Settings(db_path=windows)) == windows
    assert board_factory._sqlite_path(Settings(db_path="C:/Users/me/.superleader/board.db")) == (
        "C:/Users/me/.superleader/board.db"
    )
    # A windows board_url is a path, not a URL, so it stays usable.
    assert board_factory._sqlite_path(Settings(board_url=r"C:\srv\board.db")) == r"C:\srv\board.db"


def test_sqlite_path_hands_non_text_values_to_the_backend_untouched():
    # A pathlib path or bytes is a legal path for the sqlite backend; the
    # factory must not flatten it into a repr.
    from pathlib import Path

    path = Path("/tmp/board.db")
    assert board_factory._sqlite_path(Settings(db_path=path)) == path
    assert board_factory._sqlite_path(Settings(db_path=b"/tmp/board.db")) == b"/tmp/board.db"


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


# -- sqlite build ---------------------------------------------------------


def test_sqlite_build_uses_the_configured_path(tmp_path):
    db_path = str(tmp_path / "nested" / "board.db")
    built = board_factory.build(Settings(backend="sqlite", db_path=db_path, agent="a"), environ={})
    assert isinstance(built, sqlite_board.SqliteBoard)
    assert built.db_path == db_path
    assert built.rows() == []


def test_sqlite_build_passes_the_path_to_a_args_only_backend(tmp_path, monkeypatch):
    """Found a bug: an ``*args``/``**kwargs`` sqlite class got no path at all.

    Such a class exposes no named parameters for the factory to match, so the
    empty keyword call succeeded first and the backend quietly used some other
    file; the path now goes over positionally.
    """
    monkeypatch.setitem(
        sys.modules,
        "superleader.sqlite_board",
        fake_module("superleader.sqlite_board", SqliteBoard=RecordingBoard),
    )
    db_path = str(tmp_path / "board.db")
    built = board_factory.build(Settings(backend="sqlite", db_path=db_path, agent="a"), environ={})
    assert isinstance(built, RecordingBoard)
    assert built.args[0] == db_path


def test_sqlite_build_accepts_the_memory_boundary(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    built = board_factory.build(Settings(backend="sqlite", db_path=":memory:", agent="a"), environ={})
    assert built.db_path == ":memory:"
    assert built.rows() == []
    assert not (tmp_path / DEFAULT_DB).exists()


def test_sqlite_build_default_path_sits_under_the_working_directory(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    built = board_factory.build(Settings(backend="sqlite", agent="a"), environ={})
    assert built.db_path == DEFAULT_DB
    assert (tmp_path / DEFAULT_DB).exists()


@pytest.mark.parametrize("bad_path", [5, ["/tmp/a.db"], {"db": 1}, True, 0.5])
def test_sqlite_build_with_an_unusable_path_falls_back_to_the_default(tmp_path, monkeypatch, bad_path):
    # A path of the wrong type cannot be opened; the factory falls back to the
    # default database instead of raising, so a wake keeps running.
    monkeypatch.chdir(tmp_path)
    built = board_factory.build(Settings(backend="sqlite", db_path=bad_path, agent="a"), environ={})
    assert built.db_path == DEFAULT_DB


def test_sqlite_build_with_a_unicode_path(tmp_path):
    db_path = str(tmp_path / ("board-%s.db" % UNICODE))
    built = board_factory.build(Settings(backend="sqlite", db_path=db_path, agent=UNICODE), environ={})
    assert built.db_path == db_path
    assert built.rows() == []


def test_sqlite_build_with_a_windows_style_path(tmp_path, monkeypatch):
    # A windows path is handed over exactly as it was written: the factory
    # neither rewrites the separators nor refuses the path.
    monkeypatch.chdir(tmp_path)
    windows = r".superleader\board.db"
    built = board_factory.build(Settings(backend="sqlite", db_path=windows, agent="a"), environ={})
    assert built.db_path == windows
    assert built.rows() == []


def test_injected_sqlite_failure_is_not_swallowed_into_an_empty_board(tmp_path, monkeypatch):
    # An injected database failure surfaces to the caller: the factory does
    # not quietly hand back a hosted board that would read the wrong data.
    def broken_connect(*args, **kwargs):
        raise sqlite3.OperationalError("unable to open database file")

    db_path = str(tmp_path / "board.db")
    monkeypatch.setattr(sqlite3, "connect", broken_connect)
    with pytest.raises(sqlite3.OperationalError):
        board_factory.build(Settings(backend="sqlite", db_path=db_path), environ={})
    monkeypatch.undo()
    built = board_factory.build(Settings(backend="sqlite", db_path=db_path), environ={})
    assert built.db_path == db_path


def test_injected_import_failure_falls_back_to_the_hosted_board(monkeypatch):
    # A backend module that cannot be imported (a missing file, a broken
    # install) leaves the kit on the hosted board, as the module docstring
    # promises.
    def no_import(name, *args, **kwargs):
        raise OSError("cannot read module %s" % name)

    monkeypatch.setattr(importlib, "import_module", no_import)
    built = board_factory.build(
        Settings(backend="sqlite", board_url="http://board.example/api", agent="a"), environ={}
    )
    assert isinstance(built, board.Board)
    assert built.base_url == "http://board.example/api"


# -- github build ---------------------------------------------------------


def test_github_build_passes_owner_repo_and_token():
    """Found a bug: every github value the factory worked out was dropped.

    The github backend class takes ``*args``/``**kwargs``, so the factory's
    signature match found no named parameters and called it with nothing at
    all, losing the owner, the repo, the token and the transport.
    """
    built = board_factory.build(
        Settings(backend="github", owner="own", repo="rep", agent="a", token_env=TOKEN_ENV),
        environ={TOKEN_ENV: TOKEN},
    )
    assert isinstance(built, github_board.GithubBoard)
    assert built.owner == "own"
    assert built.repo == "rep"
    assert built.token == TOKEN


def test_github_build_reads_owner_and_repo_from_the_board_url():
    """Found a bug: owner and repo parsed out of settings never reached the board.

    A ``board_url`` naming a github repository, or a ``repo`` written as
    ``owner/repo``, was parsed and then thrown away by the same empty call the
    previous test describes.
    """
    built = board_factory.build(
        Settings(backend="github", board_url="https://github.com/own/rep", token_env=TOKEN_ENV),
        environ={TOKEN_ENV: TOKEN},
    )
    assert built.owner == "own"
    assert built.repo == "rep"
    assert built.token == TOKEN
    # A repo given as owner/repo names both halves.
    built = board_factory.build(
        Settings(backend="github", repo="own/rep", token_env=TOKEN_ENV),
        environ={TOKEN_ENV: TOKEN},
    )
    assert built.owner == "own"
    assert built.repo == "rep"


def test_github_build_keeps_the_injected_transport():
    """Found a bug: the injected transport was dropped for github backends.

    The github board fell back to its default urllib transport, so a caller
    that injected one (tests, offline runs) silently went to the network.
    """
    seen = []

    def transport(method, url, headers, body):
        seen.append((method, url))
        return 200, b"[]", {}

    built = board_factory.build(
        Settings(backend="github", owner="own", repo="rep"), environ={}, transport=transport
    )
    assert built.transport is transport
    # The github board reaches the issues endpoint through the injected
    # transport, which proves no real network was used.
    assert built.rows() == []
    # It is the paged board now, so the first call also asks for the first
    # page explicitly while keeping the issues endpoint.
    assert seen[0][1].split("?", 1)[0].endswith("/repos/own/rep/issues")
    assert "per_page=" in seen[0][1] and "page=1" in seen[0][1]


def test_github_build_never_stores_the_token_where_an_owner_belongs():
    """Found a bug: with no owner and no repo the token was handed over as one.

    The factory's positional guesses put the token where an owner belongs, so
    a token would have travelled in a github API path.
    """
    built = board_factory.build(
        Settings(backend="github", token_env=TOKEN_ENV), environ={TOKEN_ENV: TOKEN}
    )
    assert built.owner == ""
    assert built.repo == ""
    assert built.token == TOKEN


def test_github_build_without_owner_and_repo_still_gets_its_token():
    """Found a bug: a repo given as ``owner/repo`` kept only its last half.

    The owner split out of the slug was dropped along with everything else,
    so the board was built pointing at the wrong repository.
    """
    built = board_factory.build(
        Settings(backend="github", repo="own/rep", token_env=TOKEN_ENV),
        environ={TOKEN_ENV: TOKEN},
    )
    assert built.token == TOKEN
    assert built.owner == "own"


def test_github_build_keeps_unicode_owner_and_repo():
    """Found a bug: unicode owner and repo names never reached the board."""
    built = board_factory.build(
        Settings(backend="github", owner=UNICODE, repo=UNICODE), environ={}
    )
    assert built.owner == UNICODE
    assert built.repo == UNICODE


def test_github_build_calls_nothing_at_build_time():
    """Found a bug: the values the factory parsed were simply not handed over."""
    built = board_factory.build(
        Settings(backend="github", owner="own", repo="rep"), environ={}, transport=caught_transport
    )
    assert built.owner == "own"


def test_github_build_falls_back_to_hosted_when_the_module_is_missing(monkeypatch):
    monkeypatch.setattr(board_factory, "_try_import", lambda name: None)
    built = board_factory.build(
        Settings(backend="github", board_url="http://board.example/api", agent="a"), environ={}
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
    for name in ("nope", "my backend!", LONG, "os", "superleader.sqlite_board"):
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