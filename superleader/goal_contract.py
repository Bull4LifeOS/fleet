"""Admit and verify hand-offs with an immutable, two-sided goal contract.

This implements the ``Take first`` mechanism in ``docs/research/sl-q13.md``:
every DONE WHEN atom needs an executable ``{cmd, expect}`` predicate, a
known-good control must pass on finished work, and a known-bad control must
fail on the untouched base. It copies OfficeRL's strict all-goal and
initial-fail/gold-pass acceptance, and CuVerFlo's frozen, hash-bound
specification (both sourced in that research file).

The module evaluates receipts; it does not execute commands or access the
network. Receipt maps use atom IDs (``atom-1``, ``atom-2``, ...) and the keys
``known_good`` and ``known_bad``. A receipt is a boolean or a mapping with a
boolean ``passed`` field or a numeric ``returncode`` matched to ``expect``.
Missing evidence never counts as a passing atom or a failing negative control.

Its measure is :func:`counters`: dispatch admissions, verified landings, and
refusals by reason (``no_predicate``, ``vacuous_control``,
``edited_after_freeze``, ``atom_failed``, and ``known_good_failed``).
:func:`reset_counters` starts a new measurement window.
"""

from collections import Counter
import copy
import hashlib
import json


_COUNTER_NAMES = (
    "admitted",
    "verified",
    "no_predicate",
    "vacuous_control",
    "edited_after_freeze",
    "atom_failed",
    "known_good_failed",
)
_COUNTERS = Counter()
_MISSING = object()


def counters():
    """Return an independent, zero-filled snapshot so callers can measure refusals."""
    return {name: _COUNTERS[name] for name in _COUNTER_NAMES}


def reset_counters():
    """Clear the measurement window without changing any existing contract."""
    _COUNTERS.clear()


def _refuse(reason):
    """Count one failed gate and return its stable machine-readable verdict."""
    _COUNTERS[reason] += 1
    return False, reason


def _canonical(value):
    """Serialize once, deterministically, for both freezing and transport audits."""
    return json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
        allow_nan=False,
    )


def _predicate_for(predicates, index, atom_id, text):
    """Find a predicate by position, stable atom ID, or original DONE WHEN text."""
    if isinstance(predicates, (list, tuple)):
        return predicates[index] if index < len(predicates) else None
    if not isinstance(predicates, dict):
        return None
    if "cmd" in predicates and index == 0:
        return predicates
    for key in (atom_id, index, str(index), text):
        try:
            if key in predicates:
                return predicates[key]
        except TypeError:
            continue
    return None


def contract(done_when, predicates, known_good=None, known_bad=None):
    """Bind every DONE WHEN item to a predicate and name both validation controls.

    ``predicates`` may be a position-aligned sequence or a mapping keyed by
    ``atom-N``, zero-based position, or the item text. Missing and malformed
    predicates are retained as ``None`` or opaque data so :func:`admit`, rather
    than construction, can issue and count the dispatch refusal. The returned
    record owns a deep copy: later caller mutations cannot silently rewrite it.
    """
    items = list(done_when) if isinstance(done_when, (list, tuple)) else [done_when]
    atoms = []
    for index, item in enumerate(items):
        atom_id = "atom-{}".format(index + 1)
        text = "" if item is None else str(item)
        predicate = _predicate_for(predicates, index, atom_id, text)
        atoms.append({
            "id": atom_id,
            "done_when": text,
            "predicate": copy.deepcopy(predicate),
        })
    return {
        "version": 1,
        "atoms": atoms,
        "known_good": copy.deepcopy(known_good),
        "known_bad": copy.deepcopy(known_bad),
    }


def freeze(contract_record):
    """Return the SHA-256 version hash of the complete canonical contract.

    Hashing atoms, commands, expectations, and both controls makes any later
    predicate or control edit visible to :func:`verify`; no mutable hash is
    stored inside the contract itself.
    """
    payload = _canonical(contract_record).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def _valid_predicate(predicate):
    """Whether a record names a nonempty command and an explicit expectation."""
    if not isinstance(predicate, dict) or "expect" not in predicate:
        return False
    cmd = predicate.get("cmd")
    return isinstance(cmd, (str, list, tuple)) and bool(cmd)


def _contract_problem(record):
    """Return the first admission-safe structural refusal, or None when complete."""
    if not isinstance(record, dict) or not isinstance(record.get("atoms"), list):
        return "no_predicate"
    if not record["atoms"]:
        return "no_predicate"
    for atom in record["atoms"]:
        if not isinstance(atom, dict) or not _valid_predicate(atom.get("predicate")):
            return "no_predicate"
    if not _valid_predicate(record.get("known_good")):
        return "vacuous_control"
    if not _valid_predicate(record.get("known_bad")):
        return "vacuous_control"
    return None


def _receipt(results, keys):
    """Read the first named receipt without treating absent evidence as a result."""
    if not isinstance(results, dict):
        return _MISSING
    for key in keys:
        if key is None:
            continue
        try:
            if key in results:
                return results[key]
        except (TypeError, ValueError):
            continue
    return _MISSING


def _outcome(results, keys, predicate):
    """Return True/False for a receipt, or None when its evidence is absent/bad."""
    receipt = _receipt(results, keys)
    if receipt is _MISSING:
        return None
    if isinstance(receipt, bool):
        return receipt
    if isinstance(receipt, int):
        return receipt == predicate.get("expect")
    if not isinstance(receipt, dict):
        return None
    if "passed" in receipt:
        return receipt["passed"] if isinstance(receipt["passed"], bool) else None
    if "returncode" in receipt:
        code = receipt["returncode"]
        if isinstance(code, bool) or not isinstance(code, int):
            return None
        return code == predicate.get("expect")
    return None


def _atom_outcome(results, atom):
    """Evaluate an atom by stable ID, with text/command aliases for integrations."""
    predicate = atom.get("predicate")
    keys = (atom.get("id"), atom.get("done_when"), predicate.get("cmd"))
    return _outcome(results, keys, predicate)


def _control_outcome(results, name, predicate):
    """Evaluate a control while accepting readable aliases in external receipts."""
    aliases = {
        "known_good": ("known_good", "known-good", "good_control"),
        "known_bad": ("known_bad", "known-bad", "bad_control"),
    }
    return _outcome(results, aliases[name] + (predicate.get("cmd"),), predicate)


def admit(contract_record, base_results):
    """Return ``(True, 'admitted')`` only for executable, non-vacuous dispatch.

    Every atom and both controls need predicates. The known-bad control must
    have explicit failing base evidence; a pass, missing receipt, or malformed
    receipt is ``vacuous_control`` because none proves the measure can refuse.
    """
    problem = _contract_problem(contract_record)
    if problem:
        return _refuse(problem)
    bad = _control_outcome(
        base_results, "known_bad", contract_record["known_bad"]
    )
    if bad is not False:
        return _refuse("vacuous_control")
    _COUNTERS["admitted"] += 1
    return True, "admitted"


def verify(contract_record, frozen_hash, base_results, tip_results):
    """Verify strict tip success, two-sided controls, and the frozen version.

    The hash is checked before any evidence so edited predicates are reported as
    such. Landing then independently rechecks dispatch structure and negative
    base evidence, requires every atom on the tip, and requires the known-good
    control there. Partial success is always a refusal, never an average score.
    """
    try:
        current_hash = freeze(contract_record)
    except (TypeError, ValueError, OverflowError):
        return _refuse("edited_after_freeze")
    if not isinstance(frozen_hash, str) or current_hash != frozen_hash:
        return _refuse("edited_after_freeze")

    problem = _contract_problem(contract_record)
    if problem:
        return _refuse(problem)
    bad = _control_outcome(
        base_results, "known_bad", contract_record["known_bad"]
    )
    if bad is not False:
        return _refuse("vacuous_control")
    for atom in contract_record["atoms"]:
        if _atom_outcome(tip_results, atom) is not True:
            return _refuse("atom_failed")
    good = _control_outcome(
        tip_results, "known_good", contract_record["known_good"]
    )
    if good is not True:
        return _refuse("known_good_failed")
    _COUNTERS["verified"] += 1
    return True, "verified"
