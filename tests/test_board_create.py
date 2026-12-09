"""Tests for the hosted board client's fifth call, ``create``.

The hosted board must offer the same five calls as the owned backends. These
tests drive ``Board.create`` through a recording fake transport, so the request
method, URL, payload and error mapping are all observable without a network.
"""

import json

import pytest

from superleader import board


TOKEN = "create-secret-token-do-not-leak"
AGENT = "agent-a"


class FakeBoardTransport:
    """Record requests and keep created tasks so ``row`` can read them back."""

    def __init__(self):
        self.calls = []
        self.tasks = {}
        self._next_id = 0

    def __call__(self, method, url, headers, body_bytes):
        self.calls.append((method, url, headers, body_bytes))
        if method == "POST" and url.endswith("/api/v2/tasks"):
            payload = json.loads(body_bytes.decode("utf-8"))
            self._next_id += 1
            task = dict(payload)
            task.update({"id": str(self._next_id), "status": "open", "notes": []})
            self.tasks[task["id"]] = task
            return 200, json.dumps({"task": task}).encode("utf-8"), {}
        if method == "GET" and "/api/v2/tasks/" in url:
            task_id = url.rsplit("/", 1)[1]
            task = self.tasks.get(task_id)
            if task is None:
                return 404, b'{"error":"not found"}', {}
            return 200, json.dumps({"task": task}).encode("utf-8"), {}
        return 404, b'{"error":"not found"}', {}


def make_board(transport):
    return board.Board("http://example.com", AGENT, TOKEN, transport=transport)


def test_create_posts_payload_and_returns_unwrapped_task():
    fake = FakeBoardTransport()
    b = make_board(fake)

    created = b.create(
        {"title": "first row", "assignee": "a1", "score": 9, "cost": 2}
    )

    method, url, headers, body_bytes = fake.calls[0]
    assert method == "POST"
    assert url == "http://example.com/api/v2/tasks"
    assert headers["Authorization"] == "Bearer " + TOKEN
    assert json.loads(body_bytes.decode("utf-8")) == {
        "title": "first row",
        "assignee": "a1",
        "score": 9,
        "cost": 2,
    }

    assert created["id"] == "1"
    assert created["title"] == "first row"
    assert created["assignee"] == "a1"
    assert created["score"] == 9
    assert created["cost"] == 2

    fetched = b.row(created["id"])
    assert fetched["id"] == created["id"]
    assert fetched["title"] == "first row"
    assert fetched["assignee"] == "a1"
    assert fetched["score"] == 9
    assert fetched["cost"] == 2


def test_create_accepts_string_mapping_and_keyword_shapes_alike():
    fake = FakeBoardTransport()
    b = make_board(fake)

    from_string = b.create("same row", "a1", 9, 2)
    from_mapping = b.create(
        {"title": "same row", "assignee": "a1", "score": 9, "cost": 2}
    )
    from_keywords = b.create(
        title="same row", assignee="a1", score=9, cost=2
    )

    payloads = [
        json.loads(call[3].decode("utf-8")) for call in fake.calls
    ]
    expected = {
        "title": "same row",
        "assignee": "a1",
        "score": 9,
        "cost": 2,
    }
    assert payloads == [expected, expected, expected]
    for created in (from_string, from_mapping, from_keywords):
        assert created["title"] == "same row"
        assert created["assignee"] == "a1"
        assert created["score"] == 9
        assert created["cost"] == 2
        assert fake.tasks[created["id"]]["id"] == created["id"]
    assert from_keywords["id"] == "3"


def test_create_without_title_raises_before_any_request():
    fake = FakeBoardTransport()
    b = make_board(fake)

    with pytest.raises(board.BoardError):
        b.create()
    with pytest.raises(board.BoardError):
        b.create(assignee="a1", score=9, cost=2)

    assert fake.calls == []


def test_create_error_status_raises_redacted_board_error():
    def transport(method, url, headers, body_bytes):
        return 401, json.dumps({"error": "bad token " + TOKEN}).encode("utf-8")

    b = make_board(transport)

    with pytest.raises(board.BoardError) as excinfo:
        b.create("first row")

    assert excinfo.value.status == 401
    assert TOKEN not in str(excinfo.value)
    assert "[redacted]" in str(excinfo.value)
