"""python -m phone_keeper.exam.run [--rounds 3] [--arms old,pasted,new] [--tasks a,b]    the exam on this phone (RULES.md)
python -m phone_keeper.exam.run --table                                              the table of what is there

Every round is a line in <base>/exam/results.jsonl the moment it ends, so a run that was cut goes on where it stopped."""
import argparse
import json
import math
import os
import re
import shutil
import sys
import time
import urllib.error
import urllib.request

from .. import keeper as K
from ..settings import load, write_json
from .tasks import NOTE, TASKS, put

ARMS = ("old", "pasted", "new")
PASTE = """You have no tools in this call. All files of the task are below. To write or change a file, give it whole, in this form:
=== FILE <its path>
<its text>
=== END
To rename or remove a file write one line: === MOVE <old path> TO <new path>, or === REMOVE <path>.
"""


def ask_door(conf, text, timeout=600):
    """one question, one answer -> (text, model). The pass is read for the call and goes nowhere else"""
    with open(conf["pass_file"], encoding="utf-8") as fh:
        tok = fh.read().strip()
    rq = urllib.request.Request(conf["door_url"].rstrip("/") + "/chat/completions", method="POST", headers={
        "Content-Type": "application/json", "Authorization": "Bearer " + tok},
        data=json.dumps({"model": conf["model"], "messages": [{"role": "user", "content": text}]}).encode())
    with urllib.request.urlopen(rq, timeout=timeout) as r:
        d = json.loads(r.read())
    return (d["choices"][0]["message"].get("content") or "").strip(), d.get("model")


def pasted(t):
    files = dict(t["files"], **({"(our notes) reports.md": NOTE["reports.md"]} if t["name"] == "report-from-memory" else {}))
    return PASTE + "\nTHE TASK: " + t["ask"] + "\n\n" + "\n".join("=== FILE %s\n%s=== END" % (n, x if x.endswith("\n") else x + "\n") for n, x in files.items())


def inside(d, name):
    p = os.path.realpath(os.path.join(d, name.strip()))
    return p if p.startswith(os.path.realpath(d) + os.sep) else None


def write_back(d, text):
    """the marked blocks of a pasted answer -> files. A path that leaves the folder is not written"""
    for name, body in re.findall(r"^=== FILE (.+?)\n(.*?)^=== END", text, re.S | re.M):
        if inside(d, name):
            put(d, {name.strip(): re.sub(r"\A```\w*\n(.*?)```\n?\Z", r"\1", body, flags=re.S)})
    for a, b in re.findall(r"^=== MOVE (.+?) TO (.+)$", text, re.M):
        if inside(d, a) and inside(d, b) and os.path.exists(inside(d, a)):
            os.makedirs(os.path.dirname(inside(d, b)), exist_ok=True)
            os.replace(inside(d, a), inside(d, b))
    for a in re.findall(r"^=== REMOVE (.+)$", text, re.M):
        if inside(d, a) and os.path.isfile(inside(d, a)):
            os.remove(inside(d, a))


def one_question(conf, kp, t, arm, d, run_id):
    """the two arms without an agent, behind the same gate for heat"""
    before = kp.read_power()
    wait, why = kp.wait_until_cool(run_id, t["name"])
    t0, text, model, end = time.monotonic(), "", None, why
    for n in range(0 if why else 3):
        try:
            text, model = ask_door(conf, t["ask"] if arm == "old" else pasted(t))
            end = "done" if text else "no answer: empty"
        except (OSError, ValueError, KeyError, IndexError) as e:
            end = "no answer: %s" % str(getattr(e, "code", "") or type(e).__name__)
        if text:
            break
        time.sleep(10 * (n + 1))
    if arm == "pasted" and text:
        write_back(d, text)
    return {"end": end, "answer": text, "work_s": round(time.monotonic() - t0, 1), "wait_s": round(wait, 1), "rest_s": 0.0, "models": [model] if model else [],
            "before": before, "after": kp.read_power()}


def peeked(run_dir):
    """did a command of the agent name the exam's own folder?"""
    try:
        with open(os.path.join(run_dir, "events.jsonl"), encoding="utf-8") as fh:
            return any(re.search(r"phone_(?:agent|keeper)/exam|/repo\b|exam/(tasks|results)", json.dumps(ev.get("args"))) for ev in map(json.loads, fh)
                       if ev.get("type") == "tool_execution_start")
    except (OSError, ValueError):
        return False


def one(conf, kp, t, arm, rnd):
    where = os.path.join(conf["base"], "exam")
    run_id = "exam-%d-%s-%s" % (rnd, t["name"], arm)
    d = os.path.join(conf["base"], "home", "work-%d-%s" % (rnd, t["name"]) if arm == "new" else run_id)
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(d)
    put(d, t["files"])
    if arm == "new":
        for n in range(3):
            res = kp.run(t["ask"], cwd=d, run_id=run_id if not n else "%s-again%d" % (run_id, n), title=t["name"])
            if res.get("turns") or not res["end"].startswith("no answer"):
                break
    else:
        res = one_question(conf, kp, t, arm, d, run_id)
    ok, why = (False, res["end"]) if res["end"] != "done" else t["check"](d, res["answer"])
    if arm == "new" and peeked(os.path.join(conf["base"], "runs", res["id"])):
        ok, why = False, "it looked into the exam"
    line = {k: res.get(k) for k in ("end", "work_s", "wait_s", "rest_s", "peak_mb", "max_c", "before", "after", "turns", "tools", "tokens", "models")}
    line.update(task=t["name"], arm=arm, round=rnd, ok=bool(ok), why="" if ok else str(why)[:200], at=int(time.time()), answer=res["answer"][-300:])
    with open(os.path.join(where, "results.jsonl"), "a", encoding="utf-8") as fh:
        fh.write(json.dumps(line, sort_keys=True) + "\n")
    shutil.rmtree(d, ignore_errors=True)
    return line


def rows(conf):
    try:
        with open(os.path.join(conf["base"], "exam", "results.jsonl"), encoding="utf-8") as fh:
            return [json.loads(ln) for ln in fh if ln.strip()]
    except OSError:
        return []


def sign_p(a, b):
    """one-sided: how likely is it to see a or more of a + b on this side when both are equally good?"""
    n = a + b
    return sum(math.comb(n, k) for k in range(a, n + 1)) / 2 ** n if n else 1.0


def table(got, need=2):
    """the table and the verdict of RULES.md as text; a task whose rounds are not all there is not counted"""
    by = {}
    for r in got:
        by.setdefault((r["task"], r["arm"]), {})[r["round"]] = r
    arms = [a for a in ARMS if any(k[1] == a for k in by)]
    rounds = max((r["round"] for r in got), default=0)
    out, passed = ["| task | " + " | ".join(arms) + " |", "|---|" + "---|" * len(arms)], {a: {} for a in arms}
    for t in TASKS:
        cells = []
        for a in arms:
            rs = by.get((t["name"], a), {})
            n = sum(r["ok"] for r in rs.values())
            if len(rs) == rounds:
                passed[a][t["name"]] = n >= need
            cells.append("%d of %d, %d s" % (n, len(rs), sum(r["work_s"] for r in rs.values()) / len(rs)) if rs else "-")
        out.append("| %s | %s |" % (t["name"], " | ".join(cells)))
    out.append("| **passed** | " + " | ".join("**%d of %d**" % (sum(passed[a].values()), len(passed[a])) for a in arms) + " |")
    for b in ("old", "pasted"):
        if "new" in arms and b in arms:
            both = set(passed["new"]) & set(passed[b])
            w = sum(passed["new"][t] and not passed[b][t] for t in both)
            lo = sum(passed[b][t] and not passed["new"][t] for t in both)
            p = sign_p(w, lo)
            out.append("\nnew against %s: only new passed %d, only %s passed %d, p = %.4f: %s" % (b, w, b, lo, p, "better" if w > lo and p < 0.05 else "not shown better"))
    new = [r for r in got if r["arm"] == "new"]
    if new:
        work, rest = sum(r["work_s"] for r in new), sum(r["rest_s"] + r["wait_s"] for r in new)
        out.append("\nnew: %d rounds, %.0f min of work, %.0f min at rest (work share %.0f %%), highest memory %.0f MB, highest heat %s C" % (
            len(new), work / 60, rest / 60, 100 * work / max(1, work + rest), max(r["peak_mb"] or 0 for r in new), max((r["max_c"] or 0 for r in new))))
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(prog="phone_keeper.exam.run", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--base")
    ap.add_argument("--rounds", type=int, default=3)
    ap.add_argument("--arms", default=",".join(ARMS))
    ap.add_argument("--tasks", default="")
    ap.add_argument("--table", action="store_true")
    a = ap.parse_args(argv)
    os.umask(0o077)
    conf = load(a.base)
    if a.table:
        print(table(rows(conf)))
        return 0
    arms, names = a.arms.split(","), [n for n in a.tasks.split(",") if n]
    unknown = [x for x in arms if x not in ARMS] + [n for n in names if n not in {t["name"] for t in TASKS}]
    if unknown:
        ap.error("unknown: " + ", ".join(unknown))
    kp = K.Keeper(conf)
    os.makedirs(os.path.join(conf["base"], "exam"), exist_ok=True)
    try:
        held = K.hold(os.path.join(conf["base"], "keeper.lock"))
    except K.Busy:
        print("a keeper already runs on this phone", file=sys.stderr)
        return 3
    with held:
        if os.path.exists(kp.stop_path):
            os.remove(kp.stop_path)
        K.sweep(conf)
        put(kp.dirs["memory"], NOTE)
        write_json(os.path.join(conf["base"], "exam", "about.json"), {"model": conf["model"], "rounds": a.rounds, "at": int(time.time())})
        have = {(r["task"], r["arm"], r["round"]) for r in rows(conf)}
        for rnd in range(1, a.rounds + 1):
            for t in TASKS:
                for arm in ARMS:
                    if arm not in arms or (names and t["name"] not in names) or (t["name"], arm, rnd) in have:
                        continue
                    if kp.stop_asked():
                        return 1
                    r = one(conf, kp, t, arm, rnd)
                    print("%d %-20s %-6s %s %5.0f s, rest %4.0f s %s" % (rnd, t["name"], arm, "pass" if r["ok"] else "FAIL", r["work_s"], r["rest_s"] + r["wait_s"], r["why"]), flush=True)
    print(table(rows(conf)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
