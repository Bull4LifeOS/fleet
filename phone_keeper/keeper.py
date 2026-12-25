"""The keeper: runs the agent program for one task and brings it to a clean end.

It waits until the phone may work, starts the agent, writes down what it does, freezes it (and everything it started) while the
phone is too hot or too empty, and ends it at the limit of time or memory or when somebody says stop. Freezing loses no work:
the same processes go on when the phone is cool again."""
import fcntl
import json
import os
import shlex
import signal
import subprocess
import sys
import threading
import time

from . import memory, power, procs
from .settings import read_json, write_json

OWN_ENV = ("PATH", "PREFIX", "TMPDIR", "LANG", "LD_LIBRARY_PATH", "ANDROID_ROOT", "ANDROID_DATA", "TERMUX_VERSION")
DEPTH = "PHONE_AGENT_DEPTH"


def folders(conf):
    b = conf["base"]
    f = {n: os.path.join(b, n) for n in ("runs", "memory", "inbox", "agent", "home", "slots")}
    for p in f.values():
        os.makedirs(p, exist_ok=True)
    return f


def me_cmd():
    """how the agent calls this program again"""
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return "PYTHONSAFEPATH=1 PYTHONPATH=%s %s -m phone_keeper" % (shlex.quote(root), shlex.quote(sys.executable))


def door_files(conf, where):
    """the agent program's own two settings files: our door is its only provider, and the pass is named by its file, never copied"""
    write_json(os.path.join(where, "models.json"), {"providers": {"door": {
        "baseUrl": conf["door_url"], "api": "openai-completions", "authHeader": True,
        "apiKey": "!cat " + shlex.quote(conf["pass_file"]),
        "models": [{"id": conf["model"], "name": conf["model"], "contextWindow": conf["context"], "maxTokens": 16384}]}}})
    write_json(os.path.join(where, "settings.json"), {"retry": {"enabled": True, "maxRetries": 6, "baseDelayMs": 4000},
                                                      "cacheWarming": "off", "enableInstallTelemetry": False})


def child_env(conf, run_id, depth):
    """a short list, so that nothing of the shell that started us reaches the agent by accident. A helper's agent carries its asker's
    mark, so heat, memory and the word stop reach it with the rest of the task"""
    run_id = os.environ.get(procs.MARK) or run_id if depth > 1 else run_id
    env = {k: os.environ[k] for k in OWN_ENV if k in os.environ}
    env.update({"HOME": os.path.join(conf["base"], "home"), "PI_OFFLINE": "1", "PI_SKIP_VERSION_CHECK": "1", "NO_COLOR": "1",
                "PHONE_AGENT_BASE": conf["base"], procs.MARK: run_id, DEPTH: str(depth)})
    hook = os.path.join(env.get("PREFIX", "/nowhere"), "lib", "libtermux-exec-ld-preload.so")
    if os.path.exists(hook):               # without it "#!/usr/bin/env node" finds nothing in Termux
        env["LD_PRELOAD"] = hook
    return env


class Reader(threading.Thread):
    """reads the agent's lines as they come; keeps the whole messages and tool results, drops the word-by-word pieces"""

    def __init__(self, pipe, path):
        super().__init__(daemon=True)
        self.pipe, self.path = pipe, path
        self.answer, self.error, self.turns, self.tools, self.tokens, self.models, self.doing = "", "", 0, 0, 0, [], "starting"
        self.settled = False

    def run(self):
        with open(self.path, "w", encoding="utf-8") as out:
            for raw in self.pipe:
                try:
                    ev = json.loads(raw)
                except ValueError:
                    continue
                if not isinstance(ev, dict) or ev.get("type") == "message_update":
                    continue
                if ev.get("type") != "agent_end":        # it repeats every message
                    out.write(json.dumps(ev) + "\n")
                    out.flush()
                self.take(ev)

    def take(self, ev):
        kind = ev.get("type")
        if kind == "tool_execution_start":
            self.tools += 1
            args = ev.get("args") if isinstance(ev.get("args"), dict) else {}
            self.doing = ("%s %s" % (ev.get("toolName"), args.get("command") or args.get("path") or "")).strip()
        elif kind == "message_end":
            m = ev.get("message") if isinstance(ev.get("message"), dict) else {}
            if m.get("role") != "assistant":
                return
            self.turns += 1
            self.doing = "thinking"
            u = m.get("usage") if isinstance(m.get("usage"), dict) else {}
            self.tokens += int(u.get("totalTokens") or 0)
            name = m.get("responseModel") or m.get("model")
            if name and name not in self.models:
                self.models.append(name)
            c = m.get("content")
            text = c if isinstance(c, str) else "".join(p.get("text", "") for p in c or [] if isinstance(p, dict) and p.get("type") == "text")
            self.error = str(m.get("errorMessage") or "") if m.get("stopReason") in ("error", "aborted") else ""
            if text.strip():
                self.answer = text.strip()
        elif kind == "agent_settled":
            self.settled = True


class Keeper:
    """one task from the asking to the result; the clock, the sleep and the phone's readings can be put in by a test"""

    def __init__(self, conf, read_power=None, free_mb=procs.free_mb, step_s=1.0, say=None):
        self.conf, self.dirs = conf, folders(conf)
        self.read_power = read_power or (lambda: power.read(conf))
        self.free_mb, self.step_s = free_mb, step_s
        self.say = say or (lambda line: None)
        self.state_path = os.path.join(conf["base"], "state.json")
        self.stop_path = os.path.join(conf["base"], "stop")

    # ---- what the phone's app shows ---------------------------------------------------------------------------------------
    def state(self, state, line, **more):
        write_json(self.state_path, dict(more, state=state, line=line[:160], at=int(time.time()), pid=os.getpid()))

    def stop_asked(self):
        return os.path.exists(self.stop_path)

    def wait_until_cool(self, run_id, title):
        """-> (seconds waited, why it may not start or '')"""
        t0, resting, power_now = time.monotonic(), False, None
        while True:
            power_now = self.read_power()
            resting, why = power.rests(self.conf, power_now, resting)
            if not resting:
                return time.monotonic() - t0, ""
            if self.stop_asked():
                return time.monotonic() - t0, "stopped"
            if time.monotonic() - t0 > self.conf["rest_limit_s"]:
                return time.monotonic() - t0, "rested too long (%s)" % why
            self.state("resting", "resting before \"%s\": %s" % (title, why), run=run_id)
            time.sleep(self.step_s)

    def run(self, task, cwd=None, run_id=None, title=None, helper=False):
        """-> the result, also written to runs/<id>/result.json and as one line to log.jsonl"""
        conf = self.conf
        depth = int(os.environ.get(DEPTH) or 0) + 1 if helper else 1
        run_id = run_id or time.strftime("%Y%m%d-%H%M%S", time.gmtime()) + "-%d" % os.getpid()
        title = " ".join((title or task).split())[:60]
        home = os.path.join(self.dirs["runs"], run_id)
        cwd = os.path.abspath(cwd or os.path.join(home, "work"))
        os.makedirs(home, exist_ok=True)
        os.makedirs(cwd, exist_ok=True)
        p0 = self.read_power()
        res = {"id": run_id, "title": title, "at": int(time.time()), "end": "", "ok": False, "answer": "", "helper": helper,
               "before": p0, "wait_s": 0.0, "rest_s": 0.0, "work_s": 0.0, "peak_mb": 0.0, "max_c": p0["temp_c"], "made_to_stop": 0}
        reader = None
        try:
            if not helper:
                res["wait_s"], res["end"] = self.wait_until_cool(run_id, title)
                if not res["end"] and (self.free_mb() or 0) < conf["floor_mb"]:
                    res["end"] = "not started: under %d MB of memory free" % conf["floor_mb"]
            if not res["end"]:
                reader = self._work(task, cwd, home, run_id, title, helper, depth, res)
        except Exception as e:                 # the log must have a line for every task that was asked for
            res["end"] = "keeper fault: %s: %s" % (type(e).__name__, str(e)[:200])
        finally:
            if not helper:                     # a helper shares its asker's mark: ending "all of them" would end the asker too
                res["made_to_stop"] = procs.stop_all(run_id, conf["grace_s"])
        if reader is not None:
            reader.join(5)
            res.update(answer=reader.answer, turns=reader.turns, tools=reader.tools, tokens=reader.tokens, models=reader.models)
            if res["end"] == "done" and (reader.error or not reader.answer):
                res["end"] = "no answer: " + (reader.error or "the agent said nothing")[:300]
        res["ok"] = res["end"] == "done"
        res["after"] = self.read_power()
        for k in ("wait_s", "rest_s", "work_s", "peak_mb"):
            res[k] = round(res[k], 1)
        write_json(os.path.join(home, "result.json"), res)
        with open(os.path.join(conf["base"], "log.jsonl"), "a", encoding="utf-8") as fh:
            fh.write(json.dumps(dict(res, answer=res["answer"][:200]), sort_keys=True) + "\n")
        if not helper:
            self.state("idle", "last: \"%s\" %s, %d s of work, %d s at rest" % (
                title, "done" if res["ok"] else res["end"], res["work_s"], res["wait_s"] + res["rest_s"]), run=run_id, ok=res["ok"])
        return res

    def _work(self, task, cwd, home, run_id, title, helper, depth, res):
        conf = self.conf
        door_files(conf, self.dirs["agent"])
        words = os.path.join(home, "start.md")
        with open(words, "w", encoding="utf-8") as fh:
            fh.write(memory.start_text(self.dirs["memory"], conf["memory_chars"], me_cmd() if conf["subtasks"] else "", helper))
        cmd = list(conf["agent_cmd"]) + [
            "--print", "--mode", "json", "--offline", "--no-extensions", "--no-mcp", "--no-skills", "--no-prompt-templates",
            "--no-approve", "--agent-dir", self.dirs["agent"], "--session-dir", os.path.join(home, "session"),
            "--provider", "door", "--model", conf["model"], "--tools", conf["tools"], "--append-system-prompt", words, "--", task]
        with open(os.path.join(home, "stderr.txt"), "wb") as err:
            p = subprocess.Popen(cmd, cwd=cwd, env=child_env(conf, run_id, depth), stdin=subprocess.DEVNULL,
                                 stdout=subprocess.PIPE, stderr=err, start_new_session=not helper)
        reader = Reader(p.stdout, os.path.join(home, "events.jsonl"))
        reader.start()
        if not helper:
            self.state("working", "\"%s\" begins" % title, run=run_id, power=res["before"])
        last, resting = time.monotonic(), False
        while p.poll() is None:
            time.sleep(self.step_s)
            now = time.monotonic()
            res["rest_s" if resting else "work_s"] += now - last
            last = now
            if res["work_s"] > conf["limit_s"]:
                res["end"] = "over its time of %d s" % conf["limit_s"]
            elif not helper:
                res["end"] = self._watch(run_id, res)
                resting = self._heat(run_id, title, res, reader, resting)
                if resting and res["rest_s"] > conf["rest_limit_s"]:
                    res["end"] = "rested too long"
            if res["end"]:
                if helper:                     # only its own agent; what that left is ended with the asker's task
                    p.terminate()
                    try:
                        p.wait(conf["grace_s"])
                    except subprocess.TimeoutExpired:
                        p.kill()
                else:
                    res["made_to_stop"] = procs.stop_all(run_id, conf["grace_s"])
                p.wait()
                return reader
        res["end"] = "done" if p.returncode == 0 else "the agent program ended with code %d" % p.returncode
        return reader

    def _watch(self, run_id, res):
        """memory and the word stop -> why to end now, or ''"""
        mb = procs.memory_mb(procs.members(run_id))
        res["peak_mb"] = max(res["peak_mb"], mb)
        if self.stop_asked():
            return "stopped"
        if mb > self.conf["max_mb"]:
            return "over its memory of %d MB" % self.conf["max_mb"]
        free = self.free_mb()
        if free is not None and free < self.conf["floor_mb"]:
            return "the phone had only %d MB free" % free
        return ""

    def _heat(self, run_id, title, res, reader, resting):
        """freezes or wakes the whole task -> resting?"""
        p = self.read_power()
        if p["temp_c"] is not None:
            res["max_c"] = max(res["max_c"] or p["temp_c"], p["temp_c"])
        now, why = power.rests(self.conf, p, resting)
        if now:
            procs.send(procs.members(run_id), signal.SIGSTOP)      # every step again: a child may be younger than the last list
        elif resting:
            procs.send(procs.members(run_id), signal.SIGCONT)
        self.state("resting" if now else "working", ("resting in \"%s\": %s" % (title, why)) if now else
                   "\"%s\", %d s: %s" % (title, res["work_s"], reader.doing), run=run_id, power=p)
        return now


# ---- the doors of the program -----------------------------------------------------------------------------------------------
class Busy(RuntimeError):
    pass


def hold(path):
    """an exclusive lock that the system lets go when its holder dies -> the open file; Busy when another holds it"""
    fh = open(path, "a+", encoding="utf-8")
    try:
        fcntl.flock(fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        fh.close()
        raise Busy(path)
    os.set_inheritable(fh.fileno(), False)
    return fh


def status(conf):
    """what the state file says, and whether a keeper is alive: a killed one cannot write its own end"""
    st = read_json(os.path.join(conf["base"], "state.json"), {}) or {}
    try:
        hold(os.path.join(conf["base"], "keeper.lock")).close()
    except Busy:
        return dict(st, alive=True)
    if st.get("state") in ("working", "resting"):
        st = {"state": "off", "line": "the keeper was ended from outside at work", "at": st.get("at")}
    elif st:
        st = dict(st, state="off")
    return dict(st, alive=False)


def sweep(conf):
    """a keeper that was killed leaves its agent behind: the next one ends it. Call it only while holding the keeper's lock"""
    runs = set(os.listdir(folders(conf)["runs"]))
    left = sorted({r for r in procs.marks().values() if r in runs})
    for r in left:
        procs.stop_all(r, conf["grace_s"])
    return left


def helper_slot(conf, wait_s=600, sleep=time.sleep):
    """one of the places for helpers, waited for -> the held file"""
    end = time.monotonic() + wait_s
    while True:
        for n in range(int(conf["subtasks"])):
            try:
                return hold(os.path.join(folders(conf)["slots"], "helper-%d" % n))
            except Busy:
                continue
        if time.monotonic() > end or not conf["subtasks"]:
            raise Busy("no place for a helper")
        sleep(1)


def next_task(conf):
    """the oldest task file of the inbox -> (path, doc) or None. A file that does not read is put aside, not tried for ever"""
    box = folders(conf)["inbox"]
    for n in sorted(os.listdir(box)):
        if not n.endswith(".json"):
            continue
        path = os.path.join(box, n)
        doc = read_json(path)
        if isinstance(doc, dict) and isinstance(doc.get("task"), str) and doc["task"].strip():
            return path, doc
        os.replace(path, path + ".unreadable")
    return None


def serve(conf, keeper, beat_s=60, idle_s=2.0, until=None):
    """takes the inbox's tasks one after the other until somebody says stop; a line in beats.jsonl each minute, awake or at work"""
    end, done = threading.Event(), 0
    box = folders(conf)["inbox"]
    for n in os.listdir(box):
        if n.endswith(".taken"):                  # a keeper was killed in this task: kept to be read, not tried again, or it could kill for ever
            os.replace(os.path.join(box, n), os.path.join(box, n[:-6] + ".cut"))

    def beats():
        while not end.is_set():
            with open(os.path.join(conf["base"], "beats.jsonl"), "a", encoding="utf-8") as fh:
                st = read_json(keeper.state_path, {}) or {}
                fh.write(json.dumps(dict(keeper.read_power(), at=int(time.time()), pid=os.getpid(), state=st.get("state"),
                                         free_mb=int(keeper.free_mb() or 0)), sort_keys=True) + "\n")
            end.wait(beat_s)
    threading.Thread(target=beats, daemon=True).start()
    try:
        while not keeper.stop_asked() and (until is None or not until(done)):
            got = next_task(conf)
            if got is None:
                keeper.state("idle", "awake, nothing to do")
                time.sleep(idle_s)
                continue
            path, doc = got
            taken = path + ".taken"
            os.replace(path, taken)
            keeper.run(doc["task"], cwd=doc.get("cwd"), run_id=doc.get("id"), title=doc.get("title"))
            os.remove(taken)
            done += 1
    finally:
        end.set()
        keeper.state("off", "the keeper is off")
    return done
