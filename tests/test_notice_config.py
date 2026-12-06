"""Tests for superleader.notice_config.

These exercise the offline notice-settings check only: a fake environ dict
stands in for the real environment, file paths live under ``tmp_path``, and
no network access is made.
"""

from superleader.notice_config import problems

SENTINEL = "sentinel-secret-do-not-leak"
VALID_LOOPBACK = "http://127.0.0.1:8765/hook"


def _joined(problems_list):
    return "\n".join(problems_list)


def test_valid_loopback_webhook_from_environ_returns_empty():
    environ = {"SUPERLEADER_WEBHOOK_URL": VALID_LOOPBACK}
    assert problems(environ=environ) == []


def test_valid_file_path_explicit_returns_empty(tmp_path):
    target = tmp_path / "notices.log"
    assert problems(environ={}, file_path=str(target)) == []


def test_valid_file_path_as_path_object_returns_empty(tmp_path):
    target = tmp_path / "notices.log"
    assert problems(environ={}, file_path=target) == []


def test_both_missing_names_both_variables():
    result = problems(environ={})
    assert result
    text = _joined(result)
    assert "SUPERLEADER_WEBHOOK_URL" in text
    assert "SUPERLEADER_NOTICE_FILE" in text
    assert "webhook_url" in text
    assert "file_path" in text
    assert all(isinstance(problem, str) for problem in result)


def test_both_missing_empty_env_strings_count_as_missing():
    environ = {"SUPERLEADER_WEBHOOK_URL": "", "SUPERLEADER_NOTICE_FILE": ""}
    result = problems(environ=environ)
    assert result
    text = _joined(result)
    assert "SUPERLEADER_WEBHOOK_URL" in text
    assert "SUPERLEADER_NOTICE_FILE" in text


def test_webhook_no_scheme_names_webhook_url():
    for bad in ("hooks.example.com/hook", "/hook", "127.0.0.1/hook"):
        result = problems(environ={}, webhook_url=bad)
        assert result, bad
        assert "webhook_url" in _joined(result)


def test_webhook_ftp_scheme_names_webhook_url():
    result = problems(environ={}, webhook_url="ftp://127.0.0.1/hook")
    assert result
    assert "webhook_url" in _joined(result)


def test_webhook_no_host_names_webhook_url():
    for bad in ("http:///hook", "https://", "http://"):
        result = problems(environ={}, webhook_url=bad)
        assert result, bad
        assert "webhook_url" in _joined(result)


def test_webhook_invalid_port_names_webhook_url():
    result = problems(environ={}, webhook_url="http://127.0.0.1:99999/hook")
    assert result
    assert "webhook_url" in _joined(result)


def test_sentinel_in_webhook_path_appears_in_no_problem_string():
    bad_urls = [
        "ftp://127.0.0.1/%s" % SENTINEL,
        "http:///%s" % SENTINEL,
        "%s" % SENTINEL,
        "http://127.0.0.1:99999/%s" % SENTINEL,
        "example.com/%s" % SENTINEL,
    ]
    for bad in bad_urls:
        result = problems(environ={}, webhook_url=bad)
        assert result, bad
        assert "webhook_url" in _joined(result)
        for problem in result:
            assert isinstance(problem, str)
            assert SENTINEL not in problem


def test_file_path_existing_directory_produces_problem(tmp_path):
    result = problems(environ={}, file_path=str(tmp_path))
    assert result
    assert "file_path" in _joined(result)


def test_file_path_parent_is_existing_file_produces_problem(tmp_path):
    blocker = tmp_path / "a-file"
    blocker.write_text("not a directory", encoding="utf-8")
    result = problems(environ={}, file_path=str(blocker / "notices.log"))
    assert result
    assert "file_path" in _joined(result)


def test_both_sinks_valid_together_return_empty(tmp_path):
    environ = {
        "SUPERLEADER_WEBHOOK_URL": VALID_LOOPBACK,
        "SUPERLEADER_NOTICE_FILE": str(tmp_path / "notices.log"),
    }
    assert problems(environ=environ) == []


def test_explicit_arguments_win_over_environ(tmp_path):
    environ = {
        "SUPERLEADER_WEBHOOK_URL": "ftp://127.0.0.1/hook",
        "SUPERLEADER_NOTICE_FILE": str(tmp_path),
    }
    result = problems(
        environ=environ,
        webhook_url=VALID_LOOPBACK,
        file_path=str(tmp_path / "notices.log"),
    )
    assert result == []


def test_explicit_empty_string_counts_as_missing():
    environ = {"SUPERLEADER_WEBHOOK_URL": VALID_LOOPBACK}
    result = problems(environ=environ, webhook_url="")
    assert result
    text = _joined(result)
    assert "SUPERLEADER_WEBHOOK_URL" in text
    assert "SUPERLEADER_NOTICE_FILE" in text
