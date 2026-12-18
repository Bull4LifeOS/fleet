"""K12 SECOND-ATTEMPT: failed rows get a clean second try, judged by checks.

RED-FIRST: on fleet main ``superleader.attempts`` does not exist, so these
behavior tests fail at ``_module``. On the branch, a failed first candidate is
filtered out before picking and an all-failing pool abstains with both checks.
"""

try:
    from superleader import attempts
except ImportError:  # keep the red-first run a test failure, not a collection error
    attempts = None


def _module():
    assert attempts is not None, "K12 attempts module must exist"
    return attempts


def _candidate(candidate_id, check_passed, public_pass_rate, changed_lines, check=""):
    candidate = {
        "id": candidate_id,
        "check_passed": check_passed,
        "public_pass_rate": public_pass_rate,
        "changed_lines": changed_lines,
    }
    if check:
        candidate["check"] = check
    return candidate


def test_plan_buys_a_second_attempt_only_when_the_last_attempt_failed():
    """Ignoring history order would buy retries after a recovered row."""
    module = _module()
    module.reset_counters()

    assert module.plan([]) == 1
    assert module.plan([{"check_passed": True}]) == 1
    assert module.plan([{"check_passed": False}, {"check_passed": True}]) == 1
    assert module.plan([{"check_passed": True}, {"check_passed": False}]) == 2
    assert module.counters["pools_1"] == 3
    assert module.counters["pools_2"] == 1


def test_brief_carries_only_the_row_brief_and_previous_diagnosis():
    """Serializing the whole row would leak the anchored failed transcript."""
    module = _module()
    row = {
        "id": "row-1",
        "brief": "Repair the parser.\nRun its check.",
        "transcript": "FAILED ATTEMPT TRANSCRIPT: anchored reasoning",
    }
    original = dict(row)

    result = module.brief(row, "first: test_parser exited 1")

    assert result == (
        "Repair the parser.\nRun its check.\n"
        "Previous pool diagnosis: first: test_parser exited 1"
    )
    assert "FAILED ATTEMPT TRANSCRIPT" not in result
    assert "anchored reasoning" not in result
    assert row == original


def test_brief_accepts_an_abstain_record_and_omits_an_empty_diagnosis():
    """A picker result must feed the next clean brief without reformatting it."""
    module = _module()
    row = {"brief": "Repair the parser.", "transcript": "do not copy"}

    clean = module.brief(row, {"abstain": True, "diagnosis": "first: check failed"})

    assert clean == "Repair the parser.\nPrevious pool diagnosis: first: check failed"
    assert module.brief(row, "") == "Repair the parser."
    assert module.brief(row, None) == "Repair the parser."


def test_red_first_failed_first_candidate_cannot_beat_passing_second_candidate():
    """Judging before filtering would let the higher-scoring failed patch win."""
    module = _module()
    module.reset_counters()
    first = _candidate("first", False, 1.0, 500, "test_parser: exited 1")
    second = _candidate("second", True, 0.5, 20, "test_parser: passed")

    picked = module.pick([first, second])

    assert picked is second
    assert picked["id"] == "second"
    assert module.counters["picks"] == 1
    assert module.counters["abstains"] == 0
    assert module.counters["second_attempt_passed"] == 1


def test_red_first_all_failing_pool_abstains_with_both_failing_checks():
    """Forcing a winner would discard the diagnosis needed by the next pool."""
    module = _module()
    module.reset_counters()
    first = _candidate("first", False, 0.9, 100, "test_parser: wrong token")
    second = _candidate("second", False, 0.8, 80, "test_parser: missing branch")

    picked = module.pick([first, second])

    assert picked["abstain"] is True
    assert set(picked) == {"abstain", "diagnosis"}
    diagnosis = picked["diagnosis"]
    assert "first" in diagnosis
    assert "second" in diagnosis
    assert "wrong token" in diagnosis
    assert "missing branch" in diagnosis
    assert module.counters["picks"] == 0
    assert module.counters["abstains"] == 1
    assert module.counters["second_attempt_passed"] == 0


def test_pick_filters_every_failed_candidate_before_comparing_rates():
    """A failed high-rate candidate must not outrank either passing patch."""
    module = _module()
    failed = _candidate("failed", False, 1.0, 1)
    low = _candidate("low", True, 0.4, 100)
    high = _candidate("high", True, 0.7, 200)

    assert module.pick([failed, low, high])["id"] == "high"


def test_pick_uses_public_pass_rate_before_patch_size():
    """Reversing the ranking would prefer a smaller but less proven patch."""
    module = _module()
    small = _candidate("small", True, 0.60, 2)
    proven = _candidate("proven", True, 0.75, 200)

    assert module.pick([small, proven])["id"] == "proven"


def test_pick_breaks_equal_public_rates_by_fewest_changed_lines():
    """Ignoring the tie-break would retain the needlessly larger patch."""
    module = _module()
    large = _candidate("large", True, 0.75, 200)
    small = _candidate("small", True, 0.75, 2)

    assert module.pick([large, small])["id"] == "small"


def test_pick_treats_a_missing_or_non_boolean_check_as_not_passed():
    """Truthy or absent check evidence cannot be allowed through the filter."""
    module = _module()
    missing = _candidate("missing", None, 1.0, 1)
    del missing["check_passed"]
    truthy = _candidate("truthy", 1, 0.9, 1)
    passed = _candidate("passed", True, 0.1, 100)

    assert module.pick([missing, truthy, passed])["id"] == "passed"


def test_empty_pool_abstains_with_a_reusable_diagnosis():
    """An empty candidate list has no defensible winner either."""
    module = _module()

    picked = module.pick([])

    assert picked["abstain"] is True
    assert "no candidates" in picked["diagnosis"]


def test_counters_measure_all_pool_outcomes_and_reset_cleanly():
    """Each requested measure must move once for its own pool outcome."""
    module = _module()
    module.reset_counters()
    assert module.counters == {
        "pools_1": 0,
        "pools_2": 0,
        "picks": 0,
        "abstains": 0,
        "second_attempt_passed": 0,
    }

    module.plan([])
    module.plan([{"check_passed": False}])
    module.pick([_candidate("only", True, 0.5, 1)])
    module.pick([
        _candidate("first", False, 0.9, 10),
        _candidate("second", True, 0.5, 2),
    ])
    module.pick([_candidate("failed", False, 0.1, 10)])

    assert module.counters == {
        "pools_1": 1,
        "pools_2": 1,
        "picks": 2,
        "abstains": 1,
        "second_attempt_passed": 1,
    }
    module.reset_counters()
    assert set(module.counters.values()) == {0}


def test_module_docstring_names_research_source_and_counters():
    """The porting reader needs the mechanism's evidence and measure in place."""
    module = _module()
    doc = module.__doc__ or ""

    assert "sl-q19" in doc
    assert "2612.05399" in doc
    for name in ("pools_1", "pools_2", "picks", "abstains", "second_attempt_passed"):
        assert name in doc
