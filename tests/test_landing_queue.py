import json
from pathlib import Path

from superleader import landing_queue


def test_enqueue_list(tmp_path):
    path = tmp_path / "q.json"
    item = landing_queue.enqueue(path, row="r1", branch="b1", worktree="/tmp/wt", status="queued")
    assert item["row"] == "r1"
    items = landing_queue.list(path)
    assert len(items) == 1
    assert items[0]["branch"] == "b1"
    assert items[0]["worktree"] == "/tmp/wt"
    assert items[0]["status"] == "queued"


def test_dequeue_order(tmp_path):
    path = tmp_path / "q.json"
    landing_queue.enqueue(path, row="r1", branch="b1", worktree="w1", status="queued")
    landing_queue.enqueue(path, row="r2", branch="b2", worktree="w2", status="queued")
    first = landing_queue.dequeue(path)
    assert first["row"] == "r1"
    remaining = landing_queue.list(path)
    assert [i["row"] for i in remaining] == ["r2"]
    second = landing_queue.dequeue(path)
    assert second["row"] == "r2"
    assert landing_queue.dequeue(path) is None


def test_persistence(tmp_path):
    path = tmp_path / "q.json"
    landing_queue.enqueue(path, row="r1", branch="b1", worktree="w1", status="queued")
    # new instance / re-read
    items = landing_queue.list(path)
    assert len(items) == 1
    q = landing_queue.LandingQueue(path)
    assert len(q) == 1
    assert q.list()[0]["row"] == "r1"


def test_class_form(tmp_path):
    path = tmp_path / "q.json"
    q = landing_queue.LandingQueue(path)
    q.enqueue(row="r1", branch="b1", worktree="w1", status="queued")
    assert len(q) == 1
    assert q.dequeue()["row"] == "r1"
    assert q.list() == []


def test_empty_list(tmp_path):
    path = tmp_path / "missing.json"
    assert landing_queue.list(path) == []
