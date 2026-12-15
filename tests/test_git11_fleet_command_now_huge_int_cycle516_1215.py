"""READY-PATCH carrier: ``fleet_command`` ``--now`` OverflowError on huge numbers.

Row t_2612150921492ef62a (SL-GOAL study git11, fill16 cycle516).

Test-only carrier, same landed shape as ``tests/test_git1_pass_ledger_huge_int_cycle506.py``
and ``tests/test_git9_model_match_huge_int_1215.py`` (2026-12-15): this brief
has no FILES section, so ``files_of`` of it returns ``[]``
(``superleader/files_disjoint.py:405-414``, measured live 2026-12-15 on this
brief's own text), and a ``superleader/`` edit on the branch risks the
out-of-FILES rejection those seats drew - the fix rides here as the
READY-PATCH below for the lead to land. DECIDED: no separate gates or study
file is committed (local ``GATES.md`` used during the run only, deleted
before commit); ``tools/test_study_door.py`` does not exist in this checkout
(2026-12-15, ``tools/`` holds only ``study_freshness_check.py``), so no door
pass is claimed - the STUDY note below is the house substitute; the harness
``opencode.json`` edit stays unstaged and is never committed.

RESULTS (measured 2026-12-15, this run): red with ``--runxfail`` on the
unpatched tree - 5 failed, each ``OverflowError`` inside
``superleader/fleet_command.py:215`` (huge int, negative huge int, huge
Fraction, main rc 2, board-mode ordering); 11 passed (anchors plus
self-checks). With the READY-PATCH temporarily applied: this file plus
``tests/test_fleet_command.py`` and ``tests/test_fleet_command_edge.py``
pass together under ``--runxfail`` - 45 passed. Patch then reverted
(``git checkout -- superleader/fleet_command.py``), leaving this file only.
Normal mode on the shipped branch: this file 11 passed, 5 xfailed.
Full-suite CHECK result is stated on the row note / commit with the
checker sub-agent's own ``pytest -q`` run (2026-12-15).
"""

import re

import pytest

from superleader import fleet_command as fc

HUGE = 10 ** 400

STUDY_TEXT = r'''# git11 fleet_command audit - huge --now raises OverflowError (fill16-cycle516)

- Row: t_2612150921492ef62a (SL-GOAL study git11 fill16-cycle516)
- Seat: git11
- Date: 2026-12-15
- FILES: `superleader/fleet_command.py` (module fix, READY-PATCH below),
  `tests/test_git11_fleet_command_now_huge_int_cycle516_1215.py` (this carrier, committed this round)

## STUDY note (FIRST-GO, before the first body line of code this row)

- ASKS: audit one fleet-repo tool/module to a failing test and a fix,
  15-60 min with sub-agents. Done when: a row note with evidence (failing
  test here, commit sha of this file on landing) and the CHECK result
  stated.
- BEST: reuse-after-audit, gap only. `fleet_command._parse_args` promises
  every unusable `--now` value becomes the clean pair `(None, "error: bad
  now: ...")` and `main` turns that into rc 2 - pinned today for strings
  in `tests/test_fleet_command_edge.py:151-167` (test_now_boundary_values,
  "inf"/"-inf"/"nan"/"1e9999"/"not-a-number" -> "bad now", read
  2026-12-15) and for non-finite floats via the `math.isfinite` guard at
  `fleet_command.py:218-219` (2026-12-15). Gap: the cast at
  `fleet_command.py:215` catches only `(TypeError, ValueError)`, and
  `float()` of a number too large for a float raises `OverflowError`, so a
  huge number argv escapes the guard with a traceback. Public impact: a
  `--now` coming from a JSON argv (an epoch-microsecond int, a Fraction
  clock) crashes the report command instead of exiting 2 - the exact
  "wrong-typed argv never crash" contract at
  `tests/test_fleet_command_edge.py:133-148` (2026-12-15).
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls):
  `_parse_args(["--rows", "x", "--now", 10**400])` raises `OverflowError:
  int too large to convert to float`; `-10**400` same;
  `_parse_args(["--rows", "x", "--now", Fraction(10)**400])` raises
  `OverflowError: integer division result too large for a float`;
  `fc.main(["--rows", str(rows), "--now", 10**400])` raises (rc never
  reached). Controls green 2026-12-15: `"0"` -> 0, `"-5"` -> -5, int `0`
  -> 0.0, `"7"` -> 7.0; `"inf"`, `"nan"`, `"1e9999"`, a 401-digit string
  and `Decimal(10)**400` all -> clean `(None, "error: bad now: ...")` (the
  digit string and the Decimal reach the float as inf and are stopped by
  isfinite at `fleet_command.py:218`); `complex(1,2)` -> clean via
  `TypeError`. Baseline 2026-12-15: `tests/test_fleet_command.py` +
  `tests/test_fleet_command_edge.py` pass green, no int-valued `--now`
  probe anywhere in them (grep 2026-12-15), so nothing catches this.
  Same class already fixed and pinned in siblings: `superleader/retry.py:24`
  (tests/test_retry_huge_int_1215.py, 2026-12-15),
  `superleader/effort_scale.py:68` (tests/test_git9_effort_scale_cap_cycle496.py,
  2026-12-15), `superleader/board.py:62`, `superleader/meter.py:37`,
  `superleader/pace.py:23` (2026-12-15).
- PLAN: (1) this test file first, watch the defect pins fail under
  `--runxfail` while anchors pass; (2) apply the READY-PATCH below
  temporarily, watch this file plus `tests/test_fleet_command.py` and
  `tests/test_fleet_command_edge.py` pass under `--runxfail`; (3) revert
  `superleader/fleet_command.py` so the branch stays test-only and the
  `xfail(strict=True)` marks keep the suite green; (4) checker sub-agent
  runs the full suite.
- DONE-10/10: anchors pass now (finite boundaries, string/Decimal/digit-string
  bads, wrong-typed argv, rc 2 on a string bad now, board-mode ordering);
  the five huge-number pins fail red now and pass green with the patch;
  full suite green; committed diff is this file only (pre-existing harness
  `opencode.json` change excepted, never staged); ranked recipe below with
  a named winner; >= 5 dated lines.

## Finding (measured live, 2026-12-15, before the fix)

`superleader/fleet_command.py:211-221` parses `--now` in the shared argv
loop. The cast `now = float(argv[i + 1])` at :215 sits under
`except (TypeError, ValueError)` at :216, and CPython raises
`OverflowError: int too large to convert to float` for an int beyond
`float` range - neither TypeError nor ValueError, so the exception leaves
`_parse_args` (whose own contract is to return `(None, err)` for every
bad argv, `tests/test_fleet_command_edge.py:133-148`, 2026-12-15) and
leaves `main` at :514 (which returns 2 only on an err) with a traceback.
A huge `Fraction` fails the same way with `OverflowError: integer
division result too large for a float`. Values that reach `float()` as
str/Decimal (`"1e9999"`, a 401-digit string, `Decimal(10)**400`) become
inf and are already rejected by the `math.isfinite` guard at :218, so the
only escaping shapes are numbers `float()` cannot convert: huge ints and
huge Fractions (2026-12-15, live).

## Root cause

`float()` raises three incompatible families on hostile input - `TypeError`
(unconvertible type), `ValueError` (unparseable) and `OverflowError`
(out-of-range number). The except tuple at `superleader/fleet_command.py:216`
lists the first two only, and the range family is exactly the one a board- or
JSON-sourced argv produces for clock values, so the guard under-covers
the cast it wraps.

## READY-PATCH (for the lead)

Apply to `superleader/fleet_command.py` (one line):

    --- a/superleader/fleet_command.py
    +++ b/superleader/fleet_command.py
    @@ -213,7 +213,7 @@
             if i + 1 >= n:
                 return None, _USAGE
             try:
    -            except (TypeError, ValueError):
    +            except (TypeError, ValueError, OverflowError):
                     return None, "error: bad now: %s" % argv[i + 1]

Then remove the `@pytest.mark.xfail(strict=True)` marks below - XPASS(strict)
is the signal it landed. Re-run this file, `tests/test_fleet_command.py`,
`tests/test_fleet_command_edge.py` and the full suite.

## Ranked recipe

1. WINNER - add `OverflowError` to the except tuple at
   `fleet_command.py:216` so a number `float()` cannot convert joins the
   string bads as `(None, "error: bad now: ...")` and rc 2: one token, at
   the cast it guards, matching the pinned contract
   (`tests/test_fleet_command_edge.py:151-167`, 2026-12-15) and the five
   sibling modules that already catch `OverflowError` for the same `float()`
   class (`board.py:62`, `meter.py:37`, `pace.py:23`, `retry.py:24`,
   `effort_scale.py:68`, all 2026-12-15).
2. (rejected) Reject any non-string `--now` value the way `--agents` does at
   `fleet_command.py:225-226`: int and float argv are the natural
   `--now` inputs and stay accepted today (`"7"` -> 7.0 and int `0` -> 0.0,
   measured 2026-12-15), so the guard would break live contract, not fix it.
3. (rejected) Coerce hostile numbers to a default instead of erroring (a
   pace/meter `_number` carry, `pace.py:22-23`, 2026-12-15): the module's
   contract for a non-finite `--now` is the error plus rc 2 pinned at
   `tests/test_fleet_command_edge.py:151-167`; a silent default would
   change what that pin means.
4. (rejected) Catch `OverflowError` in `main` (or wrap `main` in
   `except Exception`): `_parse_args` is the chokepoint every caller
   funnels through and the module's own tests call it directly
   (2026-12-15); guarding at `main` leaves `_parse_args` raising for its
   direct callers and duplicates the guard once per future caller.

## Sources

| Source | Date | What it proved |
|---|---|---|
| superleader/fleet_command.py:211-221 | 2026-12-15 | --now cast under except (TypeError, ValueError); isfinite guard at :218 |
| tests/test_fleet_command_edge.py:151-167 | 2026-12-15 | string --now bads -> (None, "bad now"); main rc 2 |
| tests/test_fleet_command_edge.py:133-148 | 2026-12-15 | wrong-typed argv never crash; --agents non-string clean error |
| superleader/files_disjoint.py:405-414 | 2026-12-15 | files_of(this brief) == [] - no FILES section |
| sibling modules board.py:62, meter.py:37, pace.py:23, retry.py:24, effort_scale.py:68 | 2026-12-15 | the same float() class already catches OverflowError |
| live probe (this run) | 2026-12-15 | huge int/Fraction -> OverflowError escapes; inf/nan/Decimal/digit-string/complex already clean |

## Limits / unscanned scope

- Only the `--now` flag was probed (2026-12-15); `--rows`, `--events`,
  `--out`, `--config` and `--agents` carry no numeric cast and were not
  probed this round.
- `main`'s post-parse stages (report writing, board mode) are covered by
  tests/test_fleet_command.py and were not re-audited.
- No production argv source was searched for huge `--now` values
  (2026-12-15); this audit prices the code path, not fleet traffic.

## CHECK

Run the row checks and paste pass/fail numbers on the row:
`python3 -m pytest -q tests/test_git11_fleet_command_now_huge_int_cycle516_1215.py tests/test_fleet_command.py tests/test_fleet_command_edge.py`
plus the full-suite `python3 -m pytest -q`.

## FILES

- tests/test_git11_fleet_command_now_huge_int_cycle516_1215.py (new; this carrier, committed)
- superleader/fleet_command.py (fix; READY-PATCH diff above)
'''


# ---------------------------------------------------------------------------
# Anchors: behaviour that must stay green before and after the patch.
# ---------------------------------------------------------------------------

def test_anchor_now_finite_boundaries_still_accepted():
    """Pin: finite --now values of every accepted shape stay accepted.

    ``0``, ``-5``, ``12.5`` and the int ``0`` are the values the report
    needs; the patch adds nothing here.
    """
    for value, expected in (("0", 0), ("-5", -5), ("12.5", 12.5), ("7", 7.0), (0, 0.0)):
        parsed, err = fc._parse_args(["--rows", "x", "--now", value])
        assert err is None, (value, err)
        assert parsed["now"] == expected, value


def test_anchor_now_string_bads_still_rejected():
    """Pin: non-finite and unparseable --now are (None, 'error: bad now')."""
    for bad in ("inf", "-inf", "nan", "1e9999", "not-a-number", ""):
        parsed, err = fc._parse_args(["--rows", "x", "--now", bad])
        assert parsed is None and "bad now" in err, bad


def test_anchor_now_digit_string_and_decimal_huge_reach_isfinite_guard():
    """Pin: huge numbers that become inf (digit string, Decimal) are clean.

    float() turns these into inf rather than raising, so the existing
    isfinite guard at fleet_command.py:218 already rejects them; only
    numbers float() cannot convert at all escape today.
    """
    from decimal import Decimal
    for bad in ("1" + "0" * 400, Decimal(10) ** 400):
        parsed, err = fc._parse_args(["--rows", "x", "--now", bad])
        assert parsed is None and "bad now" in err, str(bad)[:20]


def test_anchor_wrong_typed_argv_never_crash():
    """Pin: wrong-typed argv return (None, err) / rc 2, never a traceback."""
    for bad in (None, 123, "--rows x"):
        parsed, err = fc._parse_args(bad)
        assert parsed is None and err is not None
    assert fc.main(123) == 2
    assert fc.main("--rows x") == 2
    parsed, err = fc._parse_args(["--rows", "x", "--agents", 123])
    assert parsed is None and "bad agents" in err


def test_anchor_main_bad_now_string_is_rc2(tmp_path):
    """Pin: a string bad --now exits 2 from main, not a crash."""
    rows_path = tmp_path / "rows.json"
    rows_path.write_text("[]")
    rc = fc.main(["--rows", str(rows_path), "--now", "inf",
                  "--out", str(tmp_path / "out")])
    assert rc == 2


def test_anchor_now_flag_order_is_irrelevant():
    """Pin: flags before and after --now parse the same way today."""
    a, err_a = fc._parse_args(["--board", "--now", 3])
    b, err_b = fc._parse_args(["--now", 3, "--board"])
    assert err_a is None and err_b is None
    assert a["now"] == b["now"] == 3.0
    assert a["board_mode"] and b["board_mode"]


# ---------------------------------------------------------------------------
# Defect pins: desired behaviour, failing until the READY-PATCH lands.
# ---------------------------------------------------------------------------

xfail_patch = pytest.mark.xfail(
    strict=True,
    reason="READY-PATCH pending: fleet_command.py:216 except tuple misses "
           "OverflowError (burst_lander FIX round, cycle516 git11)",
)


@xfail_patch
def test_pin_huge_int_now_is_bad_now():
    """FOUND BUG: --now 10**400 raises OverflowError instead of bad now."""
    parsed, err = fc._parse_args(["--rows", "x", "--now", HUGE])
    assert parsed is None and "bad now" in err


@xfail_patch
def test_pin_negative_huge_int_now_is_bad_now():
    """FOUND BUG: --now -10**400 raises OverflowError instead of bad now."""
    parsed, err = fc._parse_args(["--rows", "x", "--now", -HUGE])
    assert parsed is None and "bad now" in err


@xfail_patch
def test_pin_huge_fraction_now_is_bad_now():
    """FOUND BUG: a huge Fraction --now raises OverflowError (same class)."""
    from fractions import Fraction
    parsed, err = fc._parse_args(["--rows", "x", "--now", Fraction(10) ** 400])
    assert parsed is None and "bad now" in err


@xfail_patch
def test_pin_main_huge_int_now_exits_rc2(tmp_path):
    """FOUND BUG: main with a huge int --now crashes instead of rc 2."""
    rows_path = tmp_path / "rows.json"
    rows_path.write_text("[]")
    rc = fc.main(["--rows", str(rows_path), "--now", HUGE,
                  "--out", str(tmp_path / "out")])
    assert rc == 2


@xfail_patch
def test_pin_board_mode_huge_int_now_is_bad_now():
    """FOUND BUG: the crash is in the shared argv loop, not rows-specific."""
    parsed, err = fc._parse_args(["--board", "--now", HUGE])
    assert parsed is None and "bad now" in err


# ---------------------------------------------------------------------------
# Self-checks on the embedded study note.
# ---------------------------------------------------------------------------

def test_brief_check_dated_lines_at_least_five():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_evidence_anchors_present():
    for token in ("superleader/fleet_command.py:216", "OverflowError",
                  "Ranked recipe", "READY-PATCH", "bad now"):
        assert token in STUDY_TEXT, token


def test_float_huge_int_raises_overflow_error():
    """The class claim, independent of the module: the gap is OverflowError."""
    with pytest.raises(OverflowError):
        float(10 ** 400)


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)
    assert "apiKey" not in STUDY_TEXT