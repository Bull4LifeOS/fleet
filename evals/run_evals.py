#!/usr/bin/env python3
"""evals.run_evals - score the skill's scenarios by running their checks.

The skill ships its scenarios as markdown files under ``evals/scenarios/``
(today they live in ``skills/superleader/evals/scenarios/``, which this module
finds by default). Each file states the situation, the observable PASS
criteria and, when one exists, a ``check:`` line naming a command. This
module reads those files, runs the checks and reports one status per scenario,
so a change to the skill is judged by scenarios that pass or fail instead of
by opinion.

The rubric that ships with the scenarios decides the three statuses:

* a scenario whose ``check:`` line names a command is decided by that
  command's exit code -- 0 is PASS, anything else is FAIL;
* a scenario with no check (a line reading "none", "none yet", "n/a" or an
  empty value) is UNSCORED, never PASS: the judge reading the row and the
  ledger is advisory and its verdict can never stand in for a check;
* a check that times out or cannot be started is a FAIL with zero evidence
  of a pass, reported as exit code -1 or 127.

Running a command in a directory with a timeout is
:func:`superleader.landing_runner.run_tests`'s job, so the runner reuses that
module rather than carrying a second copy of its process handling.

Usage, from the tree root::

    python evals/run_evals.py --list      # the scenario names
    python evals/run_evals.py             # run the checks, human report
    python evals/run_evals.py --json      # one JSON object per scenario
    python evals/run_evals.py --dir PATH --timeout 60 --cwd PATH

The exit code is 1 when any scenario FAILs, 0 when none does (UNSCORED is
neutral, since it carries no evidence either way) and 2 for a usage error.
Only the standard library and the kit's own modules are used; no network
access is made.
"""

import argparse
import json
import re
import sys
from pathlib import Path

# The tree holding this script and the ``superleader`` package it builds on.
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from superleader import landing_runner

# The three verdicts a scenario can get. UNSCORED exists so a scenario with no
# check is reported honestly instead of being guessed into a PASS or a FAIL.
PASS = "PASS"
FAIL = "FAIL"
UNSCORED = "UNSCORED"

DEFAULT_TIMEOUT = 300.0

_TITLE_RE = re.compile(
    r"^#{1,6}\s*Scenario\s*#?(\d+)?\s*[:\u2013-]?\s*(.+?)\s*$", re.IGNORECASE)
_HEADING_RE = re.compile(r"^#{1,6}\s")
_CHECK_HEADING_RE = re.compile(r"^#{1,6}\s*check\b", re.IGNORECASE)
_CHECK_LINE_RE = re.compile(
    r"^\s*(?:[-*+]\s+)?`?check:`?\s*(.*?)\s*$", re.IGNORECASE)
# A check line that names no command: the scenario is scored by a judge (or by
# nothing) rather than by an exit code.
_NO_CHECK_RE = re.compile(r"^(none|unscored|pending|tbd|n/?a)\b|^[\u2013-]$")


class Scenario:
    """One scenario file: its name, its number and its check command.

    ``check`` is the command string named by the scenario's ``check:`` line, or
    ``None`` when the scenario names no runnable command (``has_check`` tells
    the two apart). ``label`` is the ``NN name`` shown in listings.
    """

    def __init__(self, *, name, number=None, title=None, slug="", path=None,
                 check=None):
        self.name = name
        self.number = number
        self.title = title if title else name
        self.slug = slug
        self.path = Path(path) if path is not None else None
        self.check = check

    @property
    def has_check(self):
        """True when the scenario names a command whose exit code decides it."""
        return self.check is not None

    @property
    def label(self):
        """The ``NN name`` shown in listings and reports."""
        if self.number is None:
            return self.name
        return "%02d %s" % (self.number, self.name)

    def __repr__(self):
        return "Scenario(name=%r, number=%r, check=%r)" % (
            self.name, self.number, self.check)


class ScenarioResult:
    """One scenario's score: name, status, seconds and the evidence for it.

    ``status`` is PASS, FAIL or UNSCORED; ``seconds`` is how long the check ran
    (0.0 when nothing ran); ``exit_code`` is the check's exit code, or ``None``
    for UNSCORED; ``evidence`` is the first line of a failing check's output
    (or why it never produced a verdict), or ``None`` for a PASS. Fields are
    plain attributes, and mapping access (``result["status"]``) is provided
    for callers that treat a result as a record.
    """

    def __init__(self, *, scenario, status, seconds, exit_code=None,
                 evidence=None):
        self.scenario = scenario
        self.name = scenario.name
        self.number = scenario.number
        self.status = status
        self.seconds = float(seconds)
        self.exit_code = exit_code
        self.command = scenario.check
        self.evidence = evidence

    @property
    def label(self):
        """The ``NN name`` shown in listings and reports."""
        return self.scenario.label

    @property
    def passed(self):
        """True only when a check ran and exited 0."""
        return self.status == PASS

    @property
    def failed(self):
        """True when a check ran and did not exit 0."""
        return self.status == FAIL

    @property
    def unscored(self):
        """True when the scenario named no check to run."""
        return self.status == UNSCORED

    def to_dict(self):
        """Return the serialisable record: name, status, seconds and why."""
        return {
            "name": self.name,
            "number": self.number,
            "status": self.status,
            "seconds": round(self.seconds, 3),
            "exit_code": self.exit_code,
            "command": self.command,
            "evidence": self.evidence,
        }

    def __getitem__(self, key):
        if isinstance(key, str) and key in self.to_dict():
            return self.to_dict()[key]
        raise KeyError(key)

    def get(self, key, default=None):
        try:
            return self[key]
        except KeyError:
            return default

    def __contains__(self, key):
        return isinstance(key, str) and key in self.to_dict()

    def keys(self):
        return self.to_dict().keys()

    def items(self):
        return self.to_dict().items()

    def values(self):
        return self.to_dict().values()

    def __eq__(self, other):
        if isinstance(other, ScenarioResult):
            return self.to_dict() == other.to_dict()
        if isinstance(other, dict):
            data = self.to_dict()
            return all(key in data and data[key] == value
                       for key, value in other.items())
        return NotImplemented

    def __ne__(self, other):
        result = self.__eq__(other)
        return result if result is NotImplemented else not result

    def __repr__(self):
        return "ScenarioResult(name=%r, status=%r, seconds=%r)" % (
            self.name, self.status, self.seconds)


def _scenario_title(text):
    """Return (number, title) from the first Scenario heading in *text*.

    The heading form is ``# Scenario NN: a short name``; both the number and
    the name are optional, so a file with no such heading yields (None, None)
    and the caller falls back to the file name.
    """
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped.startswith("#"):
            continue
        match = _TITLE_RE.match(stripped)
        if match:
            number = int(match.group(1)) if match.group(1) else None
            return number, match.group(2)
    return None, None


def _check_section(text):
    """Return the lines under the ``## Check`` heading, or every line.

    The check line belongs to the Check section; a mention of ``check:`` inside
    a Setup or PASS paragraph is prose, not a command to run. A file with no
    Check heading is searched whole, so a scenario that puts its command on a
    line of its own outside that section is still scored.
    """
    lines = text.splitlines()
    start = None
    for index, line in enumerate(lines):
        if _CHECK_HEADING_RE.match(line.strip()):
            start = index + 1
            break
    if start is None:
        return lines
    section = []
    for line in lines[start:]:
        if _HEADING_RE.match(line.strip()):
            break
        section.append(line)
    return section


def _strip_wrapping_backticks(value):
    """Drop one pair of backticks wrapping a whole command."""
    if len(value) >= 2 and value.startswith("`") and value.endswith("`"):
        return value[1:-1].strip()
    return value


def _check_command(lines):
    """Return the command named by the first ``check:`` line, or ``None``.

    Only a line that *begins* with ``check:`` (after an optional bullet, quote
    mark or leading space) is a command; a sentence that mentions ``check:``
    mid-line is prose and is left alone. A line that names no command ("none",
    "none yet", "n/a", an empty value) means the scenario has nothing runnable,
    so it is reported UNSCORED rather than guessed at.
    """
    for line in lines:
        match = _CHECK_LINE_RE.match(line)
        if not match:
            continue
        value = _strip_wrapping_backticks(match.group(1).strip())
        if _NO_CHECK_RE.match(value):
            return None
        return value or None
    return None


def parse_scenario(path):
    """Read one scenario file at *path* into a :class:`Scenario`.

    The name comes from the ``# Scenario NN: title`` heading (falling back to
    the file stem) and the check from the ``check:`` line of the ``## Check``
    section, so scoring needs no hand-kept index next to the files.
    """
    path = Path(path)
    text = path.read_text(encoding="utf-8")
    number, title = _scenario_title(text)
    check = _check_command(_check_section(text))
    name = title if title else path.stem
    return Scenario(name=name, number=number, title=title, slug=path.stem,
                    path=path, check=check)


def _sort_key(scenario):
    """Sort scenarios by number, then name; unnumbered ones go last."""
    if scenario.number is None:
        return (1, 0, scenario.name)
    return (0, scenario.number, scenario.name)


def discover_scenarios(directory):
    """Return every ``*.md`` scenario under *directory*, numbered ones first.

    A missing or empty directory is not an error here: the caller decides what
    no scenarios means (``main`` treats it as a usage error).
    """
    directory = Path(directory)
    if not directory.is_dir():
        return []
    scenarios = [parse_scenario(path)
                 for path in sorted(directory.glob("*.md"))]
    scenarios.sort(key=_sort_key)
    return scenarios


def default_scenarios_dir(root=None):
    """Return the directory holding the scenarios for the tree at *root*.

    ``<root>/evals/scenarios`` is tried first, then
    ``<root>/skills/superleader/evals/scenarios``, which is where the kit ships
    them today; the first directory that exists wins, so moving the scenarios
    needs no code change here. *root* defaults to the tree holding this script.
    """
    root = Path(root) if root is not None else ROOT
    for candidate in (root / "evals" / "scenarios",
                      root / "skills" / "superleader" / "evals" / "scenarios"):
        if candidate.is_dir():
            return candidate
    return root / "evals" / "scenarios"


def _first_line(text):
    """Return the first non-blank line of *text*, or ``None``."""
    for line in (text or "").splitlines():
        if line.strip():
            return line.strip()
    return None


def _clip(text, limit=120):
    """Shorten *text* to *limit* characters with an ellipsis when cut."""
    if text is None:
        return ""
    text = str(text)
    if len(text) <= limit:
        return text
    return text[:limit].rstrip() + "..."


def run_check(command, cwd, timeout=DEFAULT_TIMEOUT):
    """Run one *command* in *cwd*; return (exit_code, seconds, evidence, timed_out).

    The run goes through :func:`superleader.landing_runner.run_tests`, which
    owns the timeout, the process-group kill and the output capture -- this
    module adds no second copy of that. A killed run reports exit code -1 and a
    command that cannot start reports 127, and neither is ever a pass: a check
    that produced no verdict has not passed. ``evidence`` is the first line of
    the check's output, which is what a judge or a reader quotes.
    """
    result = landing_runner.run_tests(cwd, timeout=timeout, command=command)
    seconds = float(result.duration)
    if result.timed_out:
        return -1, seconds, "timed out after %g seconds" % (timeout,), True
    exit_code = result.returncode
    if exit_code != 0:
        return exit_code, seconds, _first_line(result.output), False
    return exit_code, seconds, None, False


def score_scenario(scenario, cwd=None, timeout=DEFAULT_TIMEOUT):
    """Score one *scenario*: PASS, FAIL or UNSCORED.

    A scenario with no check is UNSCORED with zero seconds and no exit code, so
    it can never be mistaken for a pass. Otherwise the check decides: exit
    code 0 is PASS and anything else (including a timeout) is FAIL carrying the
    first line of the check's output as evidence.
    """
    if not getattr(scenario, "check", None):
        return ScenarioResult(scenario=scenario, status=UNSCORED, seconds=0.0,
                              exit_code=None, evidence=None)
    cwd = Path(cwd) if cwd is not None else ROOT
    exit_code, seconds, evidence, timed_out = run_check(
        scenario.check, cwd, timeout)
    status = PASS if (exit_code == 0 and not timed_out) else FAIL
    return ScenarioResult(scenario=scenario, status=status, seconds=seconds,
                          exit_code=exit_code, evidence=evidence)


def score_all(scenarios, cwd=None, timeout=DEFAULT_TIMEOUT):
    """Score every scenario in *scenarios*, in the order given."""
    cwd = Path(cwd) if cwd is not None else ROOT
    return [score_scenario(scenario, cwd=cwd, timeout=timeout)
            for scenario in scenarios]


def format_list(scenarios):
    """Return the ``--list`` text: one ``NN name`` line per scenario."""
    return "".join("%s\n" % scenario.label for scenario in scenarios)


def _detail(result):
    """Return the ``(...)`` half of a report line for one *result*."""
    parts = ["%.2fs" % result.seconds]
    if result.status == UNSCORED:
        parts.append("no check")
    elif result.exit_code == -1:
        parts.append("timed out")
    elif result.exit_code:
        parts.append("exit %s" % (result.exit_code,))
    return ", ".join(parts)


def format_report(results):
    """Return the human report: one status line per scenario.

    A FAIL names its exit code and quotes the first line of the check's output,
    so the evidence for the verdict is on the same line as the verdict.
    """
    lines = []
    for result in results:
        line = "%s %s (%s)" % (result.status, result.label, _detail(result))
        if result.status != UNSCORED and result.evidence:
            if not result.evidence.startswith("timed out"):
                line += ": " + _clip(result.evidence)
        lines.append(line)
    return "\n".join(lines)


def format_summary(results):
    """Return the one-line tally of PASS, FAIL and UNSCORED results."""
    counts = {PASS: 0, FAIL: 0, UNSCORED: 0}
    for result in results:
        counts[result.status] = counts.get(result.status, 0) + 1
    return "%d PASS, %d FAIL, %d UNSCORED" % (
        counts[PASS], counts[FAIL], counts[UNSCORED])


def json_lines(results):
    """Return one JSON object per scenario, one per line (JSON Lines)."""
    return "".join(json.dumps(result.to_dict(), sort_keys=True) + "\n"
                   for result in results)


def main(argv=None):
    """CLI entry point; see the module docstring for flags and exit codes."""
    parser = argparse.ArgumentParser(
        prog="run_evals",
        description="Score the skill's eval scenarios by running their checks.")
    parser.add_argument("--list", action="store_true",
                        help="print the scenario names and exit")
    parser.add_argument("--json", action="store_true",
                        help="print one JSON object per scenario instead of "
                             "the report")
    parser.add_argument("--dir", "--scenarios", dest="directory",
                        default=None, metavar="PATH",
                        help="scenario directory (default: the kit's own)")
    parser.add_argument("--cwd", default=None, metavar="PATH",
                        help="directory the checks run in "
                             "(default: the tree root)")
    parser.add_argument("--timeout", type=float, default=DEFAULT_TIMEOUT,
                        metavar="SECONDS",
                        help="seconds before a check is killed (default: 300)")
    args = parser.parse_args(argv)

    directory = (Path(args.directory) if args.directory
                 else default_scenarios_dir(ROOT))
    scenarios = discover_scenarios(directory)
    if not scenarios:
        sys.stderr.write("error: no scenarios found in %s\n" % directory)
        return 2

    if args.list:
        sys.stdout.write(format_list(scenarios))
        return 0

    cwd = Path(args.cwd) if args.cwd else ROOT
    results = score_all(scenarios, cwd=cwd, timeout=args.timeout)
    if args.json:
        sys.stdout.write(json_lines(results))
    else:
        sys.stdout.write(format_report(results) + "\n")
        sys.stdout.write(format_summary(results) + "\n")
    return 1 if any(result.status == FAIL for result in results) else 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())


__all__ = [
    "PASS", "FAIL", "UNSCORED", "DEFAULT_TIMEOUT",
    "Scenario", "ScenarioResult",
    "parse_scenario", "discover_scenarios", "default_scenarios_dir",
    "run_check", "score_scenario", "score_all",
    "format_list", "format_report", "format_summary", "json_lines",
    "main",
]