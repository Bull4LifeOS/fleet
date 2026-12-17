"""W-world-w4-08 watch-towers: the row's python gate for make.py's pure logic.

What and why: make.py runs inside Blender, where bpy exists and pytest cannot
follow; the bpy half of this row is gated by the family's node check on the
exported GLBs (world_lab/assets/watch-towers/check.test.mjs). This gate imports
make.py as a plain module - it imports bpy only inside its Blender-side
functions, never at module scope - and checks the parts that need no GPU and no
Blender install: the family contract (palette, budgets, naming, angles), the
deterministic live-reading -> emission mapping that lets a live reading drive
the live_beacon light, the argv outdir resolution and the per-model print line.
"""
import importlib.util
import os
import sys

import pytest

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAKE_PATH = os.path.join(REPO_ROOT, "world_lab", "assets", "watch-towers", "make.py")


def load_make():
    """Import world_lab/assets/watch-towers/make.py as a plain module."""
    spec = importlib.util.spec_from_file_location("watch_towers_make", MAKE_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture(scope="module")
def make():
    return load_make()


def test_family_contract_constants(make):
    """The brief's fixed numbers are the ones the script and the checks use."""
    assert make.PREFIX == "watch-towers-"
    assert make.TRI_BUDGET == 900
    assert make.GLB_MAX_BYTES == 400 * 1024
    assert make.PREVIEW_PX == 512
    assert make.CYCLES_SAMPLES == 16
    assert make.SEED == 20261217
    assert make.ANGLE_A == (45.0, 34.0)
    assert make.ANGLE_B == (215.0, 34.0)


def test_palette_is_exactly_the_briefs_five_materials(make):
    """Only pal_slate, pal_brass, pal_teal, pal_glass and live_beacon may ship."""
    assert set(make.PALETTE) == {
        "pal_slate",
        "pal_brass",
        "pal_teal",
        "pal_glass",
        "live_beacon",
    }
    live = make.PALETTE["live_beacon"]
    assert len(live["emission"]) == 3
    assert all(0.0 <= c <= 1.0 for c in live["emission"])
    assert live["emission_strength"] > 0.0


def test_four_variants_each_with_a_builder(make):
    """4 variants, each with a builder function - the family's shape."""
    assert len(make.MODELS) == 4
    assert len(set(make.MODELS)) == 4
    assert set(make.BUILDERS) == set(make.MODELS)
    assert all(callable(fn) for fn in make.BUILDERS.values())


def test_beacon_emission_maps_a_reading_to_a_glow_strength(make):
    """A live reading in [0, 1] drives the exported emission strength."""
    bottom = make.beacon_emission(0.0)
    top = make.beacon_emission(1.0)
    assert bottom > 0.0
    assert top > bottom
    grid = [i / 8.0 for i in range(9)]
    values = [make.beacon_emission(v) for v in grid]
    assert values == sorted(values), "emission strength must not decrease as the reading rises"
    # a reading outside [0, 1] clamps to the ends, it may not invert the mapping
    assert make.beacon_emission(1.7) == top
    assert make.beacon_emission(-0.4) == bottom


def test_live_reading_is_seeded_deterministic_and_per_model(make):
    """Each variant's reading comes from the family seed: same run, same glow."""
    first = {name: make.live_reading(name) for name in make.MODELS}
    second = {name: make.live_reading(name) for name in make.MODELS}
    assert first == second
    assert all(0.0 <= v <= 1.0 for v in first.values())
    assert len(set(first.values())) == len(make.MODELS), "each variant should read differently"


def test_outdir_from_argv(make, monkeypatch):
    """outdir is argv after '--', else the script's own folder."""
    make_argv = ["blender", "-b", "--python", MAKE_PATH, "--", "/tmp/opencode/watch-build"]
    monkeypatch.setattr(sys, "argv", make_argv)
    assert make.outdir_from_argv() == "/tmp/opencode/watch-build"
    monkeypatch.setattr(sys, "argv", ["blender", "-b", "--python", MAKE_PATH, "--"])
    assert make.outdir_from_argv() == os.path.dirname(MAKE_PATH)
    monkeypatch.setattr(sys, "argv", ["blender", "-b", "--python", MAKE_PATH])
    assert make.outdir_from_argv() == os.path.dirname(MAKE_PATH)


def test_angle_tags_match_the_familys_fixed_angles(make):
    """Two fixed preview angles, tagged exactly like every other family."""
    assert make.angle_tag(make.ANGLE_A) == "az45el34"
    assert make.angle_tag(make.ANGLE_B) == "az215el34"


def test_model_draco_and_preview_paths(make):
    """models/watch-towers-<name>.glb, its _draco copy, and the two previews."""
    outdir = "/tmp/opencode/watch-build"
    assert make.glb_path(outdir, "tower") == os.path.join(
        outdir, "models", "watch-towers-tower.glb")
    assert make.draco_path(outdir, "tower") == os.path.join(
        outdir, "models", "watch-towers-tower_draco.glb")
    assert make.preview_path(outdir, "tower", make.angle_tag(make.ANGLE_A)) == os.path.join(
        outdir, "previews", "watch-towers-tower-az45el34.png")
    assert make.preview_path(outdir, "tower", make.angle_tag(make.ANGLE_B)) == os.path.join(
        outdir, "previews", "watch-towers-tower-az215el34.png")


def test_model_line_prints_triangles_and_bounds(make):
    """DONE WHEN 1: one line per model with its triangles and bounds."""
    line = make.model_line("tower", 531, (0.0, 0.0, 0.0), (0.45, 0.45, 3.83), 37112)
    assert "model watch-towers-tower tris=531 " in line
    assert "min=(0.000,0.000,0.000) " in line
    assert "max=(0.450,0.450,3.830) " in line
    assert "bytes=37112" in line