import json

import pytest

from superleader import github_board

TOKEN = "super-secret-token-do-not-leak"


def make_board(transport, owner="owner", repo="repo", base="https://api.github.com"):
    return github_board.GithubBoard(owner, repo, TOKEN, transport=transport, base_url=base)


def test_create_issue_posts_to_issues():
    calls = []

    def transport(method, url, headers, body_bytes):
        calls.append((method, url, headers, body_bytes))
        return 201, json.dumps({"number": 1, "title": "t", "body": "b", "state": "open", "labels": [{"name": "open"}]}).encode()

    b = make_board(transport)
    row = b.create(title="t", body="b")
    assert calls[0][0] == "POST"
    assert calls[0][1] == "https://api.github.com/repos/owner/repo/issues"
    body = json.loads(calls[0][3])
    assert body["title"] == "t"
    assert body["body"] == "b"
    assert row["id"] == 1
    assert row["status"] == "open"


def test_list_issues():
    calls = []

    def transport(method, url, headers, body_bytes):
        calls.append((method, url, headers, body_bytes))
        return 200, json.dumps([{"number": 2, "title": "x", "state": "open", "labels": [{"name": "open"}]}]).encode()

    b = make_board(transport)
    rows = b.rows()
    assert calls[0][0] == "GET"
    # state=all: the issues API defaults to open-only, which would drop rows
    # closed as done from the board (see tests/test_github_board_closed.py).
    assert calls[0][1] == "https://api.github.com/repos/owner/repo/issues?state=all"
    assert rows[0]["id"] == 2
    assert rows[0]["title"] == "x"


def test_claim_via_label():
    calls = []

    def transport(method, url, headers, body_bytes):
        calls.append((method, url, headers, body_bytes))
        return 200, json.dumps({"number": 7, "title": "x", "labels": [{"name": "claimed"}]}).encode()

    b = make_board(transport)
    row = b.claim(7)
    assert calls[0][0] == "POST"
    assert calls[0][1] == "https://api.github.com/repos/owner/repo/issues/7/labels"
    body = json.loads(calls[0][3])
    assert body == {"labels": ["claimed"]}
    assert row["status"] == "claimed"


def test_note_via_comment():
    calls = []

    def transport(method, url, headers, body_bytes):
        calls.append((method, url, headers, body_bytes))
        return 201, json.dumps({"id": 99, "body": "hello"}).encode()

    b = make_board(transport)
    res = b.note(7, "hello")
    assert calls[0][0] == "POST"
    assert calls[0][1] == "https://api.github.com/repos/owner/repo/issues/7/comments"
    body = json.loads(calls[0][3])
    assert body == {"body": "hello"}
    assert isinstance(res, dict)


def test_row_returns_issue():
    def transport(method, url, headers, body_bytes):
        return 200, json.dumps({"number": 42, "title": "x", "labels": []}).encode()

    b = make_board(transport)
    r = b.row("42")
    assert r["id"] == 42
    assert r["title"] == "x"


def test_headers():
    calls = []

    def transport(method, url, headers, body_bytes):
        calls.append((method, url, headers, body_bytes))
        return 200, b"[]"

    b = make_board(transport)
    b.rows()
    h = calls[0][2]
    assert h["Authorization"] == "Bearer " + TOKEN
    assert h["Content-Type"] == "application/json"


def test_status_filter():
    def transport(method, url, headers, body_bytes):
        return 200, json.dumps([
            {"number": 1, "title": "a", "labels": [{"name": "open"}]},
            {"number": 2, "title": "b", "labels": [{"name": "claimed"}]},
        ]).encode()

    b = make_board(transport)
    rows = b.rows(status="claimed")
    assert len(rows) == 1
    assert rows[0]["id"] == 2


def test_board_backend_subclass():
    bb = pytest.importorskip("superleader.board_backend")
    assert issubclass(github_board.GithubBoard, bb.BoardBackend)


def test_no_network_default_transport(monkeypatch):
    import urllib.request

    captured = {}

    def fake_urlopen(req, timeout=None):
        captured["timeout"] = timeout
        captured["url"] = req.full_url

        class R:
            status = 200

            def read(self):
                return b"[]"

            def __enter__(self):
                return self

            def __exit__(self, *a):
                return False

        return R()

    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)
    b = github_board.GithubBoard("o", "r", TOKEN, transport=None)
    assert b.rows() == []
    assert captured["timeout"] == 60
