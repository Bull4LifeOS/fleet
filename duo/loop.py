"""One agent's day: take a task, let the agent program build it, run the task's test, tell it what failed, again.

It ends a task when the same change passed its test twice, or at the task's minutes or tries. What it hands in is a patch of the
task's own files with the log of the test, never a push. It runs as the agent's user, inside the agent's service: it holds no
key, and what it says is only a claim; duo/check.py decides on a clean tree.
"""
import argparse
import json
import os
import shutil
import signal
import subprocess
import sys
import time
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from duo import tasks  # noqa: E402

TAIL = 6000
FIRST = """You build one small part of the open program in this folder.

THE PART: {title}
{goal}

You may change only: {files}
The test that decides: {test}
Write the part in one go, run that test yourself, read what fails, repair, and run it again until every test passes. Stop there.
The test is the exact description of the part and you may not change it. Python's standard library only. No network. Do not commit.
You need no other file than these:
{reads}"""
AGAIN = """The test does not pass yet: {why}

The end of its output:
{tail}

Find the cause, repair it in {files}, and run the test again: {test}"""


def sh(cmd, cwd, timeout, env=None):
    """(exit code, output) of a command and all it started; 124 when its time was up"""
    p = subprocess.Popen(cmd, cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, start_new_session=True)
    try:
        out, _ = p.communicate(timeout=max(1, timeout))
        code = p.returncode
    except subprocess.TimeoutExpired:
        code = 124
        out = b""
    try:
        os.killpg(p.pid, signal.SIGKILL)                  # what a test or an agent left running ends with it
    except ProcessLookupError:
        pass
    if code == 124:
        out, _ = p.communicate()
    return code, out.decode("utf-8", "replace")


def git(tree, *args):
    return subprocess.run(["git", "-c", "core.hooksPath=/dev/null", "-c", "core.fsmonitor=false", *args], cwd=tree, check=True, capture_output=True).stdout.decode("utf-8", "replace")


def only_own(tree, files):
    """put back whatever lies outside the task's files; -> those paths"""
    out = []
    for entry in git(tree, "status", "--porcelain", "-z", "-uall", "--no-renames").split("\0"):
        path = entry[3:]
        if not path or path in files:
            continue
        out.append(path)
        if entry[:2] == "??":
            full = os.path.join(tree, path)
            shutil.rmtree(full) if os.path.isdir(full) and not os.path.islink(full) else os.remove(full)
        else:
            git(tree, "checkout", "-q", "HEAD", "--", path)
    return out


def read(tree, path):
    with open(os.path.join(tree, path), encoding="utf-8") as f:
        return f.read()


def patch(tree, files):
    """the change of the task's files against the start"""
    there = [f for f in files if os.path.lexists(os.path.join(tree, f)) or git(tree, "ls-files", "--", f)]
    if not there:
        return ""
    git(tree, "add", "-A", "--", *there)
    return git(tree, "diff", "--cached", "--no-ext-diff", "--no-textconv", "--no-renames", "HEAD", "--", *there)


def work(task, tree, agent, now=time.monotonic, run=sh, rest=time.sleep, last=None):
    """-> the record of one task: how it ended, its patch and the last log of its test. agent(prompt, seconds, again) runs it;
    again = it goes on in the talk it had, so it knows what it tried"""
    git(tree, "reset", "-q", "--hard")
    git(tree, "clean", "-q", "-fdx")
    t0 = now()
    end = min(t0 + 60 * task["minutes"], last or float("inf"))        # last = the run's own end: what is there then is tested and handed in
    words = dict(title=task["title"], goal=task["goal"], files=", ".join(task["files"]), test=" ".join(task["test"]),
                 reads="".join("\n=== %s ===\n%s" % (p, read(tree, p)) for p in task["reads"]))
    rec = {"id": task["id"], "end": "tries", "tries": 0, "left_out": [], "patch": "", "log": ""}
    prompt, stumbles, before = FIRST.format(**words), 0, ""
    while rec["tries"] < task["tries"]:
        left = end - now()
        if left < 60:
            rec["end"] = "time"
            break
        rec["tries"] += 1
        code = agent(prompt, left, rec["tries"] > 1)
        rec["left_out"] = sorted(set(rec["left_out"]) | set(only_own(tree, task["files"])))
        rec["patch"] = patch(tree, task["files"])
        if code and rec["patch"] == before:                # the agent program itself failed (no model answered): no try of the agent's
            stumbles += 1
            if stumbles == 10:
                rec["end"] = "no agent"
                break
            rec["tries"] -= 1
            rest(30)
            continue
        before, ok = rec["patch"], False
        for _ in range(2):                                 # twice on the same change: a test that passes now and then is not green
            code, out = run(task["test"], tree, 600)
            ok, why = tasks.green(task, code, out)
            rec["log"] = out[-60000:]
            if not ok:
                break
        if ok and rec["patch"]:
            rec["end"] = "green"
            break
        prompt = AGAIN.format(why=why or "you changed nothing", tail=out[-TAIL:], **words)
    rec["seconds"] = round(now() - t0)
    return rec


def used():
    """{gb, cpu_s} this service has used at most, as the kernel counts it; {} where it does not"""
    try:
        with open("/proc/self/cgroup", encoding="utf-8") as f:
            at = "/sys/fs/cgroup" + f.read().strip().split("::")[-1]
        with open(at + "/memory.peak", encoding="utf-8") as f:
            gb = round(int(f.read()) / 2 ** 30, 2)
        with open(at + "/cpu.stat", encoding="utf-8") as f:
            return {"gb": gb, "cpu_s": round(int(f.read().split()[1]) / 1e6)}
    except (OSError, ValueError, IndexError):
        return {}


def main():
    ap = argparse.ArgumentParser()
    for k in ("name", "tree", "out", "door"):
        ap.add_argument("--" + k, required=True)
    ap.add_argument("--agent-program", required=True)
    ap.add_argument("--seconds", type=int, required=True, help="the time of the whole run")
    a = ap.parse_args()
    word, last = os.environ["DUO_WORD"], time.monotonic() + a.seconds
    log = open(os.path.join(a.out, "agent.log"), "a", encoding="utf-8")

    def agent(prompt, seconds, again):
        env = dict(os.environ, OPENCODE_CONFIG=os.path.join(os.environ["HOME"], "opencode.json"), OPENCODE_DISABLE_AUTOUPDATE="1")
        code, out = sh([a.agent_program, "run", "--standalone", "--auto", "-m", "door/free", *(["--continue"] if again else []), prompt], a.tree, seconds, env)
        log.write("\n=== the agent ended with %s\n%s\n" % (code, out[-200000:]))
        log.flush()
        return code

    while last - time.monotonic() > 120:                   # a task begun in the last minutes is a task nobody ends
        req = urllib.request.Request(a.door + "/next", data=b"", method="POST", headers={"Authorization": "Bearer " + word})
        with urllib.request.urlopen(req, timeout=60) as r:
            if r.status == 204:
                break
            task = json.loads(r.read())
        rec = work(task, a.tree, agent, last=last)
        rec["agent"] = a.name
        with open(os.path.join(a.out, task["id"] + ".json"), "w", encoding="utf-8") as f:
            json.dump(rec, f, indent=1)
        with open(os.path.join(a.out, "used.json"), "w", encoding="utf-8") as f:
            json.dump(used(), f)
        print("%s %s: %s after %d tries, %d s" % (a.name, task["id"], rec["end"], rec["tries"], rec["seconds"]), flush=True)


if __name__ == "__main__":
    main()
