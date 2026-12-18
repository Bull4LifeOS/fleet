"""K5: every written rule keeps an executable check, both fixtures, and a guarded ablation."""

import copy
import importlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
C07 = ROOT / "evals" / "cases" / "c07-idle-open-rows.json"


def _module():
    """Import lazily so the red-first failure is a missing-module failure on main."""
    return importlib.import_module("superleader.rule_ledger")


def _check(result):
    """A rule's executable check: called with the frozen case's input, returns a verdict."""
    return lambda *args, **kwargs: result


def _idle_check(*args, **kwargs):
    """Refuse a live idle seat with open rows, the shape zombie.gate decides on."""
    record = args[0] if args else {}
    if record.get("open_rows"):
        return ("refuse", "idle with %s open rows" % record["open_rows"])
    return True


def _raising_check(exc):
    """A check that raises; a ledger records it instead of crashing the trial."""
    def check(*args, **kwargs):
        raise exc
    return check


def _case(case_id, expect, base=None, args=None):
    """One frozen gate case, shaped like evals/cases/*.json."""
    case = {
        "id": case_id,
        "kind": "gate",
        "input": {"args": args if args is not None else [], "kwargs": {}},
        "expect": expect,
    }
    if base is not None:
        case["base"] = base
    return case


def _rule(rule_ledger, **overrides):
    """A complete rule record: an input-driven check plus both fixtures."""
    record = rule_ledger.rule(
        "r-c07-idle",
        _idle_check,
        _case("good", "pass", args=[{"open_rows": 0}]),
        _case("bad", "refuse", args=[{"open_rows": 3}]),
    )
    record.update(overrides)
    return record


def test_rule_with_no_known_bad_fixture_is_refused():
    """Red-first: a rule naming no known-bad fixture never enters the ledger."""
    rule_ledger = _module()
    rule_ledger.reset_counters()
    record = _rule(rule_ledger)
    record.pop("known_bad")
    assert rule_ledger.register(record) == (False, "no_known_bad")
    assert rule_ledger.counters()["no_known_bad"] == 1


def test_rule_with_no_check_is_refused():
    """A written rule with nothing executable behind it is not a rule."""
    rule_ledger = _module()
    rule_ledger.reset_counters()
    record = _rule(rule_ledger)
    record["check"] = None
    assert rule_ledger.register(record) == (False, "no_check")
    assert rule_ledger.counters()["no_check"] == 1


def test_rule_with_no_known_good_fixture_is_refused():
    """A rule needs its passing fixture too, or nothing proves it is not over-broad."""
    rule_ledger = _module()
    rule_ledger.reset_counters()
    record = _rule(rule_ledger)
    record.pop("known_good")
    assert rule_ledger.register(record) == (False, "no_known_good")
    assert rule_ledger.counters()["no_known_good"] == 1


def test_complete_rule_is_registered():
    """A rule naming a check and both fixtures is admitted once."""
    rule_ledger = _module()
    rule_ledger.reset_counters()
    assert rule_ledger.register(_rule(rule_ledger)) == (True, "registered")
    assert rule_ledger.counters()["registered"] == 1


def test_register_runs_both_fixtures_and_counts_them():
    """Admission executes both fixtures through the trial's own case runner."""
    rule_ledger = _module()
    rule_ledger.reset_counters()
    rule_ledger.register(_rule(rule_ledger))
    assert rule_ledger.counters()["fixture_checks"] == 2


def test_rule_whose_check_passes_its_known_bad_fixture_is_refused():
    """A check that does not refuse its own known-bad case is vacuous, not a rule."""
    rule_ledger = _module()
    rule_ledger.reset_counters()
    record = _rule(rule_ledger, check=_check(True))
    assert rule_ledger.register(record) == (False, "vacuous_known_bad")
    assert rule_ledger.counters()["vacuous_known_bad"] == 1


def test_rule_whose_check_refuses_its_known_good_fixture_is_refused():
    """A check that refuses its own passing fixture is over-broad at the door."""
    rule_ledger = _module()
    rule_ledger.reset_counters()
    record = _rule(rule_ledger, check=_check(("refuse", "over-broad")))
    assert rule_ledger.register(record) == (False, "over_broad")
    assert rule_ledger.counters()["over_broad"] == 1


def test_rule_whose_check_errors_on_a_fixture_is_refused():
    """A check that raises on its own fixtures is not executable in fact."""
    rule_ledger = _module()
    rule_ledger.reset_counters()
    record = _rule(rule_ledger, check=_raising_check(RuntimeError("boom")))
    assert rule_ledger.register(record) == (False, "check_error")
    assert rule_ledger.counters()["check_error"] == 1


def test_rule_builder_deep_copies_fixtures_and_cases():
    """Later caller mutations cannot silently rewrite a built rule."""
    rule_ledger = _module()
    good = _case("good", "pass")
    bad = _case("bad", "refuse")
    cases = [_case("held-out", "refuse")]
    record = rule_ledger.rule("r", _check(True), good, bad, cases=cases)
    good["expect"] = "refuse"
    bad["input"]["args"].append("edited")
    cases[0]["expect"] = "pass"
    assert record["known_good"]["expect"] == "pass"
    assert record["known_bad"]["input"]["args"] == []
    assert record["cases"][0]["expect"] == "refuse"


def test_verdict_status_pair_and_string_refuse():
    """The exam runner's forms: a ("refuse", reason) pair and a non-empty string refuse."""
    rule_ledger = _module()
    rule_ledger.reset_counters()
    pair = rule_ledger.trial(
        _rule(rule_ledger, check=_check(("refuse", "idle with 3 open rows"))),
        [_case("bad", "refuse")],
    )
    assert pair["per_case"][0]["with_rule"] == {
        "refused": True, "reason": "idle with 3 open rows",
    }
    assert pair["harm_prevented"] == 1
    text = rule_ledger.trial(
        _rule(rule_ledger, check=_check("quota exceeded")),
        [_case("bad", "refuse")],
    )
    assert text["per_case"][0]["with_rule"]["refused"] is True
    assert text["per_case"][0]["with_rule"]["reason"] == "quota exceeded"


def test_verdict_bool_and_dict_forms_pass():
    """A True check and a {"passed": True} receipt both mean no refusal."""
    rule_ledger = _module()
    rule_ledger.reset_counters()
    for result in (True, {"passed": True, "reason": "fine"}):
        receipt = rule_ledger.trial(
            _rule(rule_ledger, check=_check(result)), [_case("good", "pass")]
        )
        assert receipt["per_case"][0]["with_rule"]["refused"] is False
        assert receipt["false_refusals"] == 0
        assert receipt["harm_prevented"] == 0


def test_verdict_problem_list_refuses_with_first_item_as_reason():
    """A non-empty list of problems refuses; its first item is the reason."""
    rule_ledger = _module()
    rule_ledger.reset_counters()
    receipt = rule_ledger.trial(
        _rule(rule_ledger, check=_check(["idle with 3 open rows", "no heartbeat"])),
        [_case("bad", "refuse")],
    )
    assert receipt["per_case"][0]["with_rule"] == {
        "refused": True, "reason": "idle with 3 open rows",
    }


def test_trial_records_harm_prevented_false_refusals_and_cost():
    """One receipt records the four trial fields the research file names."""
    rule_ledger = _module()
    rule_ledger.reset_counters()
    receipt = rule_ledger.trial(
        _rule(rule_ledger),
        [
            _case("bad", "refuse", args=[{"open_rows": 3}]),
            _case("good", "pass", args=[{"open_rows": 0}]),
        ],
    )
    assert receipt["rule"] == "r-c07-idle"
    assert receipt["cases"] == 2
    assert receipt["harm_prevented"] == 1
    assert receipt["false_refusals"] == 0
    assert receipt["cost"] == 2
    assert receipt["outcome"] == "prevents_harm"
    assert receipt["with_rule"] == {"refused": 1, "passed": 1}
    assert receipt["without_rule"] == {"refused": 0, "passed": 2}


def test_trial_counts_a_false_refusal_on_a_passing_case():
    """A check that refuses good work is recorded as a false refusal, never hidden."""
    rule_ledger = _module()
    rule_ledger.reset_counters()
    receipt = rule_ledger.trial(
        _rule(rule_ledger, check=_check(("refuse", "over-broad"))),
        [_case("good", "pass")],
    )
    assert receipt["false_refusals"] == 1
    assert receipt["harm_prevented"] == 0
    assert receipt["outcome"] == "no_harm"
    assert receipt["prunable"] is True


def test_declared_cost_replaces_the_execution_count():
    """A rule may declare its own cost; the receipt keeps it instead of counting runs."""
    rule_ledger = _module()
    rule_ledger.reset_counters()
    receipt = rule_ledger.trial(
        _rule(rule_ledger, cost=12.5), [_case("bad", "refuse")]
    )
    assert receipt["cost"] == 12.5


def test_without_rule_arm_reads_the_declared_base():
    """A case declaring base "refuse" is already refused without the rule."""
    rule_ledger = _module()
    rule_ledger.reset_counters()
    receipt = rule_ledger.trial(
        _rule(rule_ledger),
        [_case("bad", "refuse", base="refuse", args=[{"open_rows": 3}])],
    )
    assert receipt["without_rule"] == {"refused": 1, "passed": 0}
    assert receipt["per_case"][0]["harm_if_pruned"] is False
    assert receipt["harm_prevented"] == 1


def test_trial_does_not_run_broken_checks_as_a_crash():
    """A raising check is recorded as an error case, not an exception in the trial."""
    rule_ledger = _module()
    rule_ledger.reset_counters()
    receipt = rule_ledger.trial(
        _rule(rule_ledger, check=_raising_check(RuntimeError("boom"))),
        [_case("bad", "refuse")],
    )
    assert receipt["errors"] == 1
    assert receipt["per_case"][0]["error"] == "RuntimeError: boom"
    assert receipt["harm_prevented"] == 0


def test_value_error_from_a_check_refuses_like_the_exam_runner():
    """The exam runner treats a ValueError as a refusal; the ledger does the same."""
    rule_ledger = _module()
    rule_ledger.reset_counters()
    receipt = rule_ledger.trial(
        _rule(rule_ledger, check=_raising_check(ValueError("bad input"))),
        [_case("bad", "refuse")],
    )
    assert receipt["errors"] == 0
    assert receipt["per_case"][0]["with_rule"] == {
        "refused": True, "reason": "ValueError: bad input",
    }


def test_gate_spec_check_replays_a_real_frozen_case():
    """A {"module", "function"} spec runs the kit's own gate the way the exam runner does."""
    rule_ledger = _module()
    rule_ledger.reset_counters()
    case = json.loads(C07.read_text())
    receipt = rule_ledger.trial(
        _rule(rule_ledger, check={"module": "zombie", "function": "gate"}),
        [case],
    )
    assert receipt["cases"] == 1
    assert receipt["harm_prevented"] == 1
    assert "idle" in receipt["per_case"][0]["with_rule"]["reason"]


def test_trial_is_frozen_against_later_caller_mutation():
    """The receipt deep-copies its cases: later edits change neither arm's evidence."""
    rule_ledger = _module()
    rule_ledger.reset_counters()
    cases = [_case("bad", "refuse", args=[{"open_rows": 3}])]
    receipt = rule_ledger.trial(_rule(rule_ledger), cases)
    cases[0]["expect"] = "pass"
    cases[0]["base"] = "refuse"
    assert cases[0] is not receipt["per_case"][0]
    assert receipt["per_case"][0]["expect"] == "refuse"
    assert receipt["harm_prevented"] == 1
    assert receipt["harm_if_pruned"] == 1


def test_trial_loads_frozen_case_files_by_path():
    """Cases may be given as dicts or as paths to evals/cases/*.json files."""
    rule_ledger = _module()
    rule_ledger.reset_counters()
    receipt = rule_ledger.trial(
        _rule(rule_ledger, check={"module": "zombie", "function": "gate"}),
        [str(C07), Path(C07)],
    )
    assert receipt["cases"] == 2
    assert receipt["harm_prevented"] == 2


def test_case_with_no_expectation_is_run_but_never_classified():
    """A frozen case without an expect is executed and recorded, never silently scored."""
    rule_ledger = _module()
    rule_ledger.reset_counters()
    receipt = rule_ledger.trial(
        _rule(rule_ledger), [_case("mystery", None, args=[{"open_rows": 3}])]
    )
    assert receipt["cases"] == 1
    assert receipt["harm_prevented"] == 0
    assert receipt["false_refusals"] == 0
    entry = receipt["per_case"][0]
    assert "harm_prevented" not in entry and "false_refusal" not in entry
    assert entry["with_rule"]["refused"] is True


def test_prune_ok_is_false_while_the_rule_prevents_harm():
    """A rule that prevents harm is kept even with no headline gain."""
    rule_ledger = _module()
    rule_ledger.reset_counters()
    record = _rule(rule_ledger, cases=[_case("held-out", "refuse")])
    assert rule_ledger.prune_ok(record) is False
    assert rule_ledger.counters()["retained"] == 1
    assert rule_ledger.counters()["pruned"] == 0


def test_prune_ok_falls_back_to_the_two_fixtures():
    """With no held-out cases the known-bad fixture alone decides the pruning."""
    rule_ledger = _module()
    rule_ledger.reset_counters()
    assert rule_ledger.prune_ok(_rule(rule_ledger)) is False


def test_prune_ok_is_true_when_without_rule_loses_nothing():
    """When every case the rule covers is already refused without it, pruning costs nothing."""
    rule_ledger = _module()
    rule_ledger.reset_counters()
    record = _rule(
        rule_ledger,
        cases=[_case("redundant", "refuse", base="refuse")],
    )
    assert rule_ledger.prune_ok(record) is True
    assert rule_ledger.counters()["pruned"] == 1
    assert rule_ledger.counters()["retained"] == 0


def test_counters_snapshot_and_reset_are_independent():
    """The measure is an independent snapshot; reset opens a new window."""
    rule_ledger = _module()
    rule_ledger.reset_counters()
    rule_ledger.register(_rule(rule_ledger))
    rule_ledger.trial(
        _rule(rule_ledger), [_case("bad", "refuse", args=[{"open_rows": 3}])]
    )
    snapshot = rule_ledger.counters()
    assert snapshot["registered"] == 1
    assert snapshot["trials"] == 1
    assert snapshot["cases_run"] == 1
    assert snapshot["harm_prevented"] == 1
    snapshot["trials"] = 99
    rule_ledger.reset_counters()
    assert rule_ledger.counters()["trials"] == 0
    assert rule_ledger.counters()["registered"] == 0


def test_trial_on_no_cases_records_an_empty_receipt():
    """An empty frozen set is a valid trial: nothing run, nothing prevented."""
    rule_ledger = _module()
    rule_ledger.reset_counters()
    receipt = rule_ledger.trial(_rule(rule_ledger), [])
    assert receipt["cases"] == 0
    assert receipt["cost"] == 0
    assert receipt["outcome"] == "no_harm"
    assert receipt["prunable"] is True


def test_trial_mutating_inputs_never_edits_the_rule_record():
    """The trial never rewrites the rule it measures."""
    rule_ledger = _module()
    rule_ledger.reset_counters()
    record = _rule(rule_ledger)
    before = copy.deepcopy(record)
    rule_ledger.trial(record, [_case("bad", "refuse")])
    assert record == before


def test_retire_ok_refuses_an_incident_only_rule_and_admits_one_read_on_unseen_weeks():
    """Retirement fails without a later-week refusal, not merely an incident replay."""
    rule_ledger = _module()
    rule_ledger.reset_counters()
    incident = _case("incident", "refuse", args=[{"open_rows": 3}])
    incident["week"] = "2026-W50"
    record = _rule(rule_ledger, written_week="2026-W50")

    incident_only = rule_ledger.retire_ok(record, [incident])
    assert set(incident_only) == {"rule", "door", "unseen_cases", "retire", "why"}
    assert incident_only["rule"] == "r-c07-idle"
    assert incident_only["door"] == "registered"
    assert incident_only["unseen_cases"] == 1
    assert incident_only["retire"] is False
    assert "unseen-week read" in incident_only["why"]

    later = _case("later-known-bad", "refuse", args=[{"open_rows": 2}])
    later["week"] = "2026-W51"
    unseen = rule_ledger.retire_ok(record, [incident, later])
    assert unseen["door"] == "registered"
    assert unseen["unseen_cases"] == 2
    assert unseen["retire"] is True


def test_preamble_size_reports_the_loaded_layer_against_its_stated_budget():
    """The retro sees real line/byte counts and either budget overflow blocks within."""
    rule_ledger = _module()
    base = "\n".join(["x"] * 45)
    over_bytes = base + "x" * (30000 - len(base.encode("utf-8")))
    under_bytes = base + "x" * (20000 - len(base.encode("utf-8")))

    assert rule_ledger.preamble_size(over_bytes) == {
        "lines": 45, "bytes": 30000, "within": False,
    }
    assert rule_ledger.preamble_size(under_bytes) == {
        "lines": 45, "bytes": 20000, "within": True,
    }

    over_lines = "\n".join(["x"] * 201)
    assert rule_ledger.preamble_size(over_lines) == {
        "lines": 201, "bytes": 401, "within": False,
    }