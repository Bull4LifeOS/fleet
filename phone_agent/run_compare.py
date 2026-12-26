"""Compare two runs of the tests and say whether a change made things worse (task run-compare)."""

LABELS = ("broken", "fixed", "silenced", "new_red")


def compare(before, after):
    """Diff two runs, each a dict of test name to "pass", "fail" or "skip".

    Returns a dict with a sorted list per key:
    - broken: passed before, fails now
    - fixed: did not pass before (failed or skipped) and was there, passes now
    - silenced: passed or failed before, is skipped or missing now
    - new_red: was missing or skipped before, fails now
    """
    c = {label: [] for label in LABELS}
    for name in sorted(set(before) | set(after)):
        b = before.get(name)
        a = after.get(name)
        if b == "pass" and a == "fail":
            c["broken"].append(name)
        elif name in before and b != "pass" and a == "pass":
            c["fixed"].append(name)
        elif b in ("pass", "fail") and a != "pass" and a != "fail":
            c["silenced"].append(name)
        elif b != "pass" and b != "fail" and a == "fail":
            c["new_red"].append(name)
    return c


def worse(change):
    """True when anything is broken, silenced or newly red."""
    return bool(change.get("broken") or change.get("silenced") or change.get("new_red"))


WORD = {"broken": "broken", "fixed": "fixed", "silenced": "silenced", "new_red": "new and red"}


def line(change):
    """One human-readable line, in that order, only what is not empty, at most three names."""
    parts = []
    for label in LABELS:
        names = change.get(label, [])
        if not names:
            continue
        shown = names[:3]
        text = ", ".join(shown)
        if len(names) > 3:
            text += " and %d more" % (len(names) - 3)
        parts.append("%d %s: %s" % (len(names), WORD[label], text))
    return "; ".join(parts) if parts else "no change"
