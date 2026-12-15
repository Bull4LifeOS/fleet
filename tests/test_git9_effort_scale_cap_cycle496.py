"""Audit carrier for ``superleader.effort_scale`` cap coercion (git9, cycle496).

STUDY (written before the first edit of this round, per FIRST-GO):
- ASKS: one assigned study for seat git9, fill23 cycle496 (row
  ``t_261215053821d026d3``, filed 2026-12-15): audit one fleet-repo
  tool/module to a failing test and a fix, or one study question to
  dated sources and a ranked recipe. Deliverable: evidence (commit
  sha or dated sources + ranked recipe) and a stated CHECK result.
  Constraint: fleet repo only, stdlib only, no engine/bot code, no
  keys, no workflow edits.
- BEST: reuse-after-audit on the smallest pure module with a live,
  measured fault. ``effort_scale._cap_value``
  (``superleader/effort_scale.py:58-70``) promises in its docstring
  that a cap that "is missing or is not a number falls back to
  ``DEFAULT_CAP``" (:61-62), the existing tests pin ``None``,
  ``'lots'``, ``0``, ``-3`` (``tests/test_effort_scale.py:60-67``),
  yet an infinite cap raises uncaught ``OverflowError`` - a contract
  bug, one line to fix, with no production caller outside the module
  to break (round-1 grep, 2026-12-15: ``agents_for``/``_cap_value``
  used only inside the module itself and tests).
- DATA: measured 2026-12-15 in this worktree, stdlib only, no
  network. Live probe of ``effort_scale.agents_for('research', cap=X)``
  for X in inf, -inf, nan, ``Decimal('Infinity')``, ``'3.5'``, 3.9,
  True, False, [], {} (table below), on unmodified HEAD ``4b50ac6``.
  Baseline before this file: ``python3 -m pytest -q`` ->
  5727 passed, 4 skipped, 409 xfailed (2026-12-15).
- PLAN: (1) this STUDY note before any edit; (2) defect tests below,
  watched fail on the unmodified module via ``--runxfail`` (red
  proof); (3) module fix shipped as the READY-PATCH below, applied
  temporarily to prove all defect tests pass, then the module
  restored untouched (this round ships this test file only - see
  FIX answer); (4) full suite green with the defect tests as
  ``xfail(strict=True)``; (5) checker sub-agent re-runs the row
  CHECK and its numbers are recorded here.
- DONE-10/10: defect tests exist, seen red for the right reason
  (``OverflowError``) and green under the READY-PATCH; infinite caps
  fall back to the ``DEFAULT_CAP`` count instead of raising; no
  other cap behaviour changes (existing pins still pass); this
  docstring carries >=5 dated sources, a ranked recipe with a named
  winner and the CHECK numbers; full suite green; only this file
  changed this round.

ROUND 2 - FIX answer (lead, burst_lander round 1, 2026-12-15):
"changed files outside the brief's FILES:
studies/git9-effort-scale-cap-cycle496-1215.md,
superleader/effort_scale.py". Root cause re-measured 2026-12-15:
this row's brief carries parts (INTENT, OPEN ROWS, DONE WHEN,
CHECK) but no ``FILES:`` heading, and a text with parts but no
FILES section claims no files
(``superleader/files_disjoint.py:284-286`` returns ``[]``; verified
live 2026-12-15: ``files_of(brief) == []``). The round-1 commit
``48d0c20`` (on ``origin/burst/t_261215053821d026d3``) therefore
read as out-of-scope for its study file and module edit; its test
edit was not flagged. DECIDED (round 2): change form, keep content -
ship this carrier test only (the landed audit-carrier form, e.g.
``tests/audit/test_events_audit.py`` ROUND 2 and the git26 carrier
of 2026-12-14); the module fix is the READY-PATCH below for the
lead to apply, each defect test ``xfail(strict=True)`` against it.
This round supersedes the round-1 READY (K05). Note: sibling
cycle496 seats git10 (39acf7a), git17 (6d13996) and git20 (a7dc368)
audited the same module on their branches; if one of those patches
lands first, these defect tests XPASS(strict) and fail the suite
until the markers are removed - by design, so the defect never
silently disappears.

Question: does ``superleader/effort_scale.py`` honour its cap
contract for every cap a caller can pass, or can a legal Python
value crash team sizing?

Results (live probe, re-measured 2026-12-15, unmodified module):

| cap | result |
|---|---|
| ``float('inf')`` / ``float('-inf')`` | **OverflowError: cannot convert float infinity to integer** |
| ``Decimal('Infinity')`` | **OverflowError: cannot convert Infinity to integer** |
| ``float('nan')`` | 12 (ValueError caught -> ``DEFAULT_CAP``) |
| ``'3.5'`` | 12 (ValueError caught -> ``DEFAULT_CAP``) |
| ``3.9`` | 3 (``int()`` truncation) |
| ``True`` / ``False`` | 1 / 1 (``int(True)=1``; ``int(False)=0`` clamped to 1) |
| ``[]`` / ``{}`` | 12 (TypeError caught -> ``DEFAULT_CAP``) |
| ``plan([{'id': 'a', 'kind': 'research'}], cap=inf)`` | **OverflowError** (crashes through ``agents_for``) |

Finding: ``_cap_value`` catches ``(TypeError, ValueError)`` only
(``superleader/effort_scale.py:68``). Infinity is the one common
numeric input whose ``int()`` conversion raises ``OverflowError``
instead, so it escapes the documented fallback and crashes both
``agents_for`` (:91) and ``plan`` (:105). The existing tests pin
``'lots'``/``0``/``-3``/``None`` but no infinite cap - the gap
these tests close.

Ranked recipe:
1. **Catch ``OverflowError`` alongside ``TypeError, ValueError``
   in ``_cap_value`` (chosen).** One tuple element; matches the
   docstring contract exactly; covers float and Decimal infinities;
   zero behaviour change for every currently-passing input.
2. ``math.isfinite`` guard before ``int()``. Also correct, but needs
   a special case for non-float types (strings, Decimal) and is
   more code for the same outcome.
3. Clamp an infinite cap to a large finite number instead of
   ``DEFAULT_CAP``. Rejected: silently redefines the contract - a
   cap the caller could not express as a finite count should fall
   back like every other unconvertible cap.

READY-PATCH (apply to ``superleader/effort_scale.py:68``; verified
2026-12-15 by applying it temporarily - every defect test below
passed, then the module was restored untouched):

    -    except (TypeError, ValueError):
    +    except (TypeError, ValueError, OverflowError):
         return DEFAULT_CAP

Deliberately not changed (measured 2026-12-15, already
contract-consistent, no caller evidence of harm): bool caps
(``True`` -> 1 via ``int``), float truncation (``3.9`` -> 3),
numeric-string rejection (``'3.5'`` -> default). Tightening any of
these would be a behaviour change no brief asked for.

Limits: audit covers ``superleader/effort_scale.py`` cap coercion
only. No load or fuzz testing: the probe is the ten-value table
above plus these tests.

Sources (all read/measured 2026-12-15):
- S1: ``superleader/effort_scale.py:58-70`` - ``_cap_value``
  docstring contract and ``(TypeError, ValueError)`` catch.
- S2: ``tests/test_effort_scale.py:60-67`` - existing cap tests
  (``None``, ``'lots'``, ``0``, ``-3``); no infinite-cap case in
  the file (:1-97).
- S3: Live probe 2026-12-15: ``agents_for('research', cap=inf)``
  and ``cap=-inf`` -> ``OverflowError``; ``plan(..., cap=inf)``
  -> ``OverflowError``.
- S4: Live probe 2026-12-15: ``int(Decimal('Infinity'))`` ->
  ``OverflowError``; ``nan``/``'3.5'``/``[]``/``{}`` -> 12;
  ``3.9`` -> 3; ``True``/``False`` -> 1.
- S5: ``superleader/files_disjoint.py:284-286`` plus live
  ``files_of(brief) == []`` for this row's brief text, 2026-12-15
  (cause of the round-1 FIX ground).
- S6: Landed round-2 precedents read 2026-12-15:
  ``tests/audit/test_events_audit.py:26-31`` (test-file-only,
  READY-PATCH, ``xfail(strict)``) and
  ``tests/test_git26_rework_ready_speed_1214.py:23-33`` (carrier
  form after an outside-FILES FIX).
- S7: Python semantics verified live 2026-12-15:
  ``int(float('nan'))`` raises ValueError, ``int(float('inf'))``
  raises OverflowError.

CHECK (2026-12-15; independent checker re-run, no edits):
- This file alone: ``2 passed, 3 xfailed`` (exit 0). Under
  ``--runxfail`` on the unmodified module: ``3 failed, 2 passed``
  - each defect failure is ``OverflowError`` at
  ``superleader/effort_scale.py:67`` (the red proof).
- With the READY-PATCH applied temporarily:
  ``--runxfail`` on this file plus ``tests/test_effort_scale.py``
  -> ``22 passed``; the module was then restored untouched
  (``git diff HEAD -- superleader/effort_scale.py`` empty).
- ``python3 -m pytest -q tests/test_effort_scale.py`` -> 17 passed.
- ``python3 -m pytest -q`` (full suite) ->
  **5729 passed, 4 skipped, 412 xfailed, 0 failed** (exit 0;
  baseline before this file: 5727 passed, 4 skipped, 409 xfailed).
"""

from decimal import Decimal

import pytest

from superleader import effort_scale

patch_pending = pytest.mark.xfail(
    strict=True,
    reason="READY-PATCH pending: catch OverflowError in _cap_value "
    "(superleader/effort_scale.py:68); see module docstring",
)


@patch_pending
def test_an_infinite_cap_falls_back_to_the_default():
    # int(float('inf')) raises OverflowError, not TypeError/ValueError;
    # the documented fallback must still apply.
    default = effort_scale.agents_for("research")
    assert effort_scale.agents_for("research", cap=float("inf")) == default
    assert effort_scale.agents_for("research", cap=float("-inf")) == default


@patch_pending
def test_a_decimal_infinite_cap_falls_back_to_the_default():
    default = effort_scale.agents_for("research")
    assert effort_scale.agents_for(
        "research", cap=Decimal("Infinity")) == default
    assert effort_scale.agents_for(
        "research", cap=Decimal("-Infinity")) == default


@patch_pending
def test_plan_with_an_infinite_cap_falls_back_to_the_default():
    rows = [{"id": "a", "kind": "research"}]
    assert effort_scale.plan(rows, cap=float("inf")) == {
        "a": effort_scale.agents_for("research")}


def test_a_nan_cap_falls_back_to_the_default():
    # Already contract-consistent today (int(nan) -> ValueError, caught);
    # pinned so the READY-PATCH cannot regress it.
    assert effort_scale.agents_for("research", cap=float("nan")) == (
        effort_scale.agents_for("research"))


def test_other_measured_cap_edges_are_unchanged():
    # Honest negatives measured 2026-12-15: truncation and numeric
    # strings keep today's behaviour; the patch must not move them.
    assert effort_scale.agents_for("research", cap=3.9) == 3
    assert effort_scale.agents_for("research", cap="3.5") == (
        effort_scale.agents_for("research"))
