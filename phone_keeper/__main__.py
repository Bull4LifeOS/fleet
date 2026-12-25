"""python -m phone_keeper run|sub|serve|add|status|beat|stop"""
import argparse
import json
import os
import sys
import time

from . import keeper as K
from . import power
from .settings import load, read_json, write_json


def main(argv=None):
    ap = argparse.ArgumentParser(prog="phone_keeper", description=__doc__)
    ap.add_argument("--base", help="the phone's folder (default ~/phone_agent)")
    sub = ap.add_subparsers(dest="verb", required=True)
    for name, text in (("run", "run one task now and print its answer"), ("sub", "a helper for a part (called by the agent itself)"),
                       ("add", "put a task into the inbox of 'serve'")):
        p = sub.add_parser(name, help=text)
        p.add_argument("task")
        p.add_argument("--cwd")
        p.add_argument("--title")
    sub.add_parser("serve", help="work through the inbox until 'stop'")
    p = sub.add_parser("status", help="one line: what the agent does now")
    p.add_argument("--json", action="store_true")
    p = sub.add_parser("beat", help="once a minute from the phone's app: takes the battery reading, answers with the state")
    p.add_argument("reading", help='{"level": 80, "temp_c": 31.5, "charging": true, "at": 1700000000}; null = the phone has no answer; - = read it from the input')
    p = sub.add_parser("stop", help="end the running task and the keeper cleanly")
    p.add_argument("--wait", type=float, default=30)
    a = ap.parse_args(argv)
    os.umask(0o077)                        # what the agent writes is this app's alone
    conf = load(a.base)
    kp = K.Keeper(conf)
    lock = os.path.join(conf["base"], "keeper.lock")

    if a.verb in ("status", "beat"):
        st = K.status(conf)
        if a.verb == "beat":
            fault = power.take(conf, sys.stdin.read() if a.reading == "-" else a.reading)
            print(json.dumps(dict({k: st.get(k) for k in ("state", "line", "at", "alive")}, fault=fault), sort_keys=True))
        else:
            print(json.dumps(st, sort_keys=True) if a.json else (st.get("line") or "never started"))
        return 0
    if a.verb == "stop":
        try:
            K.hold(lock).close()
            print("nothing runs")
            return 0
        except K.Busy:
            pass
        open(kp.stop_path, "w").close()
        end = time.monotonic() + a.wait
        while time.monotonic() < end:
            try:
                K.hold(lock).close()
                print("stopped")
                return 0
            except K.Busy:
                time.sleep(0.3)
        print("it still runs after %d s" % a.wait)
        return 1
    if a.verb == "add":
        name = "%d-%d.json" % (time.time() * 1000, os.getpid())
        write_json(os.path.join(K.folders(conf)["inbox"], name), {"task": a.task, "cwd": a.cwd, "title": a.title})
        print(name)
        return 0
    if a.verb == "sub":
        if int(os.environ.get(K.DEPTH) or 0) != 1:
            print("only the first agent of a task may start a helper", file=sys.stderr)
            return 2
        try:
            slot = K.helper_slot(conf)
        except K.Busy as e:
            print(str(e), file=sys.stderr)
            return 3
        run = os.environ[K.procs.MARK]
        with slot:
            res = kp.run(a.task, cwd=a.cwd or os.getcwd(), run_id="%s.h%d" % (run, os.getpid()), title=a.title, helper=True)
        print(res["answer"] if res["ok"] else "the helper ended without a result: " + res["end"])
        return 0 if res["ok"] else 1

    try:
        held = K.hold(lock)
    except K.Busy:
        print("a keeper already runs on this phone", file=sys.stderr)
        return 3
    with held:
        if os.path.exists(kp.stop_path):
            os.remove(kp.stop_path)
        for r in K.sweep(conf):
            print("ended what an earlier keeper left: " + r, file=sys.stderr)
        if a.verb == "serve":
            K.serve(conf, kp)
            return 0
        res = kp.run(a.task, cwd=a.cwd, title=a.title)
    print(res["answer"] if res["ok"] else "ended: " + res["end"])
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
