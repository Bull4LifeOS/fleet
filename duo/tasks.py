"""The form of a task: one JSON file, written by us and kept in this repository. Nothing else ever becomes a prompt.

{"id": "keeper", "title": "...", "goal": "what to build, in plain words", "files": ["phone_agent/keeper.py"],
 "reads": ["phone_agent/tests/test_keeper.py"],
 "test": ["python3", "-m", "unittest", "-v", "phone_agent.tests.test_keeper"], "tests": 9, "minutes": 40, "tries": 5}

files = the only paths a patch may touch; reads = the files the agent gets with the task, so it asks no model for them; test = the one command that decides; tests = how many tests it has to run, so an
empty or a cut-short run is never green.
"""
import json
import os
import re

KEYS = {"id": str, "title": str, "goal": str, "files": list, "reads": list, "test": list, "tests": int, "minutes": int, "tries": int}
ID = re.compile(r"[a-z][a-z0-9-]{1,39}")


def problems(t):
    """what is wrong with a task, in words; [] = a task"""
    if not isinstance(t, dict):
        return ["a task is one JSON object"]
    out = ["%s is missing or not a %s" % (k, kind.__name__) for k, kind in KEYS.items()
           if not isinstance(t.get(k), kind) or isinstance(t.get(k), bool) or not t.get(k)]
    out += ["%s is not a field of a task" % k for k in t if k not in KEYS]
    if out:
        return out
    if not ID.fullmatch(t["id"]):
        out.append("the id has other letters than a-z, 0-9 and -")
    for f in t["files"]:
        if not isinstance(f, str) or not inside(f):
            out.append("%r is not a path inside the repository" % (f,))
        elif "/tests/" in "/" + f or f.startswith((".github/", "duo/")):
            out.append("%s: tests, workflows and this kit are not an agent's to change" % f)
        elif not f.startswith("phone_agent/"):
            out.append("%s lies outside phone_agent/, and an agent sees no other folder" % f)
    out += ["%r is not a path inside the repository" % (f,) for f in t["reads"] if not isinstance(f, str) or not inside(f)]
    if not all(isinstance(w, str) and w for w in t["test"]):
        out.append("test is a list of words")
    if not 1 <= t["minutes"] <= 120 or not 1 <= t["tries"] <= 20:
        out.append("minutes go from 1 to 120, tries from 1 to 20")
    return out


def inside(path):
    """a plain relative path that stays inside the tree"""
    return bool(path) and not path.startswith(("/", "-")) and "\\" not in path and ".." not in path.split("/") and ".git" not in path.split("/")


def read(folder):
    """every task of a folder by its id; a file that is no task stops the run, for a wrong task wastes an hour"""
    out = {}
    for name in sorted(os.listdir(folder)):
        if not name.endswith(".json"):
            continue
        with open(os.path.join(folder, name), encoding="utf-8") as f:
            t = json.load(f)
        bad = problems(t)
        if bad:
            raise ValueError("%s: %s" % (name, "; ".join(bad)))
        if t["id"] in out:
            raise ValueError("%s: a second task named %s" % (name, t["id"]))
        out[t["id"]] = t
    return out


def green(task, code, output):
    """(True, "") when the test command passed and ran all its tests; else (False, why)"""
    if code != 0:
        return False, "the test command ended with %s" % code
    ran = re.findall(r"^Ran (\d+) tests? in ", output, re.M)
    if not ran or not re.search(r"^OK\s*$", output, re.M):
        return False, "no plain OK of the test runner (a skipped test counts as not run)"
    if int(ran[-1]) < task["tests"]:
        return False, "only %s of %d tests ran" % (ran[-1], task["tests"])
    return True, ""
