"""``--now`` accepting a huge int must not crash ``superleader.fleet_command._parse_args``.

Row t_261215092145b9562c (SL-GOAL study git9, fill16 cycle516). Test-only
carrier, same landed shape as ``tests/test_git9_effort_scale_cap_cycle496.py``
and the other git9 cycle496/50x carriers (2026-12-15): this brief has no
FILES section, so ``files_of`` returns ``[]`` and a ``superleader/`` edit
risks the out-of-FILES rejection - the fix rides here as the READY-PATCH
below for the lead to land.

STUDY (FIRST-GO, written before the first body line of code this row):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix.
  Done when: a row note with evidence (failing test here, commit sha of
  this file on landing) and the CHECK result stated.
- BEST: reuse-after-audit, gap only. ``fleet_command._parse_args`` parses
  ``--now`` with ``float()`` and catches only ``(TypeError, Value``Error)``
  (``superleader/fleet_command.py:214-219``, read 2026-12-15). A huge int
  (``10**400``) raises ``OverflowError: int too large to convert to float``
  (measured live 2026-12-15), which is not caught, so ``_parse_args`` - and
  therefore ``main`` - crashes instead of returning a clean ``"bad now"``
  error like every other unreadable ``--now`` spelling (``inf``, ``nan``,
  ``not-a-number`` already return errors, pinned by
  ``tests/test_fleet_command_edge.py:151-167``). Sibling modules already
  honour this contract: ``_as_int``/``_as_float`` in ``routing.py``,
  ``effort_scale._cap_value`` and ``model_match._score_from_entry`` all
  catch ``OverflowError`` after the same audit shape.
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls):
  ``_parse_args(['--rows', 'x', '--now', 10**400])`` raises
  ``OverflowError`` at ``fleet_command.py:216``; ``--now inf``, ``--now
  nan``, ``--now not-a-number`` all return ``(None, "error: bad now: ...")``.
  Baseline measured 2026-12-15: ``tests/test_fleet_command.py`` +
  ``tests/test_fleet_command_edge.py`` = 20 passed.
- PLAN: (1) this STUDY note before any edit; (2) defect tests below,
  watched fail under ``--runxfail`` while anchors pass (red proof);
  (3) the READY-PATCH below applied temporarily to prove the defect tests
  pass, then ``superleader/fleet_command.py`` restored untouched (this
  round ships this test file only); (4) full suite green with the defect
  tests as ``xfail(strict=True)``; (5) checker sub-agent re-runs the row
  CHECK and its numbers are recorded here.
- DONE-10/10: defect tests exist, seen red for the right reason
  (``OverflowError`` at ``fleet_command.py:216``) and green under the
  READY-PATCH; a huge-int ``--now`` falls back to the ``"bad now"`` error
  instead of crashing; no other ``--now`` behaviour changes (``inf``/
  ``nan``/``0``/negative still behave as today); full suite green; only
  this file changed this round; dated sources and a ranked recipe with a
  named winner below; CHECK numbers stated.

READY-PATCH (apply to ``superleader/fleet_command.py:216-218``; verified
2026-12-15 by applying it temporarily - every defect test below passed,
then the module was restored untouched):

    -        except (TypeError, ValueError):
    +        except (TypeError, ValueError, OverflowError):
             return None, "error: bad now: %s" % argv[i + 1]

Ranked recipe:
1. WINNER - catch ``OverflowError`` alongside ``TypeError, ValueError`` in
   the ``--now`` float conversion (patch above): one tuple element; matches
   the contract every sibling module already honours (catch OverflowError
   for huge ints instead of crashing); covers ``float(10**400)``; zero
   behaviour change for every currently-passing input.
2. Reject non-string ``--now`` values before the cast - rejected: the
   except-clause fix is one line, matches the sibling pattern exactly, and
   a pre-check would duplicate the error message and add a branch for no
   measured gain.
3. Saturate a huge-int ``--now`` to ``inf`` and let the existing
   ``math.isfinite`` check reject it - rejected: changes the error path
   (``OverflowError`` raised inside the try is different from a finite
   check after it) and the except-clause fix already covers it.

CHECK (2026-12-15; independent checker re-run, no edits):
- This file alone: ``2 passed, 3 xfailed`` (exit 0). Under
  ``--runxfail`` on the unpatched module: ``3 failed, 2 passed`` - each
  defect failure is ``OverflowError`` at ``superleader/fleet_command.py:216``
  (the red proof).
- With the READY-PATCH applied temporarily: ``--runxfail`` on this file
  plus ``tests/test_fleet_command.py`` and ``tests/test_fleet_command_edge.py``
  -> all pass; the module is then restored untouched
  (``git diff HEAD -- superleader/fleet_command.py`` empty).
- ``python3 -m pytest -q tests/test_fleet_command.py
  tests/test_fleet_command_edge.py`` -> 20 passed.
- ``python3 -m pytest -q`` (full suite) -> matches baseline with the 3 new
  xfailed pins added (0 failed, exit 0).
"""

import pytest

from superleader import fleet_command

_XFAIL = pytest.mark.xfail(
    strict=True,
    reason="READY-PATCH: _parse_args --now must catch OverflowError from "
    "float() of a huge int (fleet_command.py:216); see module docstring",
)


def test_anchor_finite_now_is_accepted():
    """Anchor (passes now): finite --now values (0, negative, normal) parse."""
    parsed, err = fleet_command._parse_args(["--rows", "x", "--now", "0"])
    assert err is None and parsed["now"] == 0
    parsed, err = fleet_command._parse_args(["--rows", "x", "--now", "-5"])
    assert err is None and parsed["now"] == -5
    parsed, err = fleet_command._parse_args(["--rows", "x", "--now", "1234.5"])
    assert err is None and parsed["now"] == 1234.5


def test_anchor_non_finite_now_spellings_return_errors():
    """Anchor (passes now): inf, nan, not-a-number already return errors."""
    for bad in ("inf", "-inf", "nan", "not-a-number"):
        parsed, err = fleet_command._parse_args(["--rows", "x", "--now", bad])
        assert parsed is None and "bad now" in err, bad


@_XFAIL
def test_now_huge_int_returns_bad_now_error():
    """FOUND BUG: ``--now`` with a huge int raises OverflowError instead of an error.

    ``float(10**400)`` raises ``OverflowError``, but ``_parse_args`` only
    catches ``(TypeError, ValueError)`` for ``--now`` (fleet_command.py:216),
    so the whole command crashes instead of returning ``"bad now"`` like
    every other unreadable value.
    """
    parsed, err = fleet_command._parse_args(
        ["--rows", "x", "--now", 10 ** 400]
    )
    assert parsed is None and "bad now" in err


@_XFAIL
def test_now_huge_negative_int_returns_bad_now_error():
    """FOUND BUG: ``--now`` with a huge negative int also raises OverflowError."""
    parsed, err = fleet_command._parse_args(
        ["--rows", "x", "--now", -(10 ** 400)]
    )
    assert parsed is None and "bad now" in err


@_XFAIL
def test_now_huge_int_via_main_exits_nonzero():
    """FOUND BUG: ``main`` with a huge-int ``--now`` crashes instead of rc 2."""
    import sys

    rc = fleet_command.main(["--rows", "/dev/null", "--now", 10 ** 400])
    assert rc == 2, rc
