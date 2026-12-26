"""The local door: the one address an agent can reach. It runs under a user of its own and holds the pass of this run.

    POST /v1/chat/completions   a model's answer, fetched from the service with the pass; the agent never sees the pass
    GET  /v1/models             the one name a client asks for
    POST /next                  the next task nobody has, or 204 when there is none. With --from-list the service's list of work says which:
                                it hears the ids of this repository's tasks and names one of them; the text of a task comes from here alone

An agent shows its own word (Authorization: Bearer ...), made for this run, good on this machine alone. What is asked and
answered is not written down; only the counts are, one line an agent, for the comparison.
"""
import argparse
import hmac
import json
import os
import re
import sys
import threading
import time
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from duo import run_pass, tasks  # noqa: E402

BODY_MOST = 4 * 1024 * 1024
CALL_S = 420                      # a good answer took 80 s in the middle and 400 s at most; one that hung took 25 minutes and a whole task
REST_S = 600                      # so long an agent waits when every good model rests; a longer rest is told to it
MODEL = "free"


class Door:
    def __init__(self, words, todo, upstream, pass_word, name, counts_path, opener=None, now=time.time, most=0, listed=False, rest=time.sleep):
        self.most, self.asked = most, 0
        self.listed, self.rest, self.turn = listed, rest, threading.Lock()
        self.words, self.todo, self.upstream = words, list(todo), upstream.rstrip("/")
        self.pass_word, self.name, self.counts_path = pass_word, name, counts_path
        self.open = opener or urllib.request.urlopen
        self.now, self.lock = now, threading.Lock()
        self.counts = {a: {"calls": 0, "answered": 0, "refused": 0, "tokens_in": 0, "tokens_out": 0, "wait_s": 0.0, "longest_s": 0.0, "rested_s": 0, "by": {}, "tasks": []} for a in words}

    def who(self, header):
        """the agent whose word this is, or None"""
        word = header[7:] if (header or "").startswith("Bearer ") else ""
        return next((a for a, w in self.words.items() if word and hmac.compare_digest(w.encode(), word.encode())), None)

    def named(self):
        """the task the service's list names now, or None"""
        for i in range(3):
            if i:
                self.rest(5)
            try:
                i = run_pass.work({"service": self.upstream, "pass": self.pass_word, "name": self.name}, "next", {"has": [t["id"] for t in self.todo]}, self.open).get("id")
                return next((t for t in self.todo if t["id"] == i), None)
            except (OSError, ValueError, AttributeError) as e:
                print("the list did not answer: %s" % e, flush=True)
        return None

    def next(self, agent):
        with self.turn:                                    # one agent after the other: the list is asked over the net, and no model's answer waits for that
            t = None if not self.todo else self.named() if self.listed else self.todo[0]
            if t is None:
                return None
            self.todo.remove(t)
        with self.lock:
            self.counts[agent]["tasks"].append(t["id"])
            self.save()
            return t

    def save(self):
        tmp = self.counts_path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(self.counts, f, indent=1)
        os.replace(tmp, self.counts_path)

    def ask(self, agent, raw):
        """(status, content type, body, retry-after) of the service for one request of an agent"""
        body = json.loads(raw)
        if not isinstance(body, dict) or not body.get("messages"):
            raise ValueError("no messages")
        body["model"] = MODEL                              # which model answers is the service's choice, never an agent's
        req = urllib.request.Request(self.upstream + "/api/v2/openai/chat/completions", data=json.dumps(body).encode(), method="POST", headers={
            "Content-Type": "application/json", "Authorization": "Bearer " + self.pass_word, "X-CC-Agent": self.name,
            "x-b4l-public": "yes", "User-Agent": "duo-door/1"})      # all text here is this public repository's
        late = 0
        for left in (2, 1, 0):
            with self.lock:
                if self.most and self.asked >= self.most:
                    return 403, "application/json", json.dumps({"error": {"message": "the %d calls of this run are used" % self.most}}).encode(), None
                self.asked += 1
            t0 = self.now()
            code, kind, out, after = self.call(req, t0 + CALL_S)
            used = usage(out) if code == 200 else (0, 0, "")
            with self.lock:
                c, took = self.counts[agent], self.now() - t0
                c["calls"] += 1
                c["answered" if code == 200 else "refused"] += 1
                c["tokens_in"] += used[0]
                c["tokens_out"] += used[1]
                by = (used[2] or "no name") if code == 200 else "too long" if code == 504 else "refused %d" % code
                c["by"][by] = c["by"].get(by, 0) + 1
                c["wait_s"], c["longest_s"] = round(c["wait_s"] + took, 1), round(max(c["longest_s"], took), 1)
                self.save()
            late += code == 504
            wait = resting(code, out, after)
            if code == 200 or left == 0 or late == 2 or (code != 504 and wait is None):
                break                                      # an answer that takes too long is asked for once more, a rest is waited for
            if code != 504:
                self.rest(wait)
                with self.lock:
                    c["rested_s"] += wait
        return code, kind, out, after

    def call(self, req, end):
        """(status, content type, body, retry-after); 504 when the answer is not whole at the moment end"""
        try:
            with self.open(req, timeout=CALL_S) as r:
                parts = []
                while part := r.read1(65536):              # piece by piece: a model that thinks in circles keeps the line busy for ever
                    parts.append(part)
                    if self.now() > end:
                        raise TimeoutError
                return r.status, r.headers.get("Content-Type") or "application/json", b"".join(parts), None
        except urllib.error.HTTPError as e:
            return e.code, "application/json", e.read(), e.headers.get("Retry-After")
        except OSError as e:
            if isinstance(e, TimeoutError) or isinstance(getattr(e, "reason", None), TimeoutError):
                return 504, "application/json", json.dumps({"error": {"message": "the answer took too long (%d s)" % CALL_S}}).encode(), None
            return 502, "application/json", json.dumps({"error": {"message": "the service did not answer (%s)" % type(e).__name__}}).encode(), None


def resting(code, out, after):
    """the seconds until a model may be asked again, as the service says it; None when it does not, or when that is longer than REST_S"""
    if code not in (429, 502, 503):
        return None
    try:
        s = int(after) if after else int(json.loads(out)["b4l"]["retry_after_s"])
    except (ValueError, KeyError, TypeError):
        return None
    return s if 0 <= s <= REST_S else None


def usage(raw):
    """(tokens in, tokens out, the model's name) of an answer, plain or as an event stream; 0 and "" where it names none"""
    text = raw.decode("utf-8", "replace")
    parts = [ln[5:].strip() for ln in text.split("\n") if ln.startswith("data:")] or [text]
    best, name = (0, 0), ""
    for p in parts:
        try:
            d = json.loads(p)
            if re.fullmatch(r"[\w./:@-]{1,80}", str(d.get("model") or "")):
                name = d["model"]
            u = d.get("usage") or {}
            best = max(best, (int(u.get("prompt_tokens") or 0), int(u.get("completion_tokens") or 0)))
        except (ValueError, AttributeError, TypeError):
            continue
    return (*best, name)


def handler(door):
    class H(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def log_message(self, *a):                        # no line a request
            pass

        def send(self, code, body=b"", kind="application/json", after=None):
            self.send_response(code)
            self.send_header("Content-Type", kind)
            self.send_header("Content-Length", str(len(body)))
            if after:
                self.send_header("Retry-After", after)
            try:
                self.end_headers()
                self.wfile.write(body)
            except ConnectionError:                        # the agent left; its answer goes nowhere
                self.close_connection = True

        def agent(self):
            a = door.who(self.headers.get("Authorization"))
            if a is None:
                self.close_connection = True
                self.send(401, b'{"error": {"message": "not an agent of this run"}}')
            return a

        def do_GET(self):
            if self.agent() is None:
                return
            if self.path == "/v1/models":
                self.send(200, json.dumps({"object": "list", "data": [{"id": MODEL, "object": "model"}]}).encode())
            else:
                self.send(404, b'{"error": {"message": "this door has no such page"}}')

        def do_POST(self):
            a = self.agent()
            if a is None:
                return
            n = int(self.headers.get("Content-Length") or 0)
            if n > BODY_MOST:
                self.close_connection = True
                return self.send(413, b'{"error": {"message": "too long"}}')
            raw = self.rfile.read(n)
            if self.path == "/next":
                t = door.next(a)
                return self.send(204) if t is None else self.send(200, json.dumps(t).encode())
            if self.path != "/v1/chat/completions":
                return self.send(404, b'{"error": {"message": "this door has no such page"}}')
            try:
                code, kind, out, after = door.ask(a, raw)
            except ValueError as e:
                return self.send(400, json.dumps({"error": {"message": "not a request: %s" % e}}).encode())
            self.send(code, out, kind, after)
    return H


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, required=True)
    ap.add_argument("--state", required=True, help="the door's own folder: words.json, pass.json; it writes counts.json there")
    ap.add_argument("--tasks", required=True)
    ap.add_argument("--only", default="", help="task ids with commas; empty = all")
    ap.add_argument("--calls", type=int, default=0, help="calls to a model for the whole run; 0 = no limit")
    ap.add_argument("--from-list", action="store_true", help="the service's list of work names the next task")
    a = ap.parse_args()
    with open(os.path.join(a.state, "words.json"), encoding="utf-8") as f:
        words = json.load(f)
    with open(os.path.join(a.state, "pass.json"), encoding="utf-8") as f:
        p = json.load(f)
    all_tasks = tasks.read(a.tasks)
    ids = [i for i in a.only.split(",") if i] or list(all_tasks)
    door = Door(words, [all_tasks[i] for i in ids], p["service"], p["pass"], p["name"], os.path.join(a.state, "counts.json"), most=a.calls, listed=a.from_list)
    door.save()
    ThreadingHTTPServer(("127.0.0.1", a.port), handler(door)).serve_forever()


if __name__ == "__main__":
    main()
