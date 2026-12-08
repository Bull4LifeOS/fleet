"""Edge-case hardening tests for superleader.notice_config.

The module is purely offline: it makes no network or subprocess calls,
parses the webhook URL with ``urlparse``, and stats the notice file
path. Injected-failure tests therefore fake ``urlparse`` and the
``Path`` stat/expand calls instead of touching a real network or
filesystem. Tests whose docstring starts with "Bug found:" pin a crash
or wrong result that the pre-hardening module actually exhibited.
"""

import os
from pathlib import Path

import superleader.notice_config as notice_config
from superleader.notice_config import problems

SENTINEL = "sentinel-secret-do-not-leak"
VALID = "http://127.0.0.1:8765/hook"
MISSING_WEBHOOK = "SUPERLEADER_WEBHOOK_URL"
MISSING_FILE = "SUPERLEADER_NOTICE_FILE"


def _joined(result):
    return "\n".join(result)


def _assert_str_list(result):
    assert isinstance(result, list)
    assert all(isinstance(problem, str) for problem in result)


class _RaisingStr:
    """Object whose __str__ always raises."""

    def __str__(self):
        raise RuntimeError("boom from __str__")


class _NonStringStr:
    """Object whose __str__ illegally returns a non-string."""

    def __str__(self):
        return 123  # type: ignore[return-value]


class _EvilStripStr(str):
    """String subclass whose strip raises, like a hostile wrapper."""

    def strip(self, *args, **kwargs):
        raise RuntimeError("boom from strip")


class _ReturnsEvilStripStr:
    """Object whose __str__ hands back a string with a raising strip."""

    def __str__(self):
        return _EvilStripStr(VALID)


class _RaisingGetDict(dict):
    """Dict whose .get raises but whose item access still works."""

    def get(self, key, default=None):
        raise RuntimeError("boom from get")


class _ExplodingMapping:
    """Mapping whose .get and __getitem__ both raise."""

    def get(self, key):
        raise RuntimeError("boom from get")

    def __getitem__(self, key):
        raise RuntimeError("boom from __getitem__")


def test_missing_when_default_environ_has_neither_variable(monkeypatch):
    monkeypatch.delenv("SUPERLEADER_WEBHOOK_URL", raising=False)
    monkeypatch.delenv("SUPERLEADER_NOTICE_FILE", raising=False)
    result = problems()
    _assert_str_list(result)
    assert len(result) == 2
    assert MISSING_WEBHOOK in _joined(result)
    assert MISSING_FILE in _joined(result)


def test_environ_none_reads_the_process_environment(monkeypatch):
    monkeypatch.setenv("SUPERLEADER_WEBHOOK_URL", VALID)
    monkeypatch.delenv("SUPERLEADER_NOTICE_FILE", raising=False)
    assert problems() == []


def test_unicode_whitespace_only_values_count_as_missing():
    result = problems(
        environ={},
        webhook_url="\u00a0\u2003\u3000",
        file_path="\u00a0",
    )
    _assert_str_list(result)
    assert len(result) == 2
    assert MISSING_WEBHOOK in _joined(result)
    assert MISSING_FILE in _joined(result)


def test_wrong_type_webhook_values_are_named_problems_not_crashes():
    for bad in (12345, 4.5, True, [VALID], {"url": VALID}, object()):
        result = problems(environ={}, webhook_url=bad)
        _assert_str_list(result)
        assert result, bad
        assert "webhook_url" in _joined(result)
    result = problems(environ={"SUPERLEADER_WEBHOOK_URL": 12345})
    assert "webhook_url" in _joined(result)


def test_wrong_type_file_values_do_not_crash(tmp_path):
    for bad in (123, 4.5, False, {"path": 1}, ["a", "b"], object()):
        result = problems(environ={}, file_path=bad)
        _assert_str_list(result)


def test_raising_str_values_count_as_missing_not_crash():
    """Bug found: a value whose __str__ raised crashed problems()."""
    result = problems(environ={}, webhook_url=_RaisingStr(), file_path=_RaisingStr())
    _assert_str_list(result)
    assert len(result) == 2
    result = problems(
        environ={
            "SUPERLEADER_WEBHOOK_URL": _RaisingStr(),
            "SUPERLEADER_NOTICE_FILE": _RaisingStr(),
        }
    )
    _assert_str_list(result)
    assert len(result) == 2


def test_non_string_str_result_counts_as_missing_not_crash():
    """Bug found: __str__ returning an int raised TypeError in _text."""
    result = problems(environ={}, webhook_url=_NonStringStr())
    _assert_str_list(result)
    assert len(result) == 2
    result = problems(environ={"SUPERLEADER_NOTICE_FILE": _NonStringStr()})
    _assert_str_list(result)
    assert MISSING_FILE in _joined(result)


def test_str_subclass_with_raising_strip_is_read_as_text():
    """Bug found: a __str__ result with a raising strip crashed _text."""
    assert problems(environ={}, webhook_url=_ReturnsEvilStripStr()) == []
    assert problems(environ={}, webhook_url=_EvilStripStr(VALID)) == []


def test_environ_mapping_whose_get_raises_falls_back_or_is_missing():
    """Bug found: a mapping whose .get raised RuntimeError crashed."""
    environ = _RaisingGetDict({"SUPERLEADER_WEBHOOK_URL": VALID})
    assert problems(environ=environ) == []
    result = problems(environ=_ExplodingMapping())
    _assert_str_list(result)
    assert len(result) == 2


def test_non_mapping_environ_counts_as_missing():
    for environ in ("text", 42, [("k", "v")], object()):
        result = problems(environ=environ)
        _assert_str_list(result)
        assert len(result) == 2, environ


def test_bytes_values_are_decoded_not_stringified(tmp_path):
    """Bug found: str(bytes) hid a real directory path as a fake name."""
    assert problems(environ={}, webhook_url=VALID.encode("utf-8")) == []
    assert problems(environ={"SUPERLEADER_WEBHOOK_URL": VALID.encode()}) == []
    result = problems(environ={}, file_path=os.fsencode(tmp_path))
    _assert_str_list(result)
    assert result
    assert "file_path" in _joined(result)
    target = tmp_path / "notices.log"
    assert problems(environ={}, file_path=bytearray(os.fsencode(target))) == []


def test_control_characters_in_webhook_url_are_flagged():
    """Bug found: NUL and other control characters passed as valid."""
    bad_urls = [
        "http://127.0.0.1/hoo\x00k",
        "http://127.0.0.1/\x01hook",
        "http://127.0.0.1/\x1fhook",
        "http://127.0.0.1/\x7fhook",
        "http://ho\x02st/hook",
        "http://127.0.0.1/\x00" + SENTINEL,
    ]
    for bad in bad_urls:
        result = problems(environ={}, webhook_url=bad)
        _assert_str_list(result)
        assert result, repr(bad)
        assert "webhook_url" in _joined(result)
        assert SENTINEL not in _joined(result)


def test_nul_in_file_path_is_flagged_not_a_crash():
    """Bug found: a NUL byte in the path is unusable and unsafe to stat."""
    result = problems(
        environ={}, webhook_url=VALID, file_path="notices\x00.log"
    )
    _assert_str_list(result)
    assert result
    assert "file_path" in _joined(result)


def test_unknown_home_user_never_crashes():
    result = problems(
        environ={}, file_path="~notice-config-no-such-user-98765/notices.log"
    )
    _assert_str_list(result)
    assert len(result) <= 1


def test_expanduser_failure_is_a_problem_not_a_crash(monkeypatch):
    """Bug found: Path.expanduser raises RuntimeError for a bad ~name."""

    def raiser(self):
        raise RuntimeError("fake home lookup failure")

    monkeypatch.setattr(Path, "expanduser", raiser)
    result = problems(environ={}, webhook_url=VALID, file_path="~/notices.log")
    _assert_str_list(result)
    assert result
    assert "file_path" in _joined(result)


def test_injected_is_dir_failure_is_left_for_the_writer(monkeypatch, tmp_path):
    """A stat failure proves nothing locally, so it stays unreported."""

    def raiser(self):
        raise OSError("fake stat failure")

    monkeypatch.setattr(Path, "is_dir", raiser)
    assert problems(environ={}, file_path=str(tmp_path / "notices.log")) == []


def test_injected_exists_failure_is_left_for_the_writer(monkeypatch, tmp_path):
    def raiser(self):
        raise OSError("fake stat failure")

    monkeypatch.setattr(Path, "exists", raiser)
    assert problems(environ={}, file_path=str(tmp_path / "notices.log")) == []


def test_injected_runtime_stat_failure_does_not_crash(monkeypatch, tmp_path):
    """Bug found: a non-OSError stat failure escaped the OSError guard."""

    def raiser(self):
        raise RuntimeError("fake stat failure")

    monkeypatch.setattr(Path, "is_dir", raiser)
    assert problems(environ={}, file_path=str(tmp_path / "notices.log")) == []


def test_injected_urlparse_failure_is_an_invalid_url_problem(monkeypatch):
    """Bug found: urlparse raising a non-ValueError crashed the check."""

    def raiser(text):
        raise RuntimeError("fake parse failure")

    monkeypatch.setattr(notice_config, "urlparse", raiser)
    result = problems(environ={}, webhook_url="http://127.0.0.1/" + SENTINEL)
    _assert_str_list(result)
    assert result
    assert "webhook_url" in _joined(result)
    assert SENTINEL not in _joined(result)


def test_windows_style_paths_do_not_crash():
    # On this platform a Windows path is an ordinary relative name: it
    # exists nowhere as a directory, so it comes back clean, not crashed.
    for win_path in (
        r"C:\notices\hook.log",
        "C:/notices/hook.log",
        r"D:\hook.log",
        r"\\server\share\hook.log",
    ):
        result = problems(environ={}, file_path=win_path)
        _assert_str_list(result)
        assert result == [], win_path
    for bad_url in (r"http:\127.0.0.1\hook", r"C:\hook"):
        result = problems(environ={}, webhook_url=bad_url)
        _assert_str_list(result)
        assert result, bad_url
        assert "webhook_url" in _joined(result)


def test_unicode_values_behave_and_are_never_echoed_from_webhook():
    assert problems(environ={}, webhook_url="http://münchen.example/hook") == []
    result = problems(
        environ={}, webhook_url="ftp://127.0.0.1/通知" + SENTINEL
    )
    _assert_str_list(result)
    assert result
    assert SENTINEL not in _joined(result)
    result = problems(environ={}, webhook_url="http://127.0.0.1/\u00a0hook")
    assert result
    assert "webhook_url" in _joined(result)


def test_unicode_file_names(tmp_path):
    target = tmp_path / "通知-🚀.log"
    assert problems(environ={}, file_path=str(target)) == []
    folder = tmp_path / "フォルダ"
    folder.mkdir()
    result = problems(environ={}, file_path=str(folder))
    _assert_str_list(result)
    assert result
    assert "file_path" in _joined(result)


def test_very_long_strings_do_not_crash():
    long_hook = "http://127.0.0.1/" + "a" * 100000
    assert problems(environ={}, webhook_url=long_hook) == []
    result = problems(environ={}, file_path="x" * 100000)
    _assert_str_list(result)
    long_port = "http://127.0.0.1:" + "9" * 5000 + "/hook"
    result = problems(environ={}, webhook_url=long_port)
    _assert_str_list(result)
    assert result
    assert "webhook_url" in _joined(result)
    result = problems(environ={}, webhook_url=" " * 10000, file_path=" " * 10000)
    _assert_str_list(result)
    assert len(result) == 2


def test_boundary_ports():
    assert problems(environ={}, webhook_url="http://127.0.0.1:0/hook") == []
    assert problems(environ={}, webhook_url="http://127.0.0.1:65535/hook") == []
    assert problems(environ={}, webhook_url="http://127.0.0.1:/hook") == []
    for bad in (
        "http://127.0.0.1:65536/hook",
        "http://127.0.0.1:-1/hook",
        "http://127.0.0.1:abc/hook",
    ):
        result = problems(environ={}, webhook_url=bad)
        _assert_str_list(result)
        assert result, bad
        assert "webhook_url" in _joined(result)


def test_existing_fifo_is_not_a_regular_file(tmp_path):
    fifo = tmp_path / "notice-pipe"
    os.mkfifo(fifo)
    result = problems(environ={}, file_path=str(fifo))
    _assert_str_list(result)
    assert result
    assert "file_path" in _joined(result)


def test_symlink_loop_path_does_not_crash(tmp_path):
    loop = tmp_path / "loop"
    loop.symlink_to(loop)
    result = problems(environ={}, file_path=str(loop))
    _assert_str_list(result)
