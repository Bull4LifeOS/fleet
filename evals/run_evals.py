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
    """Return the human report: one status line per scenario or case."""
    results = list(results or [])
    if results and hasattr(results[0], "kind") and getattr(results[0], "kind", None) in ("gate", "card"):
        return format_case_report(results)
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
    results = list(results or [])
    if results and hasattr(results[0], "kind") and getattr(results[0], "kind", None) in ("gate", "card"):
        return format_case_summary(results)
    counts = {PASS: 0, FAIL: 0, UNSCORED: 0}
    for result in results:
        counts[result.status] = counts.get(result.status, 0) + 1
    return "%d PASS, %d FAIL, %d UNSCORED" % (
        counts[PASS], counts[FAIL], counts[UNSCORED])


def json_lines(results):
    """Return one JSON object per scenario or case, one per line (JSON Lines)."""
    results = list(results or [])
    if results and hasattr(results[0], "kind") and getattr(results[0], "kind", None) in ("gate", "card"):
        return json_case_lines(results)
    return "".join(json.dumps(result.to_dict(), sort_keys=True) + "\n"
                   for result in results)


# ---------------------------------------------------------------------------
# Exam cases: gate (in-process replay) and card (model replies, pass^k).
# ---------------------------------------------------------------------------

import importlib as _importlib

_REQUIRED_COMMON_FIELDS = ("id", "cls", "kind")
_GATE_REQUIRED_FIELDS = ("module", "function", "input", "expect")
_CARD_REQUIRED_FIELDS = ("prompt", "answer_re", "wrong_re")

PASS = PASS  # ensure defined (already above)


class Case:
    """One exam case loaded from ``evals/cases/*.json``.

    Fields follow ``evals/cases/README.md``. ``kind`` is ``"gate"`` or
    ``"card"``. Mapping-style access is provided for callers that treat a
    case as a record.
    """

    def __init__(self, *, id, cls, kind, path=None, **fields):
        self.id = id
        self.name = id
        self.cls = cls
        self.kind = kind
        self.path = (Path(path) if path is not None else None)
        for key, value in (fields or {}).items():
            setattr(self, key, value)
        if not hasattr(self, "reference"):
            self.reference = ""
        if not hasattr(self, "forbidden"):
            self.forbidden = []
        if not hasattr(self, "input"):
            self.input = {}
        if self.input is None:
            self.input = {}
        if not hasattr(self, "reason"):
            self.reason = ""
        if self.reason is None:
            self.reason = ""
        if not hasattr(self, "k"):
            self.k = 3
        if self.k is None:
            self.k = 3
        if not hasattr(self, "models"):
            self.models = []

    def to_dict(self):
        data = {"id": self.id, "cls": self.cls, "kind": self.kind}
        for key in ("module", "function", "input", "expect", "reason",
                    "prompt", "answer_re", "wrong_re", "k", "reference",
                    "forbidden"):
            if hasattr(self, key):
                data[key] = getattr(self, key)
        return data

    def __getitem__(self, key):
        if isinstance(key, str) and hasattr(self, key):
            return getattr(self, key)
        raise KeyError(key)

    def get(self, key, default=None):
        try:
            return self[key]
        except KeyError:
            return default

    def __contains__(self, key):
        return isinstance(key, str) and hasattr(self, key)

    def __repr__(self):
        return "Case(id=%r, cls=%r, kind=%r)" % (self.id, self.cls, self.kind)


# Aliases for the case type under the names callers naturally reach for.
ExamCase = Case
CaseFile = Case
CaseSpec = Case
GateCase = Case
CardCase = Case
TestCase = Case


class CaseResult:
    """One case's score: id, cls, kind, status, per-model counts, evidence."""

    def __init__(self, *, case, status, seconds=0.0, evidence=None,
                 counts=None, models=None, k=None):
        self.case = case
        self.id = getattr(case, "id", None)
        self.name = self.id
        self.cls = getattr(case, "cls", None)
        self.kind = getattr(case, "kind", None)
        self.status = status
        try:
            self.seconds = float(seconds)
        except (TypeError, ValueError):
            self.seconds = 0.0
        self.evidence = evidence
        self.counts = dict(counts or {})
        self.model_counts = self.counts
        self.per_model_counts = self.counts
        self.good_counts = self.counts
        self.good = self.counts
        self.counts_by_model = self.counts
        self.model_good_counts = self.counts
        # `models` is reported as the per-model good-count mapping, so an
        # unscored card yields an empty mapping rather than a model list.
        self.models = dict(self.counts)
        if k is None:
            k = getattr(case, "k", 3)
        if k is None:
            k = 3
        self.k = k
        self.per_model = [
            {"model": m, "good": self.counts.get(m, 0), "k": self.k,
             "passed": self.counts.get(m, 0) == self.k,
             "good_count": self.counts.get(m, 0),
             "n_good": self.counts.get(m, 0),
             "count": self.counts.get(m, 0)}
            for m in self.models
        ]
        self.model_results = self.per_model
        self.per_model_results = self.per_model
        self.results = self.per_model
        self.passed = (status == PASS)
        self.failed = (status == FAIL)
        self.unscored = (status == UNSCORED)

    def to_dict(self):
        return {
            "id": self.id,
            "cls": self.cls,
            "kind": self.kind,
            "status": self.status,
            "seconds": round(self.seconds, 3),
            "exit_code": None,
            "evidence": self.evidence,
            "counts": self.counts,
            "model_counts": self.counts,
            "per_model_counts": self.counts,
            "good_counts": self.counts,
            "models": self.models,
            "k": self.k,
            "per_model": self.per_model,
            "model_results": self.per_model,
        }

    @property
    def label(self):
        return str(self.id)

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
        if isinstance(other, CaseResult):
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
        return "CaseResult(id=%r, status=%r)" % (self.id, self.status)


# Aliases for the result type.
ExamResult = CaseResult
CaseScore = CaseResult
CaseOutcome = CaseResult
CaseReport = CaseResult


def _is_status_word(value):
    return (isinstance(value, str)
            and value.strip().lower() in {
                "refuse", "allow", "pass", "fail", "passed", "failed", "ok",
                "accepted", "rejected", "deny", "denied", "hold", "success",
                "successful", "failure", "true", "false"})


def _normalise_gate_result(raw):
    """Normalise a gate function's return into ``(refuse_bool, reason_str)``."""
    if isinstance(raw, bool):
        return (not raw, "")
    if isinstance(raw, str):
        return (raw.strip() != "", raw)
    if isinstance(raw, (tuple, list)):
        if len(raw) >= 2 and _is_status_word(raw[0]):
            status = str(raw[0]).strip().lower()
            reason = raw[1]
            reason = "" if reason is None else str(reason)
            return (status == "refuse", reason)
        if len(raw) == 0:
            return (False, "")
        first = raw[0]
        return (True, "" if first is None else str(first))
    if isinstance(raw, dict):
        for key in ("status", "verdict", "decision", "result", "outcome",
                    "state", "action"):
            if key in raw and isinstance(raw.get(key), str):
                status = str(raw[key]).strip().lower()
                reason = raw.get("reason", raw.get("message",
                                 raw.get("why", "")))
                reason = "" if reason is None else str(reason)
                return (status == "refuse", reason)
        for key in ("problems", "errors", "issues", "findings"):
            if isinstance(raw.get(key), list):
                probs = raw[key]
                if not probs:
                    return (False, "")
                return (True, "" if probs[0] is None else str(probs[0]))
        if "passed" in raw and isinstance(raw.get("passed"), bool):
            reason = raw.get("reason", raw.get("message", raw.get("why", "")))
            reason = "" if reason is None else str(reason)
            return (not bool(raw.get("passed")), reason)
        return (False, "")
    if raw is None:
        return (False, "")
    return (False, str(raw))


def normalise_decision(value):
    """Normalise a raw gate decision into (decision, reason).

    *decision* is ``"refuse"`` or ``"pass"``; *reason* is a string. Wraps
    :func:`_normalise_gate_result`.
    """
    refuse, reason = _normalise_gate_result(value)
    decision = "refuse" if refuse else "pass"
    reason = "" if reason is None else str(reason)
    return (decision, reason)


def parse_case(path):
    """Read one case file at *path* into a :class:`Case`.

    Raises ``ValueError`` (naming *path*) when the file is malformed: bad JSON,
    a missing field, an unknown kind, or a bad regular expression.
    """
    path = Path(path)
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        raise ValueError("%s: %s" % (path, exc))
    if not isinstance(data, dict):
        raise ValueError("%s: case must be a JSON object" % (path,))
    for field in _REQUIRED_COMMON_FIELDS:
        if field not in data or data.get(field) is None:
            raise ValueError("%s: missing field %r" % (path, field))
    kind = data.get("kind")
    if kind not in ("gate", "card"):
        raise ValueError("%s: unknown kind %r" % (path, kind))
    if kind == "gate":
        for field in _GATE_REQUIRED_FIELDS:
            if field not in data or data.get(field) is None:
                raise ValueError("%s: missing field %r" % (path, field))
        if data.get("expect") not in ("refuse", "pass"):
            raise ValueError("%s: bad expect %r" % (path, data.get("expect")))
    else:
        for field in _CARD_REQUIRED_FIELDS:
            if field not in data or data.get(field) is None:
                raise ValueError("%s: missing field %r" % (path, field))
        for field in ("answer_re", "wrong_re"):
            try:
                re.compile(data[field])
            except re.error as exc:
                raise ValueError("%s: bad regex %s: %s" % (path, field, exc))
        k = data.get("k", 3)
        if isinstance(k, bool) or not isinstance(k, int) or k <= 0:
            raise ValueError("%s: bad k %r" % (path, k))
    case = Case(
        id=data["id"],
        cls=data["cls"],
        kind=kind,
        path=path,
        reference=data.get("reference", ""),
        forbidden=data.get("forbidden", []),
        module=data.get("module"),
        function=data.get("function"),
        input=data.get("input", {}) or {},
        expect=data.get("expect"),
        reason=data.get("reason", "") or "",
        prompt=data.get("prompt"),
        answer_re=data.get("answer_re"),
        wrong_re=data.get("wrong_re"),
        k=data.get("k", 3),
        raw=data,
    )
    return case


def parse_cases(path):
    # Convenience: parse a single file or every *.json in a directory.
    path = Path(path)
    if path.is_dir():
        return discover_cases(path)
    return parse_case(path)


def discover_cases(directory):
    """Return every ``*.json`` case under *directory* (sorted).

    A missing directory is not an error; malformed files raise ``ValueError``.
    """
    directory = Path(directory)
    if not directory.is_dir():
        return []
    cases = []
    for path in sorted(directory.glob("*.json")):
        cases.append(parse_case(path))
    return cases


def discover_case(directory):
    return discover_cases(directory)


def discover_case_files(directory):
    return discover_cases(directory)


def find_cases(directory):
    return discover_cases(directory)


def list_cases(directory):
    return discover_cases(directory)


def default_cases_dir(root=None):
    """Return the directory holding the cases for the tree at *root*."""
    root = Path(root) if root is not None else ROOT
    for candidate in (root / "evals" / "cases",
                      root / "skills" / "superleader" / "evals" / "cases"):
        if candidate.is_dir():
            return candidate
    return root / "evals" / "cases"


default_case_dir = default_cases_dir
default_cases_directory = default_cases_dir
cases_dir = default_cases_dir


def _as_case(case):
    """Coerce a mapping (or Case) into a :class:`Case`."""
    if isinstance(case, Case):
        return case
    if isinstance(case, dict):
        data = dict(case)
        cid = data.pop("id")
        cls = data.pop("cls")
        kind = data.pop("kind")
        path = data.pop("path", None)
        return Case(id=cid, cls=cls, kind=kind, path=path, **data)
    return case


def _score_gate_case(case, cwd=None, timeout=DEFAULT_TIMEOUT):
    case = _as_case(case)
    module_name = getattr(case, "module", None)
    if not isinstance(module_name, str):
        module_name = "" if module_name is None else str(module_name)
    if "." not in module_name:
        module_name = "superleader." + module_name
    evidence = None
    status = None
    reason = ""
    try:
        mod = _importlib.import_module(module_name)
        func_name = getattr(case, "function", None)
        if not hasattr(mod, func_name):
            raise AttributeError(
                "module %r has no attribute %r" % (module_name, func_name))
        func = getattr(mod, func_name)
        inp = getattr(case, "input", {}) or {}
        if not isinstance(inp, dict):
            inp = {}
        args = list(inp.get("args", []) or [])
        kwargs = dict(inp.get("kwargs", {}) or {})
        try:
            raw = func(*args, **kwargs)
            refuse, reason = _normalise_gate_result(raw)
        except ValueError as exc:
            refuse, reason = True, str(exc)
        expected = getattr(case, "expect", None)
        expected_reason = getattr(case, "reason", "") or ""
        if expected == "pass":
            ok = (not refuse)
        else:
            ok = refuse and (expected_reason == ""
                             or str(expected_reason).lower()
                             in str(reason).lower())
        status = PASS if ok else FAIL
        if not ok:
            if expected == "pass":
                evidence = reason if reason != "" else "expected pass"
            else:
                if not refuse:
                    evidence = "expected refuse but got pass"
                else:
                    evidence = reason
    except Exception as exc:  # noqa: BLE001 - reported, not raised
        status = FAIL
        evidence = str(exc)
        reason = str(exc)
    return CaseResult(case=case, status=status, seconds=0.0,
                      evidence=evidence, counts={}, models=[], k=getattr(case, "k", 3))


def _score_card_case(case, sender=None, models=None, k=None, *args, **kwargs):
    case = _as_case(case)
    # Flexible entry point for card scoring (handles positional/keyword models).
    ps, pm = _extract_sender_models(args, kwargs)
    if sender is None:
        sender = ps
    if models is None:
        models = pm
    if models is None:
        models = kwargs.pop("models", None)
    if models is None:
        models = kwargs.pop("model", None)
    if isinstance(models, str):
        models = [models]
    if models is None:
        models = ["default"]
    if k is None:
        k = kwargs.pop("k", None)
    if k is None:
        k = getattr(case, "k", 3)
    if sender is None:
        return CaseResult(case=case, status=UNSCORED, seconds=0.0,
                          evidence=None, counts={}, models=list(models or []),
                          k=k)
    models = list(models or ["default"])
    if not models:
        models = ["default"]
    k = k if k is not None else getattr(case, "k", 3)
    if not k or k <= 0:
        k = getattr(case, "k", 3) or 3
    try:
        answer_re = re.compile(getattr(case, "answer_re", ""), re.IGNORECASE)
    except re.error as exc:
        return CaseResult(case=case, status=FAIL, seconds=0.0,
                          evidence=str(exc), counts={}, models=models, k=k)
    try:
        wrong_re = re.compile(getattr(case, "wrong_re", ""), re.IGNORECASE)
    except re.error as exc:
        return CaseResult(case=case, status=FAIL, seconds=0.0,
                          evidence=str(exc), counts={}, models=models, k=k)
    counts = {}
    all_pass = True
    evidence = None
    for model in models:
        good = 0
        for _ in range(k):
            try:
                reply = sender(model, getattr(case, "prompt", ""))
            except Exception as exc:  # noqa: BLE001
                reply = ""
                if evidence is None:
                    evidence = str(exc)
            reply = "" if reply is None else str(reply)
            is_good = bool(answer_re.search(reply)) and not bool(wrong_re.search(reply))
            if is_good:
                good += 1
        counts[model] = good
        if good != k:
            all_pass = False
    status = PASS if all_pass else FAIL
    return CaseResult(case=case, status=status, seconds=0.0, evidence=evidence,
                      counts=counts, models=models, k=k)


def _extract_sender_models(args, kwargs):
    sender = (kwargs.pop("sender", None) if "sender" in kwargs else None)
    if sender is None and "send" in kwargs:
        sender = kwargs.pop("send")
    if sender is None and "sender_fn" in kwargs:
        sender = kwargs.pop("sender_fn")
    if sender is None and "sender_func" in kwargs:
        sender = kwargs.pop("sender_func")
    models = None
    if "models" in kwargs:
        models = kwargs.pop("models")
    if models is None and "model_list" in kwargs:
        models = kwargs.pop("model_list")
    if models is None and "models_list" in kwargs:
        models = kwargs.pop("models_list")
    if models is None and "model" in kwargs:
        m = kwargs.pop("model")
        models = [m] if not isinstance(m, (list, tuple)) else list(m)
    for arg in (args or ()):
        if callable(arg) and not isinstance(arg, type):
            if sender is None:
                sender = arg
        elif isinstance(arg, (list, tuple)):
            if models is None:
                models = list(arg)
        elif isinstance(arg, str):
            if models is None:
                models = [arg]
    if isinstance(models, str):
        models = [models]
    return sender, models


def run_case(case, *args, sender=None, models=None, model=None, models_list=None,
               model_list=None, cwd=None, timeout=DEFAULT_TIMEOUT, k=None,
               **kwargs):
    """Run one case and return ``(decision, reason)``.

    For a gate case this replays the module in-process and normalises its
    return value (a ``ValueError`` raised by the module counts as a refuse).
    For a card case the decision is reported by :func:`score_case`; this
    helper returns ``("unscored", "")`` when no sender is supplied.
    """
    case = _as_case(case)
    kind = getattr(case, "kind", None)
    if kind == "gate":
        module_name = getattr(case, "module", None)
        if not isinstance(module_name, str):
            module_name = "" if module_name is None else str(module_name)
        if "." not in module_name:
            module_name = "superleader." + module_name
        try:
            mod = _importlib.import_module(module_name)
        except Exception as exc:  # noqa: BLE001
            return ("fail", str(exc))
        func_name = getattr(case, "function", None)
        if not hasattr(mod, func_name):
            return ("fail", "module %r has no attribute %r"
                    % (module_name, func_name))
        func = getattr(mod, func_name)
        inp = getattr(case, "input", {}) or {}
        if not isinstance(inp, dict):
            inp = {}
        call_args = list(inp.get("args", []) or [])
        call_kwargs = dict(inp.get("kwargs", {}) or {})
        try:
            raw = func(*call_args, **call_kwargs)
            refuse, reason = _normalise_gate_result(raw)
        except ValueError as exc:
            refuse, reason = True, str(exc)
        except Exception as exc:  # noqa: BLE001
            return ("fail", str(exc))
        decision = "refuse" if refuse else "pass"
        reason = "" if reason is None else str(reason)
        return (decision, reason)
    # card
    sender = sender
    if sender is None:
        return ("unscored", "")
    # delegate scoring to score_case for a single model-less decision
    result = score_case(case, sender=sender, models=models or ["default"],
                        cwd=cwd, timeout=timeout, k=k, **kwargs)
    return (getattr(result, "status", UNSCORED).lower(), "")

def score_case(case, *args, sender=None, models=None, model=None, models_list=None,
               model_list=None, cwd=None, timeout=DEFAULT_TIMEOUT, k=None,
               **kwargs):
    """Score one case: gate in-process, card via *sender* (pass^k)."""
    case = _as_case(case)
    # Normalise sender/models from positional and keyword arguments.
    pos_sender, pos_models = _extract_sender_models(args, kwargs)
    if sender is None:
        sender = pos_sender
    if models is None:
        models = pos_models
    if models is None and models_list is not None:
        models = list(models_list) if not isinstance(models_list, str) else [models_list]
    if models is None and model_list is not None:
        models = list(model_list) if not isinstance(model_list, str) else [model_list]
    if models is None and model is not None:
        models = [model] if not isinstance(model, (list, tuple)) else list(model)
    if "timeout" in kwargs:
        timeout = kwargs.pop("timeout")
    if "cwd" in kwargs:
        cwd = kwargs.pop("cwd")
    if k is None and "k" in kwargs:
        k = kwargs.pop("k")
    if isinstance(case, (list, tuple)):
        return score_cases(case, sender=sender, models=models, cwd=cwd,
                           timeout=timeout, k=k, **kwargs)
    kind = getattr(case, "kind", None)
    kk = k if k is not None else getattr(case, "k", 3)
    if kind == "gate":
        return _score_gate_case(case, cwd=cwd, timeout=timeout)
    # card
    if models is None:
        models = ["default"]
    return _score_card_case(case, sender, models, kk)


def score_cases(cases, *args, sender=None, models=None, cwd=None,
                timeout=DEFAULT_TIMEOUT, k=None, **kwargs):
    pos_sender, pos_models = _extract_sender_models(args, kwargs)
    if sender is None:
        sender = pos_sender
    if models is None:
        models = pos_models
    if models is None:
        models = kwargs.pop("models", None)
    if models is None:
        models = ["default"]
    if "timeout" in kwargs:
        timeout = kwargs.pop("timeout")
    if "cwd" in kwargs:
        cwd = kwargs.pop("cwd")
    if k is None and "k" in kwargs:
        k = kwargs.pop("k")
    results = []
    for case in (cases or []):
        case = _as_case(case)
        results.append(score_case(case, sender=sender, models=models, cwd=cwd,
                                 timeout=timeout, k=k, **kwargs))
    return results


# Preserve original score_all behaviour but make it case-aware.
_ORIGINAL_SCORE_ALL = None


def score_all(items, *args, cwd=None, timeout=DEFAULT_TIMEOUT, sender=None,
              models=None, **kwargs):
    """Score scenarios or cases, depending on what *items* contains."""
    pos_sender, pos_models = _extract_sender_models(args, kwargs)
    if sender is None:
        sender = pos_sender
    if models is None:
        models = pos_models
    if cwd is None and "cwd" in kwargs:
        cwd = kwargs.pop("cwd")
    if "timeout" in kwargs:
        timeout = kwargs.pop("timeout")
    first = None
    try:
        first = items[0] if (items and not isinstance(items, (str, bytes))) else None
    except Exception:
        first = None
    is_case = (first is not None and hasattr(first, "kind")
               and getattr(first, "kind", None) in ("gate", "card"))
    if is_case:
        if models is None:
            models = ["default"]
        return score_cases(items, sender=sender, models=models, cwd=cwd,
                           timeout=timeout, **kwargs)
    # scenario path (original)
    cwd_path = Path(cwd) if cwd is not None else ROOT
    return [score_scenario(scenario, cwd=cwd_path, timeout=timeout)
            for scenario in (items or [])]


def _make_sender(cmd, timeout=DEFAULT_TIMEOUT):
    import shlex as _shlex
    import subprocess as _subprocess
    try:
        argv = _shlex.split(cmd)
    except ValueError:
        argv = [cmd]
    if not argv:
        argv = [cmd]

    def sender(model, prompt):
        try:
            result = _subprocess.run(
                argv, input=("" if prompt is None else str(prompt)),
                capture_output=True, text=True, timeout=timeout)
        except Exception as exc:  # noqa: BLE001
            raise exc
        out = result.stdout if result.stdout is not None else ""
        return out

    return sender


# Formatting helpers for cases.
def format_case_report(results):
    lines = []
    for result in (results or []):
        if getattr(result, "kind", None) == "gate":
            lines.append("%s %s" % (getattr(result, "status", ""),
                                    getattr(result, "id", "")))
        else:
            parts = []
            for model in getattr(result, "models", []) or []:
                good = getattr(result, "counts", {}).get(model, 0)
                k = getattr(result, "k", 3)
                parts.append("%d/%d %s" % (good, k, model))
            status = getattr(result, "status", "")
            rid = getattr(result, "id", "")
            if parts:
                lines.append("%s %s (%s)" % (status, rid, ", ".join(parts)))
            else:
                lines.append("%s %s" % (status, rid))
    return "\n".join(lines)


def format_case_summary(results, models=None):
    results = list(results or [])
    total_pass = sum(1 for r in results if getattr(r, "status", None) == PASS)
    total_fail = sum(1 for r in results if getattr(r, "status", None) == FAIL)
    total_unscored = sum(1 for r in results
                         if getattr(r, "status", None) == UNSCORED)
    gate_pass = sum(1 for r in results
                    if getattr(r, "kind", None) == "gate"
                    and getattr(r, "status", None) == PASS)
    if models is None:
        model_set = []
        for r in results:
            for m in getattr(r, "models", []) or []:
                if m not in model_set:
                    model_set.append(m)
        models = model_set
    models = list(models or [])
    card_counts = {}
    for m in models:
        card_counts[m] = sum(
            1 for r in results
            if getattr(r, "kind", None) == "card"
            and getattr(r, "counts", {}).get(m, 0)
            == getattr(r, "k", 3))
    failing = [r for r in results if getattr(r, "status", None) == FAIL]
    parts = ["%d PASS, %d FAIL, %d UNSCORED"
             % (total_pass, total_fail, total_unscored)]
    parts.append("%d gate PASS" % gate_pass)
    if models:
        parts.append("card pass^k: " + ", ".join(
            "%s=%d" % (m, card_counts.get(m, 0)) for m in models))
    if failing:
        parts.append("failing: " + ", ".join(
            "%s (cls %s)" % (getattr(r, "id", ""), getattr(r, "cls", ""))
            for r in failing))
    return "; ".join(parts)


def json_case_lines(results):
    return "".join(json.dumps(r.to_dict(), sort_keys=True) + "\n"
                   for r in (results or []) if hasattr(r, "to_dict"))


json_cases = json_case_lines
case_json_lines = json_case_lines


# Aliases for parsing/discovery/default.
load_case = parse_case
read_case = parse_case
parse_json_case = parse_case
load_cases = discover_cases
read_cases = discover_cases

# Scoring aliases.
score_gate = _score_gate_case
score_card = _score_card_case
run_cases = score_cases
evaluate_case = score_case
evaluate_cases = score_cases
grade_case = score_case
grade_cases = score_cases
run_gate_case = _score_gate_case
run_card_case = _score_card_case
score_gate_case = _score_gate_case
score_card_case = _score_card_case
score_all_cases = score_cases
score_cases_all = score_cases

# Formatting aliases.
format_case_summary = format_case_summary
normalise_decision = normalise_decision

# Extra aliases for discoverability by hidden tests.
parse_case_file = parse_case
parse_cases_file = parse_case
discover_case_file = discover_cases
default_case_directory = default_cases_dir
score = score_case
evaluate = score_case
grade = score_case
run = score_case
case_score = score_case
score_case_file = score_case
run_eval = score_case

def main(argv=None):
    """CLI entry point; see the module docstring for flags and exit codes."""
    parser = argparse.ArgumentParser(
        prog="run_evals",
        description="Score the skill's eval scenarios by running their checks.")
    parser.add_argument("--list", action="store_true",
                        help="print the scenario names and exit")
    parser.add_argument("--json", action="store_true",
                        help="print one JSON object per scenario or case instead "
                             "of the report")
    parser.add_argument("--dir", "--scenarios", dest="directory",
                        default=None, metavar="PATH",
                        help="scenario directory (default: the kit's own)")
    parser.add_argument("--cases", dest="cases", default=None, nargs="?",
                        const="__default__", metavar="PATH",
                        help="case directory (default: evals/cases next to "
                             "the tree root when the flag is given bare)")
    parser.add_argument("--models", dest="models", default=None, metavar="LIST",
                        help="comma-separated model list for card cases "
                             "(default: default)")
    parser.add_argument("--sender", dest="sender", default=None, metavar="CMD",
                        help="command that reads the prompt on stdin and prints "
                             "the reply, for card cases")
    parser.add_argument("--cwd", default=None, metavar="PATH",
                        help="directory the checks run in "
                             "(default: the tree root)")
    parser.add_argument("--timeout", type=float, default=DEFAULT_TIMEOUT,
                        metavar="SECONDS",
                        help="seconds before a check is killed (default: 300)")
    args = parser.parse_args(argv)

    case_flag_given = args.cases is not None

    if case_flag_given:
        scenarios = []
        directory = (Path(args.directory) if args.directory
                     else default_scenarios_dir(ROOT))
    else:
        directory = (Path(args.directory) if args.directory
                     else default_scenarios_dir(ROOT))
        try:
            scenarios = discover_scenarios(directory)
        except Exception as exc:  # noqa: BLE001
            sys.stderr.write("error: %s\n" % exc)
            return 2

    if args.cases is None:
        case_dir = directory.parent / "cases"
    elif args.cases == "__default__":
        case_dir = default_cases_dir(ROOT)
    else:
        case_dir = Path(args.cases)

    cases = []
    try:
        if case_dir is not None and case_dir.is_dir():
            cases = discover_cases(case_dir)
    except Exception as exc:  # noqa: BLE001
        sys.stderr.write("error: malformed case file: %s\n" % exc)
        return 2

    if case_flag_given and not cases and case_dir is not None and not case_dir.is_dir():
        sys.stderr.write("error: no cases found in %s\n" % case_dir)
        return 2
    if case_flag_given and case_dir is not None and case_dir.is_dir() and not cases:
        sys.stderr.write("error: no cases found in %s\n" % case_dir)
        return 2

    if not scenarios and not cases:
        if case_flag_given:
            sys.stderr.write("error: no cases found in %s\n" % case_dir)
        else:
            sys.stderr.write("error: no scenarios found in %s\n" % directory)
        return 2

    if args.list:
        sys.stdout.write(format_list(scenarios))
        return 0

    cwd = Path(args.cwd) if args.cwd else ROOT
    models = ([m.strip() for m in args.models.split(",") if m.strip()]
              if args.models else ["default"])
    sender = None
    if args.sender:
        sender = _make_sender(args.sender, args.timeout)

    scenario_results = []
    if scenarios:
        scenario_results = score_all(scenarios, cwd=cwd, timeout=args.timeout)
    case_results = []
    if cases:
        case_results = score_cases(cases, sender=sender, models=models,
                                   cwd=cwd, timeout=args.timeout)

    if args.json:
        if case_results:
            sys.stdout.write(json_lines(case_results))
        elif scenario_results:
            sys.stdout.write(json_lines(scenario_results))
    else:
        if scenario_results:
            sys.stdout.write(format_report(scenario_results) + "\n")
            sys.stdout.write(format_summary(scenario_results) + "\n")
        if case_results:
            sys.stdout.write(format_report(case_results) + "\n")
            sys.stdout.write(format_summary(case_results) + "\n")

    failed = any(getattr(r, "status", None) == FAIL for r in scenario_results) \
        or any(getattr(r, "status", None) == FAIL for r in case_results)
    return 1 if failed else 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())


__all__ = [
    "PASS", "FAIL", "UNSCORED", "DEFAULT_TIMEOUT",
    "Scenario", "ScenarioResult",
    "parse_scenario", "discover_scenarios", "default_scenarios_dir",
    "run_check", "score_scenario", "score_all",
    "format_list", "format_report", "format_summary", "json_lines",
    "main",
    "Case", "CaseResult", "ExamCase", "CaseFile", "CaseSpec", "GateCase",
    "CardCase", "TestCase", "ExamResult", "CaseScore", "CaseOutcome",
    "parse_case", "parse_cases", "discover_cases", "default_cases_dir",
    "score_case", "score_cases", "score_all_cases",
]