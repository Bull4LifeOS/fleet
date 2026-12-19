"""STUDY note and behavior tests for K7 SCALE-SIM.

ASKS: Add only superleader/scale_sim.py and this test. Simulate the kit at
10/100/1000 agents and measure idle waits, duplicate claims, scope conflicts,
stall detection, and queue-ranking cost for lead and self-dispatch modes.

BEST: docs/research/sl-q14.md:153-157 takes bounded coordinator span and
self-dispatch from NatureSwarm, disjoint write scopes from Compose, and local
ranking from Learning Self-Orchestration. Reuse the kit's queue, overlap,
stall, and shard mechanisms instead of adding another production dispatcher.

DATA: The title's SCALE-SIM row is unbuilt on main; its pasted SCOPE-LEASE
brief names a module already landed by 4c9b134d, so rebuilding that would not
be red-first. The simulator must be seeded, stdlib-only, and fast at 1000
agents. The pre-existing opencode.json modification is outside this row.

PLAN: Capture the absent-module red; implement the smallest complete seeded
simulation and markdown CLI; test determinism, all required scales, planted
duplicate claims and conflicts, input failures, and output; run independent
checks and the whole suite; commit only the two allowed files.

DONE-10/10: every required scale lands every generated row; repeated seeds
replay identically; planted double claims and overlapping scopes are measured;
lead and self policies are distinguishable; invalid input fails explicitly;
the CLI publishes the same counters; red/green summaries and python3 -m pytest
-q output are fresh; the final diff contains only the two named files.
CHECK: python3 -m pytest -q. EXPECT: passed.

DECIDED: The row title controls because SCOPE-LEASE already exists on main.
The row forbids GATES.md, so this note is the acceptance ledger.
"""

import subprocess
import sys

import pytest

try:
    from superleader import scale_sim
except ImportError:  # Keeps the red-first run a test failure, not a collection error.
    scale_sim = None


def _module():
    assert scale_sim is not None, "K7 scale_sim module must exist"
    return scale_sim


def test_same_seed_returns_identical_result():
    """Unseeded randomness would make scale regressions impossible to replay."""
    module = _module()
    first = module.simulate(12, 36, seed=7, mode="self")
    second = module.simulate(12, 36, seed=7, mode="self")

    assert first == second


def test_planted_double_claim_counts_once():
    """Two agents naming one row in one tick are one duplicate claim."""
    module = _module()
    result = module.simulate(12, 36, seed=3, mode="self", plant_double_claim=True)

    assert result["duplicate_claims"] == 1


def test_ten_agents_land_every_row():
    """Ten agents with enough time must land all thirty generated rows."""
    module = _module()
    result = module.simulate(10, 30, seed=1, mode="lead")

    assert result["landed"] == 30
    assert result["ticks"] > 0


def test_lead_idle_share_exceeds_self_at_one_hundred_agents():
    """The coordinator span must create more measured idle wait than self-dispatch."""
    module = _module()
    lead = module.simulate(100, 300, seed=1, mode="lead")
    self_dispatch = module.simulate(100, 300, seed=1, mode="self")

    assert lead["idle_share"] > self_dispatch["idle_share"]


def test_one_thousand_agents_finish_three_thousand_rows_quickly():
    """The largest required fleet must scale without model calls or a long run."""
    module = _module()
    result = module.simulate(1000, 3000, seed=1, mode="self")

    assert result["landed"] == 3000
    assert result["ticks"] > 0


def test_cli_prints_markdown_table_for_each_agent_count_and_mode():
    """The CLI publishes the same scale evidence the measurement API returns."""
    module = _module()
    completed = subprocess.run(
        [
            sys.executable,
            "-m",
            "superleader.scale_sim",
            "--agents",
            "10,100,1000",
            "--rows-per-agent",
            "3",
            "--seed",
            "1",
        ],
        check=True,
        capture_output=True,
        text=True,
        timeout=30,
    )

    lines = completed.stdout.splitlines()
    assert lines[0] == "| agents | mode | landed | ticks | idle_share | duplicate_claims | scope_conflicts | stall_detect_ticks | rank_ms |"
    assert lines[1] == "|---:|---|---:|---:|---:|---:|---:|---:|---:|"
    assert len(lines) == 11
    expected_modes = []
    for agents in (10, 100, 1000):
        for mode in ("lead", "self", "shards"):
            expected_modes.append((agents, mode))
    for line, (agents, mode) in zip(lines[2:], expected_modes):
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        assert cells[:4] == [str(agents), mode, str(agents * 3), cells[3]]
        assert int(cells[3]) > 0
        assert 0.0 <= float(cells[4]) <= 1.0
        assert int(cells[5]) >= 0
        assert int(cells[6]) >= 0
        assert int(cells[7]) >= 0
        assert float(cells[8]) >= 0.0


def test_shards_serializes_overlapping_scopes_instead_of_running_them():
    """Treating shards as an alias for lead dispatch would hide its conflict policy."""
    module = _module()
    lead = module.simulate(100, 300, seed=5, mode="lead")
    sharded = module.simulate(100, 300, seed=5, mode="shards")

    assert lead["scope_conflicts"] > 0
    assert sharded["scope_conflicts"] == 0
    assert sharded["landed"] == 300


def test_planted_stall_is_detected_on_the_third_tick_and_replanned():
    """Marking stalled work landed would fabricate progress instead of recovery."""
    module = _module()
    result = module.simulate(4, 8, seed=1, mode="lead")

    assert result["stall_detect_ticks"] == 3
    assert result["landed"] == 8


@pytest.mark.parametrize("mode", ["lead", "self", "shards"])
def test_planted_double_claim_counts_once_in_every_mode(mode):
    """Ignoring fault injection in one policy would leave its race handling unmeasured."""
    module = _module()
    result = module.simulate(12, 36, seed=3, mode=mode, plant_double_claim=True)

    assert result["duplicate_claims"] == 1
    assert result["landed"] == 36


@pytest.mark.parametrize("mode", ["lead", "self", "shards"])
def test_all_measures_have_defined_ranges(mode):
    """Missing counters or idle ratios outside zero..one make scale tables incomparable."""
    module = _module()
    result = module.simulate(10, 30, seed=9, mode=mode)

    assert set(result) == {
        "landed", "ticks", "idle_share", "duplicate_claims",
        "scope_conflicts", "stall_detect_ticks", "rank_ms",
    }
    assert result["landed"] == 30
    assert result["ticks"] > 0
    assert 0.0 <= result["idle_share"] <= 1.0
    assert result["duplicate_claims"] >= 0
    assert result["scope_conflicts"] >= 0
    assert result["stall_detect_ticks"] >= 0
    assert result["rank_ms"] >= 0.0


@pytest.mark.parametrize("field", ["n_agents", "n_rows"])
@pytest.mark.parametrize("value", [0, -1, 1.5, True, "10"])
def test_row_and_agent_counts_must_be_positive_integers(field, value):
    """Coercing invalid fleet sizes would change the requested experiment."""
    module = _module()
    arguments = {"n_agents": 2, "n_rows": 4, field: value}

    with pytest.raises(ValueError, match=field):
        module.simulate(seed=1, mode="self", **arguments)


@pytest.mark.parametrize("span", [0, -1, 1.5, True, "8"])
def test_span_must_be_a_positive_integer(span):
    """An invalid coordinator span cannot produce a meaningful lead policy."""
    module = _module()
    with pytest.raises(ValueError, match="span"):
        module.simulate(2, 4, seed=1, mode="lead", span=span)


def test_unknown_mode_is_rejected():
    """An unsupported dispatch policy must fail instead of silently changing meaning."""
    module = _module()
    with pytest.raises(ValueError, match="mode"):
        module.simulate(2, 4, seed=1, mode="unknown")
"""K7b SCALE-SCOPES: the workload grows with the fleet; the fixed one replays K7.

Appended to tests/test_sl_kit_k7_scale_sim.py (the file K7 owns), never a new
file, so K7's own 30 tests keep pinning the fixed 48-scope workload.
"""


def test_scaled_workload_at_one_thousand_agents_measures_the_policy_not_the_cap():
    """At 1000 agents the shard policy must not read the workload's 48-scope cap."""
    module = _module()
    scaled = module.simulate(1000, 3000, seed=1, mode="shards")
    fixed = module.simulate(1000, 3000, seed=1, mode="shards", scopes=6)
    assert fixed["idle_share"] > scaled["idle_share"], (
        "a fixed 48-scope workload must idle more than a scaled one at 1000 agents"
    )
    assert scaled["scope_conflicts"] == 0
    assert scaled["landed"] == 3000


def test_fixed_workload_reproduces_k7_table_rows_exactly():
    """The pinned scope count is the K7 measurement, unchanged for every policy."""
    module = _module()
    expected = {
        ("lead", 10): {"landed": 30, "ticks": 10, "duplicate_claims": 0, "scope_conflicts": 3},
        ("self", 10): {"landed": 30, "ticks": 10, "duplicate_claims": 0, "scope_conflicts": 4},
        ("shards", 10): {"landed": 30, "ticks": 23, "duplicate_claims": 0, "scope_conflicts": 0},
        ("lead", 100): {"landed": 300, "ticks": 45, "duplicate_claims": 0, "scope_conflicts": 73},
        ("self", 100): {"landed": 300, "ticks": 12, "duplicate_claims": 0, "scope_conflicts": 444},
        ("shards", 100): {"landed": 300, "ticks": 34, "duplicate_claims": 0, "scope_conflicts": 0},
        ("lead", 1000): {"landed": 3000, "ticks": 410, "duplicate_claims": 0, "scope_conflicts": 1086},
        ("self", 1000): {"landed": 3000, "ticks": 14, "duplicate_claims": 0, "scope_conflicts": 47380},
        ("shards", 1000): {"landed": 3000, "ticks": 254, "duplicate_claims": 0, "scope_conflicts": 0},
    }
    idle = {
        ("lead", 10): 0.140000,
        ("self", 10): 0.140000,
        ("shards", 10): 0.626087,
        ("lead", 100): 0.821778,
        ("self", 100): 0.331667,
        ("shards", 100): 0.764118,
        ("lead", 1000): 0.979968,
        ("self", 1000): 0.413357,
        ("shards", 1000): 0.967665,
    }
    for (mode, agents), result in expected.items():
        actual = module.simulate(agents, agents * 3, seed=1, mode=mode, scopes=6)
        for key, value in result.items():
            assert actual[key] == value, (mode, agents, key, actual[key], value)
        assert round(actual["idle_share"], 6) == idle[(mode, agents)], (
            mode, agents, actual["idle_share"], idle[(mode, agents)]
        )


def test_cli_prints_both_workloads_by_default_and_by_argument():
    """The CLI prints each mode at 10/100/1000 on both workloads."""
    module = _module()
    scaled = subprocess.run(
        [sys.executable, "-m", "superleader.scale_sim", "--agents", "10,100,1000",
         "--rows-per-agent", "3", "--seed", "1"],
        check=True, capture_output=True, text=True, timeout=60,
    )
    fixed = subprocess.run(
        [sys.executable, "-m", "superleader.scale_sim", "--agents", "10,100,1000",
         "--rows-per-agent", "3", "--seed", "1", "--scopes", "6"],
        check=True, capture_output=True, text=True, timeout=60,
    )
    for completed in (scaled, fixed):
        lines = completed.stdout.splitlines()
        assert lines[0].startswith("| agents | mode | landed |")
        assert len(lines) == 11
        modes = [(a, m) for a in (10, 100, 1000) for m in ("lead", "self", "shards")]
        for line, (agents, mode) in zip(lines[2:], modes):
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            assert cells[0] == str(agents)
            assert cells[1] == mode
    # the default (scaled) table and the pinned table must differ at 1000 agents
    assert scaled.stdout.splitlines()[-1] != fixed.stdout.splitlines()[-1]


def test_scope_shape_defaults_grow_but_a_pin_stays_fixed():
    """The optional scopes parameter pins the workload; default grows past six."""
    module = _module()
    areas, files = module._scope_shape(None, 1000)
    assert areas == 100
    assert files == module.FILES_PER_AREA
    pinned_areas, pinned_files = module._scope_shape(6, 1000)
    assert pinned_areas == 6
    assert pinned_files == module.FILES_PER_AREA
    small_areas, _ = module._scope_shape(None, 10)
    assert small_areas == module.AREAS

