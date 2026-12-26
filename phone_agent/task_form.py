"""The form of a task: read it, write it, name every mistake.

A task is a short text a person can type on a phone, one field a line, the
field's name in capitals first: TASK (its id), GOAL (may go on over the next
lines until the next field), FILES (paths with commas), TEST (the command) and
MINUTES (a whole number, may be left out: 60). The order of the fields is free,
blank lines only separate the fields, and the edges of every value are trimmed.
A path in FILES stays inside the repository.
"""
import re
from dataclasses import dataclass

FIELDS = ("TASK", "GOAL", "FILES", "TEST", "MINUTES")
ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")    # small letters, digits and hyphens
WHOLE_NUMBER = re.compile(r"[0-9]+")


@dataclass
class Task:
    """One small task for the agent: what to do, on which files, how to check."""

    id: str
    goal: str
    files: tuple
    test: str
    minutes: int = 60


class TaskError(ValueError):
    """The text is not a task; problems names every mistake of the text."""

    def __init__(self, problems):
        super().__init__("\n".join(problems))
        self.problems = list(problems)


def _field(line):
    """(name, rest) of a field line, or (None, "") if the line is not one."""
    word = line.split(None, 1)[0] if line else ""
    if word in FIELDS:
        return word, line[len(word):].strip()
    return None, ""


def _path_problem(path):
    """Why the path may not stand in FILES, or None if it may."""
    if not path:
        return "a path may not be empty"
    if path.startswith("/"):
        return f"{path!r} is not inside the repository"
    parts = path.split("/")
    if "" in parts or "." in parts:
        return f"{path!r} is not a plain path inside the repository"
    if ".." in parts:
        return f"{path!r} leaves the repository"
    return None


def read(text):
    """The Task the text names, or TaskError whose problems name every mistake."""
    problems = []
    values = {}          # field name -> its trimmed value (first occurrence)
    seen = {}            # field name -> line number of its first occurrence
    goal_more = []       # the lines the GOAL goes on over
    open_field = None    # the field whose lines may still follow

    for lineno, raw in enumerate(text.split("\n"), 1):
        line = raw.strip()
        if not line:
            if open_field == "GOAL":
                goal_more.append("")
            continue
        name, rest = _field(line)
        if name is None:
            if open_field == "GOAL":
                goal_more.append(line)
            elif not values:
                problems.append(f"line {lineno}: {line!r} comes before the first field.")
            else:
                problems.append(
                    f"line {lineno}: {line!r} does not belong to any field"
                    " (only GOAL goes on over more lines)."
                )
            continue
        if name in seen:
            problems.append(f"line {lineno}: {name} twice (first on line {seen[name]}).")
        else:
            seen[name] = lineno
            values[name] = rest
        open_field = name

    for name in ("TASK", "GOAL", "FILES", "TEST"):
        if name not in seen:
            problems.append(f"{name} is missing.")

    goal = ""
    if "TASK" in seen and not ID.fullmatch(values["TASK"]):
        problems.append(
            f"line {seen['TASK']}: TASK must be small letters, digits and hyphens,"
            f" not {values['TASK']!r}."
        )

    if "GOAL" in seen:
        goal = "\n".join([values["GOAL"]] + goal_more).strip()
        if not goal:
            problems.append(f"line {seen['GOAL']}: GOAL is empty.")

    files = ()
    if "FILES" in seen:
        for path in (p.strip() for p in values["FILES"].split(",")):
            why = _path_problem(path)
            if why:
                problems.append(f"line {seen['FILES']}: {why}.")
            else:
                files += (path,)

    if "TEST" in seen and not values["TEST"]:
        problems.append(f"line {seen['TEST']}: TEST is empty.")

    if "MINUTES" in seen:
        given = values["MINUTES"]
        if not WHOLE_NUMBER.fullmatch(given):
            problems.append(
                f"line {seen['MINUTES']}: MINUTES must be a whole number of minutes,"
                f" not {given!r}."
            )
        elif int(given) < 1:
            problems.append(f"line {seen['MINUTES']}: MINUTES must be 1 or more, not {given!r}.")

    if problems:
        raise TaskError(problems)

    return Task(
        id=values["TASK"],
        goal=goal,
        files=files,
        test=values["TEST"],
        minutes=int(values["MINUTES"]) if "MINUTES" in seen else 60,
    )


def write(task):
    """The text of the task, one field a line, as read() takes it back."""
    goal = task.goal.split("\n") if task.goal else [""]
    lines = [
        "TASK " + task.id,
        "GOAL " + goal[0],
        *goal[1:],
        "FILES " + ", ".join(task.files),
        "TEST " + task.test,
        "MINUTES " + str(task.minutes),
    ]
    return "\n".join(lines) + "\n"
