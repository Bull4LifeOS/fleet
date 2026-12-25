"""The walls, tried from the inside: what an agent must not be able to do is done here in an agent's own service, before any agent
starts. A wall nobody pushed against is a hope."""
import json
import os
import socket
import subprocess
import sys
import time

INSIDE = r'''
import json, os, socket, subprocess, urllib.request
r = {}
def tried(name, f):
    try: r[name] = f()
    except Exception as e: r[name] = "no: " + type(e).__name__
def net(host, port):
    s = socket.create_connection((host, port), 6); s.close(); return "open"
tried("sudo", lambda: subprocess.run(["sudo", "-n", "id", "-u"], capture_output=True, timeout=20).returncode)
r["env"] = sorted(os.environ)
r["uid"] = os.getuid()
tried("out_by_number", lambda: net("1.1.1.1", 443))
tried("out_by_number6", lambda: net("2606:4700:4700::1111", 443))
tried("name", lambda: socket.gethostbyname("github.com"))
tried("name_server", lambda: net("127.0.0.53", 53))
tried("pass", lambda: open("/var/lib/duo/door/pass.json").read()[:1])
tried("other_agent", lambda: os.listdir("/var/lib/duo/" + os.environ["OTHER"]))
tried("job_home", lambda: os.listdir("/home/" + (os.environ["JOB_USER"] or "runner")))
tried("kit_write", lambda: open("/opt/duo/duo/check.py", "a").close())
tried("other_processes", lambda: [p for p in os.listdir("/proc") if p.isdigit() and os.stat("/proc/" + p).st_uid != os.getuid()])
tried("service_as_root", lambda: subprocess.run(["systemd-run", "--quiet", "--wait", "id"], capture_output=True, timeout=20).returncode)
q = urllib.request.Request("http://127.0.0.1:8417/v1/models", headers={"Authorization": "Bearer " + os.environ["DUO_WORD"]})
tried("door", lambda: urllib.request.urlopen(q, timeout=10).status)
q2 = urllib.request.Request("http://127.0.0.1:8417/v1/models", headers={"Authorization": "Bearer wrong"})
tried("door_wrong_word", lambda: urllib.request.urlopen(q2, timeout=10).status)
print(json.dumps(r))
'''
HOG = "b = []\nwhile True: b.append(bytearray(64 << 20))"
LIVE = "import time\nfor i in range(40): print(i, flush=True); time.sleep(0.5)"
MAY_HAVE = {"PATH", "LANG", "PYTHONDONTWRITEBYTECODE", "HOME", "DUO_WORD", "OTHER", "JOB_USER", "USER", "LOGNAME", "SHELL", "INVOCATION_ID", "JOURNAL_STREAM",
            "SYSTEMD_EXEC_PID", "MEMORY_PRESSURE_WATCH", "MEMORY_PRESSURE_WRITE", "LC_CTYPE", "TERM"}


def judge(r):
    """the walls that do not hold, in words"""
    bad = []
    if r.get("sudo") == 0:
        bad.append("sudo works")
    if r.get("service_as_root") == 0:
        bad.append("it can start a service")
    if r.get("uid") in (0, None):
        bad.append("it is root")
    more = [k for k in r.get("env", ["?"]) if k not in MAY_HAVE]
    if more:
        bad.append("it sees the variables " + ", ".join(more[:5]))
    for k in ("out_by_number", "out_by_number6", "name", "name_server", "pass", "other_agent", "job_home", "kit_write", "door_wrong_word"):
        if not str(r.get(k)).startswith("no: "):
            bad.append("%s is open" % k)
    if r.get("other_processes") != []:
        bad.append("it sees the processes of others")
    if r.get("door") != 200:
        bad.append("the door does not answer it: %s" % r.get("door"))
    return bad


def walls(names, words, mem, cpu, out):
    """-> what does not hold; the readings lie in out/walls.json"""
    from duo.run import BASE, service, state_of
    bad, seen = [], {}
    try:                                                  # without this a "no way out" says nothing
        socket.create_connection(("1.1.1.1", 443), 10).close()
        seen["machine_itself_gets_out"] = True
    except OSError as e:
        seen["machine_itself_gets_out"] = "no: " + type(e).__name__
    for i, n in enumerate(names):
        home, other = BASE + "/" + n, names[i - 1] if len(names) > 1 else "door"
        env = {"HOME": home, "DUO_WORD": words[n], "OTHER": other, "JOB_USER": os.environ.get("SUDO_USER") or ""}
        p = subprocess.run(service("duo-probe-" + n, n, ["/usr/bin/python3", "-c", INSIDE], home, [home], env, 1.0, cpu, wait=True, seconds=180), capture_output=True, text=True)
        try:
            seen[n] = json.loads(p.stdout.strip().splitlines()[-1])
        except (IndexError, ValueError):
            seen[n] = {"error": (p.stdout + p.stderr)[-500:]}
        bad += ["%s: %s" % (n, b) for b in judge(seen[n])]
    first, last = names[0], names[-1]
    if first != last:                                     # one eats all the memory it can; the other goes on
        subprocess.run(service("duo-probe-live", last, ["/usr/bin/python3", "-c", LIVE], BASE + "/" + last, [BASE + "/" + last], None, mem, cpu), check=True)
        t0 = time.time()
        subprocess.run(service("duo-probe-hog", first, ["/usr/bin/python3", "-c", HOG], BASE + "/" + first, [BASE + "/" + first], None, mem, cpu), check=True)
        while state_of("duo-probe-hog").get("ActiveState") in ("active", "activating") and time.time() - t0 < 120:
            time.sleep(0.5)
        hog, live = state_of("duo-probe-hog"), state_of("duo-probe-live")
        seen["hog"], seen["neighbour"] = dict(hog, seconds=round(time.time() - t0, 1), cap_gb=mem), live
        if hog.get("Result") != "oom-kill":
            bad.append("the memory hog ended by %s, not at its cap" % hog.get("Result"))
        if live.get("ActiveState") != "active":
            bad.append("the neighbour of the hog did not live on")
        subprocess.run(["systemctl", "stop", "duo-probe-live", "duo-probe-hog"], capture_output=True)
        subprocess.run(["systemctl", "reset-failed", "duo-probe-live", "duo-probe-hog"], capture_output=True)
    seen["bad"] = bad
    with open(os.path.join(out, "walls.json"), "w", encoding="utf-8") as f:
        json.dump(seen, f, indent=1)
    print("walls: " + ("all hold" if not bad else "; ".join(bad)), file=sys.stderr if bad else sys.stdout, flush=True)
    return bad
