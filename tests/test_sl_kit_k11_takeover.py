"""K11 TAKEOVER-RECEIPT: verify evidence, then refuse repeated first actions.

STUDY note (FIRST-GO, written in GATES.md before this test file):
- ASKS: add a stdlib takeover receipt, optional handoff/precompact wiring, and
  red-first tests without changing legacy behavior when no receipt is supplied.
- BEST: extend K8's canonical JSON attachment pattern and the current typed
  brief; keep execution behind the caller's run function and compare normalized
  actions exactly, as docs/research/sl-q15.md's Take first section requires.
- DATA: HSC-Bench retained more evidence yet still repeated completed updates;
  Scrouting found most claimed reproductions false. The existing handoff gate
  checks field presence, not either behavior.
- PLAN: prove false legacy evidence and duplicate resume red first, implement
  receipt/replay/admit/resume and optional transport, then run focused and full
  suites plus independent checks.
- DONE-10/10: all four functions and five counters are exercised; false and
  unverifiable evidence cannot be admitted; repeated done/failed actions are
  refused; legacy output is unchanged; only K11's four allowed files change.
"""

import copy

import pytest

from superleader import brief_lint, handoff, handoff_gate, precompact

try:
    from superleader import takeover
except ImportError:  # keep the red-first run a test failure, not collection error
    takeover = None


def _module():
    """Return the new module only after a legacy control can run on main."""
    assert takeover is not None, "K11 takeover module must exist"
    return takeover


def _receipt(module, evidence=None, done=None, failed=None):
    """Build a small receipt with independently readable test fixtures."""
    return module.receipt(
        "row-1",
        ["keep the existing parser API"],
        done if done is not None else ["read the parser tests"],
        failed if failed is not None else ["patch without a regression test"],
        evidence if evidence is not None else [
            {"claim": "tests pass", "cmd": "run tests", "expect": 0}
        ],
        ["whether the sibling row changed"],
    )


def _fields():
    """Return a complete legacy handoff whose false evidence gate cannot see."""
    return {
        "intent": "carry the verified parser repair to the next receiver safely",
        "open_rows": "none open; the sender claims that the tests pass",
        "done_when": "the receiver checks the evidence before editing",
        "files": "superleader/takeover.py",
        "check": "python3 -m pytest -q",
    }


def test_red_first_false_evidence_passes_legacy_gate_but_admit_refuses():
    """Removing replay/admit would preserve main's false 'tests pass' handoff."""
    legacy = handoff.build(**_fields())
    parsed = handoff.parse(legacy)
    assert handoff_gate.gate(
        parsed["intent"],
        parsed["open_rows"],
        parsed["done_when"],
        parsed["files"],
        parsed["check"],
    ) == []

    module = _module()
    module.reset_counters()
    record = _receipt(module)
    replayed = module.replay(record, lambda cmd: (1, "1 failed"))

    assert replayed["evidence"][0]["status"] == "false"
    assert module.admit(replayed) == (False, "false_evidence")
    assert module.counters["evidence_replayed"] == 1
    assert module.counters["false_evidence_refused"] == 1


def test_red_first_resume_refuses_a_normalized_done_action():
    """Comparing raw text would allow the exact HSC-Bench duplicate with new case."""
    module = _module()
    module.reset_counters()
    record = _receipt(module, done=["Run   the focused tests"], failed=[])

    assert module.resume(record, "  run THE focused\nTESTS ") == (
        False,
        "repeated_first_action",
    )
    assert "first_action" not in record
    assert module.counters["repeated_first_actions_refused"] == 1


def test_receipt_builds_one_normalized_record_and_owns_its_input():
    """Returning caller containers would let later edits rewrite the handoff."""
    module = _module()
    module.reset_counters()
    decisions = [" keep   the API "]
    done = [" wrote   tests "]
    failed = [" old   patch "]
    evidence = [{"claim": " tests   pass ", "cmd": " run   tests ", "expect": 0}]
    unknowns = [" sibling   state "]

    record = module.receipt(
        " row-1 ", decisions, done, failed, evidence, unknowns
    )

    assert record == {
        "row": "row-1",
        "decisions": ["keep the API"],
        "done_actions": ["wrote tests"],
        "failed_attempts": ["old patch"],
        "evidence": [{"claim": "tests pass", "cmd": "run tests", "expect": 0}],
        "unknowns": ["sibling state"],
    }
    decisions.append("late edit")
    evidence[0]["claim"] = "edited later"
    assert record["decisions"] == ["keep the API"]
    assert record["evidence"][0]["claim"] == "tests pass"
    assert module.counters["receipts_built"] == 1


def test_receipt_accepts_single_strings_without_splitting_characters():
    """Treating a string as a list would corrupt every state field."""
    module = _module()

    record = module.receipt("row", "decision", "done", "failed", [], "unknown")

    assert record["decisions"] == ["decision"]
    assert record["done_actions"] == ["done"]
    assert record["failed_attempts"] == ["failed"]
    assert record["unknowns"] == ["unknown"]


def test_replay_matches_exit_codes_and_expected_output():
    """Checking only exit zero would miss a command that printed the wrong result."""
    module = _module()
    module.reset_counters()
    record = _receipt(module, evidence=[
        {"claim": "suite passes", "cmd": "tests", "expect": 0},
        {"claim": "count is visible", "cmd": "count", "expect": "2 passed"},
    ])
    calls = []

    def run(cmd):
        calls.append(cmd)
        return (0, "2 passed") if cmd == "tests" else (0, "xx 2 passed yy")

    replayed = module.replay(record, run)

    assert calls == ["tests", "count"]
    assert [item["status"] for item in replayed["evidence"]] == [
        "replayed",
        "replayed",
    ]
    assert module.counters["evidence_replayed"] == 2
    assert module.admit(replayed) == (True, "admitted")


@pytest.mark.parametrize(
    "result,expect",
    [
        ((1, "2 passed"), 0),
        ((0, "1 failed"), "2 passed"),
        ((0, "2 passed"), None),
    ],
)
def test_replay_marks_mismatched_or_unusable_expectations_false(result, expect):
    """Treating any completed process as proof would admit unusable evidence."""
    module = _module()
    record = _receipt(module, evidence=[
        {"claim": "claim", "cmd": "check", "expect": expect}
    ])

    replayed = module.replay(record, lambda cmd: result)

    assert replayed["evidence"][0]["status"] == "false"
    assert module.admit(replayed) == (False, "false_evidence")


def test_replay_turns_runner_errors_and_bad_results_into_false_evidence():
    """A crashed replay cannot crash the handoff or become established fact."""
    module = _module()
    module.reset_counters()
    record = _receipt(module, evidence=[
        {"claim": "raises", "cmd": "raise", "expect": 0},
        {"claim": "malformed", "cmd": "bad", "expect": 0},
    ])

    def run(cmd):
        if cmd == "raise":
            raise OSError("missing executable")
        return "not an exit/output pair"

    replayed = module.replay(record, run)

    assert [item["status"] for item in replayed["evidence"]] == ["false", "false"]
    assert module.counters["evidence_replayed"] == 2


def test_replay_skips_no_cmd_claims_and_can_replace_an_old_verdict():
    """Executing an empty command or retaining stale failure would misstate evidence."""
    module = _module()
    module.reset_counters()
    record = _receipt(module, evidence=[
        {"claim": "not executable", "cmd": "", "expect": 0},
        {"claim": "now passes", "cmd": "check", "expect": 0},
    ])
    module.replay(record, lambda cmd: (1, "failed"))

    replayed = module.replay(record, lambda cmd: (0, "passed"))

    assert replayed["evidence"][0]["cmd"] == ""
    assert "status" not in replayed["evidence"][0]
    assert replayed["evidence"][1]["status"] == "replayed"
    assert module.counters["evidence_replayed"] == 2


def test_admit_refuses_unreplayed_executable_evidence():
    """Admitting pending items would turn verify-then-resume into resume-only."""
    module = _module()
    record = _receipt(module)

    assert module.admit(record) == (False, "evidence_not_replayed")


def test_admit_moves_no_cmd_claims_to_unknowns_once():
    """Keeping an unexecutable claim in evidence would pass it off as fact later."""
    module = _module()
    module.reset_counters()
    record = _receipt(module, evidence=[
        {"claim": "replayed fact", "cmd": "check", "expect": 0},
        {"claim": "somebody said so", "cmd": " ", "expect": 0},
    ])
    module.replay(record, lambda cmd: (0, "ok"))

    assert module.admit(record) == (False, "no_cmd")
    assert record["unknowns"] == ["whether the sibling row changed", "somebody said so"]
    assert record["evidence"] == [{
        "claim": "replayed fact",
        "cmd": "check",
        "expect": 0,
        "status": "replayed",
    }]
    assert module.counters["claims_moved_to_unknowns"] == 1
    assert module.admit(record) == (True, "admitted")
    assert module.counters["claims_moved_to_unknowns"] == 1


def test_admit_handles_all_no_cmd_claims_even_when_false_evidence_also_exists():
    """Returning on the first bad item would leave another unverifiable claim behind."""
    module = _module()
    module.reset_counters()
    record = _receipt(module, evidence=[
        {"claim": "false fact", "cmd": "false", "expect": 0},
        {"claim": "unknown one", "expect": None},
        {"claim": "unknown two", "cmd": None, "expect": 0},
    ])
    module.replay(record, lambda cmd: (1, "no"))

    assert module.admit(record) == (False, "false_evidence")
    assert [item["claim"] for item in record["evidence"]] == ["false fact"]
    assert record["unknowns"][-2:] == ["unknown one", "unknown two"]
    assert module.counters["claims_moved_to_unknowns"] == 2
    assert module.counters["false_evidence_refused"] == 1


@pytest.mark.parametrize("action", [None, "", "  \n "])
def test_resume_requires_a_stated_first_action(action):
    """Defaulting an omitted action would remove the receiver-side check entirely."""
    module = _module()
    record = _receipt(module)

    assert module.resume(record, action) == (False, "first_action_required")


def test_resume_refuses_failed_attempts_and_records_only_a_new_action():
    """Checking done actions alone would send the receiver down a known dead end."""
    module = _module()
    module.reset_counters()
    record = _receipt(module, done=[], failed=["Apply   the OLD patch"])

    assert module.resume(record, "apply the old\npatch") == (
        False,
        "repeated_first_action",
    )
    assert module.resume(record, "write a focused regression test") == (True, "resumed")
    assert record["first_action"] == "write a focused regression test"
    assert module.counters["repeated_first_actions_refused"] == 1


def test_resume_does_not_reject_a_merely_related_new_action():
    """Substring matching would refuse useful new work the brief never prohibited."""
    module = _module()
    record = _receipt(module, done=["run tests"], failed=[])

    assert module.resume(record, "run tests with coverage for the new branch") == (
        True,
        "resumed",
    )


def test_handoff_attaches_one_canonical_receipt_and_preserves_legacy_shape():
    """A separate precompact-only format would break another-seat takeover."""
    module = _module()
    record = _receipt(module)
    legacy = handoff.build(**_fields())

    assert "TAKEOVER RECEIPT:" not in legacy
    assert set(handoff.parse(legacy)) == {
        "intent", "open_rows", "done_when", "files", "check"
    }

    attached = handoff.build(receipt=record, **_fields())
    parsed = handoff.parse(attached)

    assert attached.count("TAKEOVER RECEIPT:") == 1
    assert parsed["receipt"] == record
    assert parsed["files"] == _fields()["files"]
    assert parsed["done_when"] == _fields()["done_when"]


def test_handoff_receipt_coexists_with_k8_goal_contract():
    """Replacing the contract branch would break the already-landed K8 path."""
    module = _module()
    record = _receipt(module)
    contract = {"version": 1, "atoms": [{"id": "atom-1"}]}

    parsed = handoff.parse(handoff.build(
        contract=contract,
        receipt=record,
        **_fields(),
    ))

    assert parsed["contract"] == contract
    assert parsed["goal_contract"] == contract
    assert parsed["receipt"] == record


def test_handoff_malformed_receipt_is_present_but_unusable():
    """Dropping malformed JSON would make a broken attachment look intentionally absent."""
    module = _module()
    attached = handoff.build(receipt=_receipt(module), **_fields())
    prefix, _, suffix = attached.partition("TAKEOVER RECEIPT: ")
    malformed = prefix + "TAKEOVER RECEIPT: not-json\n" + suffix.split("\n", 1)[1]

    parsed = handoff.parse(malformed)

    assert "receipt" in parsed
    assert parsed["receipt"] is None
    assert parsed["files"] == _fields()["files"]


def test_legacy_file_named_like_receipt_is_not_consumed_before_check():
    """Consuming markers before CHECK would change a legacy no-receipt brief."""
    fields = _fields()
    fields["files"] = "TAKEOVER RECEIPT: notes about a file"

    parsed = handoff.parse(handoff.build(**fields))

    assert parsed["files"] == fields["files"]
    assert "receipt" not in parsed


def test_precompact_reuses_the_same_receipt_and_legacy_render_is_unchanged():
    """Two formats would make a resumed self lose evidence another seat retains."""
    module = _module()
    record = _receipt(module)
    args = (["row one remains open"], ["claim"], ["decision"], "take a new action")

    legacy = precompact.render(*args)
    resumed = precompact.render(*args, receipt=record)
    direct = handoff.build(receipt=record, **_fields())

    assert "TAKEOVER RECEIPT:" not in legacy
    assert brief_lint.lint(resumed) == []
    marker = "TAKEOVER RECEIPT: "
    direct_json = direct.split(marker, 1)[1].splitlines()[0]
    resumed_json = resumed.split(marker, 1)[1].splitlines()[0]
    assert resumed_json == direct_json
    assert handoff.parse(resumed)["receipt"] == record


def test_precompact_write_can_carry_a_receipt(tmp_path):
    """Render-only wiring would lose the resumed-self receipt in the real writer."""
    module = _module()
    record = _receipt(module)
    path = tmp_path / "handoff.md"

    result = precompact.write(
        path,
        ["row one remains open"],
        ["claim"],
        ["decision"],
        "take a new action",
        receipt=record,
    )

    assert result == path
    assert handoff.parse(path.read_text(encoding="utf-8"))["receipt"] == record


def test_counters_measure_every_requested_outcome_and_reset_cleanly():
    """Missing zeroed measures would make false evidence and rework invisible."""
    module = _module()
    module.reset_counters()
    expected = {
        "receipts_built": 0,
        "evidence_replayed": 0,
        "false_evidence_refused": 0,
        "claims_moved_to_unknowns": 0,
        "repeated_first_actions_refused": 0,
        "rediscovery_refused": 0,
    }
    assert module.counters == expected

    record = _receipt(module, evidence=[
        {"claim": "false", "cmd": "check", "expect": 0},
        {"claim": "unknown", "cmd": "", "expect": 0},
    ])
    module.replay(record, lambda cmd: (1, "failed"))
    module.admit(record)
    module.resume(record, "patch without a regression test")

    assert module.counters == {
        "receipts_built": 1,
        "evidence_replayed": 1,
        "false_evidence_refused": 1,
        "claims_moved_to_unknowns": 1,
        "repeated_first_actions_refused": 1,
        "rediscovery_refused": 0,
    }
    module.reset_counters()
    assert module.counters == expected


def test_replay_returns_the_same_record_it_marks():
    """Returning an unmarked copy would let callers accidentally admit stale state."""
    module = _module()
    record = _receipt(module)
    original = copy.deepcopy(record)

    returned = module.replay(record, lambda cmd: (0, "ok"))

    assert returned is record
    assert original["evidence"][0].get("status") is None
    assert record["evidence"][0]["status"] == "replayed"


def test_module_docstring_names_research_sources_and_counters():
    """The engine port needs the source and the measure, not an orphaned utility."""
    module = _module()
    doc = module.__doc__ or ""

    assert "sl-q15.md" in doc
    assert "HSC-Bench" in doc
    assert "Scrouting" in doc
    for name in (
        "receipts_built",
        "evidence_replayed",
        "false_evidence_refused",
        "claims_moved_to_unknowns",
        "repeated_first_actions_refused",
    ):
        assert name in doc


def test_continuation_names_each_rediscovery_kind():
    """Ignoring receipt state or earlier trace entries would hide repeated work."""
    module = _module()
    module.reset_counters()
    record = _receipt(module, failed=["run the flaky integration suite"])
    actions = [
        {"kind": "read", "target": "parser tests"},
        {"kind": "write", "target": "superleader/takeover.py"},
        {"kind": "write", "target": "superleader/takeover.py"},
        {"kind": "decide", "target": "keep the existing parser API"},
        {"kind": "command", "target": "run the flaky integration suite"},
    ]

    assert module.continuation(record, actions) == [
        {"action": "parser tests", "kind": "read", "verdict": "reread_path"},
        {
            "action": "superleader/takeover.py",
            "kind": "write",
            "verdict": "continued",
        },
        {
            "action": "superleader/takeover.py",
            "kind": "write",
            "verdict": "repeated_write",
        },
        {
            "action": "keep the existing parser API",
            "kind": "decide",
            "verdict": "reopened_decision",
        },
        {
            "action": "run the flaky integration suite",
            "kind": "command",
            "verdict": "redone_failed_attempt",
        },
    ]
    assert module.counters["rediscovery_refused"] == 4


def test_resume_refuses_a_rediscovering_first_action():
    """Returning the legacy generic refusal would lose the trace verdict."""
    module = _module()
    module.reset_counters()
    record = _receipt(module, failed=["run the flaky integration suite"])
    actions = [
        {"kind": "read", "target": "parser tests"},
        {"kind": "write", "target": "superleader/takeover.py"},
        {"kind": "write", "target": "superleader/takeover.py"},
        {"kind": "decide", "target": "keep the existing parser API"},
        {"kind": "command", "target": "run the flaky integration suite"},
    ]

    assert module.resume(record, "read the parser tests", actions) == (
        False,
        "reread_path",
    )
    assert record["rediscovery"][0]["verdict"] == "reread_path"
    assert "first_action" not in record


def test_resume_without_actions_keeps_its_current_verdicts():
    """Routing two-argument calls through trace verdicts would break legacy callers."""
    module = _module()
    module.reset_counters()
    record = _receipt(module)

    assert module.resume(record, "read the parser tests") == (
        False,
        "repeated_first_action",
    )
    assert module.resume(record, "write a new parser adapter") == (True, "resumed")
    assert record["first_action"] == "write a new parser adapter"
