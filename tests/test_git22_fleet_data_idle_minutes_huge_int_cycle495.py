"""fleet_data idle-minutes huge-int conversion audit (row t_261215053301e89f86,
SL-GOAL study git22, fill18 cycle495).

Test-only carrier, same landed shape as
``tests/test_git25_model_match_huge_int_cycle495.py`` (2026-12-15): this brief
has no FILES section, so a ``superleader/`` edit risks the out-of-FILES
rejection that seat drew last cycle - the fix rides here as the READY-PATCH
below for the lead to land. DECIDED: no separate gates or study file is
committed (local ``GATES.md`` used during the run only, deleted before
commit); ``tools/test_study_door.py`` does not exist in this checkout
(2026-12-15, ``tools/`` holds only ``study_freshness_check.py``), so no
door pass is claimed - the STUDY note below is the house substitute.

STUDY (FIRST-GO, written before the first body line of code this row):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix.
  Done when: a row note with evidence (failing test here, commit sha of
  this file on landing) and the CHECK result stated.
- BEST: reuse-after-audit, gap only. ``superleader/fleet_data.py``
  ``collect`` (fleet_data.py:421-580, read 2026-12-15) converts each idle
  minute value with ``float(value)`` and catches only ``(TypeError,
  ValueError)`` at line 548-549; the sibling ``_coerce_now``
  (fleet_data.py:104-123, 2026-12-15) and ``superleader/model_match.py``
  siblings already handle the overflow case, and ``superleader/meter.py``
  ``_finite_number`` (meter.py:23-40, 2026-12-15) catches ``Exception``
  broadly so a huge int t is skipped rather than crashing. Gap: an idle
  value that is a huge int (``10**400``) makes ``collect`` raise
  ``OverflowError`` instead of keeping the original value, so a report
  backed by a meter returning one damaged idle entry crashes the whole
  fleet report.
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls):
  with ``fleet_data._meter_mod.idle_minutes`` monkeypatched to return
  ``{'a': 10**400}``, ``fleet_data.collect([], [], now=0)`` raises
  ``OverflowError: int too large to convert to float`` (2026-12-15);
  control green 2026-12-15: same monkeypatch returning ``{'a': 5}`` yields
  ``idle_minutes == {'a': 5.0}``; ``{'a': 'x'}`` yields
  ``idle_minutes == {'a': 'x'}`` (non-numeric kept, 2026-12-15);
  ``collect([], [], now=0)`` with no monkeypatch yields ``idle_minutes == {}``
  (2026-12-15). Baseline 2026-12-15: ``tests/test_fleet_data.py`` and
  ``tests/test_fleet_data_edge.py`` green, no huge-int idle case anywhere
  in them (2026-12-15).
- PLAN: (1) this test file first, watch the defect pins fail red (xfail)
  while anchors pass; (2) apply the READY-PATCH below temporarily, watch
  this file and ``tests/test_fleet_data.py`` pass; (3) revert
  ``superleader/fleet_data.py`` byte-identical so the branch stays
  test-only and the ``xfail(strict=True)`` marks keep the suite green;
  (4) checker sub-agent runs the full suite.
- DONE-10/10: anchors pass now; the huge-int pins fail red now and pass
  green with the patch; full suite green; committed diff is this file only
  (pre-existing harness ``opencode.json`` change excepted, never staged);
  ranked recipe below with a named winner; >= 5 dated lines.

READY-PATCH (apply to ``superleader/fleet_data.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it
landed):

    --- a/superleader/fleet_data.py
    +++ b/superleader/fleet_data.py
    @@ collect idle-minutes loop, fleet_data.py:545-550
         idle_minutes = {}
         for key, value in (idle or {}).items():
             try:
                 idle_minutes[key] = float(value)
    -            except (TypeError, ValueError):
    +            except (TypeError, ValueError, OverflowError):
                 idle_minutes[key] = value

Ranked recipe (2026-12-15): winner = add ``OverflowError`` to the single
``except (TypeError, ValueError)`` clause in the idle-minutes conversion
loop of ``superleader/fleet_data.py`` (line 549) so a huge-int idle value
is kept verbatim (matching the existing non-numeric branch) instead of
crashing ``collect``. Rejected alternatives:
(1) saturate huge ints to ``+inf`` like ``model_score._to_float`` -
rejected because idle_minutes is a duration in minutes and an ``inf`` value
would poison JSON strictness and downstream sums; keeping the original int
matches the non-numeric fallback already in the loop;
(2) drop the entry entirely - rejected because it would silently hide a
damaged idle record the lead should see (the loop already keeps non-numeric
values for exactly that reason);
(3) widen to ``except Exception`` - rejected because it would also swallow
programming errors such as ``KeyboardInterrupt``-adjacent bugs and diverge
from the narrow, named siblings. Date sources: this repository's own
``superleader/fleet_data.py`` ``_coerce_now`` (2026-12-15) already catches
``OverflowError``; ``superleader/meter.py`` ``_finite_number`` (2026-12-15)
catches ``Exception`` broadly; Python 3 stdlib ``float()`` documents
``OverflowError`` for out-of-range integers.
"""

from __future__ import annotations

import pytest

from superleader import fleet_data


# ---------------------------------------------------------------- anchors (green now)
def test_anchor_empty_report_has_no_idle_minutes():
    assert fleet_data.collect([], [], now=0)["idle_minutes"] == {}


def test_anchor_numeric_idle_value_becomes_float(monkeypatch):
    monkeypatch.setattr(fleet_data._meter_mod, "idle_minutes", lambda *a, **k: {"a": 5})
    out = fleet_data.collect([], [], now=0)
    assert out["idle_minutes"] == {"a": 5.0}


def test_anchor_non_numeric_idle_value_is_kept(monkeypatch):
    monkeypatch.setattr(fleet_data._meter_mod, "idle_minutes", lambda *a, **k: {"a": "x"})
    out = fleet_data.collect([], [], now=0)
    assert out["idle_minutes"] == {"a": "x"}


def test_anchor_mixed_idle_values(monkeypatch):
    monkeypatch.setattr(
        fleet_data._meter_mod, "idle_minutes", lambda *a, **k: {"a": 5, "b": "y"}
    )
    out = fleet_data.collect([], [], now=0)
    assert out["idle_minutes"] == {"a": 5.0, "b": "y"}


# ---------------------------------------------------------------- defect pins (xfail until READY-PATCH lands)
@pytest.mark.xfail(strict=True, reason="READY-PATCH not applied: OverflowError")
def test_pin_huge_int_idle_value_does_not_crash(monkeypatch):
    monkeypatch.setattr(
        fleet_data._meter_mod, "idle_minutes", lambda *a, **k: {"a": 10 ** 400}
    )
    out = fleet_data.collect([], [], now=0)
    assert out["idle_minutes"] == {"a": 10 ** 400}


@pytest.mark.xfail(strict=True, reason="READY-PATCH not applied: OverflowError")
def test_pin_huge_int_idle_value_mixed_with_numeric(monkeypatch):
    monkeypatch.setattr(
        fleet_data._meter_mod, "idle_minutes",
        lambda *a, **k: {"a": 10 ** 400, "b": 5},
    )
    out = fleet_data.collect([], [], now=0)
    assert out["idle_minutes"] == {"a": 10 ** 400, "b": 5.0}


@pytest.mark.xfail(strict=True, reason="READY-PATCH not applied: OverflowError")
def test_pin_huge_int_idle_value_does_not_poison_other_keys(monkeypatch):
    monkeypatch.setattr(
        fleet_data._meter_mod, "idle_minutes",
        lambda *a, **k: {"a": 10 ** 400, "b": 7},
    )
    # collect must still return the rest of the report intact
    out = fleet_data.collect([], [], now=0, agents=["a", "b"])
    assert out["agents"] == ["a", "b"]
    assert out["idle_minutes"] == {"a": 10 ** 400, "b": 7.0}
