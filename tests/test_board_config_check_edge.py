"""Edge-case tests for superleader.board_config_check.

These pin how the offline check behaves on messy real input: empty and
missing settings, wrong types, unicode and very long strings,
Windows-style paths, and injected failures of the only I/O the module
makes (pathlib stat calls; it makes no subprocess or network calls).
Tests that found a bug say so in their docstring.
"""

import os
from pathlib import Path
from types import SimpleNamespace as NS

import pytest

from superleader import board_config_check
from superleader.board_config_check import problems

SENTINEL = "sentinel-token-value-do-not-leak"
TOKEN_ENV = "MY_TOKEN"


def _joined(result):
    assert isinstance(result, list)
    assert all(isinstance(item, str) for item in result)
    return "\n".join(result)


def _github(**overrides):
    fields = {
        "backend": "github",
        "owner": "owner1",
        "repo": "repo1",
        "token_env": TOKEN_ENV,
    }
    fields.update(overrides)
    return NS(**fields)


def test_none_and_empty_settings_report_hosted_missing():
    """Empty or missing input (including None) must not crash."""
    for settings in (None, object(), {}, 42, "settings", [], NS()):
        result = problems(settings, environ={})
        text = _joined(result)
        assert "board_url" in text
        assert "agent" in text


def test_whitespace_only_fields_count_as_missing():
    """Whitespace-only values are empty for every required field."""
    result = problems(
        _github(owner="  ", repo="\t\n", token_env="   "),
        environ={TOKEN_ENV: SENTINEL},
    )
    text = _joined(result)
    assert "owner" in text
    assert "repo" in text
    assert "token_env" in text

    hosted = problems(
        NS(backend="hosted", board_url="   ", agent="\t"),
        environ={},
    )
    text = _joined(hosted)
    assert "board_url" in text
    assert "agent" in text

    # A whitespace-only db_path counts as unset, like an empty one.
    assert problems(NS(backend="sqlite", db_path="   "), environ={}) == []


def test_wrong_type_backend_values_are_unknown_not_crash():
    """Non-string backends are reported unknown instead of crashing."""
    for bad_backend in (123, 3.5, ["sqlite"], {"name": "sqlite"}):
        result = problems(NS(backend=bad_backend), environ={})
        assert "unknown backend" in _joined(result)


def test_bytes_backend_is_decoded():
    """Bug found: a bytes backend came back as an unknown b'' repr."""
    assert problems(NS(backend=b"sqlite", db_path=b":memory:"), environ={}) == []
    assert (
        problems(
            _github(backend=b"github"),
            environ={TOKEN_ENV: SENTINEL},
        )
        == []
    )
    assert (
        problems(
            NS(backend=b"hosted", board_url="http://boards.invalid", agent="a1"),
            environ={},
        )
        == []
    )


def test_bytes_token_value_is_decoded():
    """Bug found: a whitespace-only bytes token counted as present."""
    missing = problems(_github(), environ={TOKEN_ENV: b"  "})
    text = _joined(missing)
    assert TOKEN_ENV in text
    assert SENTINEL not in text
    assert problems(_github(), environ={TOKEN_ENV: b"a-token-value"}) == []


def test_bytes_db_path_is_decoded(tmp_path):
    """Bug found: a bytes db_path named a literal b'' path, so a real
    directory passed as bytes was reported usable."""
    text = _joined(problems(NS(backend="sqlite", db_path=os.fsencode(tmp_path)), environ={}))
    assert "db_path" in text
    assert (
        problems(
            NS(backend="sqlite", db_path=os.fsencode(tmp_path / "board.db")),
            environ={},
        )
        == []
    )


class _BadStr:
    """A value whose string conversion always fails."""

    def __str__(self):
        raise RuntimeError("boom-str")


def test_unstringifiable_field_values_count_as_missing():
    """Bug found: a field whose __str__ raises crashed the check."""
    hosted = problems(NS(backend=_BadStr()), environ={})
    text = _joined(hosted)
    assert "board_url" in text
    assert "agent" in text

    # A db_path that cannot be read as text counts as unset (default).
    assert problems(NS(backend="sqlite", db_path=_BadStr()), environ={}) == []

    github = problems(_github(token_env=_BadStr()), environ={})
    assert "token_env" in _joined(github)

    with_url = problems(
        NS(backend="hosted", board_url="http://boards.invalid", agent=_BadStr()),
        environ={},
    )
    assert "agent" in _joined(with_url)


_SETTINGS_ATTRS = {
    "backend",
    "board_backend",
    "boardBackend",
    "backend_name",
    "board_url",
    "agent",
    "token_env",
    "owner",
    "repo",
    "db_path",
}


class _ExplodingSettings:
    """Settings whose known attributes raise instead of returning."""

    def __getattr__(self, name):
        if name in _SETTINGS_ATTRS:
            raise RuntimeError("boom-getattr")
        raise AttributeError(name)


class _ExplodingBoardUrl:
    """Hosted settings whose board_url attribute raises ValueError."""

    def __init__(self):
        self.backend = "hosted"
        self.agent = "agent1"

    def __getattr__(self, name):
        if name == "board_url":
            raise ValueError("boom-property")
        raise AttributeError(name)


def test_raising_settings_attributes_count_as_missing():
    """Bug found: a property raising a non-AttributeError crashed."""
    for settings in (_ExplodingSettings(), _ExplodingBoardUrl()):
        result = problems(settings, environ={})
        assert "board_url" in _joined(result)


class _ExplodingEnviron:
    """An environ whose lookups always raise."""

    def get(self, key):
        raise RuntimeError("boom-get")

    def __getitem__(self, key):
        raise RuntimeError("boom-item")


class _KeyErrorEnviron:
    """An environ whose lookups raise KeyError like a strict dict."""

    def get(self, key):
        raise KeyError(key)

    def __getitem__(self, key):
        raise KeyError(key)


def test_exploding_environ_counts_as_missing_token():
    """Bug found: an environ.get raising RuntimeError or KeyError
    crashed the check instead of reporting the token as missing."""
    for environ in (_ExplodingEnviron(), _KeyErrorEnviron()):
        result = problems(_github(), environ=environ)
        text = _joined(result)
        assert TOKEN_ENV in text
        assert SENTINEL not in text


class _GetExplodesItemWorks:
    """An environ whose get fails but item access works."""

    def get(self, key):
        raise RuntimeError("boom-get")

    def __getitem__(self, key):
        return SENTINEL


class _ItemOnlyEnviron:
    """An environ mapping with item access and no get method."""

    def __getitem__(self, key):
        if key == TOKEN_ENV:
            return SENTINEL
        raise KeyError(key)


def test_environ_get_failure_falls_back_to_item_access():
    """Bug found: when environ.get raised, item access was never tried."""
    assert problems(_github(), environ=_GetExplodesItemWorks()) == []
    assert problems(_github(), environ=_ItemOnlyEnviron()) == []


def test_wrong_type_environ_reports_missing_token():
    """Non-mapping environ values report the token missing, no crash."""
    for environ in (42, "MY_TOKEN=tok", ["MY_TOKEN"], object()):
        result = problems(_github(), environ=environ)
        assert TOKEN_ENV in _joined(result)


def test_token_value_boundaries():
    """Empty and whitespace tokens are missing; padded values count."""
    for value in ("", "   ", "\t\n"):
        result = problems(_github(), environ={TOKEN_ENV: value})
        assert TOKEN_ENV in _joined(result)
    assert problems(_github(), environ={TOKEN_ENV: "  tok  "}) == []
    assert TOKEN_ENV in _joined(problems(_github(), environ={}))


def test_unicode_everywhere_is_accepted(tmp_path):
    """Unicode titles, names and paths are ordinary non-empty text."""
    hosted = NS(
        backend="hosted",
        board_url="http://boards.invalid/böard-🔑",
        agent="agent-ümläut-🔑",
    )
    assert problems(hosted, environ={}) == []

    github = _github(
        owner="ownér-🔑",
        repo="repö-🔑",
        token_env="TÖKEN_🔑",
    )
    assert problems(github, environ={"TÖKEN_🔑": SENTINEL}) == []

    db_file = tmp_path / "böard-🔑.db"
    assert problems(NS(backend="sqlite", db_path=str(db_file)), environ={}) == []

    db_dir = tmp_path / "dïr-🔑"
    db_dir.mkdir()
    result = problems(NS(backend="sqlite", db_path=str(db_dir)), environ={})
    assert "db_path" in _joined(result)


def test_very_long_strings_do_not_crash(tmp_path):
    """Very long values keep working and stay plain problem strings."""
    long_text = "x" * 100000
    long_unicode = "ü" * 50000
    hosted = NS(backend="hosted", board_url=long_text, agent=long_unicode)
    assert problems(hosted, environ={}) == []

    github = _github(owner=long_text, repo=long_unicode)
    assert problems(github, environ={TOKEN_ENV: SENTINEL}) == []

    unknown = problems(NS(backend=long_text), environ={})
    assert "unknown backend" in _joined(unknown)

    missing_token = problems(_github(token_env=long_text), environ={})
    assert "token_env" in _joined(missing_token)

    # Over-long path components and totals must not crash the stat check.
    for db_path in ("y" * 5000 + ".db", "z" * 5000 + "/board.db"):
        result = problems(NS(backend="sqlite", db_path=db_path), environ={})
        _joined(result)
    long_under_tmp = str(tmp_path / ("w" * 2000 + ".db"))
    _joined(problems(NS(backend="sqlite", db_path=long_under_tmp), environ={}))


def test_windows_style_sqlite_paths_do_not_crash():
    """Windows-style paths on this platform are plain relative names;
    the check must not crash on backslashes or drive prefixes."""
    for db_path in (
        r"C:\Users\someone\board.db",
        r"\\server\share\board.db",
        "C:/Users/someone/board.db",
        r"C:\boards\böard.db",
        r"D:board.db",
    ):
        result = problems(NS(backend="sqlite", db_path=db_path), environ={})
        _joined(result)

    via_url = problems(
        NS(backend="sqlite", board_url=r"C:\boards\board.db"),
        environ={},
    )
    _joined(via_url)


def test_backslash_in_github_repo_is_not_a_separator():
    """A backslash repo slug keeps the slash-only separator rule."""
    result = problems(_github(owner="", repo=r"owner1\repo1"), environ={TOKEN_ENV: SENTINEL})
    text = _joined(result)
    assert "owner" in text


def test_sqlite_path_with_nul_byte_is_reported():
    """Bug found: a NUL byte in db_path was reported usable because
    pathlib treats such a path as merely missing."""
    for db_path in ("board\x00.db", b"board\x00.db"):
        result = problems(NS(backend="sqlite", db_path=db_path), environ={})
        text = _joined(result)
        assert "db_path" in text
        assert "NUL" in text


def test_sqlite_existing_fifo_is_not_a_file(tmp_path):
    """An existing non-regular file is a problem, boundary past files."""
    if not hasattr(os, "mkfifo"):
        pytest.skip("mkfifo is not available on this platform")
    fifo = tmp_path / "board.db"
    os.mkfifo(fifo)
    result = problems(NS(backend="sqlite", db_path=str(fifo)), environ={})
    text = _joined(result)
    assert "db_path" in text
    assert "not a regular file" in text


def test_sqlite_symlink_boundaries(tmp_path):
    """Symlinks follow their target; a broken link is left usable."""
    try:
        real_file = tmp_path / "real.db"
        real_file.write_text("data", encoding="utf-8")
        file_link = tmp_path / "file-link.db"
        os.symlink(real_file, file_link)
        dir_link = tmp_path / "dir-link"
        os.symlink(tmp_path, dir_link)
        broken_link = tmp_path / "broken.db"
        os.symlink(tmp_path / "missing.db", broken_link)
    except OSError:
        pytest.skip("symlinks are not available on this platform")

    assert problems(NS(backend="sqlite", db_path=str(file_link)), environ={}) == []
    result = problems(NS(backend="sqlite", db_path=str(dir_link)), environ={})
    assert "db_path" in _joined(result)
    assert problems(NS(backend="sqlite", db_path=str(broken_link)), environ={}) == []


def test_sqlite_boundary_paths(tmp_path):
    """Directories are problems; regular files and defaults are fine."""
    real_file = tmp_path / "board.db"
    real_file.write_text("data", encoding="utf-8")
    for db_path in ("~", ".", "/", str(tmp_path)):
        result = problems(NS(backend="sqlite", db_path=db_path), environ={})
        assert "db_path" in _joined(result), db_path
    assert problems(NS(backend="sqlite", db_path=str(real_file)), environ={}) == []
    assert problems(NS(backend="sqlite", db_path=":memory:"), environ={}) == []
    assert problems(NS(backend="sqlite", db_path="  :memory:  "), environ={}) == []
    assert problems(NS(backend="sqlite", db_path=""), environ={}) == []
    assert problems(NS(backend="sqlite"), environ={}) == []


def test_backend_alias_case_and_whitespace_boundaries():
    """Alias matching ignores case and surrounding whitespace."""
    for alias in ("SQLite", " sqlite ", "SQLITE3", "Local", "db"):
        assert problems(NS(backend=alias, db_path=":memory:"), environ={}) == []
    assert problems(_github(backend=" GITHUB "), environ={TOKEN_ENV: SENTINEL}) == []
    assert problems(_github(backend="Gh"), environ={TOKEN_ENV: SENTINEL}) == []
    hosted = NS(backend="", board_url="http://boards.invalid", agent="a1")
    assert problems(hosted, environ={}) == []
    assert (
        problems(
            NS(backend=None, board_backend="sqlite", db_path=":memory:"),
            environ={},
        )
        == []
    )


def test_github_repo_slash_boundaries():
    """Slash edges of owner/repo split the way the factory splits."""
    cases = [
        ("/", ["owner", "repo"]),
        ("/repo1", ["owner"]),
        ("owner1/", ["repo"]),
    ]
    for repo, expected_words in cases:
        result = problems(
            _github(owner="", repo=repo),
            environ={TOKEN_ENV: SENTINEL},
        )
        text = _joined(result)
        for word in expected_words:
            assert word in text, repo
    assert problems(_github(owner="", repo="owner1/repo1/extra"), environ={TOKEN_ENV: SENTINEL}) == []
    assert problems(_github(owner="", repo="  owner1  /  repo1  "), environ={TOKEN_ENV: SENTINEL}) == []
    assert problems(_github(owner="ownér-🔑", repo="repö-🔑"), environ={TOKEN_ENV: SENTINEL}) == []


def _fake_path_class(expanduser_error=None, is_dir_error=None, exists_error=None):
    """Build a Path stand-in whose stat calls fail as requested."""

    class FakePath:
        def __init__(self, text):
            self.text = text
            self.parents = []

        def expanduser(self):
            if expanduser_error is not None:
                raise expanduser_error
            return self

        def is_dir(self):
            if is_dir_error is not None:
                raise is_dir_error
            return False

        def exists(self):
            if exists_error is not None:
                raise exists_error
            return False

        def is_file(self):
            return False

    return FakePath


def test_injected_path_stat_oserror_is_left_to_backend(monkeypatch):
    """An OSError from stat leaves the verdict to the sqlite backend."""
    monkeypatch.setattr(
        board_config_check,
        "Path",
        _fake_path_class(is_dir_error=OSError("boom-stat")),
    )
    settings = NS(backend="sqlite", db_path="board.db")
    assert problems(settings, environ={}) == []


def test_injected_path_failures_do_not_crash(monkeypatch):
    """Bug found: RuntimeError or ValueError from expanduser or the
    stat calls crashed the check; only OSError was caught."""
    settings = NS(backend="sqlite", db_path="board.db")
    fakes = [
        _fake_path_class(expanduser_error=RuntimeError("boom-expand")),
        _fake_path_class(is_dir_error=RuntimeError("boom-is-dir")),
        _fake_path_class(is_dir_error=ValueError("boom-is-dir")),
        _fake_path_class(exists_error=RuntimeError("boom-exists")),
    ]
    for fake in fakes:
        monkeypatch.setattr(board_config_check, "Path", fake)
        assert problems(settings, environ={}) == []


def test_default_environ_comes_from_os_environ(monkeypatch):
    """Omitting environ reads the real process environment mapping."""
    monkeypatch.setenv("SL_EDGE_ONLY_TOKEN", SENTINEL)
    assert problems(_github(token_env="SL_EDGE_ONLY_TOKEN")) == []
    monkeypatch.delenv("SL_EDGE_ONLY_TOKEN")
    result = problems(_github(token_env="SL_EDGE_ONLY_TOKEN"))
    assert "SL_EDGE_ONLY_TOKEN" in _joined(result)


def test_token_value_never_leaks_in_edge_problems():
    """No edge-case problem string may contain the token value."""
    cases = [
        (_github(owner=""), {TOKEN_ENV: SENTINEL}),
        (_github(repo=""), {TOKEN_ENV: SENTINEL}),
        (_github(token_env=""), {TOKEN_ENV: SENTINEL}),
        (NS(backend="sqlite", db_path="."), {TOKEN_ENV: SENTINEL}),
        (NS(backend="sqlite", db_path="board\x00.db"), {TOKEN_ENV: SENTINEL}),
        (NS(backend=_BadStr()), {TOKEN_ENV: SENTINEL}),
        (_github(), _ExplodingEnviron()),
        (_github(), {TOKEN_ENV: b"  "}),
    ]
    for settings, environ in cases:
        for problem in problems(settings, environ=environ):
            assert isinstance(problem, str)
            assert SENTINEL not in problem


def test_sqlite_path_object_and_int_values(tmp_path):
    """Path objects and numbers as db_path are read as text safely."""
    assert problems(NS(backend="sqlite", db_path=Path(":memory:")), environ={}) == []
    assert problems(NS(backend="sqlite", db_path=Path(tmp_path / "b.db")), environ={}) == []
    result = problems(NS(backend="sqlite", db_path=12345), environ={})
    _joined(result)
