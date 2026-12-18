"""Map every written rule to an executable check and guard its removal with an ablation.

This implements the ``Take first`` in ``docs/research/sl-q6.md``: a rule-to-check
ledger in which every written rule names an executable check, a passing fixture
and a known-bad fixture, and every proposed removal is a matched with-rule /
without-rule rerun on frozen held-out cases recording the task outcome, the harm
prevented, the false refusals and the cost. The with-rule arm always executes
the check; the without-rule arm replays the outcome each frozen case recorded for
the unruled system (its ``base``). It copies the guarded ablation of that file's
sources: SCOPE compiling a natural-language policy into a predicate program
(arXiv:2610.31062), formal verification of agent governance (arXiv:2612.19882),
and external feedback repairing rule violations (arXiv:2611.29162). A rule that
prevents harm is retained even with no headline gain, so pruning becomes an
evidence decision rather than a prose deletion.

A rule record is a plain, JSON-shaped dict: ``id``; ``check``, a callable invoked
with a frozen case's ``input`` args or a ``{"module", "function"}`` gate spec
resolved inside the ``superleader`` package the way ``evals/run_evals.py`` replays
a gate case; ``known_good`` and ``known_bad`` fixtures, gate cases from
``evals/cases/*.json``; an optional numeric ``cost``; and an optional ``cases``
list of frozen held-out cases, each carrying ``expect`` ("refuse" or "pass") and
an optional ``base`` recording the without-rule outcome, ``"pass"`` by default.

:func:`register` refuses a rule with no executable check, no passing fixture, no
known-bad fixture, or one whose own fixtures prove it vacuous or over-broad.
:func:`trial` deep-copies its cases (frozen: later caller edits never rewrite the
evidence) and never edits the rule it measures; a check that raises is recorded
as an error case instead of crashing the trial, while a ``ValueError`` refuses
exactly as the exam runner scores it.

The measure is :func:`counters`: ``registered`` rules, the refusals by reason
(``no_check``, ``no_known_good``, ``no_known_bad``, ``check_error``,
``vacuous_known_bad``, ``over_broad``), ``fixture_checks``, ``trials``,
``cases_run``, ``harm_prevented``, ``false_refusals``, ``retained`` and
``pruned``; :func:`reset_counters` starts a new measurement window. Pure Python
standard library, no network.
"""

from collections import Counter
import copy
import importlib
import json
from pathlib import Path


_COUNTER_NAMES = (
    "registered", "no_check", "no_known_good", "no_known_bad", "check_error",
    "vacuous_known_bad", "over_broad", "fixture_checks", "trials", "cases_run",
    "harm_prevented", "false_refusals", "retained", "pruned",
)
_COUNTERS = Counter()
_REFUSING_STATUS = "refuse"


def counters():
    """Return an independent, zero-filled snapshot so callers can measure the ledger."""
    return {name: _COUNTERS[name] for name in _COUNTER_NAMES}


def reset_counters():
    """Clear the measurement window without changing any existing rule."""
    _COUNTERS.clear()


def _refuse(reason):
    """Count one refused rule and return its stable machine-readable verdict."""
    _COUNTERS[reason] += 1
    return False, reason


def rule(rule_id, check, known_good, known_bad, cost=None, cases=None):
    """Build one rule record owning deep copies of everything it names.

    ``cost`` and ``cases`` are optional: a declared cost replaces the trial's
    execution count, and held-out cases extend the two fixtures for
    :func:`prune_ok`. Deep copies keep later caller edits out of the record.
    """
    record = {
        "id": str(rule_id),
        "check": check,
        "known_good": copy.deepcopy(known_good),
        "known_bad": copy.deepcopy(known_bad),
    }
    if cost is not None:
        record["cost"] = cost
    if cases is not None:
        record["cases"] = copy.deepcopy(list(cases))
    return record


def _executable(check):
    """Whether a check is callable or a resolvable gate spec, never bare prose."""
    if callable(check):
        return True
    if isinstance(check, dict):
        module = check.get("module")
        function = check.get("function")
        return bool(module) and bool(function)
    return False


def _fixture(fixture):
    """A fixture is a named gate case: without an id it names no concrete case."""
    return isinstance(fixture, dict) and bool(fixture.get("id"))


def register(rule_record):
    """Admit one rule: an executable check, a passing fixture and a known-bad one.

    A rule missing any of the three is refused with the reason naming it; the two
    fixtures then run through the trial's own case runner, so a check that does
    not refuse its known-bad case is ``vacuous_known_bad``, one that refuses its
    passing case is ``over_broad`` and one that raises is ``check_error``.
    """
    if not isinstance(rule_record, dict) or not rule_record.get("id"):
        return _refuse("no_check")
    if not _executable(rule_record.get("check")):
        return _refuse("no_check")
    if not _fixture(rule_record.get("known_good")):
        return _refuse("no_known_good")
    if not _fixture(rule_record.get("known_bad")):
        return _refuse("no_known_bad")
    problem = _fixture_problem(rule_record)
    if problem:
        return _refuse(problem)
    _COUNTERS["registered"] += 1
    return True, "registered"


def _fixture_problem(rule_record):
    """Run both fixtures through :func:`_run_case` and name the first failure.

    Admission evidence comes from the runner the trial uses, so a fixture verdict
    here and a trial verdict there can never disagree.
    """
    check = _resolved_check(rule_record.get("check"))
    entries = {
        name: _run_case(check, rule_record[name])
        for name in ("known_good", "known_bad")
    }
    _COUNTERS["fixture_checks"] += 2
    if entries["known_bad"].get("error") or entries["known_good"].get("error"):
        return "check_error"
    if not entries["known_bad"]["with_rule"]["refused"]:
        return "vacuous_known_bad"
    if entries["known_good"]["with_rule"]["refused"]:
        return "over_broad"
    return None


def _verdict(result):
    """Normalize a check's return into ``(refused, reason)`` as the exam runner does.

    A ``("refuse", reason)`` pair refuses; a non-empty string refuses with itself
    as the reason; a non-empty list of problems refuses with its first item; a
    bool refuses only when false; a mapping reads ``refused``, ``passed`` or
    ``status``; anything else does not refuse.
    """
    if isinstance(result, tuple) and len(result) == 2 and isinstance(result[0], str):
        return result[0] == _REFUSING_STATUS, str(result[1])
    if isinstance(result, bool):
        return not result, "" if result else _REFUSING_STATUS
    if isinstance(result, str):
        return bool(result), result
    if isinstance(result, (list, tuple)):
        if result:
            return True, str(result[0])
        return False, ""
    if isinstance(result, dict):
        if "refused" in result:
            return bool(result["refused"]), str(result.get("reason", ""))
        if "passed" in result:
            return not result["passed"], str(result.get("reason", ""))
        if "status" in result:
            return result["status"] == _REFUSING_STATUS, str(result.get("reason", ""))
    if result is None:
        return False, ""
    return not bool(result), ""


def _resolved_check(check):
    """Return a callable invoking the rule's check with a frozen case's inputs.

    A dict gate spec resolves lazily inside ``superleader``, so a wrong module or
    function name surfaces as a recorded error case, not an import crash.
    """
    if callable(check):
        return check
    if isinstance(check, dict):
        module_name = str(check.get("module"))
        function_name = str(check.get("function"))

        def gate(*args, **kwargs):
            """Import and call the named gate in-process, with no network."""
            module = importlib.import_module("superleader." + module_name)
            return getattr(module, function_name)(*args, **kwargs)

        return gate
    return lambda *args, **kwargs: None


def _load_case(item):
    """Return one frozen case: a deep copy of a dict or a JSON file read from disk."""
    if isinstance(item, dict):
        return copy.deepcopy(item)
    if isinstance(item, (str, Path)):
        return json.loads(Path(item).read_text(encoding="utf-8"))
    raise ValueError("a frozen case is a dict or a path to its JSON file, got %r" % (item,))


def _frozen_cases(cases):
    """Deep-copy every case of a trial so later caller edits cannot rewrite it."""
    if cases is None:
        return []
    if isinstance(cases, (dict, str, Path)):
        cases = [cases]
    return [_load_case(item) for item in cases]


def _run_case(check, case):
    """Execute one frozen case under the rule and classify what it proves.

    With no rule nothing refuses, so an ``expect`` of ``"refuse"`` with the
    default ``base`` is harm that occurs when the rule is removed.
    """
    entry = {
        "id": case.get("id"),
        "expect": case.get("expect"),
        "base": case.get("base", "pass"),
    }
    inputs = case.get("input") or {}
    args = inputs.get("args") or []
    kwargs = inputs.get("kwargs") or {}
    try:
        result = check(*args, **kwargs)
    except ValueError as exc:
        entry["with_rule"] = {"refused": True, "reason": "ValueError: %s" % exc}
        return entry
    except Exception as exc:  # a broken check is evidence, never a crash
        entry["with_rule"] = {"refused": None, "reason": ""}
        entry["error"] = "%s: %s" % (type(exc).__name__, exc)
        return entry
    refused, reason = _verdict(result)
    entry["with_rule"] = {"refused": refused, "reason": reason}
    if entry["expect"] == _REFUSING_STATUS:
        entry["harm_prevented"] = bool(refused)
        entry["harm_if_pruned"] = entry["base"] != _REFUSING_STATUS
    elif entry["expect"] == "pass":
        entry["false_refusal"] = bool(refused)
    return entry


def trial(rule_record, cases):
    """Run the matched with-rule and without-rule arms over frozen held-out cases.

    Returns one receipt: per-case evidence plus ``harm_prevented``,
    ``harm_if_pruned``, ``false_refusals``, ``errors``, ``cost`` (the rule's
    declared cost, else the number of checks executed), and ``outcome``
    (``prevents_harm`` when the check refuses a case whose harm otherwise
    occurs, else ``no_harm``); it never edits the rule it measures.
    """
    frozen = _frozen_cases(cases)
    check = _resolved_check(rule_record.get("check"))
    per_case = [_run_case(check, case) for case in frozen]
    harm = sum(1 for entry in per_case if entry.get("harm_prevented"))
    false = sum(1 for entry in per_case if entry.get("false_refusal"))
    errors = sum(1 for entry in per_case if entry.get("error"))
    without = sum(1 for entry in per_case if entry["base"] == _REFUSING_STATUS)
    declared = rule_record.get("cost")
    numeric = isinstance(declared, (int, float)) and not isinstance(declared, bool)
    _COUNTERS["trials"] += 1
    _COUNTERS["cases_run"] += len(frozen)
    _COUNTERS["harm_prevented"] += harm
    _COUNTERS["false_refusals"] += false
    return {
        "rule": rule_record.get("id"),
        "cases": len(frozen),
        "with_rule": {
            "refused": sum(1 for e in per_case if e["with_rule"].get("refused")),
            "passed": sum(1 for e in per_case if not e["with_rule"].get("refused")),
        },
        "without_rule": {"refused": without, "passed": len(frozen) - without},
        "harm_prevented": harm,
        "harm_if_pruned": sum(1 for e in per_case if e.get("harm_if_pruned")),
        "false_refusals": false,
        "errors": errors,
        "cost": declared if numeric else len(frozen),
        "outcome": "prevents_harm" if harm else "no_harm",
        "prunable": harm == 0,
        "per_case": per_case,
    }


def prune_ok(rule_record):
    """Whether removing the rule loses nothing on the without-rule arm.

    The rule's frozen held-out cases decide it, or its two fixtures when it names
    none. This arm reads each case's recorded ``base`` instead of re-executing
    the check: with the rule removed, that recorded outcome is what happens, so
    pruning is sound only while no covered case lets its harm through.
    """
    cases = rule_record.get("cases")
    if not cases:
        cases = [rule_record.get("known_bad"), rule_record.get("known_good")]
    for case in cases:
        if not isinstance(case, dict):
            continue
        if case.get("expect") == _REFUSING_STATUS and case.get("base", "pass") != _REFUSING_STATUS:
            _COUNTERS["retained"] += 1
            return False
    _COUNTERS["pruned"] += 1
    return True


def retire_ok(rule_record, unseen_cases):
    """Decide whether a registered door may replace its rule's preamble prose.

    Admission alone is insufficient: at least one frozen known-bad case from a
    week later than ``written_week`` must expect and receive a refusal. This
    keeps incident-only replay from certifying transfer to work the rule never
    saw, the failure measured in ``docs/research/sl-q17.md``.
    """
    admitted, door = register(rule_record)
    frozen = _frozen_cases(unseen_cases)
    is_record = isinstance(rule_record, dict)
    written_week = rule_record.get("written_week") if is_record else None
    receipt = {
        "rule": rule_record.get("id") if is_record else None,
        "door": door,
        "unseen_cases": len(frozen),
        "retire": False,
        "why": "",
    }
    if not admitted:
        receipt["why"] = "door is not registered: %s" % door
        return receipt
    if all(case.get("week") == written_week for case in frozen):
        receipt["why"] = (
            "unseen-week read required: incident-only evidence does not show transfer"
        )
        return receipt

    check = _resolved_check(rule_record.get("check"))
    entries = [_run_case(check, case) for case in frozen]
    for case, entry in zip(frozen, entries):
        try:
            later_week = case.get("week") > written_week
        except TypeError:
            later_week = False
        if (later_week and case.get("expect") == _REFUSING_STATUS
                and entry["with_rule"].get("refused") is True):
            receipt["retire"] = True
            receipt["why"] = "registered door refused a known-bad case on an unseen week"
            return receipt
    receipt["why"] = (
        "unseen-week read required: no later-week known-bad case was refused"
    )
    return receipt


def preamble_size(text, line_cap=200, byte_cap=25600):
    """Measure the always-loaded preamble against its stated line/byte budget.

    UTF-8 bytes, rather than characters, make the retro's measurement match the
    loaded-layer cost; requiring both limits shows when later loading would
    truncate the rules instead of letting an oversized preamble look compliant.
    """
    lines = len(text.splitlines())
    size = len(text.encode("utf-8"))
    return {
        "lines": lines,
        "bytes": size,
        "within": lines <= line_cap and size <= byte_cap,
    }