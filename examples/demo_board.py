"""examples.demo_board - a tiny in-memory board server for trying the kit.

This module exists so a new user can exercise :mod:`superleader.board` (and the rest of
the kit) without an account or a network: it implements the five endpoints the board
client calls, keeps its tasks in memory, and runs on ``127.0.0.1`` only.

Usage::

    from examples.demo_board import serve
    server, base_url = serve(port=0)
    # ... use superleader.board.Board(base_url, "agent", "demo") ...
    server.shutdown()
    server.server_close()
"""

import json
import threading
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs, unquote, urlparse

# The only token this demo accepts. It is a public demo credential, not a secret.
DEMO_TOKEN = "demo"


class _Handler(BaseHTTPRequestHandler):
    """HTTP handler implementing the five board endpoints."""

    # Keep the test output clean.
    def log_message(self, format, *args):  # noqa: A002 - matches BaseHTTPRequestHandler signature
        return

    def _send(self, status, payload):
        data = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _read_json(self):
        length = int(self.headers.get("Content-Length", "0") or 0)
        raw = self.rfile.read(length) if length > 0 else b""
        if not raw:
            return {}
        try:
            obj = json.loads(raw.decode("utf-8"))
        except (ValueError, TypeError, UnicodeDecodeError):
            return {}
        return obj if isinstance(obj, dict) else {}

    def _authorized(self):
        auth = self.headers.get("Authorization", "")
        parts = auth.split(None, 1)
        if len(parts) != 2 or parts[0].lower() != "bearer":
            return False
        return parts[1].strip() == DEMO_TOKEN

    def _find_task(self, task_id):
        for task in self.server.tasks:
            if str(task.get("id")) == str(task_id):
                return task
        return None

    def _task_id_from_path(self, path, suffix=""):
        # path looks like /api/v2/tasks/<id> or /api/v2/tasks/<id>/<suffix>
        prefix = "/api/v2/tasks/"
        if not path.startswith(prefix):
            return None
        rest = path[len(prefix):]
        if suffix:
            if not rest.endswith("/" + suffix):
                return None
            rest = rest[: -(len(suffix) + 1)]
        if not rest or "/" in rest:
            return None
        return unquote(rest)

    def do_GET(self):
        if not self._authorized():
            self._send(401, {"error": "unauthorized"})
            return
        parsed = urlparse(self.path)
        path = parsed.path.rstrip("/")
        if path == "/api/v2/tasks":
            params = parse_qs(parsed.query, keep_blank_values=True)
            tasks = list(self.server.tasks)
            if "assignee" in params:
                value = params["assignee"][0] if params["assignee"] else ""
                tasks = [t for t in tasks if t.get("assignee") == value]
            if "status" in params:
                value = params["status"][0] if params["status"] else ""
                tasks = [t for t in tasks if t.get("status") == value]
            self._send(200, {"tasks": tasks})
            return
        task_id = self._task_id_from_path(path)
        if task_id is not None:
            task = self._find_task(task_id)
            if task is None:
                self._send(404, {"error": "not found"})
                return
            self._send(200, {"task": task})
            return
        self._send(404, {"error": "not found"})

    def do_POST(self):
        if not self._authorized():
            self._send(401, {"error": "unauthorized"})
            return
        parsed = urlparse(self.path)
        path = parsed.path.rstrip("/")
        body = self._read_json()

        if path == "/api/v2/tasks":
            with self.server.lock:
                self.server._next_id += 1
                new_id = str(self.server._next_id)
            task = {
                "id": new_id,
                "title": body.get("title"),
                "assignee": body.get("assignee"),
                "score": body.get("score", 0),
                "cost": body.get("cost", 0),
                "status": "open",
                "notes": [],
            }
            with self.server.lock:
                self.server.tasks.append(task)
            self._send(200, {"task": task})
            return

        task_id = self._task_id_from_path(path, "claim")
        if task_id is not None:
            task = self._find_task(task_id)
            if task is None:
                self._send(404, {"error": "not found"})
                return
            task["status"] = "claimed"
            if "agent" in body:
                task["claimed_by"] = body.get("agent")
            elif "by" in body:
                task["claimed_by"] = body.get("by")
            self._send(200, {"task": task})
            return

        task_id = self._task_id_from_path(path, "update")
        if task_id is not None:
            task = self._find_task(task_id)
            if task is None:
                self._send(404, {"error": "not found"})
                return
            note_entry = {
                "by": body.get("by"),
                "note": body.get("note"),
            }
            task["notes"].append(note_entry)
            self._send(200, {"task": task})
            return

        self._send(404, {"error": "not found"})


def serve(port=0):
    """Start a demo board server on ``127.0.0.1`` and return ``(server, base_url)``.

    The server runs in a background daemon thread. Call ``server.shutdown()`` (and
    ``server.server_close()``) when finished. ``port=0`` picks a free port.
    """
    server = ThreadingHTTPServer(("127.0.0.1", port), _Handler)
    server.daemon_threads = True
    server.tasks = []
    server.lock = threading.Lock()
    server._next_id = 0
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    base_url = "http://127.0.0.1:%d" % server.server_port
    return server, base_url

def _seed_rows(server):
    """Create the four example rows used by ``--seed``."""
    rows = [
        ("demo: high value for a1", "a1", 9, 1),
        ("demo: mid value for a1", "a1", 4, 2),
        ("demo: high value for a2", "a2", 8, 1),
        ("demo: low value for a2", "a2", 2, 1),
    ]
    with server.lock:
        for title, assignee, score, cost in rows:
            server._next_id += 1
            new_id = str(server._next_id)
            server.tasks.append({
                "id": new_id,
                "title": title,
                "assignee": assignee,
                "score": score,
                "cost": cost,
                "status": "open",
                "notes": [],
            })


if __name__ == "__main__":
    import argparse
    import time

    parser = argparse.ArgumentParser(description="Serve the in-memory demo board.")
    parser.add_argument("--port", type=int, default=8765, help="port to listen on (default: 8765)")
    parser.add_argument("--seed", action="store_true", help="create four example rows at start")
    args = parser.parse_args()

    server, base_url = serve(args.port)
    if args.seed:
        _seed_rows(server)
    print("demo board listening on %s" % base_url, flush=True)
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        pass
    finally:
        server.shutdown()
        server.server_close()
