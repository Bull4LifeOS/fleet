"""Tests for superleader.board_config_check.

These exercise the offline settings check only: a fake environ dict stands in
for the real environment and no network, board backend, or config file is used.
"""

from superleader import config
from superleader.board_config_check import problems

SENTINEL = "sentinel-token-value-do-not-leak"


def _joined(problems_list):
    return "\n".join(problems_list)


def test_valid_hosted_returns_empty():
    settings = config.Settings(
        backend="hosted",
        board_url="http://example.com",
        agent="agent-a",
        token_env="MY_TOKEN",
    )
    assert problems(settings, environ={"MY_TOKEN": SENTINEL}) == []


def test_valid_sqlite_returns_empty(tmp_path):
    settings = config.Settings(
        backend="sqlite",
        db_path=str(tmp_path / "board.db"),
        agent="agent-a",
        token_env="MY_TOKEN",
    )
    assert problems(settings, environ={}) == []


def test_valid_github_returns_empty():
    settings = config.Settings(
        backend="github",
        owner="owner1",
        repo="repo1",
        token_env="MY_TOKEN",
    )
    assert problems(settings, environ={"MY_TOKEN": SENTINEL}) == []


def test_unknown_backend_names_backend():
    settings = config.Settings(
        backend="nope",
        board_url="http://example.com",
        agent="agent-a",
    )
    result = problems(settings, environ={})
    assert result
    assert "backend" in _joined(result)


def test_github_missing_repo_names_repo():
    settings = config.Settings(
        backend="github",
        owner="owner1",
        token_env="MY_TOKEN",
    )
    result = problems(settings, environ={"MY_TOKEN": SENTINEL})
    assert result
    assert "repo" in _joined(result)


def test_github_missing_owner_names_owner():
    settings = config.Settings(
        backend="github",
        repo="repo1",
        token_env="MY_TOKEN",
    )
    result = problems(settings, environ={"MY_TOKEN": SENTINEL})
    assert result
    assert "owner" in _joined(result)


def test_github_missing_token_variable_names_variable():
    settings = config.Settings(
        backend="github",
        owner="owner1",
        repo="repo1",
        token_env="MY_TOKEN",
    )
    result = problems(settings, environ={})
    assert result
    assert "MY_TOKEN" in _joined(result)


def test_hosted_missing_board_url_and_agent_names_both():
    settings = config.Settings(backend="hosted")
    result = problems(settings, environ={})
    assert result
    text = _joined(result)
    assert "board_url" in text
    assert "agent" in text


def test_sqlite_db_path_directory_names_db_path(tmp_path):
    settings = config.Settings(
        backend="sqlite",
        db_path=str(tmp_path),
    )
    result = problems(settings, environ={})
    assert result
    assert "db_path" in _joined(result)


def test_sqlite_db_path_under_a_file_names_db_path(tmp_path):
    blocker = tmp_path / "a-file"
    blocker.write_text("not a directory", encoding="utf-8")
    settings = config.Settings(
        backend="sqlite",
        db_path=str(blocker / "board.db"),
    )
    result = problems(settings, environ={})
    assert result
    assert "db_path" in _joined(result)


def test_github_repo_in_owner_repo_form_counts_as_both():
    settings = config.Settings(
        backend="github",
        repo="owner1/repo1",
        token_env="MY_TOKEN",
    )
    assert problems(settings, environ={"MY_TOKEN": SENTINEL}) == []


def test_github_repo_field_in_owner_repo_form_counts_as_both():
    settings = config.Settings(
        backend="github",
        github_repo="owner1/repo1",
        token_env="MY_TOKEN",
    )
    assert problems(settings, environ={"MY_TOKEN": SENTINEL}) == []


def test_sentinel_token_appears_in_no_problem_string(tmp_path):
    cases = [
        (
            config.Settings(backend="nope", board_url="http://x", agent="a"),
            {"MY_TOKEN": SENTINEL},
        ),
        (
            config.Settings(backend="github", owner="owner1", token_env="MY_TOKEN"),
            {"MY_TOKEN": SENTINEL},
        ),
        (
            config.Settings(backend="github", repo="owner1/repo1", token_env="MY_TOKEN"),
            {"MY_TOKEN": SENTINEL},
        ),
        (
            config.Settings(backend="hosted", token_env="MY_TOKEN"),
            {"MY_TOKEN": SENTINEL},
        ),
        (
            config.Settings(backend="sqlite", db_path=str(tmp_path)),
            {"MY_TOKEN": SENTINEL},
        ),
    ]
    for settings, environ in cases:
        for problem in problems(settings, environ=environ):
            assert isinstance(problem, str)
            assert SENTINEL not in problem
