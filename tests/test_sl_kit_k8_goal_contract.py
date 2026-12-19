"""K8: hand-offs need executable, two-sided, tamper-evident goal contracts."""

import copy
import importlib

from superleader import handoff


def _module():
    """Import lazily so the red-first test reaches the legacy handoff assertion."""
    return importlib.import_module("superleader.goal_contract")


def _predicate(cmd="check", expect=0):
    """Return a small executable predicate record; no command is run by these tests."""
    return {"cmd": cmd, "expect": expect}


def _contract(goal_contract, items=None, predicates=None):
    """Return a valid two-atom contract with distinct positive and negative controls."""
    if items is None:
        items = ["first check passes", "second check passes"]
    if predicates is None:
        predicates = [_predicate("first"), _predicate("second")]
    return goal_contract.contract(
        items,
        predicates,
        known_good=_predicate("good"),
        known_bad=_predicate("bad"),
    )


def _base():
    """The known-bad control fails on the untouched base."""
    return {"known_bad": False}


def _tip():
    """Both goal atoms and the known-good control pass on finished work."""
    return {"atom-1": True, "atom-2": True, "known_good": True}


def test_verb_only_done_when_passes_legacy_handoff_but_admit_refuses():
    """Removing the no-predicate gate admits the exact weak handoff from the brief."""
    text = handoff.build(
        "intent with enough detail",
        None,
        "the board has been checked",
        "superleader/handoff.py",
        "python3 -m pytest -q",
    )
    assert "DONE WHEN: the board has been checked" in text

    goal_contract = _module()
    goal_contract.reset_counters()
    contract = goal_contract.contract(
        "the board has been checked",
        [None],
        known_good=_predicate("good"),
        known_bad=_predicate("bad"),
    )

    assert goal_contract.admit(contract, _base()) == (False, "no_predicate")
    assert goal_contract.counters()["no_predicate"] == 1
    assert goal_contract.counters()["admitted"] == 0


def test_known_bad_control_passing_on_base_is_vacuous():
    """Ignoring the negative control admits a check that proves nothing."""
    goal_contract = _module()
    goal_contract.reset_counters()

    assert goal_contract.admit(
        _contract(goal_contract), {"known_bad": True}
    ) == (False, "vacuous_control")
    assert goal_contract.counters()["vacuous_control"] == 1
    assert goal_contract.counters()["admitted"] == 0


def test_admit_accepts_predicates_and_a_failing_known_bad_control():
    """Rejecting valid two-sided evidence would prevent dispatch of real work."""
    goal_contract = _module()
    goal_contract.reset_counters()
    contract = _contract(goal_contract)

    assert goal_contract.admit(contract, _base()) == (True, "admitted")
    assert goal_contract.counters()["admitted"] == 1


def test_contract_binds_each_done_when_item_by_position():
    """Dropping or reordering atoms breaks the one-predicate-per-goal requirement."""
    goal_contract = _module()
    contract = goal_contract.contract(
        ["first check passes", "second check passes"],
        {"atom-1": _predicate("first"), 1: _predicate("second")},
        known_good=_predicate("good"),
        known_bad=_predicate("bad"),
    )

    assert [atom["id"] for atom in contract["atoms"]] == ["atom-1", "atom-2"]
    assert [atom["predicate"]["cmd"] for atom in contract["atoms"]] == [
        "first", "second"
    ]
    assert [atom["done_when"] for atom in contract["atoms"]] == [
        "first check passes", "second check passes"
    ]


def test_freeze_is_stable_and_verify_refuses_edited_predicates():
    """Hashing only descriptions, or not comparing it, lets builders move the goalposts."""
    goal_contract = _module()
    goal_contract.reset_counters()
    contract = _contract(goal_contract)
    frozen = goal_contract.freeze(contract)
    same_content = copy.deepcopy(contract)
    assert goal_contract.freeze(same_content) == frozen
    assert len(frozen) == 64

    contract["atoms"][0]["predicate"]["expect"] = 1
    assert goal_contract.verify(contract, frozen, _base(), _tip()) == (
        False, "edited_after_freeze"
    )
    assert goal_contract.counters()["edited_after_freeze"] == 1
    assert goal_contract.counters()["verified"] == 0


def test_verify_requires_every_atom_to_pass_on_tip():
    """Accepting an average or first passing atom would make partial work a success."""
    goal_contract = _module()
    goal_contract.reset_counters()
    contract = _contract(goal_contract)
    frozen = goal_contract.freeze(contract)
    tip = _tip()
    tip["atom-2"] = False

    assert goal_contract.verify(contract, frozen, _base(), tip) == (
        False, "atom_failed"
    )
    assert goal_contract.counters()["atom_failed"] == 1


def test_verify_requires_known_good_control_on_finished_work():
    """Skipping the positive control closes work whose reference behavior is broken."""
    goal_contract = _module()
    goal_contract.reset_counters()
    contract = _contract(goal_contract)
    frozen = goal_contract.freeze(contract)
    tip = _tip()
    tip["known_good"] = False

    assert goal_contract.verify(contract, frozen, _base(), tip) == (
        False, "known_good_failed"
    )
    assert goal_contract.counters()["known_good_failed"] == 1


def test_verify_rechecks_the_negative_control_and_accepts_valid_evidence():
    """Trusting dispatch alone would let landing use different base evidence."""
    goal_contract = _module()
    goal_contract.reset_counters()
    contract = _contract(goal_contract)
    frozen = goal_contract.freeze(contract)

    assert goal_contract.verify(contract, frozen, {"known_bad": True}, _tip()) == (
        False, "vacuous_control"
    )
    assert goal_contract.verify(contract, frozen, _base(), _tip()) == (True, "verified")
    assert goal_contract.counters()["verified"] == 1


def test_returncode_receipts_are_matched_to_each_expectation():
    """Treating every integer as truthy would make a failing exit code pass."""
    goal_contract = _module()
    contract = _contract(goal_contract)
    frozen = goal_contract.freeze(contract)

    assert goal_contract.verify(
        contract,
        frozen,
        {"known_bad": {"returncode": 1}},
        {
            "atom-1": {"returncode": 0},
            "atom-2": {"returncode": 0},
            "known_good": {"returncode": 0},
        },
    ) == (True, "verified")
    assert goal_contract.admit(contract, {"known_bad": {"returncode": 0}}) == (
        False, "vacuous_control"
    )


def test_missing_or_malformed_negative_control_is_not_failing_evidence():
    """Defaulting absent evidence to failure would admit an unmeasured base control."""
    goal_contract = _module()
    goal_contract.reset_counters()
    contract = _contract(goal_contract)
    receipts = [None, {"passed": 1}, {"returncode": True}]

    assert goal_contract.admit(contract, {}) == (False, "vacuous_control")
    for receipt in receipts:
        assert goal_contract.admit(contract, {"known_bad": receipt}) == (
            False, "vacuous_control"
        )
    assert goal_contract.counters()["vacuous_control"] == 4
    assert goal_contract.counters()["admitted"] == 0


def test_missing_or_malformed_tip_receipts_fail_closed():
    """Truthiness coercions would turn malformed atom and positive-control receipts green."""
    goal_contract = _module()
    contract = _contract(goal_contract)
    frozen = goal_contract.freeze(contract)
    receipts = [None, {"passed": 1}, {"returncode": True}]

    for key, reason in (("atom-1", "atom_failed"), ("known_good", "known_good_failed")):
        assert goal_contract.verify(contract, frozen, _base(), {
            other: value for other, value in _tip().items() if other != key
        }) == (False, reason)
        for receipt in receipts:
            tip = _tip()
            tip[key] = receipt
            assert goal_contract.verify(contract, frozen, _base(), tip) == (
                False, reason
            )


def test_handoff_attaches_and_parses_contract_but_legacy_shape_is_unchanged():
    """Failing to serialize the contract detaches admission from the handed-off goal."""
    goal_contract = _module()
    contract = _contract(goal_contract)
    fields = {
        "intent": "intent with enough detail",
        "open_rows": None,
        "done_when": ["first check passes", "second check passes"],
        "files": ["superleader/handoff.py"],
        "check": "python3 -m pytest -q",
    }

    legacy = handoff.build(**fields)
    assert "GOAL CONTRACT:" not in legacy
    assert set(handoff.parse(legacy)) == {
        "intent", "open_rows", "done_when", "files", "check"
    }

    attached = handoff.build(contract=contract, **fields)
    assert "GOAL CONTRACT:" in attached
    parsed = handoff.parse(attached)
    assert parsed["contract"] == contract
    assert parsed["goal_contract"] == contract
    assert parsed["files"] == fields["files"]
    assert parsed["done_when"] == fields["done_when"]


def test_legacy_files_that_start_with_goal_contract_text_are_not_an_attachment():
    """Consuming the marker before CHECK changes legacy input when no contract exists."""
    fields = {
        "intent": "intent with enough detail",
        "open_rows": None,
        "done_when": "the board has been checked",
        "files": "GOAL CONTRACT: notes about the goal",
        "check": "python3 -m pytest -q",
    }

    parsed = handoff.parse(handoff.build(**fields))

    assert parsed["files"] == fields["files"]
    assert "contract" not in parsed


def test_counter_snapshot_is_independent_and_reset_starts_a_new_window():
    """Mutable snapshots or missing zero reasons would corrupt the exposed measure."""
    goal_contract = _module()
    goal_contract.reset_counters()
    expected = {
        "admitted": 0,
        "verified": 0,
        "no_predicate": 0,
        "vacuous_control": 0,
        "edited_after_freeze": 0,
        "atom_failed": 0,
        "known_good_failed": 0,
    }
    assert goal_contract.counters() == expected

    snapshot = goal_contract.counters()
    snapshot["admitted"] = 99
    assert goal_contract.counters()["admitted"] == 0
    goal_contract.admit(_contract(goal_contract), _base())
    assert goal_contract.counters()["admitted"] == 1
    goal_contract.reset_counters()
    assert goal_contract.counters() == expected


def test_admit_refuses_a_predicate_dict_that_names_no_expectation():
    """A predicate without an expected outcome cannot be judged, so it is no evidence."""
    goal_contract = _module()
    goal_contract.reset_counters()
    contract = goal_contract.contract(
        ["first check passes"],
        [{"cmd": "first"}],
        known_good=_predicate("good"),
        known_bad=_predicate("bad"),
    )

    assert goal_contract.admit(contract, _base()) == (False, "no_predicate")
    assert goal_contract.counters()["no_predicate"] == 1
    assert goal_contract.counters()["admitted"] == 0


def test_admit_refuses_a_contract_that_names_no_known_good_control():
    """Without a positive control, landing could never prove the reference still passes."""
    goal_contract = _module()
    goal_contract.reset_counters()
    contract = goal_contract.contract(
        ["first check passes"],
        [_predicate("first")],
        known_bad=_predicate("bad"),
    )

    assert goal_contract.admit(contract, _base()) == (False, "vacuous_control")
    assert goal_contract.counters()["vacuous_control"] == 1
    assert goal_contract.counters()["admitted"] == 0
