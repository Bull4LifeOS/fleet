"""phone_keeper's keeper against a stand-in agent program: real processes, no phone, no network, no model"""
import json
import os
import signal
import subprocess
import sys
import textwrap
import threading
import time

import pytest

pytest.importorskip("fcntl")                      # the keeper lives on Linux and Android
from phone_keeper import keeper as K               # noqa: E402
from phone_keeper import power, procs              # noqa: E402
from phone_keeper.settings import load             # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COOL = {"level": 80.0, "temp_c": 30.0, "charging": True}
HOT = dict(COOL, temp_c=40.0)
AGENT = r'''
import json, os, signal, subprocess, sys, time
task = sys.argv[-1]
CALL = dict(os.environ, PYTHONPATH=ROOT)          # as the start text tells the real agent to do it
def ev(**k): print(json.dumps(k), flush=True)
def answer(text, **k): ev(type="message_end", message=dict({"role": "assistant", "model": "m", "content": [{"type": "text", "text": text}], "usage": {"totalTokens": 7}}, **k))
def tick(n, path="ticks"):
    for _ in range(n):
        open(path, "a").write("x"); time.sleep(0.05)
ev(type="message_update", assistantMessageEvent={"delta": "piece"})
ev(type="tool_execution_start", toolName="bash", args={"command": "work on it"})
word, _, rest = task.partition(" ")
if word == "say": answer(rest)
elif word == "ticks": tick(int(rest)); answer("ticked")
elif word == "env": answer(json.dumps(dict(os.environ)))
elif word == "fault": answer("half", stopReason="error", errorMessage="the door is shut")
elif word == "code": sys.exit(3)
elif word == "stubborn":
    child = "import signal, time\nsignal.signal(signal.SIGTERM, signal.SIG_IGN)\nwhile 1:\n open('child', 'a').write('x'); time.sleep(0.05)"
    subprocess.Popen([sys.executable, "-c", child], start_new_session=True)
    tick(int(rest or 2000)); answer("left a child")
elif word == "eat": hold = b"x" * (int(rest) << 20); time.sleep(60)
elif word == "ask":
    r = subprocess.run([sys.executable, "-m", "phone_keeper", "sub", rest], capture_output=True, text=True, start_new_session=True, env=CALL)
    answer("helper said %s (%d) %s" % (r.stdout.strip(), r.returncode, r.stderr.strip()[-80:]))
elif word == "twice":
    ps = [subprocess.Popen([sys.executable, "-m", "phone_keeper", "sub", "span"], env=CALL) for _ in range(2)]
    answer(str([p.wait() for p in ps]))
elif word == "span":
    open("spans", "a").write("in\n"); time.sleep(0.4); open("spans", "a").write("out\n"); answer("ok")
'''


@pytest.fixture
def conf(tmp_path, monkeypatch):
    base = tmp_path / "base"
    base.mkdir()
    (tmp_path / "agent.py").write_text("ROOT = %r\n" % ROOT + AGENT)
    (tmp_path / "pass").write_text("very-private-pass-4711\n")
    (tmp_path / "power.json").write_text(json.dumps(dict(COOL, at=time.time() + 3)))
    (base / "config.json").write_text(json.dumps({"agent_cmd": [sys.executable, str(tmp_path / "agent.py")], "pass_file": str(tmp_path / "pass"), "door_url": "https://door.example/v1",
                                                  "model": "m", "power_file": str(tmp_path / "power.json"), "grace_s": 1, "floor_mb": 1, "limit_s": 30}))
    monkeypatch.setattr(power, "thermal_c", lambda root="": None)
    return load(str(base))


def make(conf, readings=None, **over):
    conf.update(over)
    return K.Keeper(conf, read_power=readings or (lambda: COOL), step_s=0.05)


def until(what, secs=10):
    end = time.time() + secs
    while time.time() < end:
        if what():
            return True
        time.sleep(0.02)
    return False


def size(p):
    return os.path.getsize(p) if os.path.exists(p) else 0


def test_a_task_runs_and_leaves_its_answer_its_log_and_its_line(conf):
    r = make(conf).run("say forty-two", title="the question")
    assert (r["ok"], r["answer"], r["turns"], r["tools"], r["tokens"], r["models"]) == (True, "forty-two", 1, 1, 7, ["m"])
    assert r["before"] == COOL and r["after"] == COOL
    log = [json.loads(x) for x in open(os.path.join(conf["base"], "log.jsonl"))]
    assert [x["id"] for x in log] == [r["id"]]
    st = json.load(open(os.path.join(conf["base"], "state.json")))
    assert st["state"] == "idle" and "the question" in st["line"] and "done" in st["line"]
    assert "piece" not in open(os.path.join(conf["base"], "runs", r["id"], "events.jsonl")).read()


def test_an_agent_that_fails_is_not_done(conf):
    assert make(conf).run("fault")["end"] == "no answer: the door is shut"
    assert make(conf).run("nothing at all")["end"] == "no answer: the agent said nothing"
    assert make(conf).run("code")["end"] == "the agent program ended with code 3"


def test_the_pass_is_never_copied_and_the_shell_that_started_us_is_not_handed_on(conf, monkeypatch):
    monkeypatch.setenv("SOME_API_KEY", "not-for-the-agent")
    r = make(conf).run("env")
    env = json.loads(r["answer"])
    assert "SOME_API_KEY" not in env and env["HOME"] == os.path.join(conf["base"], "home")
    for b, _d, fs in os.walk(conf["base"]):
        for f in fs:
            assert "very-private-pass-4711" not in open(os.path.join(b, f), encoding="utf-8", errors="replace").read(), f
    assert "!cat " in open(os.path.join(conf["base"], "agent", "models.json")).read()


def test_the_memory_folder_is_read_at_every_start_and_what_is_too_long_is_named(conf):
    kp = make(conf, memory_chars=100)
    with open(os.path.join(conf["base"], "memory", "a.md"), "w") as fh:
        fh.write("the kettle is blue")
    with open(os.path.join(conf["base"], "memory", "b.md"), "w") as fh:
        fh.write("z" * 101)
    words = open(os.path.join(conf["base"], "runs", kp.run("say x")["id"], "start.md")).read()
    assert "the kettle is blue" in words and "b.md" in words and "zzz" not in words


def test_a_hot_phone_freezes_the_work_and_wakes_it_again(conf, tmp_path):
    now, ticks, box = [COOL], str(tmp_path / "w" / "ticks"), {}
    kp = make(conf, lambda: now[0])
    th = threading.Thread(target=lambda: box.update(r=kp.run("ticks 60", cwd=str(tmp_path / "w"), run_id="r1")))
    th.start()
    assert until(lambda: size(ticks) > 5)
    now[0] = HOT
    assert until(lambda: json.load(open(kp.state_path))["state"] == "resting")
    time.sleep(0.2)
    n = size(ticks)
    time.sleep(0.6)
    assert size(ticks) == n                        # frozen, not slowed
    now[0] = dict(COOL, temp_c=39.0)               # still at the line: it stays at rest
    time.sleep(0.4)
    assert size(ticks) == n
    now[0] = dict(COOL, temp_c=38.9)
    th.join(20)
    r = box["r"]
    assert r["ok"] and size(ticks) == 60           # nothing was lost
    assert r["rest_s"] > 0.9 and r["max_c"] == 40.0 and r["work_s"] < 30


def test_the_line_of_heat_and_battery(conf):
    def g(t, lv, resting):
        return power.rests(conf, {"temp_c": t, "level": lv}, resting)[0]
    assert [g(39.9, 20, False), g(40.0, 20, False), g(30, 19, False)] == [False, True, True]
    assert [g(39.0, 90, True), g(38.9, 90, True), g(30, 20, True), g(30, 21, True)] == [True, False, True, False]
    assert g(None, 90, False) and g(30, None, False)


def test_an_old_reading_is_no_reading(conf, tmp_path):
    f = tmp_path / "power.json"
    f.write_text(json.dumps(dict(COOL, at=1000)))
    assert power.read(conf, now=1100)["level"] == 80.0
    assert power.read(conf, now=1000 + conf["power_max_age_s"] + 1) == {"level": None, "temp_c": None, "charging": None}
    f.write_text("[]")
    assert power.read(conf, now=1100)["level"] is None


def test_the_kernels_battery_thermometer(tmp_path):
    for n, kind, v in ((0, "cpu", "61000"), (1, "Battery", "38500")):
        z = tmp_path / ("thermal_zone%d" % n)
        z.mkdir()
        (z / "type").write_text(kind + "\n")
        (z / "temp").write_text(v + "\n")
    assert power.thermal_c(str(tmp_path)) == 38.5
    assert power.thermal_c(str(tmp_path / "nowhere")) is None


def test_a_task_waits_for_a_cool_phone_and_can_be_stopped_there(conf):
    kp = make(conf, lambda: HOT)
    threading.Timer(0.4, lambda: open(kp.stop_path, "w").close()).start()
    r = kp.run("say x")
    assert r["end"] == "stopped" and r["wait_s"] > 0.2 and r["work_s"] == 0


@pytest.mark.parametrize("how,over,end", [("stubborn", {"limit_s": 1}, "over its time of 1 s"), ("eat 300", {"max_mb": 150}, "over its memory of 150 MB"),
                                          ("stubborn", {"floor_mb": 10}, "the phone had only 5 MB free")])
def test_a_limit_ends_everything_the_task_started(conf, tmp_path, how, over, end):
    kp = make(conf, **over)
    frees = [1000, 1000, 1000]
    if "floor_mb" in over:
        kp.free_mb = lambda: frees.pop() if frees else 5
    r = kp.run(how, cwd=str(tmp_path / "w"), run_id="r2")
    assert r["end"] == end and procs.members("r2") == []


def test_what_a_finished_agent_left_behind_is_ended(conf, tmp_path):
    r = make(conf).run("stubborn 10", cwd=str(tmp_path / "w"), run_id="r3")
    assert r["ok"] and r["made_to_stop"] == 1 and size(str(tmp_path / "w" / "child")) > 0 and procs.members("r3") == []


def test_a_helper_answers_and_belongs_to_its_askers_task(conf, tmp_path):
    kp = make(conf)
    r = kp.run("ask say hello", cwd=str(tmp_path / "w"))
    assert r["ok"] and r["answer"].startswith("helper said hello (0)")
    r = kp.run("ask ask say too deep", cwd=str(tmp_path / "w"))
    assert "only the first agent" in r["answer"]
    box = {}
    th = threading.Thread(target=lambda: box.update(r=kp.run("ask ticks 2000", cwd=str(tmp_path / "w"), run_id="r4")))
    th.start()
    assert until(lambda: size(str(tmp_path / "w" / "ticks")) > 3)
    open(kp.stop_path, "w").close()
    th.join(15)
    assert box["r"]["end"] == "stopped"
    n = size(str(tmp_path / "w" / "ticks"))
    time.sleep(0.3)
    assert size(str(tmp_path / "w" / "ticks")) == n    # the helper's agent went with it


def test_one_helper_at_a_time(conf, tmp_path):
    r = make(conf).run("twice", cwd=str(tmp_path / "w"))
    assert r["answer"] == "[0, 0]"
    assert (tmp_path / "w" / "spans").read_text().split() == ["in", "out", "in", "out"]


def cli(conf, *a, **k):
    return subprocess.run([sys.executable, "-m", "phone_keeper", "--base", conf["base"]] + list(a), capture_output=True, text=True, timeout=40, cwd=ROOT, **k)


def test_one_keeper_and_the_next_one_ends_what_a_killed_one_left(conf, tmp_path):
    w = str(tmp_path / "w")
    p = subprocess.Popen([sys.executable, "-m", "phone_keeper", "--base", conf["base"], "run", "ticks 2000", "--cwd", w], cwd=ROOT)
    assert until(lambda: size(os.path.join(w, "ticks")) > 3)
    r = cli(conf, "run", "say x")
    assert r.returncode == 3 and "already runs" in r.stderr
    assert '"alive": true' in cli(conf, "status", "--json").stdout
    p.send_signal(signal.SIGKILL)
    p.wait()
    n = size(os.path.join(w, "ticks"))
    assert until(lambda: size(os.path.join(w, "ticks")) > n + 2)      # its agent lives on, with nobody to watch it
    assert "ended from outside" in cli(conf, "status").stdout
    r = cli(conf, "run", "say back again")
    assert r.returncode == 0 and r.stdout.strip() == "back again" and "earlier keeper left" in r.stderr
    n = size(os.path.join(w, "ticks"))
    time.sleep(0.3)
    assert size(os.path.join(w, "ticks")) == n


def test_the_inbox_is_worked_through_in_order_with_a_beat(conf):
    kp = make(conf)
    box = os.path.join(conf["base"], "inbox")
    for n, text in (("1.json", '{"task": "say one", "id": "a"}'), ("2.json", "{broken"), ("3.json", '{"task": "say three", "id": "b"}')):
        with open(os.path.join(box, n), "w") as fh:
            fh.write(text)
    assert K.serve(conf, kp, beat_s=0.1, idle_s=0.05, until=lambda done: done == 2) == 2
    assert [json.loads(x)["answer"] for x in open(os.path.join(conf["base"], "log.jsonl"))] == ["one", "three"]
    assert os.listdir(box) == ["2.json.unreadable"]
    beat = json.loads(open(os.path.join(conf["base"], "beats.jsonl")).readline())
    assert beat["level"] == 80.0 and beat["pid"] == os.getpid()


def test_serve_ends_within_ten_seconds_of_the_word_stop(conf, tmp_path):
    p = subprocess.Popen([sys.executable, "-m", "phone_keeper", "--base", conf["base"], "serve"], cwd=ROOT)
    cli(conf, "add", "ticks 2000", "--cwd", str(tmp_path / "w"))
    assert until(lambda: size(str(tmp_path / "w" / "ticks")) > 3, 20)
    t0 = time.time()
    assert cli(conf, "stop").stdout.strip() == "stopped"
    assert time.time() - t0 < 10
    p.wait(10)


def test_a_name_nobody_reads_in_the_config_is_refused(conf):
    with open(os.path.join(conf["base"], "config.json"), "w") as fh:
        json.dump({"limit": 5}, fh)
    with pytest.raises(ValueError, match="limit"):
        load(conf["base"])


def test_the_app_hands_in_the_battery_and_hears_the_state(conf):
    own = os.path.join(conf["base"], "power.json")
    now = int(time.time())
    said = json.loads(cli(conf, "beat", json.dumps(dict(COOL, at=now))).stdout)
    assert said["fault"] and not said["alive"]                       # this phone's file lies outside of its folder: nothing is written there
    c = json.load(open(os.path.join(conf["base"], "config.json")))
    json.dump(dict(c, power_file=own), open(os.path.join(conf["base"], "config.json"), "w"))
    make(conf).run("say hi", title="greet")
    said = json.loads(cli(conf, "beat", json.dumps({"level": 55, "temp_c": None, "charging": False, "at": now, "more": "x"})).stdout)
    assert said["fault"] == "" and said["state"] == "off" and said["alive"] is False and "greet" in said["line"]
    assert json.load(open(own)) == {"level": 55, "temp_c": None, "charging": False, "at": now}
    assert power.rests(conf, power.read(load(conf["base"])), False) == (True, "no fresh reading of the heat")
    assert json.loads(cli(conf, "beat", "not json").stdout)["fault"] and json.load(open(own))["level"] == 55


def test_a_task_whose_keeper_was_killed_is_kept_not_tried_again(conf):
    box = K.folders(conf)["inbox"]
    open(os.path.join(box, "1.json.taken"), "w").write('{"task": "say x"}')
    assert K.serve(conf, make(conf), idle_s=0.01, until=lambda n: True) == 0
    assert os.listdir(box) == ["1.json.cut"]


def test_an_app_with_its_own_door_hands_in_the_word_that_opens_it(conf):
    cf = os.path.join(conf["base"], "config.json")
    said = json.dumps(dict(COOL, at=int(time.time()), word="w1"))

    def beat():
        return json.loads(subprocess.run([sys.executable, "-m", "phone_keeper", "--base", conf["base"], "beat", "-"], cwd=ROOT, input=said, capture_output=True,
                                         text=True).stdout)
    c = json.load(open(cf))
    json.dump(dict(c, power_file=os.path.join(conf["base"], "power.json")), open(cf, "w"))
    assert "word" in beat()["fault"] and open(conf["pass_file"]).read() == "very-private-pass-4711\n"      # a file of somebody else is left alone
    own = os.path.join(conf["base"], "door.word")
    json.dump(dict(c, power_file=os.path.join(conf["base"], "power.json"), pass_file=own), open(cf, "w"))
    assert beat()["fault"] == "" and open(own).read() == "w1\n" and os.stat(own).st_mode & 0o77 == 0
    assert "w1" not in open(os.path.join(conf["base"], "power.json")).read()
