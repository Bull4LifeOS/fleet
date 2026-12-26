"""The day report: what the agent did today, told in a few lines."""

WHY_MAX = 60                          # a why is cut to this many characters
SHOWN = 8                             # at most this many lines of tasks
KINDS = ("failed", "running", "done") # the order the tasks are told in
HEAD = ("done", "failed", "running")  # the order the first line counts in
AFTER = {"failed": "after", "running": "for", "done": "in"}


def _kind(task):
    """How the task ended: "done", "failed" or "running"."""
    return task["end"] or "running"


def _in_day(task, day):
    """Whether the task belongs to the day: it ended in it, or it runs and began before the stop."""
    start, stop = day
    if task["ended"] is None:
        return task["began"] < stop
    return start <= task["ended"] < stop


def _span(seconds):
    """The seconds as whole minutes, rounded up, at least 1, like "1 h 5 min"."""
    minutes = max(1, (seconds + 59) // 60)
    if minutes < 60:
        return "%d min" % minutes
    hours, rest = divmod(minutes, 60)
    return "%d h" % hours if rest == 0 else "%d h %d min" % (hours, rest)


def _why(why):
    """The why cut to its first line and to WHY_MAX characters, the last of them "\u2026" then."""
    text = (why or "").split("\n")[0].split("\r")[0]
    if len(text) > WHY_MAX:
        text = text[:WHY_MAX - 1] + "\u2026"
    return text


def _line(task, stop):
    """One line about one task, like "failed: keeper after 12 min - the test hangs"."""
    kind = _kind(task)
    seconds = stop - task["began"] if kind == "running" else task["ended"] - task["began"]
    text = "%s: %s %s %s" % (kind, task["id"], AFTER[kind], _span(seconds))
    rest = _why(task.get("why"))
    if rest:
        text += " - " + rest
    return text


def report(tasks, day):
    """What the tasks did in the day, told to a person in a few lines."""
    stop = day[1]
    in_day = [t for t in tasks if _in_day(t, day)]
    if not in_day:
        return "Nothing happened."
    in_day.sort(key=lambda t: (KINDS.index(_kind(t)), t["began"]))
    count = {k: sum(1 for t in in_day if _kind(t) == k) for k in KINDS}
    lines = [", ".join("%d %s" % (count[k], k) for k in HEAD if count[k])]
    lines.extend(_line(t, stop) for t in in_day[:SHOWN - 1 if len(in_day) > SHOWN else SHOWN])
    if len(in_day) > SHOWN:
        rest = in_day[SHOWN - 1:]
        more = ", ".join("%d more %s" % (sum(1 for t in rest if _kind(t) == k), k)
                         for k in KINDS if any(_kind(t) == k for t in rest))
        lines.append("and " + more)
    return "\n".join(lines)
