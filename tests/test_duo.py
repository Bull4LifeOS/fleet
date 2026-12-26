"""duo: the form of a task, the local door, an agent's loop, the walls' verdict and the step without an agent."""
import io
import json
import os
import re
import subprocess
import sys
import threading
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from duo import check, door, loop, probe, run, run_pass, tasks  # noqa: E402

TASK = {"id": "t1", "title": "a part", "goal": "build it", "files": ["pkg/a.py"], "reads": ["README.md"], "test": ["python3", "-m", "unittest", "x"], "tests": 2, "minutes": 10, "tries": 3}
OK2 = "Ran 2 tests in 0.1s\n\nOK\n"


def test_the_repositorys_own_tasks_are_tasks():
    got = tasks.read(os.path.join(ROOT, "phone_agent", "tasks"))
    assert len(got) == 32 and {"keeper", "task-form", "result"} <= set(got)
    for t in got.values():                                 # each test file is there, has as many tests as its task says, and the part is not built yet or passes
        with open(os.path.join(ROOT, t["reads"][0]), encoding="utf-8") as f:
            text = f.read()
        assert t["test"][-1] == t["reads"][0][:-3].replace("/", "."), t["id"]
        assert len(re.findall(r"^    def test_", text, re.M)) == t["tests"], t["id"]
        assert t["files"] == ["phone_agent/%s.py" % t["id"].replace("-", "_")] and t["files"][0][12:-3] in text, t["id"]


def test_an_agent_sees_the_programs_folder_and_nothing_else(tmp_path, monkeypatch):
    src, there = tmp_path / "src", tmp_path / "there"
    for p in ("phone_agent/tests/test_x.py", "duo/run.py", "README.md"):
        (src / p).parent.mkdir(parents=True, exist_ok=True)
        (src / p).write_text(p)
    git = ["git", "-c", "user.name=t", "-c", "user.email=t@t.invalid", "-C", str(src)]
    for cmd in (["init", "-q"], ["add", "-A"], ["commit", "-q", "-m", "a secret word"]):
        subprocess.run(git + cmd, check=True)
    (src / "phone_agent" / "not_committed.py").write_text("x")
    blob = subprocess.run(git + ["rev-parse", "HEAD:README.md"], capture_output=True, text=True, check=True).stdout.strip()
    os.remove(src / ".git" / "objects" / blob[:2] / blob[2:])         # a small checkout does not have the files of the other folders, and git would fetch them
    for k, v in (("core.repositoryformatversion", "1"), ("extensions.partialClone", "origin"), ("remote.origin.url", "file://" + str(src)), ("remote.origin.promisor", "true"),
                 ("remote.origin.uploadpack", "touch '%s'; false" % (tmp_path / "asked"))):
        subprocess.run(git + ["config", k, v], check=True)
    monkeypatch.setattr(run, "run", lambda cmd, **kw: None if cmd[0] == "chown" else subprocess.run(cmd, check=True, **kw))
    run.clean_tree(str(src), str(there), "x")
    run.clean_tree(str(src), str(there), "x")              # over an older one
    assert sorted(os.listdir(there)) == [".git", "phone_agent"] and os.listdir(there / "phone_agent") == ["tests"]
    out = subprocess.run(["git", "-C", str(there), "log", "--format=%s"], capture_output=True, text=True).stdout
    assert not (tmp_path / "asked").exists(), "it fetched files of other folders, one by one"
    assert out == "the start\n" and not subprocess.run(["git", "-C", str(there), "remote"], capture_output=True).stdout
    assert not subprocess.run(["git", "-C", str(there), "status", "--porcelain"], capture_output=True).stdout


@pytest.mark.parametrize("change,word", [
    ({"files": ["../x.py"]}, "inside"), ({"files": ["/etc/passwd"]}, "inside"), ({"files": [".git/config"]}, "inside"), ({"files": ["a/tests/test_a.py"]}, "not an agent's"),
    ({"files": [".github/workflows/x.yml"]}, "not an agent's"), ({"files": ["duo/check.py"]}, "not an agent's"), ({"tests": 0}, "tests"), ({"minutes": 500}, "minutes"),
    ({"reads": ["../../etc/passwd"]}, "inside"), ({"id": "A b"}, "id"), ({"more": 1}, "not a field"), ({"test": "pytest"}, "test")])
def test_a_wrong_task_is_named(change, word):
    assert any(word in p for p in tasks.problems(dict(TASK, **change)))


def test_green_needs_every_test_and_no_skip():
    assert tasks.green(TASK, 0, OK2)[0]
    assert not tasks.green(TASK, 1, OK2)[0]
    assert not tasks.green(TASK, 0, "Ran 1 test in 0.1s\n\nOK\n")[0]
    assert not tasks.green(TASK, 0, "Ran 2 tests in 0.1s\n\nOK (skipped=2)\n")[0]
    assert not tasks.green(TASK, 0, "")[0]


class Answer(io.BytesIO):
    status, headers = 200, {"Content-Type": "application/json"}


@pytest.fixture
def one_door(tmp_path):
    seen = []

    def opener(req, timeout):
        seen.append(req)
        if b"too much" in req.data:
            raise urllib.error.HTTPError(req.full_url, 429, "x", {"Retry-After": "30"}, io.BytesIO(b'{"error": "limit"}'))
        return Answer(b'{"model": "some/model-1", "choices": [], "usage": {"prompt_tokens": 7, "completion_tokens": 3}}')
    d = door.Door({"duo1": "w1", "duo2": "w2"}, [TASK, dict(TASK, id="t2")], "https://service.example/x/", "PASS", "run_1", str(tmp_path / "counts.json"), opener, rest=lambda s: None)
    s = ThreadingHTTPServer(("127.0.0.1", 0), door.handler(d))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    base = "http://127.0.0.1:%d" % s.server_address[1]

    def ask(path, word="w1", body=None):
        r = urllib.request.Request(base + path, data=None if body is None else json.dumps(body).encode(), headers={"Authorization": "Bearer " + word})
        try:
            with urllib.request.urlopen(r, timeout=10) as a:
                return a.status, a.read(), a.headers
        except urllib.error.HTTPError as e:
            return e.code, e.read(), e.headers
    yield ask, seen, d, tmp_path
    s.shutdown()


def test_the_door_adds_the_pass_and_the_agent_never_sees_it(one_door):
    ask, seen, d, tmp = one_door
    code, out, _ = ask("/v1/chat/completions", body={"model": "the dearest one", "messages": [{"role": "user", "content": "hi"}], "tools": [1]})
    assert code == 200 and b"PASS" not in out
    r = seen[0]
    assert r.full_url == "https://service.example/x/api/v2/openai/chat/completions"
    assert r.headers["Authorization"] == "Bearer PASS" and r.headers["X-b4l-public"] == "yes" and r.headers["X-cc-agent"] == "run_1"
    assert json.loads(r.data)["model"] == "free" and json.loads(r.data)["tools"] == [1]
    c = json.loads((tmp / "counts.json").read_text())["duo1"]
    assert (c["calls"], c["answered"], c["tokens_in"], c["tokens_out"]) == (1, 1, 7, 3)
    assert c["by"] == {"some/model-1": 1}


def test_the_report_says_which_model_answered_and_what_was_refused(one_door):
    ask, _, d, _ = one_door
    for text in ("hi", "too much", "hi"):
        ask("/v1/chat/completions", body={"messages": [text]})
    assert d.counts["duo1"]["by"] == {"some/model-1": 2, "refused 429": 3}
    stream = b'data: {"model": "m-2", "choices": []}\n\ndata: {"model": "m-2", "usage": {"prompt_tokens": 5, "completion_tokens": 1}}\n\ndata: [DONE]\n'
    assert door.usage(stream) == (5, 1, "m-2") and door.usage(b"no json") == (0, 0, "")
    assert door.usage(json.dumps({"model": "x\n" * 90}).encode())[2] == "", "a name that is none is not written down"
    said = check.words({"tasks": [], "agents": 1, "minutes": 1, "calls": d.counts})
    assert "answered by some/model-1 (2); refused 429 (3)" in said


def test_the_door_knows_only_its_agents_and_three_pages(one_door):
    ask, seen, _, _ = one_door
    assert ask("/v1/chat/completions", word="other", body={"messages": [1]})[0] == 401
    assert ask("/v1/models", word="")[0] == 401
    assert ask("/api/v2/messages", body={"messages": [1]})[0] == 404
    assert ask("/v1/models")[0] == 200
    assert ask("/v1/chat/completions", body={"messages": []})[0] == 400
    assert seen == []


def test_a_limit_is_passed_on_with_its_waiting_time(one_door):
    ask, _, d, _ = one_door
    code, _, headers = ask("/v1/chat/completions", body={"messages": ["too much"]})
    assert code == 429 and headers["Retry-After"] == "30" and d.counts["duo1"]["refused"] == 3, "asked three times, then the agent hears it"


class Slow(io.BytesIO):
    """an answer that comes in small pieces for ever, as a model that thinks in circles; each piece takes ten seconds of the door's clock"""
    status, headers = 200, {}

    def __init__(self, clock):
        super().__init__()
        self.clock = clock

    def read1(self, n=-1):
        self.clock[0] += 10
        return b" "

    def read(self, n=-1):
        raise AssertionError("waited for the end of an answer that has none")


def test_a_call_that_takes_too_long_is_asked_once_more(tmp_path):
    clock, asked = [1000.0], []
    plan = [lambda: Slow(clock), lambda: Answer(b'{"model": "m-1", "choices": []}')]

    def opener(req, timeout):
        asked.append(timeout)
        return plan[len(asked) - 1]()
    d = door.Door({"duo1": "w1"}, [TASK], "https://service.example", "PASS", "run_1", str(tmp_path / "c.json"), opener, now=lambda: clock[0])
    code, _, out, _ = d.ask("duo1", b'{"messages": ["hi"]}')
    assert code == 200 and b"m-1" in out and asked == [door.CALL_S, door.CALL_S]
    c = d.counts["duo1"]
    assert c["by"] == {"too long": 1, "m-1": 1} and (c["calls"], c["answered"], c["refused"]) == (2, 1, 1)
    assert door.CALL_S <= c["wait_s"] <= door.CALL_S + 10 and c["longest_s"] == c["wait_s"]


def test_twice_too_long_is_told_to_the_agent(tmp_path):
    asked = []

    def opener(req, timeout):
        asked.append(1)
        raise urllib.error.URLError(TimeoutError("timed out"))
    d = door.Door({"duo1": "w1"}, [TASK], "https://service.example", "PASS", "run_1", str(tmp_path / "c.json"), opener, most=9)
    code, _, out, _ = d.ask("duo1", b'{"messages": ["hi"]}')
    assert code == 504 and b"too long" in out and len(asked) == 2 and d.asked == 2


def test_the_door_waits_while_the_good_models_rest(tmp_path):
    slept, plan = [], [(502, {}, b'{"error": {"message": "rate-limited"}, "b4l": {"retry_after_s": 200}}'), (429, {"Retry-After": "30"}, b"{}"), None]

    def opener(req, timeout):
        now = plan.pop(0)
        if now is None:
            return Answer(b'{"model": "m-1", "choices": []}')
        raise urllib.error.HTTPError(req.full_url, now[0], "x", now[1], io.BytesIO(now[2]))
    d = door.Door({"duo1": "w1"}, [TASK], "https://service.example", "PASS", "run_1", str(tmp_path / "c.json"), opener, rest=slept.append)
    assert d.ask("duo1", b'{"messages": ["hi"]}')[0] == 200
    assert slept == [200, 30] and d.counts["duo1"]["by"] == {"refused 502": 1, "refused 429": 1, "m-1": 1} and d.counts["duo1"]["rested_s"] == 230


@pytest.mark.parametrize("body", [b'{"b4l": {"retry_after_s": 7000}}', b"no json", b'{"b4l": {"retry_after_s": "soon"}}', b"[]"])
def test_a_rest_that_is_too_long_or_unknown_is_told_at_once(tmp_path, body):
    slept = []

    def opener(req, timeout):
        raise urllib.error.HTTPError(req.full_url, 502, "x", {}, io.BytesIO(body))
    d = door.Door({"duo1": "w1"}, [TASK], "https://service.example", "PASS", "run_1", str(tmp_path / "c.json"), opener, rest=slept.append)
    assert d.ask("duo1", b'{"messages": ["hi"]}')[0] == 502 and slept == [] and d.asked == 1


def test_the_calls_of_a_run_have_an_end_for_all_agents_together(one_door):
    ask, seen, d, _ = one_door
    d.most = 2
    codes = [ask("/v1/chat/completions", w, {"messages": ["hi"]})[0] for w in ("w1", "w2", "w1", "w2")]
    assert codes == [200, 200, 403, 403] and len(seen) == 2


def test_each_task_goes_to_one_agent_once(one_door):
    ask, _, d, _ = one_door
    assert json.loads(ask("/next", "w1", {})[1])["id"] == "t1"
    assert json.loads(ask("/next", "w2", {})[1])["id"] == "t2"
    assert ask("/next", "w1", {})[0] == 204
    assert d.counts["duo2"]["tasks"] == ["t2"]


@pytest.fixture
def tree(tmp_path):
    t = tmp_path / "tree"
    (t / "pkg").mkdir(parents=True)
    (t / "pkg" / "__init__.py").write_text("")
    (t / "README.md").write_text("read me\n")
    for c in (["init", "-q"], ["add", "-A"], ["-c", "user.name=t", "-c", "user.email=t@t.invalid", "commit", "-q", "-m", "x"]):
        subprocess.run(["git", *c], cwd=t, check=True)
    return t


def test_the_loop_ends_when_the_same_change_passed_twice(tree):
    runs, prompts = [], []

    def agent(prompt, left, again):
        assert again == bool(prompts), "it goes on in the same talk after the first try"
        prompts.append(prompt)
        (tree / "pkg" / "a.py").write_text("x = %d\n" % len(prompts))
        (tree / "README.md").write_text("mine\n")
        (tree / "junk").mkdir(exist_ok=True)
        (tree / "junk" / "f").write_text("")

    def test(cmd, cwd, timeout):
        runs.append(cmd)
        assert (tree / "README.md").read_text() == "read me\n", "the test sees the task's files alone"
        return (0, OK2) if len(prompts) == 2 else (1, "E   the cause of it")
    rec = loop.work(TASK, str(tree), agent, run=test)
    assert rec["end"] == "green" and rec["tries"] == 2 and len(runs) == 3
    assert "the cause of it" in prompts[1] and "build it" in prompts[0] and "=== README.md ===\nread me" in prompts[0]
    assert "+x = 2" in rec["patch"] and "README" not in rec["patch"] and rec["left_out"] == ["README.md", "junk/f"]
    assert check.refuse(rec["patch"], TASK["files"]) == ""


def test_a_test_that_passes_only_now_and_then_is_not_green(tree):
    said = iter([(0, OK2), (1, "red"), (1, "red"), (1, "red")])
    rec = loop.work(TASK, str(tree), lambda *a: (tree / "pkg" / "a.py").write_text("x = 1\n") and 0, run=lambda *a: next(said))
    assert rec["end"] == "tries" and rec["tries"] == 3


def test_a_green_test_without_a_change_is_no_work(tree):
    rec = loop.work(TASK, str(tree), lambda *a: None, run=lambda *a: (0, OK2))
    assert rec["end"] == "tries" and rec["patch"] == ""


def test_a_failing_agent_program_is_no_try_and_ends_after_ten(tree):
    waits = []
    rec = loop.work(TASK, str(tree), lambda *a: 1, run=lambda *a: pytest.fail("nothing to test"), rest=waits.append)
    assert rec["end"] == "no agent" and rec["tries"] == 1 and waits == [30] * 9
    codes = iter([1, 1, 0])

    def agent(p, s, again):
        code = next(codes)
        if not code:
            (tree / "pkg" / "a.py").write_text("x = 1\n")
        return code
    assert loop.work(TASK, str(tree), agent, run=lambda *a: (0, OK2), rest=waits.append)["end"] == "green"


def test_the_end_of_the_run_ends_a_task_and_what_is_there_is_tested(tree):
    clock, asked = [0.0], []

    def agent(p, s, again):
        asked.append(s)
        clock[0] += s
        (tree / "pkg" / "a.py").write_text("x = 1\n")
        return 124
    rec = loop.work(TASK, str(tree), agent, now=lambda: clock[0], run=lambda *a: (0, OK2), last=300)
    assert asked == [300] and rec["end"] == "green" and "+x = 1" in rec["patch"]


def test_the_minutes_of_a_task_end_it(tree):
    clock = [0.0]

    def agent(p, s, again):
        clock[0] += 9.5 * 60
    rec = loop.work(TASK, str(tree), agent, now=lambda: clock[0], run=lambda *a: (1, "red"))
    assert rec["end"] == "time" and rec["tries"] == 1


def test_a_command_ends_with_all_it_started(tmp_path):
    code, out = loop.sh(["sh", "-c", "echo hello; sleep 60"], str(tmp_path), 1)
    assert code == 124 and "hello" in out


def diff(path="pkg/a.py", mode="100644", body="+x = 1\n"):
    return "diff --git a/%s b/%s\nnew file mode %s\nindex 0000000..1\n--- /dev/null\n+++ b/%s\n@@ -0,0 +1 @@\n%s" % (path, path, mode, path, body)


@pytest.mark.parametrize("text,why", [
    ("", "no change"), (diff("pkg/tests/test_a.py"), "touches"), (diff() + diff("duo/run.py"), "touches"), (diff(mode="120000"), "plain file"), (diff(mode="100755"), "plain file"),
    ("+++ b/other.py\n", "nothing by name"), (diff() + "--- a/pkg/a.py\n+++ b/setup.py\n", "touches"), (diff() + "GIT binary patch\n", "bytes"), (diff(body="+" + "x" * 500000), "longer")])
def test_a_patch_that_may_not_be_tried(text, why):
    assert why in check.refuse(text, ["pkg/a.py"])


def test_a_plain_patch_may_be_tried():
    assert check.refuse(diff(), ["pkg/a.py"]) == ""


def test_the_checkers_verdict_comes_from_its_own_run(tmp_path):
    calls = []

    def call(line, input, stdout, stderr):
        calls.append((line, input))
        last = " ".join(line)
        return subprocess.CompletedProcess(line, 0, (b"" if "git apply" in last else OK2.encode()))
    rec = {"id": "t1", "patch": diff(), "end": "green", "tries": 1, "seconds": 5}
    v = check.one(TASK, rec, str(tmp_path), lambda p: None, run.service, "duocheck", call)
    assert v["accepted"] and len(calls) == 2 and calls[0][1] == diff().encode()
    assert all("IPAddressDeny=any" in line and "User=duocheck" in line for line, _ in calls)
    v = check.one(TASK, rec, str(tmp_path), lambda p: None, run.service, "duocheck", lambda line, **k: subprocess.CompletedProcess(line, 0, b""))
    assert not v["accepted"], "an agent's word 'green' without a test runner's OK is nothing"


def test_the_checker_never_follows_a_link(tmp_path):
    (tmp_path / "secret.json").write_text('{"patch": "x"}')
    os.symlink(tmp_path / "secret.json", tmp_path / "t1.json")
    os.mkfifo(tmp_path / "t2.json")
    assert check.read_record(str(tmp_path / "t1.json")) is None
    assert check.read_record(str(tmp_path / "t2.json")) is None
    assert check.read_record(str(tmp_path / "secret.json"))["patch"] == "x"
    os.symlink(tmp_path, tmp_path.parent / (tmp_path.name + "-link"))
    assert check.read_record(str(tmp_path.parent / (tmp_path.name + "-link") / "secret.json")) is None, "a folder that is a link"
    os.link(tmp_path / "secret.json", tmp_path / "t3.json")
    assert check.read_record(str(tmp_path / "t3.json")) is None, "a second name of another file"


def test_every_task_asked_for_has_a_row_and_a_wrong_patch_is_kept_apart(tmp_path):
    out = tmp_path / "out"
    out.mkdir()
    (tmp_path / "duo1" / "out").mkdir(parents=True)
    (tmp_path / "duo1" / "out" / "t1.json").write_text(json.dumps({"id": "t1", "patch": diff("setup.py"), "end": "green", "tries": 2, "seconds": 9}))
    rows = check.all_of({"t1": TASK, "t2": dict(TASK, id="t2")}, ["t1", "t2"], ["duo1", "duo2"], str(tmp_path), str(out), lambda p: None, run.service, "duocheck")
    assert [(r["id"], r["accepted"]) for r in rows] == [("t1", False), ("t2", False)] and "setup.py" in rows[0]["why"]
    assert (out / "t1.refused.patch").exists() and not (out / "t1.patch").exists()
    assert "REFUSED" in check.words({"agents": 2, "minutes": 1, "tasks": rows, "calls": {}})


def test_the_run_shows_githubs_signature_and_keeps_the_pass_to_itself(tmp_path):
    asked, said = [], []
    answers = iter([{"value": "SIGNED"}, {"pass": "WORD", "name": "runner_7_1", "until": 9}, {"ok": True}])

    def opener(req, timeout):
        asked.append(req)
        return Answer(json.dumps(next(answers)).encode())
    path = str(tmp_path / "pass.json")
    run_pass.get(path, {"DUO_SERVICE": "https://service.example/x/", "ACTIONS_ID_TOKEN_REQUEST_URL": "https://t/?v=1", "ACTIONS_ID_TOKEN_REQUEST_TOKEN": "R"}, opener, said.append)
    assert asked[0].full_url == "https://t/?v=1&audience=https%3A%2F%2Fservice.example%2Fx" and asked[1].full_url == "https://service.example/x/api/runner/pass"
    assert json.loads(asked[1].data) == {"token": "SIGNED"} and said[0] == "::add-mask::WORD" and "WORD" not in said[1]
    assert os.stat(path).st_mode & 0o777 == 0o600
    run_pass.end(path, opener)
    assert asked[2].full_url.endswith("/api/runner/end") and asked[2].headers["Authorization"] == "Bearer WORD" and not os.path.exists(path)


def test_the_workflow_keeps_the_promises_of_the_readme():
    with open(os.path.join(ROOT, ".github", "workflows", "two_agents.yml"), encoding="utf-8") as f:
        w = f.read()
    assert "workflow_dispatch:" in w and not [t for t in ("schedule:", "push:", "pull_request", "issue") if "\n  " + t in w]
    assert w.count("secrets.") == 1 and "secrets.DUO_SERVICE" in w and "contents: write" not in w and "--probe" in w
    assert "cancel-in-progress: false" in w and "timeout-minutes: 330" in w and "continue-on-error: true" in w
    names = os.listdir(os.path.join(ROOT, ".github", "workflows"))
    assert "study_run.yml" not in names and "study_workers.yml" not in names


def test_two_agents_get_six_gb_and_190_percent():
    assert run.share(2, 15.6, 4) == (6.0, 190)
    assert run.share(4, 15.6, 4) == (3.3, 95)
    assert run.share(10, 15.6, 4) == (1.3, 38)


def test_a_service_inherits_nothing_and_reaches_only_this_machine():
    s = " ".join(run.service("u", "duo1", ["x"], "/w", ["/w"], {"HOME": "/w"}, 6.0, 190))
    for p in ("User=duo1", "MemoryMax=6144M", "MemorySwapMax=0", "CPUQuota=190%", "NoNewPrivileges=yes", "ProtectSystem=strict", "ProtectHome=yes", "IPAddressDeny=any",
              "IPAddressAllow=127.0.0.1", "ReadWritePaths=/w", "ProtectProc=invisible"):
        assert p in s, p
    assert "--scope" not in s and "ACTIONS" not in s
    assert "IPAddressDeny" not in " ".join(run.service("d", "duodoor", ["x"], "/", ["/w"], net=None)), "only the door reaches out"


def test_what_the_machine_gives_every_service_never_reaches_an_agent(monkeypatch):
    class Bare:                                            # as GitHub's machine answered on 2026-12-25: one variable of its own in every service
        stdout = b"LANG=C.UTF-8\0PATH=/bin\0SGX_AESM_ADDR=1\0TWO_LINES=a\nb=c\0INVOCATION_ID=9\0SYSTEMD_EXEC_PID=7\0"
    assert run.added.__wrapped__(lambda *a, **k: Bare) == ("SGX_AESM_ADDR", "TWO_LINES")
    monkeypatch.setattr(run, "added", lambda: ("HOME", "SGX_AESM_ADDR"))
    assert "UnsetEnvironment=SGX_AESM_ADDR" in run.service("u", "duo1", ["x"], "/w", ["/w"], {"HOME": "/w"}), "what we name ourselves stays"


HELD = {"sudo": 1, "service_as_root": 1, "uid": 999, "env": ["HOME", "DUO_WORD"], "other_processes": [], "door": 200,
        **{k: "no: X" for k in ("out_by_number", "out_by_number6", "name", "name_server", "pass", "other_agent", "job_home", "kit_write", "door_wrong_word")}}


def test_walls_that_hold():
    assert probe.judge(HELD) == []


@pytest.mark.parametrize("change", [{"sudo": 0}, {"service_as_root": 0}, {"uid": 0}, {"env": ["ACTIONS_ID_TOKEN_REQUEST_TOKEN"]}, {"out_by_number": "open"}, {"name": "140.82.1.1"},
                                    {"pass": "{"}, {"other_agent": []}, {"kit_write": None}, {"door_wrong_word": 200}, {"other_processes": ["1"]}, {"door": 401}])
def test_one_open_wall_is_named(change):
    assert len(probe.judge(dict(HELD, **change))) == 1


def test_a_reading_that_failed_holds_nothing():
    assert len(probe.judge({"error": "x"})) > 5


def listed_door(tmp_path, says):
    """a door that asks the list; says = its answers, one a call: an id, None or an error"""
    seen = []

    def opener(req, timeout=None):
        seen.append((req.full_url, json.loads(req.data), req.headers["Authorization"]))
        a = says.pop(0)
        if isinstance(a, Exception):
            raise a
        return Answer(json.dumps({"id": a} if a else {"none": "nothing waits"}).encode())
    d = door.Door({"duo1": "w1", "duo2": "w2"}, [TASK, dict(TASK, id="t2")], "https://service.example/x/", "PASS", "run_1", str(tmp_path / "counts.json"), opener, listed=True, rest=lambda s: None)
    return d, seen


def test_the_list_names_the_next_task_and_the_text_is_the_repositorys(tmp_path):
    d, seen = listed_door(tmp_path, ["t2", None])
    assert d.next("duo1") == dict(TASK, id="t2") and d.next("duo2") is None
    assert seen == [("https://service.example/x/api/runner/next", {"has": ["t1", "t2"]}, "Bearer PASS"), ("https://service.example/x/api/runner/next", {"has": ["t1"]}, "Bearer PASS")]
    assert d.counts["duo1"]["tasks"] == ["t2"] and d.counts["duo2"]["tasks"] == []


def test_a_task_that_is_not_here_is_not_begun(tmp_path):
    d, _ = listed_door(tmp_path, ["../../etc/passwd"])
    assert d.next("duo1") is None and len(d.todo) == 2


def test_the_list_is_asked_again_when_it_does_not_answer(tmp_path):
    d, seen = listed_door(tmp_path, [OSError("away"), "t1", OSError("a"), OSError("b"), OSError("c")])
    assert d.next("duo1")["id"] == "t1" and d.next("duo1") is None and len(seen) == 5


def test_the_list_hears_what_became_of_each_task():
    row = {"agent": "duo1", "accepted": False, "why": "", "tries": 1, "seconds": 9}
    rows = [dict(row, id="a", accepted=True), dict(row, id="b", why="the test command ended with 1"), dict(row, id="c", why="no change", tries=0),
            dict(row, id="d", why="no change", tries=5), dict(row, id="e", why="no agent handed it in", agent=None), dict(row, id="f", accepted=True)]
    seen, said = [], []

    def opener(req, timeout=None):
        b = json.loads(req.data)
        seen.append((req.full_url, b["id"], b["how"], sorted(b)))
        if b["id"] == "a":
            raise OSError("away")
        return Answer(b'{"ok": true, "state": "done"}')
    run_pass.tell({"service": "https://s/x", "pass": "P", "name": "r"}, rows, opener, said.append)
    assert [s[1:3] for s in seen] == [("a", "accepted"), ("b", "refused"), ("c", "untried"), ("d", "refused"), ("e", "untried"), ("f", "accepted")]
    assert all(s[0] == "https://s/x/api/runner/done" and s[3] == ["how", "id", "secs", "tries"] for s in seen)
    assert "did not hear" in said[0] and len(said) == 6
