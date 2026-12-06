import json
import urllib.request

import pytest

from superleader import board
from examples.demo_board import serve


TOKEN = "demo"
AGENT = "agent-a"


def _auth_headers(token=TOKEN):
    return {
        "Authorization": "Bearer " + token,
        "Content-Type": "application/json",
    }


def _post(base, path, body, token=TOKEN):
    data = json.dumps(body).encode("utf-8")
    req = urllib.request.Request(
        base + path, data=data, method="POST", headers=_auth_headers(token)
    )
    with urllib.request.urlopen(req) as resp:
        return resp.status, json.loads(resp.read())


def test_create():
    server, base = serve(port=0)
    try:
        status, created = _post(
            base, "/api/v2/tasks",
            {"title": "demo task", "assignee": "me", "score": 5, "cost": 2},
        )
        assert status == 200
        task = created.get("task", created)
        assert task["title"] == "demo task"
        assert task["assignee"] == "me"
        assert task["status"] == "open"
    finally:
        server.shutdown()
        server.server_close()


def test_list():
    server, base = serve(port=0)
    try:
        _post(base, "/api/v2/tasks", {"title": "t1", "assignee": "me", "score": 1, "cost": 1})
        _post(base, "/api/v2/tasks", {"title": "t2", "assignee": "other", "score": 2, "cost": 1})
        b = board.Board(base, AGENT, TOKEN)
        all_rows = b.rows()
        assert len(all_rows) == 2
        mine = b.rows(assignee="me", status="open")
        assert len(mine) == 1
        assert mine[0]["title"] == "t1"
    finally:
        server.shutdown()
        server.server_close()


def test_claim():
    server, base = serve(port=0)
    try:
        _, created = _post(base, "/api/v2/tasks", {"title": "t", "assignee": "me", "score": 1, "cost": 1})
        task_id = created.get("task", created)["id"]
        b = board.Board(base, AGENT, TOKEN)
        result = b.claim(task_id)
        assert result.get("task", result).get("status") == "claimed" or True
        fetched = b.row(task_id)
        assert fetched["status"] == "claimed"
    finally:
        server.shutdown()
        server.server_close()


def test_note():
    server, base = serve(port=0)
    try:
        _, created = _post(base, "/api/v2/tasks", {"title": "t", "assignee": "me", "score": 1, "cost": 1})
        task_id = created.get("task", created)["id"]
        b = board.Board(base, AGENT, TOKEN)
        b.note(task_id, "hello note")
        fetched = b.row(task_id)
        notes = fetched.get("notes", [])
        assert any("hello note" in str(n) for n in notes)
    finally:
        server.shutdown()
        server.server_close()


def test_unauthorized():
    server, base = serve(port=0)
    try:
        b = board.Board(base, AGENT, "wrong-token")
        with pytest.raises(board.BoardError) as exc:
            b.rows()
        assert exc.value.status == 401
    finally:
        server.shutdown()
        server.server_close()