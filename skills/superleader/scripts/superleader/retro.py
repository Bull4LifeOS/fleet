"""Corrections file -> fault classes ranked by count, then by days it came back. Top one: build a check."""
import re
from collections import OrderedDict


def parse(text):
    out = []
    for line in text.splitlines():
        if not line.strip():
            continue
        parts = [x.strip() for x in re.split(r"\s*\|\s*|\t", line, maxsplit=2)]
        if len(parts) < 3:
            continue
        out.append({"time": parts[0], "class": parts[1].lower(), "text": parts[2]})
    return out


def analyse(text):
    groups = OrderedDict()
    for e in parse(text):
        g = groups.setdefault(e["class"], {"class": e["class"], "count": 0, "dayset": set(), "texts": []})
        g["count"] += 1
        g["dayset"].add(e["time"].split()[0])
        g["texts"].append(e["text"])
    res = []
    for g in groups.values():
        g["days"] = len(g.pop("dayset"))
        res.append(g)
    return sorted(res, key=lambda g: (-g["count"], -g["days"], g["class"]))


def report(res):
    lines = []
    for i, g in enumerate(res):
        if i == 0:
            lines.append("TOP %s: %d corrections on %d days - build a check for this (a test, hook or meter that fails loudly); first: %s"
                         % (g["class"], g["count"], g["days"], g["texts"][0][:80]))
        else:
            lines.append("%s: %d corrections on %d days" % (g["class"], g["count"], g["days"]))
    return lines
