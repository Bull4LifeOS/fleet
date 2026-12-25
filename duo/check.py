"""The step without an agent: each patch goes on a clean tree, and its test decides there.

An agent's own word that a test passed is a claim. Here nothing of the agent's folder is used but the text of its patch: it may
touch only the files of the task as this repository names them, it makes plain files and nothing else, and the test that runs is
the repository's. The test runs as a user of its own, with no way out, for it runs code an agent wrote.
"""
import json
import os
import re
import secrets
import stat
import subprocess

from duo import tasks

PATCH_MOST = 400_000


def read_plain(path, most):
    """the last bytes of a file an agent made, or None. Root reads here: only a plain file, never a link, and its folder is no link either"""
    try:
        folder = os.open(os.path.dirname(path), os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        try:
            fd = os.open(os.path.basename(path), os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=folder)
        finally:
            os.close(folder)
    except OSError:
        return None
    with os.fdopen(fd, "rb") as f:
        st = os.fstat(f.fileno())
        if not stat.S_ISREG(st.st_mode) or st.st_nlink > 1:
            return None
        f.seek(max(0, st.st_size - most))
        return f.read(most)


def read_record(path):
    """an agent's record, or None"""
    try:
        r = json.loads(read_plain(path, 4_000_000) or b"")
    except ValueError:
        return None
    return r if isinstance(r, dict) and isinstance(r.get("patch"), str) else None


def refuse(text, files):
    """why a patch may not even be tried; "" when it may"""
    if not text.strip():
        return "no change"
    if len(text) > PATCH_MOST:
        return "the patch is longer than %d letters" % PATCH_MOST
    heads = re.findall(r"^diff --git (.*)$", text, re.M)
    allowed = {"a/%s b/%s" % (f, f): f for f in files}
    other = [h for h in heads if h not in allowed]
    if not heads or other:
        return "it touches %s" % (other[0][:200] if other else "nothing by name")
    for ln in re.findall(r"^(?:new file mode|new mode|old mode|deleted file mode) (\d+)$", text, re.M):
        if ln not in ("100644",):
            return "it makes something else than a plain file (mode %s)" % ln
    if re.search(r"^(?:rename|copy) (?:from|to) |^GIT binary patch", text, re.M):
        return "it renames, copies or carries bytes"
    for side, path in re.findall(r"^(---|\+\+\+) (.*)$", text, re.M):
        if path != "/dev/null" and path[2:] not in files and path[:2] in ("a/", "b/"):
            return "it touches %s" % path[:200]
    return ""


def one(task, rec, base, tree, service, owner, call=subprocess.run):
    """the verdict over one record: {accepted, why, log}"""
    why = refuse(rec["patch"], task["files"])
    if why:
        return {"accepted": False, "why": why, "log": ""}
    path = base + "/check/" + task["id"]
    tree(path)
    def step(cmd, text=None):
        line = service("duo-check-" + secrets.token_hex(4), owner, cmd, path, [path], {"HOME": path}, mem_gb=2.0, cpu=200, net=("127.0.0.1",), wait=True, seconds=900)
        r = call(line, input=(text or "").encode(), stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        return r.returncode, r.stdout.decode("utf-8", "replace")
    code, out = step(["/usr/bin/git", "apply", "--whitespace=nowarn", "-"], rec["patch"])
    if code:
        return {"accepted": False, "why": "the patch does not fit the clean tree", "log": out[-4000:]}
    code, out = step(["/usr/bin/env"] + task["test"])
    ok, why = tasks.green(task, code, out)
    return {"accepted": ok, "why": why, "log": out[-60000:]}


def all_of(todo, ids, names, base, out, tree, service, owner):
    """a row for every task an agent took; the accepted patches and every log lie in out"""
    rows = []
    for n in names:                                        # what the agent did, for a person; no verdict reads it
        with open(os.path.join(out, n + ".agent.log"), "wb") as f:
            f.write(read_plain("%s/%s/out/agent.log" % (base, n), 2_000_000) or b"")
    for i in ids:
        got = [(n, r) for n in names for r in [read_record("%s/%s/out/%s.json" % (base, n, i))] if r]
        if not got:
            rows.append({"id": i, "agent": None, "accepted": False, "why": "no agent handed it in", "tries": 0, "seconds": 0})
            continue
        n, rec = got[0]
        v = one(todo[i], rec, base, tree, service, owner)
        with open(os.path.join(out, i + ".log"), "w", encoding="utf-8") as f:
            f.write(v["log"])
        with open(os.path.join(out, i + (".patch" if v["accepted"] else ".refused.patch")), "w", encoding="utf-8") as f:
            f.write(rec["patch"])
        rows.append({"id": i, "agent": n, "accepted": v["accepted"], "why": v["why"], "said": str(rec.get("end"))[:20],
                     "tries": number(rec.get("tries")), "seconds": number(rec.get("seconds"))})
    return rows


def number(v):
    return v if isinstance(v, int) and not isinstance(v, bool) else 0


def words(report):
    """the report as a person reads it"""
    left = report.get("not_begun")
    out = ["%d of %d tasks accepted, %d agents, %s minutes%s" % (sum(r["accepted"] for r in report["tasks"]), len(report["tasks"]), report["agents"], report["minutes"], ", %d not begun" % left if left else "")]
    for r in report["tasks"]:
        out.append("  %-12s %-8s %s  %d tries, %d s%s" % (r["id"], r["agent"] or "-", "accepted" if r["accepted"] else "REFUSED", r["tries"], r["seconds"], ": " + r["why"] if r["why"] else ""))
    for a, c in report["calls"].items():
        out.append("  %s asked a model %d times, %d answered, %d tokens in, %d out" % (a, c["calls"], c["answered"], c["tokens_in"], c["tokens_out"]))
        by = sorted((c.get("by") or {}).items(), key=lambda b: (b[0].startswith("refused"), -b[1]))
        if by:
            out.append("    answered by " + "; ".join("%s (%d)" % b for b in by))
    return "\n".join(out)
