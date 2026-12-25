"""python -m phone_keeper.exam.day [--hours 24] [--packed 4] [--every 600]      a day of life for "serve"
python -m phone_keeper.exam.day --table

Puts the exam's tasks into the inbox of a running keeper, as our app would: for the first hours one after the other without a break
(that tells how much this phone can work for ever), then one every ten minutes. Each result is checked and written to
<base>/exam/day.jsonl. It starts and repairs nothing: when the keeper dies, that is the finding."""
import argparse
import json
import os
import re
import shutil
import sys
import time

from ..keeper import folders
from ..settings import load, read_json, write_json
from .tasks import NOTE, TASKS, put


def lines(path):
    try:
        with open(path, encoding="utf-8") as fh:
            return [json.loads(ln) for ln in fh if ln.strip()]
    except OSError:
        return []


def feed(conf, hours, packed, every, clock=time.time, sleep=time.sleep, wait_s=18000):
    where, dirs = os.path.join(conf["base"], "exam", "day.jsonl"), folders(conf)
    os.makedirs(os.path.dirname(where), exist_ok=True)
    put(dirs["memory"], NOTE)
    before = lines(where)
    t0 = before[0]["t0"] if before else int(clock())
    n = before[-1]["n"] + 1 if before else 0
    while clock() < t0 + hours * 3600:
        t, began = TASKS[n % len(TASKS)], clock()
        run_id, d = "day-%d-%d" % (t0, n), os.path.join(dirs["home"], "day-%d" % n)
        shutil.rmtree(d, ignore_errors=True)
        os.makedirs(d)
        put(d, t["files"])
        write_json(os.path.join(dirs["inbox"], "%013d.json" % (began * 1000)), {"task": t["ask"], "cwd": d, "id": run_id, "title": t["name"]})
        res, path = None, os.path.join(dirs["runs"], run_id, "result.json")
        while res is None and clock() < min(began + wait_s, t0 + hours * 3600 + 1200):
            sleep(2)
            res = read_json(path)
        ok = bool(res and res["ok"] and t["check"](d, res["answer"])[0])
        out = {k: (res or {}).get(k) for k in ("work_s", "rest_s", "wait_s", "peak_mb", "max_c", "before", "after", "tokens")}
        with open(where, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(dict(out, t0=t0, n=n, task=t["name"], packed=began < t0 + packed * 3600, ok=ok, end=(res or {}).get("end", "never answered"),
                                     at=int(clock())), sort_keys=True) + "\n")
        shutil.rmtree(d, ignore_errors=True)
        n += 1
        if clock() >= t0 + packed * 3600:
            sleep(max(0, began + every - clock()))


def gaps(beats, over=180):
    """the stretches without a beat of the keeper, as (from, seconds), and how many keepers there were"""
    ats = [b["at"] for b in beats]
    return [(a, b - a) for a, b in zip(ats, ats[1:]) if b - a > over], len({b["pid"] for b in beats})


def table(base):
    day = lines(os.path.join(base, "exam", "day.jsonl"))
    if not day:
        return "no day yet"
    beats = [b for b in lines(os.path.join(base, "beats.jsonl")) if b["at"] >= day[0]["t0"]]
    holes, keepers = gaps(beats)
    alive = (beats[-1]["at"] - beats[0]["at"]) / 3600 if beats else 0
    out = ["alive: %.1f h, %d keeper(s), %d gaps over 3 minutes%s" % (alive, keepers, len(holes), "".join("; %d s from %s" % (
        s, time.strftime("%H:%MZ", time.gmtime(a))) for a, s in holes))]
    for name, rs in (("without a break", [r for r in day if r["packed"]]), ("one every while", [r for r in day if not r["packed"]])):
        rs = [r for r in rs if r["work_s"] is not None]
        if rs:
            work, rest = sum(r["work_s"] for r in rs), sum(r["rest_s"] + r["wait_s"] for r in rs)
            out.append("%s: %d tasks, %d right, %.1f h of work, %.1f h at rest (work share %.0f %%), battery %s to %s %%, highest heat %s C, highest memory %.0f MB" % (
                name, len(rs), sum(r["ok"] for r in rs), work / 3600, rest / 3600, 100 * work / max(1, work + rest), rs[0]["before"]["level"], rs[-1]["after"]["level"],
                max(r["max_c"] or 0 for r in rs), max(r["peak_mb"] or 0 for r in rs)))
    lost = [r for r in day if re.match("never|keeper fault", r["end"])]
    return "\n".join(out + ["never answered: %d" % len(lost)])


def main(argv=None):
    ap = argparse.ArgumentParser(prog="phone_keeper.exam.day", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--base")
    ap.add_argument("--hours", type=float, default=24)
    ap.add_argument("--packed", type=float, default=4)
    ap.add_argument("--every", type=float, default=600)
    ap.add_argument("--table", action="store_true")
    a = ap.parse_args(argv)
    os.umask(0o077)
    conf = load(a.base)
    if not a.table:
        feed(conf, a.hours, a.packed, a.every)
    print(table(conf["base"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
