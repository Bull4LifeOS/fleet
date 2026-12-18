"""STUDY note and behavior tests for SL-C Q10 key cooldown.

ASKS: Add only superleader/key_cooldown.py and this test. Split transient and
hard failures, cool exact key+model pairs with caller-supplied windows, require
a restore probe rather than wall-clock expiry, rank candidates, and expose four
recovery counters. Keep the module stdlib-only, caller-owned, and free of I/O.

BEST: docs/research/sl-q10.md:190-197 takes first class-scoped, per-key
cooldown with a restore probe. Sources 1 and 9 require immediate restoration
after a task-shaped probe; source 2 limits transient blast radius to the exact
key+model id and hard blast radius to one key; source 8 separates 429/408 and
timeout/connection failures from 401/404; source 10 makes recovery measurable.
Existing retry.call remains the sole owner of in-call exponential backoff.

DATA: The initial repository search found no key_cooldown module or probe/cooldown
store. superleader/retry.py:33-80 retries only within one call and its MAX_DELAY
is unrelated. The untouched baseline was 6549 passed, 4 skipped, 870 xfailed.
The pre-existing opencode.json modification is outside this row.

PLAN: Capture an absent-module red with the four tests named by the brief and
focused edge-case tests; implement the smallest complete plain-dict store; run
the row check and full suite; independently re-read the diff against every DONE
WHEN line, then commit only the two named files.

DONE-10/10: classify handles every named status/exception and rejects others;
transient failures never bleed across key or model; hard failures affect only
one key; elapsed pairs await a probe rather than becoming ready; probe success
restores immediately and probe failure reapplies the caller's window; ordering
is ready/probe-due/cooling and stable; counters and reset have exact tests; all
public functions have behavior tests; red and green output are quoted; python3
-m pytest -q passes; the committed diff contains only the two named files.
CHECK: python3 -m pytest -q. EXPECT: passed.

DECIDED: A hard record covers every model id for that exact key, while other
keys remain ready. probe_fail reuses the latest caller-supplied window because
its signature has no window argument and the module may invent no quota. Probe
outcomes, not repeated probe_due polls, count as probes run.
"""

import pytest

try:
    from superleader import key_cooldown
except ImportError:  # Keep the absent-module red a test failure, not a collection error.
    key_cooldown = None


@pytest.fixture(autouse=True)
def _isolated_counters():
    """Keep global measurement windows independent without sharing cooldown stores."""
    if key_cooldown is not None:
        key_cooldown.reset_counters()
    yield
    if key_cooldown is not None:
        key_cooldown.reset_counters()


def _module():
    """Return the real module or fail with the missing-deliverable cause."""
    assert key_cooldown is not None, "superleader/key_cooldown.py must exist"
    return key_cooldown


def test_classify_splits_the_two_classes():
    """Treating a dead key like a rate limit would repeat the source-8 failure."""
    module = _module()

    assert module.classify(429) == "transient"
    assert module.classify(408) == "transient"
    assert module.classify(exc=TimeoutError("late")) == "transient"
    assert module.classify(exc=ConnectionError("closed")) == "transient"
    assert module.classify(exc=ConnectionResetError("reset")) == "transient"
    assert module.classify(401) == "hard"
    assert module.classify(404) == "hard"
    assert module.classify(500) is None
    assert module.classify(403) is None
    assert module.classify(exc=ValueError("bad input")) is None
    assert module.classify() is None


def test_cooldown_never_bleeds_across_key_or_model():
    """Prefix/family matching would wrongly cool sibling keys and model ids."""
    module = _module()
    store = {}

    module.fail(store, "key-a", "model-m", "transient", now=100, window=30)

    assert module.ready(store, "key-a", "model-m", now=101) is False
    assert module.ready(store, "key-a", "model-m2", now=101) is True
    assert module.ready(store, "key-b", "model-m", now=101) is True
    assert module.ready(store, "key-a-sibling", "model-m", now=101) is True


def test_hard_failure_cools_only_that_key_across_its_models():
    """A hard refusal must not blacklist another key or a model family."""
    module = _module()
    store = {}

    module.fail(store, "key-a", "model-m", "hard", now=50, window=60)

    assert module.ready(store, "key-a", "model-m", now=51) is False
    assert module.ready(store, "key-a", "model-m2", now=51) is False
    assert module.ready(store, "key-b", "model-m", now=51) is True
    assert module.ready(store, "key-b", "model-m2", now=51) is True


def test_probe_returns_the_key_the_moment_it_answers():
    """Wall-clock restoration would keep a healthy key waiting after its probe."""
    module = _module()
    store = {}
    module.fail(store, "key-a", "model-m", "transient", now=0, window=30)

    assert module.probe_due(store, "key-a", "model-m", now=10) is False
    assert module.probe_due(store, "key-a", "model-m", now=31) is True
    assert module.ready(store, "key-a", "model-m", now=31) is False

    module.probe_ok(store, "key-a", "model-m", now=31)

    assert module.ready(store, "key-a", "model-m", now=31) is True
    assert module.probe_due(store, "key-a", "model-m", now=31) is False


def test_probe_due_opens_at_the_exact_window_boundary_without_auto_restoring():
    """A strict-greater boundary or expiry-based ready flag would skip the probe."""
    module = _module()
    store = {}
    module.fail(store, "key-a", "model-m", "transient", now=5, window=2.5)

    assert module.probe_due(store, "key-a", "model-m", now=7.49) is False
    assert module.probe_due(store, "key-a", "model-m", now=7.5) is True
    assert module.ready(store, "key-a", "model-m", now=1000) is False


def test_probe_failure_recools_only_the_key_with_the_original_window():
    """Dropping the old window would invent a quota and could restore too early."""
    module = _module()
    store = {}
    module.fail(store, "key-a", "model-m", "transient", now=0, window=30)

    module.probe_fail(store, "key-a", "model-m", now=31)

    assert module.ready(store, "key-a", "model-m", now=32) is False
    assert module.ready(store, "key-a", "model-m2", now=32) is False
    assert module.ready(store, "key-b", "model-m", now=32) is True
    assert module.probe_due(store, "key-a", "model-m2", now=60) is False
    assert module.probe_due(store, "key-a", "model-m2", now=61) is True

    module.probe_ok(store, "key-a", "model-m2", now=61)
    assert module.ready(store, "key-a", "model-m", now=61) is True
    assert module.ready(store, "key-a", "model-m2", now=61) is True


def test_order_puts_the_ready_key_first():
    """Family-wide transient cooldown would leave the wrong candidate first."""
    module = _module()
    store = {}
    module.fail(store, "key-a", "model-m", "transient", now=0, window=30)

    assert module.order(store, ["key-a", "key-b"], "model-m", now=1) == ["key-b", "key-a"]
    assert module.order(store, ["key-a", "key-b"], "model-m2", now=1) == ["key-a", "key-b"]


def test_order_ranks_probe_due_between_ready_and_cooling_without_shuffling_peers():
    """Ignoring the third state would run ordinary traffic before a restore probe."""
    module = _module()
    store = {}
    module.fail(store, "key-cooling", "model-m", "transient", now=0, window=30)
    module.fail(store, "key-probe", "model-m", "transient", now=0, window=5)

    candidates = ["key-cooling", "key-ready-1", "key-probe", "key-ready-2"]
    assert module.order(store, candidates, "model-m", now=10) == [
        "key-ready-1",
        "key-ready-2",
        "key-probe",
        "key-cooling",
    ]


def test_stores_hold_all_cooldown_state_independently():
    """Module-level cooldown state would leak one router's failures into another."""
    module = _module()
    first = {}
    second = {}

    module.fail(first, "key-a", "model-m", "transient", now=0, window=30)

    assert isinstance(first, dict)
    assert second == {}
    assert module.ready(second, "key-a", "model-m", now=1) is True
    module.probe_ok(second, "key-a", "model-m", now=1)
    assert module.ready(first, "key-a", "model-m", now=1) is False


def test_counters_measure_cooldowns_probes_restores_and_failures():
    """Polling or hiding recovery events would make routing health unmeasurable."""
    module = _module()
    zero = {"cooled_pairs": 0, "probes_run": 0, "restores": 0, "probe_failures": 0}
    assert module.counters() == zero
    store = {}
    module.fail(store, "key-a", "model-m", "transient", now=0, window=30)
    module.fail(store, "key-b", "model-m", "hard", now=0, window=60)
    assert module.probe_due(store, "key-a", "model-m", now=31) is True
    assert module.probe_due(store, "key-a", "model-m", now=31) is True
    assert module.counters() == {
        "cooled_pairs": 2,
        "probes_run": 0,
        "restores": 0,
        "probe_failures": 0,
    }

    module.probe_ok(store, "key-a", "model-m", now=31)
    module.probe_fail(store, "key-b", "model-m", now=61)
    assert module.counters() == {
        "cooled_pairs": 3,
        "probes_run": 2,
        "restores": 1,
        "probe_failures": 1,
    }

    snapshot = module.counters()
    snapshot["restores"] = 99
    assert module.counters()["restores"] == 1

    module.reset_counters()
    assert module.counters() == zero
    assert module.ready(store, "key-b", "model-m", now=62) is False
