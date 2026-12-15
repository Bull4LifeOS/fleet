"""Setup-check audit: a huge timeout crashes ``setup_check.run``.

Row t_26121508061044f2f3 (SL-GOAL study git19, fill1 cycle510, 2026-12-15).

DECIDED: change form, keep scope - land ONLY this test file. The brief
carries no ``FILES:`` heading, so a ``superleader/`` edit risks the
out-of-FILES rejection this cohort drew (git7/git20 cycle496, 2026-12-15;
see tests/test_git20_effort_scale_audit_cycle496_1215.py:3-20). The module
fix travels as the READY-PATCH below for a code row whose FILES name
``superleader/setup_check.py``. No GATES.md is committed (a local one was
used during the run and deleted before commit).

STUDY (FIRST-GO, written before the first body line of code this row):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix, or
  one study question to dated sources and a ranked recipe; 15-60 min;
  row note with evidence and a stated CHECK result. Blocked HELP rows on
  other seats are lander-side escapes: not touched.
- BEST: reuse-after-audit, gap only. ``superleader/setup_check.py``
  (865 lines, read in full 2026-12-15) is the setup meter S1..S7 and
  already has an edge suite (tests/test_setup_check_edge.py). Its
  ``_number`` helper (lines 101-116) coerces timeout/counter fields to
  float: the int/float branch does ``float(value)`` with no guard, so a
  settings file carrying a JSON integer too large for float (10**400)
  makes ``setup_check.run`` raise ``OverflowError`` instead of answering
  the meter. The same defect class was already accepted as a bug and
  fixed in siblings (tests/test_retry_huge_int_1215.py, pace, model_score,
  effort_scale). No production caller of ``_number`` is exposed, but
  ``run`` itself crashes, so a lead's setup meter dies on one sloppy
  timeout value instead of reporting S7. Probed live 2026-12-15:
  ``setup_check.run`` on a ``.claude/settings.json`` with
  ``{"hooks":{"Stop":[{"command":"x","timeout":10**400}]}}`` raises
  ``OverflowError: int too large to convert to float``.
- DATA: existing pins (tests/test_setup_check.py, tests/test_setup_check_edge.py)
  cover normal parsing, JSON-with-comments, text fallbacks and boundary
  checks; no case feeds a huge integer to ``_number`` or to ``run``
  (grep 2026-12-15). ``_number`` returns ``float(value)`` unguarded for
  int/float (setup_check.py:109-110) and ``float(match.group(1))`` for a
  numeric string (setup_check.py:113-114, no OverflowError possible from
  a bounded regex string, but huge ints arrive as JSON integers, not
  strings). ``_check_s7`` uses ``entry["timeout"] > 20`` (setup_check.py:742),
  so a None timeout (the patched fallback) is already handled as "not
  proven over the limit".
- PLAN: (1) this test file first, watch the defect tests fail under
  ``--runxfail`` while anchors pass; (2) apply the READY-PATCH below
  temporarily, watch this file and the two setup_check suites pass;
  (3) revert ``superleader/setup_check.py`` so the branch stays test-only
  and the ``xfail(strict=True)`` marks keep the suite green (XPASS(strict)
  is the signal the patch landed); (4) checker sub-agent runs the full
  suite.
- DONE-10/10: anchors pass now; 2 defect tests fail red now for the named
  reason and pass green with the patch; ranked recipe with named winner and
  deciding numbers; >=5 dated lines; production file byte-unchanged on this
  branch; full suite green; committed diff is this file only (pre-existing
  harness ``opencode.json`` change excepted, never staged).

READY-PATCH (apply to ``superleader/setup_check.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it
landed):

    --- a/superleader/setup_check.py
    +++ b/superleader/setup_check.py
    @@ _number, setup_check.py:109-110
             if isinstance(value, bool) or value is None:
                 return None
    -        if isinstance(value, (int, float)):
    -            return float(value)
    +        if isinstance(value, (int, float)):
    +            try:
    +                return float(value)
    +            except (TypeError, ValueError, OverflowError):
    +                return None
             if isinstance(value, str):

Ranked recipe (deciding numbers from the live probe 2026-12-15):
1. WINNER - catch OverflowError in ``_number`` (patch above): today
   ``setup_check.run`` raises ``OverflowError`` on a settings file whose
   Stop hook carries ``"timeout": 10**400`` (a JSON integer), instead of
   answering the meter with S7 unaffected. The patched fallback returns
   None, which ``_check_s7`` already treats as "not proven over the
   limit" (setup_check.py:742), so a huge timeout no longer crashes the
   meter and no longer flips S7. One try/except, zero change for every
   finite timeout (the existing edge tests still pass).
2. Guard, same patch: keep nan/inf as None? REJECTED for this patch -
   ``_number`` already returns nan for ``float('nan')`` input without a
   finiteness check, but S7 compares ``entry["timeout"] > 20`` which is
   False for nan, so it never fails S7; changing that would be a
   behaviour change beyond the crash fix and is not asked for (class 11).
   No test pinned.
3. Extend the guard to the string branch (``float(match.group(1))``):
   REJECTED - the regex only matches a bounded ``-?\d+(\.\d+)?`` token,
   so ``float()`` of it cannot overflow; adding a try there would be dead
   code. No test pinned.

RESULTS (measured 2026-12-15, this run): red with --runxfail on the
unpatched tree - 2 failed (run crashes with OverflowError; _number raises
on 10**400), 2 passed (anchors). With the READY-PATCH temporarily
applied: this file 4 passed under --runxfail; in normal mode the 2
defect tests XPASS(strict) = FAILED, the documented landed-patch signal.
Patch then reverted (git checkout superleader/setup_check.py). Normal
mode on the shipped branch: setup_check suites + this file = 2 passed,
2 xfailed. Full suite (checker sub-agent re-run 2026-12-15): PENDING.
"""

import importlib.util
import json
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODULE = os.path.join(HERE, 'superleader', 'setup_check.py')


def _load_module():
    """Load superleader/setup_check.py by path."""
    spec = importlib.util.spec_from_file_location('setup_check', MODULE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _write_settings(root, payload):
    """Write a .claude/settings.json under root and return root."""
    d = os.path.join(root, '.claude')
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, 'settings.json'), 'w', encoding='utf-8') as f:
        json.dump(payload, f)
    return root


# --------------------------------------------------------------------------- #
# Anchors -- correct before and after the fix
# --------------------------------------------------------------------------- #


def test_number_small_int_returns_float():
    """Anchor: a normal int timeout coerces to float."""
    mod = _load_module()
    assert mod._number(5) == 5.0
    assert mod._number(0) == 0.0


def test_run_on_normal_settings_returns_dict():
    """Anchor: run() answers a normal settings folder as a dict S1..S7."""
    mod = _load_module()
    with tempfile.TemporaryDirectory() as td:
        _write_settings(td, {"hooks": {"Stop": [{"command": "x", "timeout": 10}]}})
        result = mod.run(td)
    assert isinstance(result, dict)
    assert set(result.keys()) == {"S1", "S2", "S3", "S4", "S5", "S6", "S7"}


# --------------------------------------------------------------------------- #
# Defects -- RED on the unmodified module, GREEN after its named fix
# --------------------------------------------------------------------------- #


import pytest


@pytest.mark.xfail(strict=True, reason="setup_check._number unguarded float() on huge int")
def test_number_huge_int_returns_none():
    """Defect: 10**400 must coerce to None, not raise OverflowError."""
    mod = _load_module()
    assert mod._number(10 ** 400) is None


@pytest.mark.xfail(strict=True, reason="setup_check.run crashes on huge timeout")
def test_run_huge_timeout_does_not_crash():
    """Defect: a settings file with a huge Stop timeout must not crash run()."""
    mod = _load_module()
    with tempfile.TemporaryDirectory() as td:
        _write_settings(td, {
            "hooks": {"Stop": [{"command": "x", "timeout": 10 ** 400}]}
        })
        result = mod.run(td)
    assert isinstance(result, dict)
    assert "S7" in result


if __name__ == '__main__':
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith('test_')]
    for name, fn in tests:
        fn()
        print('ok', name)
    print('%d of %d passed' % (len(tests), len(tests)))