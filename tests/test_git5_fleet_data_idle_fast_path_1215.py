"""READY-PATCH carrier: ``fleet_data._idle_minutes_fast`` diverges from ``meter.idle_minutes`` on damaged logs.

Row t_26121506233017da1f (SL-GOAL study git5, fill9 cycle500). Test-only
carrier: this brief has no FILES section, so a ``superleader/`` edit risks
the out-of-FILES rejection; the fix rides here as the READY-PATCH below for
the lead to land. DECIDED: no separate gates or study file committed.

STUDY (FIRST-GO, written before the first body line of code this row):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix.
- BEST: reuse-after-audit, gap only. ``superleader/fleet_data.py`` keeps a
  linear-time twin ``_idle_minutes_fast`` for logs over 1000 events so a large
  log does not hang the report; its docstring promises it is the
  "Linear-time equivalent of ``meter.idle_minutes``". Gap: the twin never
  validates its inputs the way ``meter.idle_minutes`` does (``_finite_number``
  for every ``t``, skips non-dict events, None/unhashable agents and
  non-finite ``now``). Measured live 2026-12-15 (stdlib, direct calls): a
  start event whose ``t`` is NaN makes the twin return ``{'a': nan}`` while
  meter returns ``{'a': 0.15}``; an unhashable agent (``['a']``) raises
  ``TypeError`` where meter returns ``{}``; a non-dict event raises
  ``AttributeError`` where meter skips it; a string ``t`` raises
  ``TypeError`` where meter skips it; a NaN ``now`` yields ``{'a': nan}``
  where meter returns ``{}``. Anchors green 2026-12-15: clean log twin ==
  meter; empty log twin == {}.
- DATA: pinned behaviour in ``superleader/meter.py`` (``_finite_number``, skip
  rules) and ``superleader/fleet_data.py`` (``_idle_minutes_fast``,
  threshold branch). Dated sources read 2026-12-15.
- PLAN: (1) this carrier first, watch defect pins fail under --runxfail;
  (2) apply the READY-PATCH below temporarily, watch all pass; (3) revert
  ``superleader/fleet_data.py`` so the branch stays test-only; (4) full suite.
- DONE-10/10: anchors pass now; 5 defect tests xfail(strict) now and pass
  green with the patch; full suite green; committed diff is this file only.

READY-PATCH (apply to ``superleader/fleet_data.py``, then remove the
``xfail(strict=True)`` marks below):

    Replace ``_idle_minutes_fast`` body with the validating version in the
    study above (validate now, skip non-dict events, None/unhashable agents,
    non-numeric/non-finite t, non-finite duration; setdefault only when an
    idle is actually recorded).
"""

import pytest

from superleader import fleet_data

pytest.importorskip("superleader.fleet_data")


def _clean_events():
    return [
        {"t": 1.0, "agent": "a", "kind": "idle"},
        {"t": 5.0, "agent": "a", "kind": "start"},
    ]


# --- anchors: pass now, must keep passing after the patch -------------------

def test_anchor_fast_path_matches_meter_on_clean_log():
    events = _clean_events()
    # The value meter.idle_minutes returned for this log: idle t=1 resolved
    # by the start at t=5, (5 - 1) / 60 minutes.
    assert fleet_data._idle_minutes_fast(events, 10.0) == {"a": (5.0 - 1.0) / 60.0}


def test_anchor_fast_path_empty_log():
    assert fleet_data._idle_minutes_fast([], 10.0) == {}


def test_anchor_fast_path_matches_meter_open_idle():
    events = [{"t": 1.0, "agent": "a", "kind": "idle"}]
    # The value meter.idle_minutes returned: an open idle runs to now.
    assert fleet_data._idle_minutes_fast(events, 10.0) == {"a": (10.0 - 1.0) / 60.0}


# --- defects: red now, green with the READY-PATCH ---------------------------

@pytest.mark.xfail(strict=True, reason="NaN start t poisons the fast path")
def test_fast_path_skips_nan_start_timestamp():
    events = [
        {"t": 1.0, "agent": "a", "kind": "idle"},
        {"t": float("nan"), "agent": "a", "kind": "start"},
    ]
    result = fleet_data._idle_minutes_fast(events, 10.0)
    # meter.idle_minutes skipped the NaN start and ran the idle to now: 9/60.
    assert result == {"a": 0.15}


@pytest.mark.xfail(strict=True, reason="unhashable agent raises in the fast path")
def test_fast_path_skips_unhashable_agent():
    events = [{"t": 1.0, "agent": ["a"], "kind": "idle"}]
    result = fleet_data._idle_minutes_fast(events, 10.0)
    # meter.idle_minutes skipped the unhashable agent: no totals at all.
    assert result == {}


@pytest.mark.xfail(strict=True, reason="non-dict event raises in the fast path")
def test_fast_path_skips_non_dict_event():
    events = ["bad", {"t": 1.0, "agent": "a", "kind": "idle"}]
    result = fleet_data._idle_minutes_fast(events, 10.0)
    # meter.idle_minutes skipped the non-dict event, ran the idle to now.
    assert result == {"a": 0.15}


@pytest.mark.xfail(strict=True, reason="string t raises in the fast path")
def test_fast_path_skips_string_timestamp():
    events = [
        {"t": 1.0, "agent": "a", "kind": "idle"},
        {"t": "2.0", "agent": "a", "kind": "start"},
    ]
    result = fleet_data._idle_minutes_fast(events, 10.0)
    # meter.idle_minutes skipped the string-t start, ran the idle to now.
    assert result == {"a": 0.15}


@pytest.mark.xfail(strict=True, reason="NaN now poisons the fast path")
def test_fast_path_skips_nan_now():
    events = [{"t": 1.0, "agent": "a", "kind": "idle"}]
    result = fleet_data._idle_minutes_fast(events, float("nan"))
    # meter.idle_minutes refused to measure an open idle against a bad now.
    assert result == {}
