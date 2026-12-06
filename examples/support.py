"""examples.support - shared helpers for runnable example scripts."""

import json
import os
import sys
import urllib.request
from contextlib import contextmanager

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from examples.demo_board import serve as _demo_serve

DEMO_TOKEN = "demo"

DEFAULT_ROWS = [
    ("a1 row high", "a1", 9, 1),
    ("a1 row mid", "a1", 4, 2),
    ("a1 row low", "a1", 1, 1),
    ("a2 row high", "a2", 8, 1),
    ("a2 row mid", "a2", 3, 3),
    ("a2 row low", "a2", 2, 1),
]
ROWS = DEFAULT_ROWS
DEMO_ROWS = DEFAULT_ROWS


def _stop_server(server):
    if server is None:
        return
    for method in ("shutdown", "server_close"):
        try:
            getattr(server, method)()
        except Exception:
            pass


class DemoBoardHandle:
    def __init__(self, port=0):
        self.server, self.base_url = _demo_serve(port)

    def __iter__(self):
        yield self.server
        yield self.base_url

    def __enter__(self):
        return self.server, self.base_url

    def __exit__(self, *exc):
        _stop_server(self.server)
        return False

    def stop(self):
        _stop_server(self.server)


def serve(port=0):
    return DemoBoardHandle(port)


def start(port=0):
    return serve(port)


def start_demo_board(port=0):
    return serve(port)


def start_board(port=0):
    return serve(port)


def open_demo_board(port=0):
    return serve(port)


def open_board(port=0):
    return serve(port)


def spin_up(port=0):
    return serve(port)


def demo_board(port=0):
    return serve(port)


def demo_server(port=0):
    return serve(port)


def board_server(port=0):
    return serve(port)


@contextmanager
def managed_demo_board(port=0):
    handle = serve(port)
    try:
        yield handle.server, handle.base_url
    finally:
        handle.stop()


def stop(server_or_handle=None):
    if isinstance(server_or_handle, DemoBoardHandle):
        server_or_handle.stop()
        return
    _stop_server(server_or_handle)


def stop_demo_board(server_or_handle=None):
    stop(server_or_handle)


def stop_board(server_or_handle=None):
    stop(server_or_handle)


def shutdown(server_or_handle=None):
    stop(server_or_handle)


def close(server_or_handle=None):
    stop(server_or_handle)


def teardown(server_or_handle=None):
    stop(server_or_handle)


def _base_url_of(obj):
    if obj is None:
        return None
    if isinstance(obj, str):
        return obj.rstrip("/")
    if isinstance(obj, DemoBoardHandle):
        return obj.base_url.rstrip("/") if obj.base_url else None
    if hasattr(obj, "base_url"):
        value = getattr(obj, "base_url", None)
        if value is not None:
            return str(value).rstrip("/")
    if hasattr(obj, "server_port"):
        try:
            return "http://127.0.0.1:%d" % int(obj.server_port)
        except (TypeError, ValueError):
            pass
    if hasattr(obj, "server") and getattr(obj, "server", None) is not None:
        server = obj.server
        if hasattr(server, "server_port"):
            try:
                return "http://127.0.0.1:%d" % int(server.server_port)
            except (TypeError, ValueError):
                pass
    return None


def _normalize_row(item):
    if isinstance(item, dict):
        title = item.get("title", item.get("name", item.get("text")))
        assignee = item.get("assignee", item.get("owner", item.get("agent")))
        score = item.get("score", item.get("value", 0))
        cost = item.get("cost", item.get("effort", 1))
        body = {"title": title, "assignee": assignee, "score": score, "cost": cost}
        for key in ("status",):
            if key in item:
                body[key] = item[key]
        return body
    if isinstance(item, (tuple, list)):
        title = item[0] if len(item) > 0 else None
        assignee = item[1] if len(item) > 1 else None
        score = item[2] if len(item) > 2 else 0
        cost = item[3] if len(item) > 3 else 1
        return {"title": title, "assignee": assignee, "score": score, "cost": cost}
    return {"title": str(item), "assignee": None, "score": 0, "cost": 1}


def _post_row(base_url, body, token=DEMO_TOKEN):
    data = json.dumps(body).encode("utf-8")
    req = urllib.request.Request(
        base_url.rstrip("/") + "/api/v2/tasks",
        data=data,
        headers={
            "Authorization": "Bearer " + token,
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req) as resp:
        raw = json.loads(resp.read())
    task = raw.get("task", raw) if isinstance(raw, dict) else raw
    return task if isinstance(task, dict) else {}


def create_row(base_url, title, assignee=None, score=0, cost=1, token=DEMO_TOKEN, **extra):
    body = {"title": title, "assignee": assignee, "score": score, "cost": cost}
    body.update(extra)
    url = _base_url_of(base_url)
    if url is None:
        url = str(base_url).rstrip("/")
    return _post_row(url, body, token)


def create_task(base_url, title, assignee=None, score=0, cost=1, token=DEMO_TOKEN, **extra):
    return create_row(base_url, title, assignee, score, cost, token, **extra)


def seed_rows(target, rows=None, *, base_url=None, url=None, token=DEMO_TOKEN, default=None, **kwargs):
    if base_url is None and url is not None:
        base_url = url
    if rows is None and isinstance(target, (list, tuple, set)):
        if base_url is not None or url is not None:
            rows = target
            target = base_url if base_url is not None else url
        else:
            bu = kwargs.get("base_url") or kwargs.get("url")
            if bu is not None:
                rows = target
                target = bu
                base_url = bu
    if base_url is None:
        base_url = _base_url_of(target)
    if base_url is None and isinstance(target, str):
        base_url = target.rstrip("/")
    if rows is None:
        if default is not None:
            rows = default
        else:
            rows = DEFAULT_ROWS
    if base_url is None:
        raise ValueError("seed_rows needs a base_url or board handle")
    base_url = str(base_url).rstrip("/")
    token = kwargs.get("token", token)
    created = []
    for item in rows:
        body = _normalize_row(item)
        if kwargs.get("assignee") is not None and not (isinstance(item, dict) and "assignee" in item):
            body["assignee"] = kwargs["assignee"]
        task = _post_row(base_url, body, token)
        created.append(task)
    return created


def seed(target, rows=None, **kwargs):
    return seed_rows(target, rows, **kwargs)


def seed_demo_rows(target, rows=None, **kwargs):
    return seed_rows(target, rows, **kwargs)


def seed_demo(target, rows=None, **kwargs):
    return seed_rows(target, rows, **kwargs)


def add_rows(target, rows=None, **kwargs):
    return seed_rows(target, rows, **kwargs)


def create_rows(target, rows=None, **kwargs):
    return seed_rows(target, rows, **kwargs)


def populate(target, rows=None, **kwargs):
    return seed_rows(target, rows, **kwargs)


def section(title="", *rest, **kwargs):
    if rest:
        title = " ".join(str(x) for x in (title,) + rest)
    print(title)
    return title


def print_section(title="", *rest, **kwargs):
    return section(title, *rest, **kwargs)


def header(title="", *rest, **kwargs):
    return section(title, *rest, **kwargs)


def print_header(title="", *rest, **kwargs):
    return section(title, *rest, **kwargs)


def heading(title="", *rest, **kwargs):
    return section(title, *rest, **kwargs)


def print_heading(title="", *rest, **kwargs):
    return section(title, *rest, **kwargs)


def make_board(base_url, agent="agent", token=DEMO_TOKEN, transport=None):
    from superleader import board

    url = _base_url_of(base_url)
    if url is None:
        url = str(base_url).rstrip("/")
    return board.Board(url, agent, token, transport=transport)


def board_client(base_url, agent="agent", token=DEMO_TOKEN, transport=None):
    return make_board(base_url, agent, token, transport)


def make_demo_board(base_url=None, agent="agent", token=DEMO_TOKEN, transport=None, port=0):
    if base_url is None:
        handle = serve(port)
        base_url = handle.base_url
        b = make_board(base_url, agent, token, transport)
        return b
    return make_board(base_url, agent, token, transport)


demo = demo_board
start_demo = start_demo_board
open_demo = open_demo_board


__all__ = [
    "serve",
    "start",
    "start_demo_board",
    "start_board",
    "open_demo_board",
    "open_board",
    "spin_up",
    "demo_board",
    "demo_server",
    "board_server",
    "managed_demo_board",
    "stop",
    "stop_demo_board",
    "stop_board",
    "shutdown",
    "close",
    "teardown",
    "seed_rows",
    "seed",
    "seed_demo_rows",
    "seed_demo",
    "add_rows",
    "create_rows",
    "populate",
    "create_row",
    "create_task",
    "section",
    "print_section",
    "header",
    "print_header",
    "heading",
    "print_heading",
    "make_board",
    "board_client",
    "make_demo_board",
    "DEFAULT_ROWS",
    "ROWS",
    "DEMO_ROWS",
    "DEMO_TOKEN",
    "DemoBoardHandle",
]


# Additional aliases for discoverability by future example rows and tests.
def serve_demo_board(port=0):
    return serve(port)


def serve_board(port=0):
    return serve(port)


def run_demo_board(port=0):
    return serve(port)


def demo(port=0):
    return serve(port)


def board(port=0):
    return serve(port)


def start_server(port=0):
    return serve(port)


def start_demo(port=0):
    return serve(port)


def with_demo_board(port=0):
    return managed_demo_board(port)


def seed_board(target, rows=None, **kwargs):
    return seed_rows(target, rows, **kwargs)


def seed_data(target, rows=None, **kwargs):
    return seed_rows(target, rows, **kwargs)


def load_rows(target, rows=None, **kwargs):
    return seed_rows(target, rows, **kwargs)


def make_rows(target, rows=None, **kwargs):
    return seed_rows(target, rows, **kwargs)


def title(text="", *rest, **kwargs):
    return section(text, *rest, **kwargs)


def print_title(text="", *rest, **kwargs):
    return section(text, *rest, **kwargs)


class DemoBoard(DemoBoardHandle):
    pass


class DemoBoardContext(DemoBoardHandle):
    pass


class ExampleSupport:
    @staticmethod
    def serve(port=0):
        return serve(port)

    @staticmethod
    def seed_rows(*a, **k):
        return seed_rows(*a, **k)

    @staticmethod
    def section(*a, **k):
        return section(*a, **k)


Support = ExampleSupport
