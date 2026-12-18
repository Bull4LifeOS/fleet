"""Mine board rows from live failures, never from ungrounded planner prose.

This is the row-generating half of the wake path named by
``docs/research/sl-q21.md`` (2026-12-18). A gap carries an ``artifact``: either
an executable check, a ``{"module", "function"}`` gate spec, or a wrapper with
``check`` (or ``gate``/``gate_spec``) and optional frozen ``input``. Proposal
admission runs that artifact and keeps it only while its verdict refuses. The
admitted row preserves the gap's title, intent, DONE WHEN, FILES and CHECK, plus
``grounding`` (the artifact's gate), optional ``grounding_input``, and the
``known_bad`` control for its DONE WHEN check.

:func:`claimable` repeats both executable proofs: the grounding artifact must
still refuse, and the row's ``done_check`` (or executable ``check``) must refuse
its known-bad case. Scope admission reuses :func:`files_disjoint.overlaps`, and
all verdicts reuse :mod:`rule_ledger`, so gap mining cannot drift into a second
check language. ``now`` is forwarded to direct callables that declare it.

The measure is :func:`counters`: mined rows, each refusal reason, and all refused
claims. :func:`reset_counters` starts a new measurement window. Standard library
only; gate execution is in-process and performs no network calls itself.
"""

from collections import Counter
import copy
import inspect

from superleader import files_disjoint, rule_ledger


_COUNTER_NAMES = (
    "mined",
    "no_grounding",
    "artifact_passes",
    "scope_overlap",
    "known_bad_accepted",
    "claims_refused",
)
_COUNTERS = Counter()


def counters():
    """Return an independent zero-filled snapshot of gap-mining evidence."""
    return {name: _COUNTERS[name] for name in _COUNTER_NAMES}


def reset_counters():
    """Clear measurements so a new wake cycle or test cannot inherit old counts."""
    _COUNTERS.clear()


def _refuse(reason):
    """Count one proposal refusal and return its stable machine-readable shape."""
    _COUNTERS[reason] += 1
    return {"row": None, "refusal": reason}


def _refuse_claim(reason):
    """Count both the specific claim ground and the total refused-claim measure."""
    _COUNTERS[reason] += 1
    _COUNTERS["claims_refused"] += 1
    return {"claimable": False, "reason": reason}


def _executable(gate):
    """Reuse the kit's callable-or-gate-spec definition of executable evidence."""
    return rule_ledger._executable(gate)


def _artifact_parts(artifact):
    """Split an artifact into its executable check, carried gate, and frozen input.

    Direct callables/specs need no wrapper. A wrapper can distinguish the local
    ``check`` used now from the importable ``gate`` carried into the row; without
    that distinction the check itself is carried, keeping every admitted row
    recheckable by :func:`claimable`.
    """
    if _executable(artifact):
        return artifact, artifact, {}
    if not isinstance(artifact, dict):
        return None, None, {}
    gate = artifact.get("gate", artifact.get("gate_spec"))
    check = artifact.get("check", gate)
    if gate is None and _executable(check):
        gate = check
    if not _executable(check) or not _executable(gate):
        return None, None, {}
    inputs = artifact.get("input") or {}
    return check, gate, inputs


def _accepts_now(gate):
    """Whether a direct callable can receive ``now`` as a keyword safely.

    Gate specs stay lazy and use their frozen kwargs instead; inspecting them
    here would import a module even when an earlier admission refusal wins.
    """
    if not callable(gate):
        return False
    try:
        parameters = inspect.signature(gate).parameters.values()
    except (TypeError, ValueError):
        return False
    return any(
        parameter.kind == inspect.Parameter.VAR_KEYWORD
        or (
            parameter.name == "now"
            and parameter.kind
            in (inspect.Parameter.POSITIONAL_OR_KEYWORD, inspect.Parameter.KEYWORD_ONLY)
        )
        for parameter in parameters
    )


def _input_with_now(gate, inputs, now):
    """Copy frozen inputs and add a clock only where the callable declared one.

    Copying prevents a mutating check from rewriting the evidence retained by a
    row or by its caller, and preserves zero-argument check compatibility.
    """
    frozen = copy.deepcopy(inputs or {})
    if not isinstance(frozen, dict):
        frozen = {"args": [frozen], "kwargs": {}}
    frozen.setdefault("args", [])
    frozen.setdefault("kwargs", {})
    if _accepts_now(gate) and "now" not in frozen["kwargs"]:
        frozen["kwargs"]["now"] = now
    return frozen


def _run(gate, inputs, now, case_id="grounding"):
    """Execute one gate through the kit's frozen-case runner and return its receipt."""
    case = {"id": case_id, "input": _input_with_now(gate, inputs, now)}
    resolved = rule_ledger._resolved_check(gate)
    return rule_ledger._run_case(resolved, case)


def _known_bad_case(known_bad):
    """Normalize a frozen gate case, or treat another value as one bad argument."""
    if isinstance(known_bad, dict) and "input" in known_bad:
        return copy.deepcopy(known_bad)
    return {
        "id": "known-bad",
        "input": {"args": [copy.deepcopy(known_bad)], "kwargs": {}},
    }


def _passed(receipt):
    """Whether execution produced an explicit pass, excluding errors and refusals."""
    return (
        not receipt.get("error")
        and receipt.get("with_rule", {}).get("refused") is False
    )


def _open_rows(open_rows):
    """Read one open row or an iterable as a snapshot for pairwise scope checks."""
    if open_rows is None:
        return []
    if isinstance(open_rows, dict):
        return [open_rows]
    try:
        return list(open_rows)
    except TypeError:
        return []


def propose(gap, open_rows=(), now=None):
    """Admit one grounded, still-failing, scope-disjoint gap as a board row.

    ``no_grounding`` means no executable artifact, ``artifact_passes`` means the
    measured gap no longer exists, and ``scope_overlap`` means any open row owns
    one of the proposed FILES according to :func:`files_disjoint.overlaps`.
    Admission deliberately leaves the DONE WHEN negative control to
    :func:`claimable`, which must re-prove it on every claim rather than trusting
    a proposal-time success.
    """
    if not isinstance(gap, dict):
        return _refuse("no_grounding")
    check, gate, inputs = _artifact_parts(gap.get("artifact"))
    if check is None:
        return _refuse("no_grounding")
    if _passed(_run(check, inputs, now)):
        return _refuse("artifact_passes")

    row = {
        "title": gap.get("title"),
        "intent": gap.get("intent"),
        "done_when": gap.get("done_when", gap.get("done")),
        "files": copy.deepcopy(gap.get("files", ())),
        "check": gap.get("check"),
        "known_bad": copy.deepcopy(gap.get("known_bad")),
        "grounding": copy.deepcopy(gate),
    }
    if inputs:
        row["grounding_input"] = copy.deepcopy(inputs)
    if "done_check" in gap:
        row["done_check"] = gap["done_check"]

    for other in _open_rows(open_rows):
        if files_disjoint.overlaps([row, other]):
            return _refuse("scope_overlap")

    _COUNTERS["mined"] += 1
    return {"row": row, "refusal": None}


def claimable(row, now=None):
    """Return whether a row's two executable grounds still refuse right now.

    The grounding gate runs first; an explicit pass refuses with
    ``artifact_passes``. The DONE WHEN check then runs against ``known_bad``;
    acceptance, missing evidence, or a check error is ``known_bad_accepted``
    because none proves the acceptance test can catch unfinished work.
    """
    if not isinstance(row, dict):
        return _refuse_claim("no_grounding")
    check, _gate, artifact_inputs = _artifact_parts(row.get("grounding"))
    if check is None:
        return _refuse_claim("no_grounding")
    inputs = row.get("grounding_input", artifact_inputs)
    if _passed(_run(check, inputs, now)):
        return _refuse_claim("artifact_passes")

    done_check = row.get("done_check", row.get("check"))
    if not _executable(done_check) or "known_bad" not in row:
        return _refuse_claim("known_bad_accepted")
    case = _known_bad_case(row["known_bad"])
    case["input"] = _input_with_now(done_check, case.get("input"), now)
    case.setdefault("id", "known-bad")
    resolved = rule_ledger._resolved_check(done_check)
    receipt = rule_ledger._run_case(resolved, case)
    if receipt.get("error") or receipt.get("with_rule", {}).get("refused") is not True:
        return _refuse_claim("known_bad_accepted")
    return {"claimable": True, "reason": None}


__all__ = ["claimable", "counters", "propose", "reset_counters"]
