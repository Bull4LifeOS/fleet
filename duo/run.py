"""Two agents on one machine: makes their users, starts the door and one service an agent, waits, and lets a step without any agent
decide. Run as root on a machine that lives for this run alone.

    sudo python3 duo/run.py --agents 2 --hours 1 --program /usr/local/bin/opencode --pass-file pass.json --out out

Each agent is a user without rights in a systemd service of its own: a share of the memory and the processors, no way to become
root, no address but this machine's own 127.0.0.1 (the door), nothing of the environment of the job that started it. The pass of the
run lies with the door's user. duo/check.py then puts every patch on a clean tree and runs its test once more.
"""
import argparse
import functools
import json
import os
import pwd
import secrets
import shutil
import subprocess
import sys
import time
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from duo import check, run_pass, tasks  # noqa: E402

BASE = "/var/lib/duo"
KIT = "/opt/duo"
PORT = 8417
#: the one folder an agent sees and a task may change
PART = "phone_agent"
DOOR, CHECKER = "duodoor", "duocheck"
#: what is closed to an agent beside the read-only system: the sockets a user could ask another process through
CLOSED = ("/run/dbus", "/run/systemd/resolve", "/run/docker.sock", "/run/containerd", "/run/snapd.socket", "/run/user")
#: the machine's own share: what the door, the system and the step without an agent need
KEEP_GB, KEEP_CPU = 2.5, 20


def share(agents, mem_gb, cpus):
    """(GB, percent of one processor) for each agent; two agents on 16 GB and 4 processors get 6 GB and 190 %"""
    return min(6.0, round((mem_gb - KEEP_GB) / agents, 1)), max(20, int((cpus * 100 - KEEP_CPU) / agents))


@functools.lru_cache(maxsize=None)
def added(call=subprocess.run):
    """the names of the variables this machine gives to every service by itself, read from an empty one (GitHub's image has some of its own)"""
    try:
        out = call(["systemd-run", "--quiet", "--wait", "--pipe", "--collect", "/usr/bin/env", "-0"], capture_output=True, timeout=60).stdout
    except (OSError, subprocess.SubprocessError):
        return ()
    names = {v.split(b"=", 1)[0].decode("utf-8", "replace") for v in out.split(b"\0") if b"=" in v}
    return tuple(sorted(names - {"PATH", "LANG", "INVOCATION_ID", "JOURNAL_STREAM", "SYSTEMD_EXEC_PID", "MEMORY_PRESSURE_WATCH", "MEMORY_PRESSURE_WRITE"}))


def service(unit, user, cmd, cwd, writes, env=None, mem_gb=1.0, cpu=100, net=("127.0.0.1",), wait=False, seconds=0):
    """the systemd-run line of one service. It inherits nothing: every variable it has is named here"""
    p = {"User": user, "WorkingDirectory": cwd, "MemoryMax": "%dM" % (mem_gb * 1024), "MemorySwapMax": "0", "CPUQuota": "%d%%" % cpu,
         "TasksMax": "600", "NoNewPrivileges": "yes", "CapabilityBoundingSet": "", "ProtectSystem": "strict", "ProtectHome": "yes",
         "PrivateTmp": "yes", "PrivateDevices": "yes", "ProtectProc": "invisible", "ProtectKernelTunables": "yes",
         "ProtectControlGroups": "yes", "RestrictSUIDSGID": "yes", "LockPersonality": "yes", "UMask": "0077", "OOMPolicy": "stop",
         "ReadWritePaths": " ".join(writes)}
    foreign = [n for n in added() if n not in (env or {})]
    if foreign:
        p["UnsetEnvironment"] = " ".join(foreign)
    if net is not None:
        p["IPAddressDeny"], p["IPAddressAllow"] = "any", " ".join(net)
        p["InaccessiblePaths"] = " ".join("-" + c for c in CLOSED)
    if seconds:
        p["RuntimeMaxSec"] = str(int(seconds))
    line = ["systemd-run", "--quiet", "--unit", unit] + (["--wait", "--pipe", "--collect"] if wait else [])
    for k, v in p.items():
        line += ["-p", "%s=%s" % (k, v)]
    for k, v in dict({"PATH": "/usr/local/bin:/usr/bin:/bin", "LANG": "C.UTF-8", "PYTHONDONTWRITEBYTECODE": "1"}, **(env or {})).items():
        line += ["-E", "%s=%s" % (k, v)]
    return line + ["--"] + list(cmd)


def run(cmd, **kw):
    return subprocess.run(cmd, check=True, **kw)


def user(name, home):
    try:
        pwd.getpwnam(name)
    except KeyError:
        run(["useradd", "--system", "--shell", "/usr/sbin/nologin", "--home-dir", home, "--no-create-home", name])


def folder(path, owner, mode=0o700):
    os.makedirs(path, exist_ok=True)
    shutil.chown(path, owner, owner)
    os.chmod(path, mode)
    return path


def put(path, owner, data):
    """one file of an owner, readable by nobody else"""
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(data, f)
    shutil.chown(path, owner, owner)


def clean_tree(src, path, owner):
    """the program's own folder (PART) at the repository's present commit, as a repository of one commit that knows nothing of where it came from"""
    shutil.rmtree(path, ignore_errors=True)
    os.makedirs(path)
    got = run(["git", "-c", "safe.directory=*", "-C", src, "archive", "--format=tar", "--prefix=%s/" % PART, "HEAD:" + PART], stdout=subprocess.PIPE).stdout
    run(["tar", "-x", "-C", path], input=got)
    for cmd in (["init", "-q"], ["add", "-A"], ["-c", "user.name=duo", "-c", "user.email=duo@localhost.invalid", "commit", "-q", "--no-verify", "-m", "the start"]):
        run(["git", "-C", path, *cmd])
    run(["chown", "-R", "%s:%s" % (owner, owner), path])


CONFIG = {"$schema": "https://opencode.ai/config.json", "model": "door/free", "small_model": "door/free", "autoupdate": False, "share": "disabled",
          "provider": {"door": {"npm": "@ai-sdk/openai-compatible", "name": "door", "options": {"baseURL": "http://127.0.0.1:%d/v1" % PORT, "apiKey": "{env:DUO_WORD}", "timeout": 1800000, "headerTimeout": 1800000, "chunkTimeout": 1800000},
                                "models": {"free": {"name": "free", "tool_call": True, "limit": {"context": 128000, "output": 16000}}}}},
          "agent": {"title": {"disable": True}},                       # a call for a talk's title is a call the work does not get
          "permission": {"webfetch": "deny", "websearch": "deny", "external_directory": "deny"}}


def prepare(a, names):
    """users, folders, the kit where only root writes, one word an agent"""
    shutil.rmtree(BASE, ignore_errors=True)                # nothing of a run before
    os.makedirs(BASE)
    os.chmod(BASE, 0o755)
    shutil.rmtree(KIT, ignore_errors=True)
    os.makedirs(KIT + "/bin")
    shutil.copytree(os.path.join(ROOT, "duo"), KIT + "/duo", ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copytree(a.tasks, KIT + "/tasks")               # the services do not see the job's home
    shutil.copy(os.path.realpath(a.program), KIT + "/bin/agent")
    run(["chmod", "-R", "a+rX,go-w", KIT])
    os.chmod(KIT + "/bin/agent", 0o755)
    words = {n: secrets.token_hex(16) for n in names}
    state = BASE + "/door"
    user(DOOR, state)
    folder(state, DOOR)
    put(state + "/words.json", DOOR, words)
    with open(a.pass_file, encoding="utf-8") as f:
        put(state + "/pass.json", DOOR, json.load(f))
    user(CHECKER, BASE + "/check")
    folder(BASE + "/check", CHECKER)
    for n in names:
        home = BASE + "/" + n
        user(n, home)
        folder(home, n)
        folder(home + "/out", n)
        clean_tree(ROOT, home + "/tree", n)
        put(home + "/opencode.json", n, CONFIG)
    return words


def door_up(word, tries=60):
    for _ in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request("http://127.0.0.1:%d/v1/models" % PORT, headers={"Authorization": "Bearer " + word}), timeout=5) as r:
                return r.status == 200
        except OSError:
            time.sleep(0.5)
    return False


def state_of(unit):
    out = subprocess.run(["systemctl", "show", unit, "-p", "ActiveState,Result,MemoryPeak,CPUUsageNSec,ExecMainStatus"], capture_output=True, text=True).stdout
    return dict(ln.split("=", 1) for ln in out.splitlines() if "=" in ln)


def machine():
    with open("/proc/meminfo", encoding="utf-8") as f:
        kb = int(f.readline().split()[1])
    return kb / 1048576.0, os.cpu_count() or 1


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--agents", type=int, default=2)
    ap.add_argument("--hours", type=float, default=1.0)
    ap.add_argument("--program", required=True, help="the agent program, one file")
    ap.add_argument("--pass-file", required=True, help='{"service": "https://...", "name": "...", "pass": "..."}')
    ap.add_argument("--tasks", default=os.path.join(ROOT, "phone_agent", "tasks"))
    ap.add_argument("--only", default="")
    ap.add_argument("--calls", type=int, default=0, help="calls to a model for the whole run; 0 = no limit")
    ap.add_argument("--from-list", action="store_true", help="the service's list of work says which of these tasks come next, and hears what became of them")
    ap.add_argument("--out", required=True)
    ap.add_argument("--probe", action="store_true", help="prove the walls first (duo/probe.py); a wall that does not hold ends the run")
    a = ap.parse_args()
    if os.geteuid() != 0:
        ap.error("root is needed to make the agents' users")
    if not 1 <= a.agents <= 10 or not 0 < a.hours <= 5.5:
        ap.error("1 to 10 agents, at most 5.5 hours")
    todo = tasks.read(a.tasks)
    ids = [i for i in a.only.split(",") if i] or list(todo)
    names = ["duo%d" % (i + 1) for i in range(a.agents)]
    os.makedirs(a.out, exist_ok=True)
    words = prepare(a, names)
    mem, cpu = share(a.agents, *machine())
    stamp, seconds = secrets.token_hex(3), a.hours * 3600
    units = {n: "duo-%s-%s" % (stamp, n) for n in names}
    door = "duo-%s-door" % stamp
    t0 = time.time()
    try:
        run(service(door, DOOR, ["/usr/bin/python3", KIT + "/duo/door.py", "--port", str(PORT), "--state", BASE + "/door", "--tasks", KIT + "/tasks", "--only", ",".join(ids), "--calls", str(a.calls), *(["--from-list"] if a.from_list else [])],
                    "/", [BASE + "/door"], net=None))
        if not door_up(words[names[0]]):
            raise SystemExit("the door did not open: " + subprocess.run(["journalctl", "-u", door, "-n", "15", "-o", "cat", "--no-pager"], capture_output=True, text=True).stdout)
        if a.probe:
            from duo import probe
            bad = probe.walls(names, words, mem, cpu, a.out)
            if bad:
                raise SystemExit("a wall does not hold, no agent starts: " + "; ".join(bad))
        for n in names:
            home = BASE + "/" + n
            run(service(units[n], n, ["/usr/bin/python3", KIT + "/duo/loop.py", "--name", n, "--tree", home + "/tree", "--out", home + "/out", "--door", "http://127.0.0.1:%d" % PORT,
                                      "--agent-program", KIT + "/bin/agent", "--seconds", str(int(seconds))], home + "/tree", [home], {"HOME": home, "DUO_WORD": words[n]}, mem, cpu, seconds=seconds + 600))
        while time.time() - t0 < seconds + 660 and any(state_of(u).get("ActiveState") in ("active", "activating") for u in units.values()):
            time.sleep(5)
        ends = {n: state_of(u) for n, u in units.items()}
        with open(BASE + "/door/counts.json", encoding="utf-8") as f:
            counts = json.load(f)
        begun = [i for n in names for i in counts[n]["tasks"]]      # from the door's own book, not from an agent's
        rows = check.all_of(todo, begun, names, BASE, a.out, lambda path: clean_tree(ROOT, path, CHECKER), service, CHECKER)
        if a.from_list:
            with open(a.pass_file, encoding="utf-8") as f:
                run_pass.tell(json.load(f), rows)
        used = {}
        for n in names:
            try:
                used[n] = json.loads(check.read_plain("%s/%s/out/used.json" % (BASE, n), 1000) or b"{}")
            except ValueError:
                used[n] = {}
        report = {"agents": a.agents, "used": used, "share": {"gb": mem, "cpu_pct": cpu}, "minutes": round((time.time() - t0) / 60, 1), "not_begun": 0 if a.from_list else len(ids) - len(begun), "tasks": rows, "calls": counts, "services": ends}
        with open(os.path.join(a.out, "report.json"), "w", encoding="utf-8") as f:
            json.dump(report, f, indent=1)
        print(check.words(report))
    finally:
        subprocess.run(["systemctl", "stop", door, *units.values()], capture_output=True)
        subprocess.run(["systemctl", "reset-failed", door, *units.values()], capture_output=True)
        shutil.rmtree(BASE + "/door", ignore_errors=True)            # the pass and the words end with the run
    return 0 if all(r["accepted"] for r in rows) and (rows or a.from_list) else 1


if __name__ == "__main__":
    sys.exit(main())
