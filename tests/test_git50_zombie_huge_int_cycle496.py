"""Huge-int readings must not crash zombie helpers or misclassify as idle.

Row t_261215053857d96998 (SL-GOAL study git50, fill23 cycle496). Test-only
carrier: this brief has no FILES section, so a ``superleader/`` edit risks
the out-of-FILES rejection; the fix rides here as the READY-PATCH below for
the lead to land. DECIDED: no separate gates or study file is committed
(local ``GATES.md`` used during the run only, deleted before commit);
``tools/test_study_door.py`` does not exist in this checkout (2026-12-15,
``tools/`` holds only ``study_freshness_check.py``), so no door pass is
claimed - the STUDY note below is the house substitute.

STUDY (FIRST-GO, written before the first body line of code this row):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix.
  Done when: a row note with evidence (failing test here, commit sha of
  this file on landing) and the CHECK result stated.
- BEST: reuse-after-audit, gap only. ``superleader/zombie.py`` promises
  ``_coerce_number`` returns "a finite float, or None" (zombie.py:243-247,
  read 2026-12-15) and ``_resolve_limit`` lets "an unusable value fall
  through to the next source instead of disabling the stall check"
  (zombie.py:601-602, 2026-12-15); ``superleader/status.py:88-93``
  (2026-12-15) already catches ``OverflowError`` -> None for the same
  cast. Gap: four sites in zombie.py cast ``float(value)`` unguarded -
  ``_coerce_number`` (zombie.py:252, 2026-12-15), ``_coerce_time``
  int/float branch (zombie.py:291, 2026-12-15), ``_truthy``
  (zombie.py:340-342, 2026-12-15) and ``_session_present``
  (zombie.py:451, 2026-12-15) - so a huge int (``10**400``) raises
  ``OverflowError`` instead of returning the contract value. Public
  impact: ``classify`` catches all exceptions -> ``idle``
  (zombie.py:697-698, 2026-12-15), so a stalled agent with a huge
  ``silence_limit`` is silently classed idle, the opposite of the
  fall-through contract pinned for junk strings at
  ``tests/test_zombie.py:282-287`` (2026-12-15).
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls):
  ``_coerce_number(10**400)``, ``_coerce_time(10**400)``,
  ``_truthy(10**400)``, ``_session_present({'pid': 10**400})`` all raise
  ``OverflowError: int too large to convert to float`` (2026-12-15);
  ``classify({'claim':'r1','session_live':True,'last_seen_at':1000},
  now=100000, silence_limit=10**400)`` -> ``'idle'`` (2026-12-15), where
  the same record with ``silence_limit='soon'`` -> ``'stalled'``.
  Controls green 2026-12-15: ``_truthy(float('inf'))`` is None,
  ``_coerce_number('1e400')`` is None, ``_coerce_time(float('inf'))``
  is None. Baseline 2026-12-15: ``tests/test_zombie.py`` = 41 passed,
  no huge-int case anywhere in it (2026-12-15).
- PLAN: (1) this test file first, watch the defect pins fail under
  ``--runxfail`` while anchors pass; (2) apply the READY-PATCH below
  temporarily, watch this file and ``tests/test_zombie.py`` pass;
  (3) revert ``superleader/zombie.py`` byte-identical so the branch
  stays test-only and the ``xfail(strict=True)`` marks keep the suite
  green; (4) checker sub-agent runs the full suite.
- DONE-10/10: anchors pass now (finite conversions, inf/nan junk, string
  junk limit fall-through); the nine huge-int pins fail red now and
  pass green with the patch; full suite green; committed diff is this
  file only (pre-existing harness ``opencode.json`` change excepted,
  never staged); ranked recipe below with a named winner; >= 5 dated
  lines.

READY-PATCH (apply to ``superleader/zombie.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/zombie.py
    +++ b/superleader/zombie.py
    @@ _coerce_number, zombie.py:251-252
         if isinstance(value, (int, float)):
    -        number = float(value)
    +        try:
    +            number = float(value)
    +        except OverflowError:
    +            return None
         elif isinstance(value, str):
    @@ _coerce_time, zombie.py:290-292
         if isinstance(value, (int, float)):
    -        number = float(value)
    -        return number if math.isfinite(number) else None
    +        return _coerce_number(value)
    @@ _truthy, zombie.py:339-342
         if isinstance(value, (int, float)):
    -        if not math.isfinite(float(value)):
    +        try:
    +            number = float(value)
    +        except OverflowError:
    +            return True
    +        if not math.isfinite(number):
             return None
    -        return float(value) != 0.0
    +        return number != 0.0
    @@ _session_present, zombie.py:450-453
         if isinstance(value, (int, float)):
    -            if math.isfinite(float(value)) and float(value) != 0.0:
    +            try:
    +                number = float(value)
    +            except OverflowError:
    +                return True
    +            if math.isfinite(number) and number != 0.0:
                 return True
             continue

Ranked recipe (deciding numbers from the measurements above):
1. WINNER - guard each cast at its own site, returning that site's
   contract value on ``OverflowError`` (None for the finite helpers,
   True for the nonzero checks, patch above): ``status.py:88-93``
   (2026-12-15) already uses exactly this guard for the same cast, and
   ``_coerce_number``'s None is what makes ``_resolve_limit`` fall
   through to the default 3600s limit (zombie.py:49, 2026-12-15), so a
   huge limit classes ``stalled`` like the junk-string pin
   (test_zombie.py:284, 2026-12-15) instead of ``idle``.
2. Saturate huge ints to +/-inf, as ``model_filter.py:86-87``
   (2026-12-15) does - rejected: zombie helpers promise finite-or-None
   (zombie.py:244, 2026-12-15), and an infinite limit would disable the
   stall check forever (silence never exceeds inf), classing a stalled
   agent ``working`` - the same silent-wrong-answer shape as today,
   with the sign flipped.
3. Widen the ``classify`` except-branch - rejected: that catch-all
   (zombie.py:697-698, 2026-12-15) is the mechanism of the bug; it
   already converts the crash into the wrong ``idle`` verdict measured
   2026-12-15, so more catching there only hides other defects too.
4. Reject huge ints at record ingestion - rejected: zombie has no
   ingestion layer (standard library only, no I/O, zombie.py:9,
   2026-12-15); the coercion helpers are the trust boundary every
   caller already funnels through.

Sources (all read or executed in this checkout, 2026-12-15):
- S1: ``superleader/zombie.py`` full read 2026-12-15 (contract lines
  243-247, 601-602; unguarded casts 252, 291, 340-342, 451;
  classify catch-all 697-698).
- S2: ``superleader/status.py:88-93`` OverflowError guard precedent,
  read 2026-12-15.
- S3: ``tests/test_zombie.py`` (41 tests, read 2026-12-15) - junk
  string fall-through pin at :282-287; no huge-int case.
- S4: ``superleader/model_filter.py:86-87`` saturation precedent, read
  2026-12-15.
- S5: ``superleader/files_disjoint.py`` ``files_of`` measured ``[]`` on
  this brief 2026-12-15 (cause of the test-only form).
- S6: live probes 2026-12-15: ``_coerce_number(10**400)``,
  ``_coerce_time(10**400)``, ``_truthy(10**400)``,
  ``_session_present({'pid': 10**400})`` all raise OverflowError;
  ``classify`` of a stalled agent with a huge limit returns ``'idle'``.
"""

import pytest

from superleader import zombie

HUGE = 10**400
NOW = 100000
OLD = 1000        # silence 99000s, past the 3600s default limit
RECENT = NOW - 10


# --- anchors: pass now, must keep passing after the patch -------------------

def test_anchor_coerce_number_finite_and_junk():
    assert zombie._coerce_number(3) == 3.0
    assert zombie._coerce_number(" 2.5 ") == 2.5
    assert zombie._coerce_number(True) is None
    assert zombie._coerce_number(float("nan")) is None
    assert zombie._coerce_number(float("inf")) is None
    assert zombie._coerce_number("1e400") is None


def test_anchor_coerce_time_inf_is_none():
    assert zombie._coerce_time(100) == 100.0
    assert zombie._coerce_time(float("inf")) is None
    assert zombie._coerce_time(None) is None


def test_anchor_truthy_words_and_inf():
    assert zombie._truthy(True) is True
    assert zombie._truthy(0) is False
    assert zombie._truthy(2) is True
    assert zombie._truthy(float("inf")) is None
    assert zombie._truthy(None) is None


def test_anchor_classify_junk_string_limit_falls_back():
    record = {"claim": "r1", "session_live": True, "last_seen_at": OLD}
    assert zombie.classify(record, NOW, silence_limit="soon") == "stalled"


# --- defects: red now, green with the READY-PATCH ---------------------------

@pytest.mark.xfail(strict=True, reason="huge int overflows _coerce_number cast")
def test_coerce_number_huge_int_is_none():
    assert zombie._coerce_number(HUGE) is None
    assert zombie._coerce_number(-HUGE) is None


@pytest.mark.xfail(strict=True, reason="huge int overflows _coerce_time cast")
def test_coerce_time_huge_int_is_none():
    assert zombie._coerce_time(HUGE) is None
    assert zombie._coerce_time(-HUGE) is None


@pytest.mark.xfail(strict=True, reason="huge int overflows _truthy cast")
def test_truthy_huge_int_is_true():
    assert zombie._truthy(HUGE) is True
    assert zombie._truthy(-HUGE) is True


@pytest.mark.xfail(strict=True, reason="huge pid overflows _session_present cast")
def test_session_present_huge_pid():
    assert zombie._session_present({"pid": HUGE}) is True
    assert zombie._session_present({"pid": 0}) is False


@pytest.mark.xfail(strict=True, reason="huge silence_limit crashes classify to idle")
def test_classify_huge_silence_limit_falls_back_to_default():
    record = {"claim": "r1", "session_live": True, "last_seen_at": OLD}
    assert zombie.classify(record, NOW, silence_limit=HUGE) == "stalled"


@pytest.mark.xfail(strict=True, reason="huge record limit crashes classify to idle")
def test_classify_huge_record_limit_falls_back():
    record = {"claim": "r1", "session_live": True, "last_seen_at": OLD,
              "silence_limit": HUGE}
    assert zombie.classify(record, NOW) == "stalled"


@pytest.mark.xfail(strict=True, reason="huge last_seen_at crashes classify to idle")
def test_classify_huge_last_seen_is_ignored():
    record = {"claim": "r1", "session_live": True, "last_seen_at": HUGE}
    assert zombie.classify(record, NOW) == "working"


@pytest.mark.xfail(strict=True, reason="huge pid crashes classify to idle")
def test_classify_huge_pid_counts_as_live_session():
    record = {"claim": "r1", "pid": HUGE, "last_seen_at": RECENT}
    assert zombie.classify(record, NOW) == "working"


@pytest.mark.xfail(strict=True, reason="huge live flag crashes classify to idle")
def test_classify_huge_live_flag_is_truthy():
    record = {"claim": "r1", "session_live": HUGE, "last_seen_at": RECENT}
    assert zombie.classify(record, NOW) == "working"


if __name__ == "__main__":
    import subprocess, sys
    print("carrier: run with pytest")
