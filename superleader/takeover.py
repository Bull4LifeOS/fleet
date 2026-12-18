"""Verify a typed takeover receipt, then resume without repeating known work.

What this does: builds the compact state another seat or a resumed self needs,
replays executable evidence through a caller-supplied runner, refuses false or
unverified claims at admission, and requires a first action that is not a done
action or failed attempt. A supplied action trace is checked in full for writes,
reads, decisions, commands and failed attempts that rediscover settled work. An
evidence claim with no command is moved explicitly to unknowns rather than
carried across the handoff as an established fact.

Research file and sources copied: ``docs/research/sl-q15.md``'s ``Take first``
section. HSC-Bench (arXiv:2610.36523) found that structured state preserved
93.0% of evidence paths yet still allowed 2 of 114 continuations to repeat a
completed update, so normalized first-action and full-trace comparisons expose
that remaining rediscovery instead of certifying the packet alone.
Scrouting (arXiv:2608.04804v2) found only 50 of 249 claimed verified
reproductions genuine, so executable evidence must be replayed before delivery.

Counters exposed as its measure: ``receipts_built``, ``evidence_replayed``
(command executions, including ones returning false), ``false_evidence_refused``
(false items rejected by admission), ``claims_moved_to_unknowns``, and
``repeated_first_actions_refused``, and ``rediscovery_refused`` (non-continued
trace verdicts). ``reset_counters`` starts a new measurement window. Pure Python
standard library; this module performs no I/O or network
calls, and ``run(cmd)`` remains the sole owner of command execution.
"""

import copy


_COUNTER_NAMES = (
    "receipts_built",
    "evidence_replayed",
    "false_evidence_refused",
    "claims_moved_to_unknowns",
    "repeated_first_actions_refused",
    "rediscovery_refused",
)

counters = {name: 0 for name in _COUNTER_NAMES}

__all__ = [
    "admit",
    "continuation",
    "counters",
    "receipt",
    "replay",
    "reset_counters",
    "resume",
]


def reset_counters():
    """Zero all measures without changing any receipt already constructed."""
    for name in _COUNTER_NAMES:
        counters[name] = 0


def _text(value):
    """Return one whitespace-normalized line, with absence represented by ''."""
    if value is None:
        return ""
    return " ".join(str(value).split())


def _strings(value):
    """Own a list of short state strings without splitting a single string."""
    if value is None:
        return []
    items = value if isinstance(value, (list, tuple)) else [value]
    return [_text(item) for item in items if _text(item)]


def _evidence_items(evidence):
    """Copy evidence into its typed shape, retaining bad claims for admission."""
    if evidence is None:
        return []
    items = evidence if isinstance(evidence, (list, tuple)) else [evidence]
    result = []
    for item in items:
        if isinstance(item, dict):
            result.append({
                "claim": _text(item.get("claim")),
                "cmd": _text(item.get("cmd")),
                "expect": copy.deepcopy(item.get("expect")),
            })
        else:
            # A malformed item is still a claim nobody can replay. Keeping it as
            # no-cmd evidence lets admit move it to unknowns instead of dropping it.
            result.append({"claim": _text(item), "cmd": "", "expect": None})
    return result


def receipt(row, decisions, done_actions, failed_attempts, evidence, unknowns):
    """Build an independent typed record for another seat or a resumed self.

    State fields become normalized lists of strings. Evidence retains exactly
    ``claim``, ``cmd`` and ``expect`` until :func:`replay` adds its verdict. The
    record owns all supplied containers so later sender edits cannot alter it.
    """
    counters["receipts_built"] += 1
    return {
        "row": _text(row),
        "decisions": _strings(decisions),
        "done_actions": _strings(done_actions),
        "failed_attempts": _strings(failed_attempts),
        "evidence": _evidence_items(evidence),
        "unknowns": _strings(unknowns),
    }


def _matches(expect, exit_code, output):
    """Match an integer exit expectation or successful output substring.

    Integer expectations compare the exact numeric return code. A string
    expectation requires exit zero and that substring in the captured output;
    accepting output alone would let a failing command establish its claim.
    """
    if type(expect) is int:
        return type(exit_code) is int and exit_code == expect
    if isinstance(expect, str):
        if isinstance(output, bytes):
            output = output.decode("utf-8", "replace")
        elif not isinstance(output, str):
            output = "" if output is None else str(output)
        return type(exit_code) is int and exit_code == 0 and expect in output
    return False


def replay(receipt_record, run):
    """Run every executable evidence item and mark it ``replayed`` or ``false``.

    Items without a nonempty command are left for :func:`admit` to move to
    unknowns. Runner exceptions and malformed results mark false evidence rather
    than escaping as established claims. The same record is marked and returned,
    so callers cannot accidentally admit an unmarked stale copy.
    """
    if not isinstance(receipt_record, dict):
        raise ValueError("receipt")
    for item in receipt_record.get("evidence", []):
        if not isinstance(item, dict):
            continue
        cmd = item.get("cmd")
        if not isinstance(cmd, str) or not cmd.strip():
            continue
        counters["evidence_replayed"] += 1
        try:
            exit_code, output = run(cmd)
            matched = _matches(item.get("expect"), exit_code, output)
        except Exception:
            # The caller owns execution policy; a failed replay is evidence of a
            # false claim here, not a reason to lose the rest of the handoff.
            matched = False
        item["status"] = "replayed" if matched else "false"
    return receipt_record


def admit(receipt_record):
    """Return ``(True, 'admitted')`` only when every retained claim replayed.

    All no-cmd claims are first moved to ``unknowns`` and counted. False evidence
    takes refusal precedence, then moved no-cmd claims, then evidence that has
    not yet replayed. After no-cmd claims are stripped, a later admission can
    succeed with those uncertainties explicit rather than silently established.
    """
    if not isinstance(receipt_record, dict):
        return False, "evidence_not_replayed"
    evidence = receipt_record.get("evidence", [])
    if not isinstance(evidence, list):
        return False, "evidence_not_replayed"
    unknowns = receipt_record.setdefault("unknowns", [])
    if not isinstance(unknowns, list):
        unknowns = []
        receipt_record["unknowns"] = unknowns

    retained = []
    moved = 0
    for item in evidence:
        cmd = item.get("cmd") if isinstance(item, dict) else None
        if isinstance(cmd, str) and cmd.strip():
            retained.append(item)
            continue
        claim = _text(item.get("claim")) if isinstance(item, dict) else _text(item)
        if claim and claim not in unknowns:
            unknowns.append(claim)
        moved += 1
    receipt_record["evidence"] = retained
    counters["claims_moved_to_unknowns"] += moved

    false_items = sum(
        isinstance(item, dict) and item.get("status") == "false"
        for item in retained
    )
    if false_items:
        counters["false_evidence_refused"] += false_items
        return False, "false_evidence"
    if moved:
        return False, "no_cmd"
    if any(not isinstance(item, dict) or item.get("status") != "replayed"
           for item in retained):
        return False, "evidence_not_replayed"
    return True, "admitted"


def continuation(receipt_record, actions):
    """Classify every receiver action against settled state and earlier trace work.

    The returned records stay in trace order and retain normalized action text.
    Commands and decisions compare whole normalized strings, while read/write
    targets are also found inside done or failed action descriptions because a
    receipt records those descriptions as prose rather than as separate paths.
    Every non-continued verdict increments one rediscovery measure.
    """
    if not isinstance(receipt_record, dict):
        raise ValueError("receipt")
    done = [_text(item).casefold() for item in receipt_record.get("done_actions", [])]
    failed = [
        _text(item).casefold() for item in receipt_record.get("failed_attempts", [])
    ]
    decisions = [_text(item).casefold() for item in receipt_record.get("decisions", [])]
    repeated_verdicts = {
        "read": "reread_path",
        "write": "repeated_write",
        "decide": "reopened_decision",
        "command": "repeated_command",
    }
    seen = set()
    results = []

    for entry in actions:
        kind = _text(entry.get("kind"))
        action = _text(entry.get("target"))
        kind_key = kind.casefold()
        normalized = action.casefold()
        key = (kind_key, normalized)
        verdict = "continued"

        if kind_key == "decide" and normalized in decisions:
            verdict = "reopened_decision"
        elif normalized and (
            normalized in failed
            or (kind_key in ("read", "write") and any(
                normalized in item for item in failed
            ))
        ):
            verdict = "redone_failed_attempt"
        elif key in seen:
            verdict = repeated_verdicts.get(kind_key, "continued")
        elif normalized and kind_key in repeated_verdicts:
            if kind_key in ("read", "write"):
                matches_done = any(normalized in item for item in done)
            else:
                matches_done = normalized in done
            if matches_done:
                verdict = repeated_verdicts[kind_key]

        if verdict != "continued":
            counters["rediscovery_refused"] += 1
        results.append({"action": action, "kind": kind, "verdict": verdict})
        seen.add(key)
    return results


def resume(receipt_record, first_action, actions=None):
    """Record and permit a new first action, or refuse omitted/repeated work.

    Case and whitespace are ignored for word-for-word comparison with both done
    actions and failed attempts. A successful continuation stores the stated
    action on the receipt, making the receiver's commitment part of the record.
    A nonempty trace is fully classified first and stored as ``rediscovery``;
    its first non-continued verdict refuses the resume with that specific reason.
    """
    if not isinstance(receipt_record, dict):
        raise ValueError("receipt")
    action = _text(first_action)
    if not action:
        return False, "first_action_required"
    if actions:
        checked = continuation(receipt_record, actions)
        receipt_record["rediscovery"] = checked
        verdict = checked[0]["verdict"]
        if verdict != "continued":
            return False, verdict
        receipt_record["first_action"] = action
        return True, "resumed"
    normalized = action.casefold()
    previous = list(receipt_record.get("done_actions", []))
    previous += list(receipt_record.get("failed_attempts", []))
    if any(_text(item).casefold() == normalized for item in previous):
        counters["repeated_first_actions_refused"] += 1
        return False, "repeated_first_action"
    receipt_record["first_action"] = action
    return True, "resumed"
