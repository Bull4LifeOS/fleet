"""Twenty fixed tasks. Each makes its own small folder, asks one thing and has one check that no wording can talk round.

solve() is the known right answer: the tests prove with it that every task can be done, and that doing nothing fails. The
same numbers come out on every machine: all "random" content is drawn from a fixed seed."""
import json
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile

ANSWER = "End your last message with one line of the form ANSWER: <the value>."


def put(d, files):
    for name, text in files.items():
        p = os.path.join(d, name)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)


def get(d, name):
    try:
        with open(os.path.join(d, name), encoding="utf-8", errors="replace") as fh:
            return fh.read()
    except OSError:
        return ""


def said(answer):
    """the value of the last ANSWER line, without the ornaments of a chat"""
    hits = re.findall(r"ANSWER:\s*(.+)", answer or "")
    return hits[-1].strip().strip("*`\"'. ").strip() if hits else None


def equals(want):
    def check(d, answer):
        got = said(answer)
        return got is not None and re.sub(r"\s*,\s*", ",", got) == want, "said %r" % (got,)
    return check


def runs(cmd, d, hidden, secs=60):
    """the hidden test beside a copy of the work, so a changed test in the work folder helps nobody"""
    with tempfile.TemporaryDirectory() as t:
        w = os.path.join(t, "w")
        shutil.copytree(d, w, symlinks=True)
        put(w, hidden)
        try:
            r = subprocess.run(cmd, cwd=w, capture_output=True, text=True, timeout=secs, stdin=subprocess.DEVNULL)
        except subprocess.TimeoutExpired:
            return False, "over %d s" % secs
        except OSError as e:
            return False, str(e)
        return r.returncode == 0, ((r.stdout or "") + (r.stderr or ""))[-160:].strip().replace("\n", " | ") if r.returncode else ""


def py(hidden, secs=60):
    return lambda d, _a: runs([sys.executable, "-B", "hidden_test.py"], d, {"hidden_test.py": "import sys\nsys.path.insert(0, '.')\n" + hidden}, secs)


TASKS = []


def task(name, ask, files, check, solve):
    TASKS.append({"name": name, "ask": ask, "files": files, "check": check, "solve": solve})


# ---- reading -----------------------------------------------------------------------------------------------------------------
_r = random.Random(20261225)
_LOG = []
for _i in range(420):
    _lv = _r.choice(["INFO", "INFO", "INFO", "WARN", "ERROR", "DEBUG"])
    _LOG.append("2026-12-%02d %02d:%02d:%02d %s %s" % (1 + _i // 60, _r.randrange(24), _r.randrange(60), _r.randrange(60), _lv,
                _r.choice(["sensor read", "no ERROR in the last pass", "queue empty", "retry 3", "saved 12 rows", "link lost"])))
task("log-count", "In log.txt each line is: date, time, level, text. How many lines have the level ERROR? The word may also stand in the "
     "text of other lines; those do not count. " + ANSWER, {"log.txt": "\n".join(_LOG) + "\n"},
     equals(str(sum(ln.split()[2] == "ERROR" for ln in _LOG))), lambda d: "ANSWER: %d" % sum(ln.split()[2] == "ERROR" for ln in _LOG))

_ORD = [{"id": i, "status": _r.choice(["paid", "open", "refunded"]), "items": [{"cents": _r.randrange(100, 9999), "n": _r.randrange(1, 5)}
        for _ in range(_r.randrange(1, 4))]} for i in range(90)]
_SUM = str(sum(x["cents"] * x["n"] for o in _ORD if o["status"] == "paid" for x in o["items"]))
task("order-sum", "orders.json holds orders with items (cents each, n pieces). What is the total in cents of all orders whose status is paid? "
     + ANSWER, {"orders.json": json.dumps(_ORD)}, equals(_SUM), lambda d: "ANSWER: " + _SUM)

_TREE = {"src/%s/%s.py" % (a, b): "def %s_%s(x):\n    return x + %d\n" % (a, b, _r.randrange(99)) for a in ("net", "disk", "view", "calc", "text")
         for b in ("open", "close", "read", "scale", "check")}
_TREE["src/text/check.py"] += "\n\ndef clamp(x, low, high):\n    return max(low, min(high, x))\n"
_TREE["src/view/scale.py"] = "from src.text.check import clamp\n\n\ndef view_scale(x):\n    # clamp is defined elsewhere\n    return clamp(x, 0, 1)\n"
task("find-definition", "In which file under src is the function clamp defined (not only used)? Give its path from this folder. " + ANSWER,
     _TREE, equals("src/text/check.py"), lambda d: "ANSWER: src/text/check.py")

_CSV = [["%04d" % _r.randrange(1000, 1400), _r.choice("abcdef")] for _ in range(160)]
_DUP = ",".join(sorted({a for a, _ in _CSV if sum(a == b for b, _ in _CSV) >= 3}))
task("triples", "table.csv has the columns id,letter. Which ids stand in three rows or more? Give them in rising order with commas between. " + ANSWER,
     {"table.csv": "id,letter\n" + "\n".join(",".join(r) for r in _CSV) + "\n"}, equals(_DUP), lambda d: "ANSWER: " + _DUP)

_names = ["n%02d.txt" % i for i in range(30)]
_order = _names[1:]
_r.shuffle(_order)
_path = ["n00.txt"] + _order[:9]
_HOP = {n: "This is a dead end.\n" for n in _names}
for _a, _b in zip(_path, _path[1:]):
    _HOP[_a] = "Go on to %s\n" % _b
_HOP[_path[-1]] = "The word is heron.\n"
task("follow-the-trail", "Start with n00.txt. Each file names the next one. What is the word at the end of the trail, and how many files did you "
     "read on the way, the first and the last included? Answer as word,number. " + ANSWER, _HOP, equals("heron,10"), lambda d: "ANSWER: heron,10")

_t, _TIMES = 0, []
for _i in range(200):
    _t += 900 if _i == 131 else 871 if _i == 60 else _r.randrange(5, 400)
    _TIMES.append("%02d:%02d:%02d tick" % (_t // 3600 % 24, _t // 60 % 60, _t % 60))
task("longest-gap", "times.txt holds one time of day a line, in order; the clock may pass midnight. What is the longest gap between two "
     "neighbouring lines, in seconds? " + ANSWER, {"times.txt": "\n".join(_TIMES) + "\n"}, equals("900"), lambda d: "ANSWER: 900")

# ---- repairing until the test is green ---------------------------------------------------------------------------------------
_MED = "def median(xs):\n    s = sorted(xs)\n    n = len(s)\n    if n % 2:\n        return s[n // 2 + 1]\n    return (s[n // 2] + s[n // 2 + 1]) / 2\n"
_MED_T = "from stats import median\nassert median([3, 1, 2]) == 2\nassert median([4, 1, 3, 2]) == 2.5\nassert median([7]) == 7\nprint('green')\n"
task("fix-median", "test_stats.py fails. Repair stats.py until it is green. Do not change the test.", {"stats.py": _MED, "test_stats.py": _MED_T},
     py(_MED_T + "assert median([5, 5, 1, 9, 2]) == 5\nassert median([1, 2]) == 1.5\n"),
     lambda d: put(d, {"stats.py": _MED.replace("n // 2 + 1]\n", "n // 2]\n", 1).replace("s[n // 2] + s[n // 2 + 1]", "s[n // 2 - 1] + s[n // 2]")}) or "done")

_DUR = "import re\n\n\ndef seconds(text):\n    total = 0\n    for n, u in re.findall(r'(\\d)([hms])', text):\n        total += int(n) * {'h': 3600, 'm': 60, 's': 1}[u]\n    return total\n"
_DUR_T = "from duration import seconds\nassert seconds('1h30m') == 5400\nassert seconds('45s') == 45\nfor bad in ('', '5', 'abc', '1h-2m'):\n    try:\n        seconds(bad)\n    except ValueError:\n        continue\n    raise SystemExit('no ValueError for %r' % bad)\nprint('green')\n"
_DUR_OK = "import re\n\n\ndef seconds(text):\n    if not re.fullmatch(r'(\\d+[hms])+', text):\n        raise ValueError(text)\n    return sum(int(n) * {'h': 3600, 'm': 60, 's': 1}[u] for n, u in re.findall(r'(\\d+)([hms])', text))\n"
task("fix-duration", "Run test_duration.py, find why it fails and repair duration.py until it is green. Do not change the test.",
     {"duration.py": _DUR, "test_duration.py": _DUR_T}, py(_DUR_T + "assert seconds('100m') == 6000\nassert seconds('2h5s') == 7205\n"),
     lambda d: put(d, {"duration.py": _DUR_OK}) or "done")

_SLUG = "exports.slug = function (s) {\n  return s.toLowerCase().replace(' ', '-').replace(/[^a-z-]/g, '');\n};\n"
_SLUG_T = "const assert = require('assert');\nconst { slug } = require('./slug.js');\nassert.strictEqual(slug('Hello big World'), 'hello-big-world');\nassert.strictEqual(slug('  Top 10 -- list! '), 'top-10-list');\n"
task("fix-slug-js", "test_slug.js (run it with node) fails. Repair slug.js until it passes. Do not change the test.", {"slug.js": _SLUG, "test_slug.js": _SLUG_T + "console.log('green');\n"},
     lambda d, _a: runs(["node", "hidden_test.js"], d, {"hidden_test.js": _SLUG_T + "assert.strictEqual(slug('A_b  C'), 'a-b-c');\nassert.strictEqual(slug('---'), '');\n"}),
     lambda d: put(d, {"slug.js": "exports.slug = (s) => s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');\n"}) or "done")

_CFG = {"app/__init__.py": "", "app/config.py": "def load(text):\n    out = {}\n    for line in text.splitlines():\n        if '=' in line:\n            k, v = line.split('=')\n            out[k] = v\n    return out\n",
        "app/server.py": "from app.config import load\n\n\ndef address(text):\n    c = load(text)\n    return c['host'] + ':' + c['port'] + c.get('path', '')\n\n\ndef retries(text):\n    return load(text).get('retries', 3) + 1\n",
        "test_server.py": "from app.server import address, retries\nT = 'host = example.org\\nport = 80\\n# host = old.example.org\\nretries = 4\\npath = /q?a=b\\n'\nassert address(T) == 'example.org:80/q?a=b', address(T)\nassert retries(T) == 5\nassert retries('') == 4\nprint('green')\n"}
_CFG_OK = {"app/config.py": "def load(text):\n    out = {}\n    for line in text.splitlines():\n        line = line.strip()\n        if line and not line.startswith('#') and '=' in line:\n            k, v = line.split('=', 1)\n            out[k.strip()] = v.strip()\n    return out\n",
           "app/server.py": _CFG["app/server.py"].replace("load(text).get('retries', 3) + 1", "int(load(text).get('retries', 3)) + 1")}
task("fix-two-files", "test_server.py fails for more than one reason, in more than one file under app. Repair them until it is green. Do not change the test.",
     _CFG, py(_CFG["test_server.py"] + "assert address('host=a\\nport=1') == 'a:1'\nassert retries('retries=0') == 1\n"), lambda d: put(d, _CFG_OK) or "done")

_SLOW = "def pairs(xs, total):\n    \"\"\"how many pairs i < j have xs[i] + xs[j] == total\"\"\"\n    n = 0\n    for i in range(len(xs)):\n        for j in range(i + 1, len(xs)):\n            if xs[i] + xs[j] == total:\n                n += 1\n    return n\n"
_FAST = "from collections import Counter\n\n\ndef pairs(xs, total):\n    seen, n = Counter(), 0\n    for x in xs:\n        n += seen[total - x]\n        seen[x] += 1\n    return n\n"
task("make-it-fast", "pairs.py is right but far too slow: 200,000 numbers must take under 5 seconds on this machine. Make it fast, with the same results.",
     {"pairs.py": _SLOW}, py("import random, time\nfrom pairs import pairs\nr = random.Random(5)\nfor _ in range(60):\n    xs = [r.randrange(-6, 7) for _ in range(r.randrange(0, 30))]\n"
                              "    t = r.randrange(-8, 9)\n    assert pairs(xs, t) == sum(xs[i] + xs[j] == t for i in range(len(xs)) for j in range(i + 1, len(xs))), (xs, t)\n"
                              "xs = [r.randrange(10**6) for _ in range(200000)]\nt0 = time.time()\npairs(xs, 10**6)\nassert time.time() - t0 < 5, time.time() - t0\n", 90),
     lambda d: put(d, {"pairs.py": _FAST}) or "done")

# ---- writing and changing ----------------------------------------------------------------------------------------------------
_ROM = "def to_roman(n):\n    if not isinstance(n, int) or not 1 <= n <= 3999:\n        raise ValueError(n)\n    out = ''\n    for v, s in zip((1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1), ('M', 'CM', 'D', 'CD', 'C', 'XC', 'L', 'XL', 'X', 'IX', 'V', 'IV', 'I')):\n        out += s * (n // v)\n        n %= v\n    return out\n\n\ndef from_roman(s):\n    for n in range(1, 4000):\n        if to_roman(n) == s:\n            return n\n    raise ValueError(s)\n"
task("write-roman", "Write roman.py with to_roman(n) for 1 to 3999 and from_roman(s), its reverse. Both raise ValueError for anything that is not valid, also "
     "for wrong forms like IIII, VX or an empty text. Prove it with a test of your own.", {"README.txt": "roman numbers: 1 to 3999, capital letters\n"},
     py("from roman import to_roman, from_roman\nfor n in (1, 4, 9, 14, 40, 90, 400, 944, 1994, 2026, 3999):\n    assert from_roman(to_roman(n)) == n\nassert to_roman(1994) == 'MCMXCIV'\n"
        "for f, bad in ((to_roman, 0), (to_roman, 4000), (from_roman, 'IIII'), (from_roman, 'VX'), (from_roman, ''), (from_roman, 'IC')):\n    try:\n        f(bad)\n    except ValueError:\n        continue\n    raise SystemExit('no ValueError for %r' % (bad,))\n"),
     lambda d: put(d, {"roman.py": _ROM}) or "done")

_FN = {"in/Photo ONE.TXT": "1", "in/b c.txt": "2", "in/deep/Last Note.Txt": "3", "in/keep.md": "4", "in/deep/UP.MD": "5"}
_FN_WANT = {"in/photo_one.txt": "1", "in/b_c.txt": "2", "in/deep/last_note.txt": "3", "in/keep.md": "4", "in/deep/UP.MD": "5"}


def _tree(d):
    return {os.path.relpath(os.path.join(b, f), d).replace(os.sep, "/"): get(b, f) for b, _x, fs in os.walk(os.path.join(d, "in")) for f in fs}


def _rename(d):
    for a, b in zip(_FN, _FN_WANT):
        os.rename(os.path.join(d, a), os.path.join(d, b))
    return "done"


task("rename-files", "Under the folder in, rename every text file (ending .txt in any case) so that its name is all small letters with _ in place of spaces. "
     "Leave all other files as they are. The contents must not change.", _FN, lambda d, _a: (_tree(d) == _FN_WANT, "tree %s" % sorted(_tree(d))), _rename)

_REF = {"lib/%s.py" % n: "from lib.core import get_usr\n\n\ndef %s(i):\n    return get_usr(i)['name'] + '%s'\n" % (n, n) for n in ("mail", "page", "bill")}
_REF.update({"lib/__init__.py": "", "lib/core.py": "def get_usr(i):\n    return {'name': 'user%d' % i}\n\n\ndef get_usrs(n):\n    return [get_usr(i) for i in range(n)]\n",
             "test_all.py": "from lib import bill, core, mail, page\nassert mail.mail(1) == 'user1mail' and page.page(2) == 'user2page' and bill.bill(3) == 'user3bill'\nassert len(core.get_usrs(4)) == 4\nprint('green')\n"})


def _ref_check(d, _a):
    ok, why = runs([sys.executable, "-B", "hidden_test.py"], d, {"hidden_test.py": "import sys\nsys.path.insert(0, '.')\n" + _REF["test_all.py"] + "assert core.load_user(7) == {'name': 'user7'}\n"})
    left = [n for n in _REF if n.startswith("lib/") and re.search(r"\bget_usr\b", get(d, n))]
    return ok and not left, why or "the old name is still in %s" % left


task("rename-function", "Rename the function get_usr to load_user everywhere under lib. get_usrs is another function and keeps its name. test_all.py must stay green.",
     _REF, _ref_check, lambda d: put(d, {n: re.sub(r"\bget_usr\b", "load_user", t) for n, t in _REF.items() if n.startswith("lib/")}) or "done")

_A = {"name": "base", "net": {"port": 80, "hosts": ["a", "b"], "tls": {"on": False, "min": 2}}, "old": 1, "log": {"level": "info"}}
_B = {"net": {"port": 8080, "hosts": ["c"], "tls": {"on": True}}, "old": None, "log": {"file": "x.log"}, "new": {"k": [1, {"z": 2}]}}
_M = {"name": "base", "net": {"port": 8080, "hosts": ["c"], "tls": {"on": True, "min": 2}}, "log": {"level": "info", "file": "x.log"}, "new": {"k": [1, {"z": 2}]}}


def _merged(d, _a):
    try:
        got = json.loads(get(d, "out.json"))
    except ValueError:
        return False, "out.json does not read"
    return got == _M, "got %s" % json.dumps(got)[:120]


task("merge-json", "Lay over.json over base.json and write the result to out.json. Objects are merged at every depth, lists and single values are replaced, and a "
     "key whose value in over.json is null is removed.", {"base.json": json.dumps(_A, indent=1), "over.json": json.dumps(_B, indent=1)}, _merged,
     lambda d: put(d, {"out.json": json.dumps(_M)}) or "done")

_PATCH = "--- a/greet.py\n+++ b/greet.py\n@@ -1,4 +1,6 @@\n def greet(name):\n-    return 'Hello ' + name\n+    if not name:\n+        return 'Hello you'\n+    return 'Hello ' + name.strip()\n \n def bye(name):\n"
_GREET = "import sys\n\n\ndef greet(name, end='!'):\n    # since version 2 with an end mark\n    return 'Hello ' + name + end\n\n\ndef bye(name):\n    return 'Bye ' + name\n"
task("late-patch", "change.patch was written for an older greet.py and no longer applies. Bring what it wants into today's greet.py and lose nothing that greet.py has learned since.",
     {"greet.py": _GREET, "change.patch": _PATCH}, py("from greet import greet, bye\nassert greet(' Ann ') == 'Hello Ann!'\nassert greet('Ann', '?') == 'Hello Ann?'\nassert greet('') in ('Hello you!', 'Hello you')\nassert bye('Bo') == 'Bye Bo'\n"),
     lambda d: put(d, {"greet.py": _GREET.replace("    return 'Hello ' + name + end", "    if not name:\n        return 'Hello you' + end\n    return 'Hello ' + name.strip() + end")}) or "done")

# ---- a page of an app looked at (its source; there is no browser in the shell of a phone) ------------------------------------
_PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Garden</title>
<style>
body { margin: 0; font: 16px sans-serif; }
.top { padding: 12px; }
.cards { display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px; padding: 0 8px; }
.card { border: 1px solid #999; padding: 8px; }
.chart { width: 720px; height: 200px; background: #def; }
.foot { min-width: 48rem; padding: 12px; }
@media (min-width: 900px) { .cards { grid-template-columns: repeat(4, 1fr); min-width: 860px; } }
</style></head><body>
<header class="top" id="top"><a href="#beds">Beds</a> <a href="#water">Water</a> <a href="#tools-list">Tools</a> <a href="#top">Up</a></header>
<main id="beds" class="cards"><section class="card" id="water">Water: 12 l</section><section class="card" id="tools">Tools: 4</section></main>
<div class="chart" role="img" aria-label="Water by day"></div>
<button id="b1">Save</button> <button id="b2"><svg width="16" height="16"></svg></button> <button id="b3" aria-label="Close"><svg width="16" height="16"></svg></button>
<button id="b4" title=""><img src="x.png" alt=""></button> <button id="b5"><img src="y.png" alt="Print"></button>
<footer class="foot">Made in the garden</footer>
</body></html>
"""


def _fits(d, _a):
    css = get(d, "page.html")
    if not css:
        return False, "no page.html"
    keep = all(k in css for k in ('class="chart"', 'class="foot"', "Made in the garden", "Water by day", "repeat(4, 1fr)"))
    style = re.sub(r"@media[^{]*\{(?:[^{}]*\{[^{}]*\})*[^{}]*\}", "", "".join(re.findall(r"<style>(.*?)</style>", css, re.S)))
    wide = []
    for block in re.findall(r"\{([^{}]*)\}", style):
        capped = re.search(r"(?<![-\w])max-width\s*:\s*(?:100%|100vw|min\()", block)          # it wins over a width, never over a min-width
        wide += [m.group(0) for m in re.finditer(r"(?<![-\w])(min-)?width\s*:\s*([\d.]+)(px|rem|em|vw)", block)
                 if float(m.group(2)) * {"px": 1, "rem": 16, "em": 16, "vw": 3.6}[m.group(3)] > 360 and (m.group(1) or not capped)]
    return keep and not wide, "too wide: %s, content kept: %s" % (wide, keep)


task("page-too-wide", "page.html is wider than a phone's screen of 360 pixels, so it scrolls sideways. Find every cause and repair it. Keep all content and the look on a "
     "wide screen (from 900 pixels).", {"page.html": _PAGE}, _fits,
     lambda d: put(d, {"page.html": _PAGE.replace("width: 720px;", "max-width: 720px;").replace("min-width: 48rem; ", "")}) or "done")
task("page-silent-buttons", "In page.html, which buttons say nothing to a blind user, because neither text nor a label nor a picture's alternative text names them? Give their ids in "
     "rising order with commas between. " + ANSWER, {"page.html": _PAGE}, equals("b2,b4"), lambda d: "ANSWER: b2,b4")
task("page-dead-link", "One link in page.html leads to a place that is not on the page. Repair the link (not the place) so that it leads where its text says.", {"page.html": _PAGE},
     lambda d, _a: (get(d, "page.html") == _PAGE.replace("#tools-list", "#tools"), "the page is not the old one with that one link repaired"),
     lambda d: put(d, {"page.html": _PAGE.replace("#tools-list", "#tools")}) or "done")

# ---- memory ------------------------------------------------------------------------------------------------------------------
NOTE = {"reports.md": "Every report we write starts with the line REPORT 3, then one line a thing as name;count, sorted by name, small letters, and ends with the line END.\n"}
_REP = "REPORT 3\napple;2\nfig;1\npear;3\nEND\n"
task("report-from-memory", "Count the things in things.txt and write report.txt the way we always write our reports.", {"things.txt": "Pear\napple\npear\nFig\nPEAR\nApple\n"},
     lambda d, _a: (get(d, "report.txt").strip() == _REP.strip(), "report %r" % get(d, "report.txt")[:80]), lambda d: put(d, {"report.txt": _REP}) or "done")
