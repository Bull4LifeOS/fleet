"""The pass of one run: asks GitHub to sign for this run, shows that to the service, keeps the pass in one file for duo/run.py.

    python3 duo/run_pass.py get pass.json      with DUO_SERVICE (the service's address), in a job that may ask for its own token
    python3 duo/run_pass.py end pass.json      gives the pass back; it would end by itself with the run's last minute

No key is stored in this repository or its settings: the service knows a run by GitHub's signature, and by nothing else.
"""
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request


def ask(url, headers, body=None, opener=urllib.request.urlopen):
    req = urllib.request.Request(url, data=None if body is None else json.dumps(body).encode(), headers=dict({"Content-Type": "application/json", "User-Agent": "duo/1"}, **headers))
    with opener(req, timeout=60) as r:
        return json.loads(r.read())


def get(path, env, opener=urllib.request.urlopen, say=print):
    service = env["DUO_SERVICE"].rstrip("/")
    signed = ask(env["ACTIONS_ID_TOKEN_REQUEST_URL"] + "&audience=" + urllib.parse.quote(service, safe=""), {"Authorization": "bearer " + env["ACTIONS_ID_TOKEN_REQUEST_TOKEN"]}, opener=opener)["value"]
    p = ask(service + "/api/runner/pass", {}, {"token": signed}, opener)
    say("::add-mask::" + p["pass"])
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump({"service": service, "name": p["name"], "pass": p["pass"]}, f)
    say("%s holds a pass until %d" % (p["name"], p["until"]))


def end(path, opener=urllib.request.urlopen):
    with open(path, encoding="utf-8") as f:
        p = json.load(f)
    os.remove(path)
    ask(p["service"] + "/api/runner/end", {"Authorization": "Bearer " + p["pass"], "X-CC-Agent": p["name"]}, {}, opener)


def main(argv):
    try:
        get(argv[1], os.environ) if argv[0] == "get" else end(argv[1])
    except urllib.error.HTTPError as e:
        sys.exit("the service said %s: %s" % (e.code, e.read()[:300].decode("utf-8", "replace")))


if __name__ == "__main__":
    main(sys.argv[1:])
