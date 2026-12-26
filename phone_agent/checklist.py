"""The checklist: the plan an agent ticks off, read into items."""
import re

ITEM = re.compile(r"^([ \t]*)(?:[-*]|\d+\.)[ \t]+\[([ xX])\][ \t]+(.+?)\s*$")


def _depth(indent):
    """How many steps the leading whitespace is in: two spaces or one tab each."""
    steps = 0
    spaces = 0
    for ch in indent:
        if ch == "\t":
            steps += 1
        else:
            spaces += 1
    return steps + spaces // 2


def read(text):
    """The checklist lines of a plan as dicts of text, done and depth; the rest is passed over."""
    items = []
    for line in text.splitlines():
        m = ITEM.match(line)
        if m:
            items.append({"text": m.group(3), "done": m.group(2) != " ", "depth": _depth(m.group(1))})
    return items


def _lowest(items, i):
    """Whether the item at i is a lowest one: no deeper items right below it."""
    return i + 1 == len(items) or items[i + 1]["depth"] <= items[i]["depth"]


def progress(items):
    """(done, all) of the lowest items; a heading with deeper items right below does not count."""
    lowest = [x for i, x in enumerate(items) if _lowest(items, i)]
    return (sum(1 for x in lowest if x["done"]), len(lowest))


def next_open(items):
    """The text of the first lowest item that is not done, or None."""
    for i, x in enumerate(items):
        if not x["done"] and _lowest(items, i):
            return x["text"]
    return None
