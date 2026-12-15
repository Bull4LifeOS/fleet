"""SL-GOAL audit tests for ``superleader.fleet_rate`` (row t_261215123408af5122, git2, cycle535).

STUDY note (FIRST-GO, written before this row's first code edit, 2026-12-15):

- ASKS: audit ``superleader/fleet_rate.py`` end to end against its own contract
  ("rows landed per hour over a window ending at ``now``; bad input yields
  ``0.0`` / ``{}`` rather than raising") and against its sibling meter module,
  which reads the same window arithmetic. Every defect must be proven by a test
  that is RED on the unmodified module, and the minimal fix must be written
  where the lead can apply it.
- BEST: reuse-after-audit, nothing rebuilt. The module's public surface and its
  hardening are already pinned by ``tests/test_fleet_rate.py`` and
  ``tests/test_fleet_rate_edge.py`` (both left unedited), so this audit only
  probes what those two do not: window arithmetic at the float limits, and the
  event-type rule. ``superleader/meter.py`` already guards the identical
  computation (``meter.py:215-217``) and already accepts any ``Mapping`` event
  (``meter.py:101,114``), so those two landed rules are the referee for the two
  fixes proposed here; no new rule is invented for this module.
- DATA: measured 2026-12-15 in this clone on the checked-out HEAD, by execution
  before any assertion was written:
    * ``landed_per_hour([a@3600, b@0, c@-10**7], 7200, hours=1e306)`` returns
      ``3e-306`` -- all three rows, including one 10 million seconds old, are
      counted over "an hour" window, because ``1e306 * 3600.0`` overflows to
      ``inf`` and ``start`` becomes ``-inf`` (``fleet_rate.py:98``); the sibling
      guard at ``meter.py:215-217`` never fires here. ``per_agent`` returns
      ``{'a': 1e-306, 'b': 1e-306, 'c': 1e-306}``. The reading a lead sees is
      "the fleet lands nothing per hour", the exact false reading the module was
      built to stop.
    * ``landed_per_hour([a@7200], 7200, hours=5e-324)`` returns ``inf`` (a
      positive, finite, non-zero window), so the public contract's "bad window
      yields ``0.0``" is broken at the other end of the float range
      (``fleet_rate.py:138``); ``per_agent`` returns ``{'a': inf}``.
    * ``landed_per_hour([<Mapping event>], 7200)`` returns ``0.0`` while
      ``meter.idle_minutes`` reads the very same Mapping record fine, because
      ``_window_counts`` accepts only ``dict`` (``fleet_rate.py:103``) where the
      meter accepts any ``Mapping`` (``meter.py:101,114``).
    * Honest negatives (no defect, and why the audit does not claim one):
      ``_finite_number`` narrowing timestamps to ``int``/``float`` while the
      meter accepts any ``Number`` is that module's own documented rule, pinned
      by ``tests/test_fleet_rate_edge.py:82-91``; a huge-but-representable
      window (``10**6`` hours) must keep every row, so the fix below must not
      reject merely large windows.
  Baseline before this file: ``python3 -m pytest -q`` -> 6126 passed,
  4 skipped, 845 xfailed, 2 warnings in 75.76s.
- PLAN: this test file only. (1) Red tests, one per defect, each marked
  ``xfail(strict=True)`` so the suite stays green with the defect recorded.
  (2) A guard test that pins the behaviour the fix must not change.
  (3) One test that applies the READY-PATCH below to a scratch copy of the
  module and re-runs every assertion, so red-to-green is proven here, not
  asserted. The lead applies the patch, then removes the three
  ``xfail(strict=True)`` marks (an XPASS(strict) is the signal it landed).
- DONE-10/10: baseline recorded above; one red test per defect, each failing on
  the unmodified module for the stated reason and green against the patched
  copy; behaviour the fix must not change is pinned; no file outside this test
  file is touched (the FIX round-1 files ``superleader/board_backup.py`` and
  ``superleader/board_doctor.py`` are byte-identical to HEAD); full suite green
  with its count on the row's result line.

FIX round 1 answered (lead: "changed files outside the brief's FILES:
superleader/board_backup.py, superleader/board_doctor.py [burst_lander round 1]"):
this branch changes ``tests/audit/test_fleet_rate_audit.py`` and nothing else --
no ``superleader/`` module, and neither of the two files the lander named. A
study row whose brief carries no ``## FILES`` section can only land its own test
file, so the module fixes ride as the READY-PATCH below, exactly as the landed
sibling audits do (``tests/audit/test_meter_audit.py`` round 2,
``tests/test_git48_bench_seat_git1_prep_1214.py``). ``superleader/fleet_rate.py``
is left byte-identical here.

READY-PATCH (for the lead): apply the six ``PATCH`` replacements below to
``superleader/fleet_rate.py`` (each anchor is asserted to occur exactly once, so
a future edit that moves a line fails loudly instead of patching the wrong
spot), then remove the ``xfail(strict=True)`` marks on
``test_out_of_range_window_counts_every_row_in_all_history``,
``test_rate_overflows_to_inf_on_a_denormal_window`` and
``test_non_dict_mapping_events_are_dropped``.
``test_ready_patch_turns_the_red_tests_green`` applies the same patch to a
scratch copy and must stay green either way.
"""

import importlib
import math
import shutil
import sys
from pathlib import Path
from types import MappingProxyType

import pytest

from superleader import fleet_rate

REPO_ROOT = Path(__file__).resolve().parents[2]
MODULE_PATH = REPO_ROOT / "superleader" / "fleet_rate.py"
NOW = 7200.0  # the default 2-hour window ending here is [0, 7200]
DENORMAL_HOURS = 5e-324  # the smallest positive float; 1/5e-324 is inf

# Each pair is (anchor, replacement). An anchor must occur exactly once in
# ``superleader/fleet_rate.py``; the applying test checks that before it
# replaces anything, so a moved line fails the audit instead of half-patching.
PATCH = (
    (
        "import math\nimport os\n",
        "import math\nimport os\nfrom collections.abc import Mapping\n",
    ),
    (
        "def _window_counts(events, now, hours):",
        '''def _rate(count, hours_f):
    """Return ``count / hours_f``, or ``0.0`` when it is not a finite number.

    A window so small that the division overflows to ``inf`` is a bad window,
    and ``inf`` is not a usable meter reading: a report would render it as
    ``inf`` rows per hour while saying nothing. The public contract is a finite
    rate or ``0.0``, matching every other bad-window case. ``hours_f`` is a
    validated positive float, so the division cannot raise; the guard keeps a
    hostile numeric subclass from turning a report into a crash.
    """
    try:
        rate = count / hours_f
    except Exception:  # noqa: BLE001 - a hostile divisor must not sink a report
        return 0.0
    return rate if math.isfinite(rate) else 0.0


def _window_counts(events, now, hours):''',
    ),
    (
        "    start = now_f - hours_f * 3600.0\n",
        '''    window = hours_f * 3600.0
    if not math.isfinite(window):
        # An out-of-range window (``hours`` so large that the multiplication
        # overflows to ``inf``) is an unbounded window: every row in all
        # history would count and be divided by an enormous divisor, which is
        # the false "the fleet lands nothing per hour" reading this module
        # exists to prevent. Fall back to the documented 2-hour default, the
        # same guard ``meter.busy_no_gain`` reads for the same computation.
        hours_f = 2.0
        window = hours_f * 3600.0
    start = now_f - window
''',
    ),
    (
        "    ``hours`` is the already-validated float window length -- callers\n"
        "    must divide by it rather than converting ``hours`` a second time,\n"
        "    which a hostile numeric subclass could make inconsistent.\n",
        "    ``hours`` is the already-validated float window length -- callers\n"
        "    must divide by it rather than converting ``hours`` a second time,\n"
        "    which a hostile numeric subclass could make inconsistent. A window\n"
        "    whose length overflows to ``inf`` counts under the documented 2-hour\n"
        "    default instead, so the returned ``hours`` is always the window that\n"
        "    was actually counted.\n",
    ),
    (
        "            if not isinstance(event, dict) or event.get(\"kind\") != \"row_done\":",
        '            if not isinstance(event, Mapping) or event.get("kind") != "row_done":',
    ),
    (
        "    return total / hours_f\n",
        "    return _rate(total, hours_f)\n",
    ),
    (
        "        agent: counts[agent] / hours_f\n",
        "        agent: _rate(counts[agent], hours_f)\n",
    ),
)

# A red test that turns green only when the READY-PATCH above lands. strict=True
# means an accidental green (the defect silently fixed elsewhere, the assertion
# weakened) fails the suite instead of hiding.
# Signatures the patched module carries. When all of them are already in the
# source the READY-PATCH has landed, and the scratch copy is the patched module
# itself. A mix of markers and anchors means a half-applied patch: the
# occurrence check below fails loudly instead of re-applying.
PATCHED_MARKERS = (
    "from collections.abc import Mapping",
    "def _rate(count, hours_f):",
    "if not math.isfinite(window):",
    'isinstance(event, Mapping)',
    "return _rate(total, hours_f)",
    "_rate(counts[agent], hours_f)",
)

# A red test that turns green only when the READY-PATCH above lands. strict=True
# means an accidental green (the defect silently fixed elsewhere, the assertion
# weakened) fails the suite instead of hiding.
xfail_patch = pytest.mark.xfail(strict=True, reason="module defect; READY-PATCH above")


def _done(agent, t, row="r1"):
    """One ``row_done`` event, the shape a usage log carries."""
    return {"t": t, "agent": agent, "kind": "row_done", "row": row}


def _mapping_event(agent, t, row="r1"):
    """One ``row_done`` event as a read-only mapping, not a ``dict``.

    ``MappingProxyType`` is a ``Mapping`` and not a ``dict``, which is exactly
    the shape a log reader can hand a report; ``meter.py:101,114`` accepts it.
    """
    return MappingProxyType(
        {"t": t, "agent": agent, "kind": "row_done", "row": row})


def _defect_events():
    """Three landed rows: two inside a 2-hour window, one far outside it."""
    return [
        _done("a", NOW - 3600),
        _done("b", 0),
        _done("c", -(10 ** 7)),
    ]


def _patched_source():
    """Return the module source with every READY-PATCH replacement applied.

    When every marker of the patched module is already in the source the
    READY-PATCH has landed, and the source is returned unchanged, so this audit
    stays green either way. An anchor that is present but occurs zero times
    after the others were applied, or more than once, means the module moved
    under this audit: that is a loud failure, never a silent partial patch.
    """
    text = MODULE_PATH.read_text(encoding="utf-8")
    if all(marker in text for marker in PATCHED_MARKERS):
        return text  # already landed: read the module as it stands
    for anchor, replacement in PATCH:
        found = text.count(anchor)
        assert found == 1, "READY-PATCH anchor found %d times: %r" % (found, anchor[:60])
        text = text.replace(anchor, replacement)
    return text


def _assert_fixed(mod):
    """The fixed readings, run against the patched scratch module only.

    Each assertion here is the value the red tests above demand, so this
    function is the audit's proof that the READY-PATCH turns them green.
    """
    # Defect 1: an out-of-range window must not read as an unbounded one.
    events = _defect_events()
    assert mod.landed_per_hour(events, NOW, hours=1e306) == 1.0
    assert mod.per_agent(events, NOW, hours=1e306) == {"a": 0.5, "b": 0.5}
    # A huge-but-representable window still counts all of history.
    assert mod.landed_per_hour(events, NOW, hours=10 ** 6) == pytest.approx(3e-06)
    # An unusable window is still not a window at all.
    assert mod.landed_per_hour(events, NOW, hours=10 ** 400) == 0.0
    assert mod.per_agent(events, NOW, hours=10 ** 400) == {}

    # Defect 2: a denormal window yields a finite rate, never inf.
    assert mod.landed_per_hour([_done("a", NOW)], NOW, hours=DENORMAL_HOURS) == 0.0
    assert mod.per_agent([_done("a", NOW)], NOW, hours=DENORMAL_HOURS) == {"a": 0.0}
    assert math.isfinite(mod.landed_per_hour([_done("a", NOW)], NOW))

    # Defect 3: an event a log reader may hand over is a row_done like any other.
    mapping = [_mapping_event("a", NOW - 10)]
    assert mod.landed_per_hour(mapping, NOW) == 0.5
    assert mod.per_agent(mapping, NOW) == {"a": 0.5}


def _assert_unchanged(mod):
    """Behaviour the READY-PATCH must not touch, identical before and after.

    Run against the live module as a guard and against the patched scratch
    module as a regression check, so the same pins hold the fix honest.
    """
    events = [_done("a", NOW - 10), _done("b", NOW - 7201)]
    assert mod.landed_per_hour(events, NOW) == 0.5
    assert mod.per_agent(events, NOW) == {"a": 0.5}
    # A wider window keeps both rows and halves the rate per hour.
    assert mod.landed_per_hour(events, NOW, hours=4) == 0.5
    assert mod.landed_per_hour(events, NOW, hours=8) == 0.25
    assert mod.landed_per_hour([], NOW) == 0.0
    assert mod.per_agent([], NOW) == {}
    # Both window ends stay inclusive: the two rows on the boundary count,
    # the row one second outside on each side does not (2 rows / 2 hours).
    boundary = [_done("a", 0), _done("b", NOW), _done("c", -1), _done("d", NOW + 1)]
    assert mod.landed_per_hour(boundary, NOW, hours=2) == 1.0


@xfail_patch
def test_out_of_range_window_counts_every_row_in_all_history():
    """Bug found: a window whose length overflows to ``inf`` is unbounded.

    ``hours=1e306`` passes validation as a finite float, then
    ``hours * 3600.0`` overflows and ``start`` becomes ``-inf``, so every row
    ever recorded lands inside the window and is divided by ``1e306``. The
    report then reads ``3e-306`` rows per hour -- "the fleet landed nothing" --
    while two rows landed inside a real two-hour window. The sibling guard at
    ``meter.py:215-217`` reads the same computation and falls back to the
    documented default; this module has no guard.
    """
    events = _defect_events()
    assert fleet_rate.landed_per_hour(events, NOW, hours=1e306) == 1.0
    assert fleet_rate.per_agent(events, NOW, hours=1e306) == {"a": 0.5, "b": 0.5}


@xfail_patch
def test_rate_overflows_to_inf_on_a_denormal_window():
    """Bug found: a positive, finite window that divides to ``inf``.

    ``hours=5e-324`` is the smallest positive float, so ``total / hours_f``
    overflows for a single in-window row and both public functions return
    ``inf`` -- not the ``0.0`` the module's contract promises for a bad window,
    and a reading no report can render.
    """
    events = [_done("a", NOW)]
    assert fleet_rate.landed_per_hour(events, NOW, hours=DENORMAL_HOURS) == 0.0
    assert fleet_rate.per_agent(events, NOW, hours=DENORMAL_HOURS) == {"a": 0.0}


@xfail_patch
def test_non_dict_mapping_events_are_dropped():
    """Bug found: a ``Mapping`` event that is not a ``dict`` is skipped.

    ``_window_counts`` accepts only ``dict`` events, so a record a log reader
    returns as another mapping type is silently dropped and the report reads
    ``0.0`` for a non-empty log. The sibling meter accepts any ``Mapping``
    (``meter.py:101,114``) and reads the very same record.
    """
    mapping = [_mapping_event("a", NOW - 10)]
    assert fleet_rate.landed_per_hour(mapping, NOW) == 0.5
    assert fleet_rate.per_agent(mapping, NOW) == {"a": 0.5}


def test_guard_documented_behaviour_unchanged():
    """The behaviour the READY-PATCH must not touch, pinned on the live module.

    Only behaviour that is identical before and after the patch is asserted
    here, so this test stays green either way and needs no edit when the patch
    lands. The defective live readings themselves are recorded as measured
    output in the STUDY note above rather than asserted, so applying the patch
    turns exactly the three red tests green and changes nothing else.
    """
    _assert_unchanged(fleet_rate)


def test_ready_patch_turns_the_red_tests_green(tmp_path):
    """Apply the READY-PATCH to a scratch copy and re-run every assertion.

    This is the audit's own red-to-green proof: the patch text is applied to a
    private copy of the package, imported under a private name, and both the
    defect assertions and the unchanged-behaviour assertions are run against
    it. Nothing in the repository tree is written, and once the READY-PATCH has
    landed the copy is simply the patched module, so the test stays green.
    """
    scratch_pkg = "_sl_fleet_rate_patched"
    package_dir = tmp_path / scratch_pkg
    package_dir.mkdir()
    source_pkg = MODULE_PATH.parent
    for name in ("__init__.py", "events.py"):
        shutil.copyfile(source_pkg / name, package_dir / name)
    (package_dir / "fleet_rate.py").write_text(_patched_source(), encoding="utf-8")

    sys.path.insert(0, str(tmp_path))
    try:
        sys.modules.pop(scratch_pkg, None)
        patched = importlib.import_module(scratch_pkg + ".fleet_rate")
        try:
            assert patched.__name__ != fleet_rate.__name__
            _assert_fixed(patched)
            _assert_unchanged(patched)
        finally:
            for key in [k for k in sys.modules if k.startswith(scratch_pkg)]:
                del sys.modules[key]
    finally:
        sys.path.remove(str(tmp_path))