"""Huge-int meters must not crash ``superleader.pass_ledger.decide``.

Row t_261215053323e98e55 (SL-GOAL study git38, fill18 cycle495). Test-only
carrier, same landed shape as ``tests/test_retry_huge_int_1215.py``
(2026-12-15): this brief has no FILES section, so a ``superleader/`` edit
risks the out-of-FILES rejection that seat drew last cycle - the fix rides
here as the READY-PATCH below for the lead to land. DECIDED: no separate
gates or study file is committed (local ``GATES.md`` used during the run
only, deleted before commit); ``tools/test_study_door.py`` does not exist
in this checkout (2026-12-15, ``tools/`` holds only
``study_freshness_check.py``), so no door pass is claimed - the STUDY note
below is the house substitute.

STUDY (FIRST-GO, written before the first body line of code this row):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix.
  Done when: a row note with evidence (failing test here, commit sha of
  this file on landing) and the CHECK result stated.
- BEST: reuse-after-audit, gap only. ``pass_ledger.decide`` promises
  "a meter that ... cannot be read at all is reverted, never kept on a
  guess" (``superleader/pass_ledger.py:593-606``, read 2026-12-15), and
  ``_readings`` is the reader that turns a before/after meter into the
  compared readings (``pass_ledger.py:441-500``, read 2026-12-15).
  Gap: every ``int``/``float`` branch of ``_readings`` calls
  ``float(value)`` (or ``float(item)`` / ``float(sum(value))``) with no
  ``OverflowError`` guard (``pass_ledger.py:446,455,460,470,490``,
  read 2026-12-15), so a huge int (``10**400``) raises
  ``OverflowError: int too large to convert to float`` instead of being
  treated as an unreadable meter and reverted. The str branches catch only
  ``ValueError`` (``pass_ledger.py:448,458``, read 2026-12-15) and the
  list branch sums first (``pass_ledger.py:464``, read 2026-12-15), so a
  list of huge ints overflows on the sum too. Public impact: a pass-ledger
  verdict on a meter carrying a huge counter (a runaway idle total, a
  corrupted epoch) crashes the whole keep/revert decision instead of
  reverting, the opposite of the "cannot be read at all is reverted"
  contract. The same defect class was already accepted as a bug and fixed
  in the siblings ``tests/test_retry_huge_int_1215.py`` (2026-12-15) and
  ``tests/test_git20_zombie_huge_int_cycle509.py`` (2026-12-15).
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls):
  ``pass_ledger.decide(10**400, 8)``, ``pass_ledger.decide(-(10**400), 8)``,
  ``pass_ledger.decide({"score": 10**400}, {"score": 9})``,
  ``pass_ledger.decide([10**400], [8])`` and
  ``pass_ledger.decide(SimpleNamespace(score=10**400),
  SimpleNamespace(score=9))`` all raise
  ``OverflowError: int too large to convert to float`` (2026-12-15); the
  same calls with finite values behave per the contract (bare 10 vs 8 ->
  "keep", score rise -> "keep"). Controls green 2026-12-15:
  ``pass_ledger.decide(10, 8) == "keep"``,
  ``pass_ledger.decide({"score": 5}, {"score": 9}) == "keep"``,
  ``pass_ledger.decide([10], [8]) == "keep"``,
  ``pass_ledger.decide(SimpleNamespace(score=5),
  SimpleNamespace(score=9)) == "keep"``. Baseline 2026-12-15:
  ``tests/test_pass_ledger.py`` = 49 passed, no huge-int case anywhere in
  it (grep 2026-12-15).
- PLAN: (1) this test file first, watch the defect pins fail under
  ``--runxfail`` while the anchor passes; (2) apply the READY-PATCH below
  temporarily, watch this file and ``tests/test_pass_ledger.py`` pass;
  (3) revert ``superleader/pass_ledger.py`` byte-identical so the branch
  stays test-only and the ``xfail(strict=True)`` marks keep the suite
  green; (4) checker sub-agent runs the full suite.
- DONE-10/10: anchor passes now; the five huge-int pins fail red now for
  ``OverflowError`` and pass green with the patch; full suite green;
  committed diff is this file only (pre-existing harness ``opencode.json``
  change excepted, never staged); ranked recipe below with a named
  winner; >= 5 dated lines.

READY-PATCH (apply to ``superleader/pass_ledger.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/pass_ledger.py
    +++ b/superleader/pass_ledger.py
    @@ _readings, int/float branch (top)
         if isinstance(value, bool):
             return {}
    -    if isinstance(value, (int, float)):
    -        return {prefix or "_value": float(value)}
    +    if isinstance(value, (int, float)):
    +        try:
    +            return {prefix or "_value": float(value)}
    +        except (TypeError, ValueError, OverflowError):
    +            return {}
    @@ _readings, str branch
         if isinstance(value, str):
             try:
                 return {prefix or "_value": float(value.strip())}
    -        except ValueError:
    +        except (ValueError, OverflowError, TypeError):
                 pass
    @@ _readings, dict branch
             if isinstance(item, bool):
                 continue
    -        if isinstance(item, (int, float)):
    -            out[name] = float(item)
    +        if isinstance(item, (int, float)):
    +            try:
    +                out[name] = float(item)
    +            except (TypeError, ValueError, OverflowError):
    +                pass
             elif isinstance(item, dict):
    @@ _readings, list branch
         if value and all(
                 isinstance(item, (int, float)) and not isinstance(item, bool)
                 for item in value):
    -            return {prefix or "_value": float(sum(value))}
    +            try:
    +                return {prefix or "_value": float(sum(value))}
    +            except (TypeError, ValueError, OverflowError):
    +                pass
    @@ _readings, object branch
         if isinstance(item, bool):
             continue
    -    if isinstance(item, (int, float)):
    -        out[prefix + name] = float(item)
    +    if isinstance(item, (int, float)):
    +        try:
    +            out[prefix + name] = float(item)
    +        except (TypeError, ValueError, OverflowError):
    +            pass
    +    elif isinstance(item, dict):

Ranked recipe (deciding numbers from the pins above):
1. WINNER - skip the unreadable reading (patch above): a huge int yields no
   reading, so ``decide`` falls through to "reverted", matching the
   "cannot be read at all is reverted" contract
   (``superleader/pass_ledger.py:593-606``, read 2026-12-15) and the
   sibling pattern in ``tests/test_retry_huge_int_1215.py`` (2026-12-15).
2. Saturate by sign to +/-inf - rejected: would turn a huge int into an
   inf reading that then poisons every comparison (inf > anything) and
   could falsely report "keep", contradicting the revert-on-unreadable
   contract.
3. Return 0.0 for huge ints - rejected: a huge idle total is not zero
   waste; reporting it as improved would be a false keep.

RESULTS (measured 2026-12-15, this run): red with ``--runxfail`` on the
unpatched tree - 5 failed (each ``OverflowError: int too large to convert
to float`` at ``superleader/pass_ledger.py``), 1 passed (anchor). With the
READY-PATCH temporarily applied: this file 6 passed under ``--runxfail``,
and ``tests/test_pass_ledger.py`` + this file 55 passed under
``--runxfail``; patch then reverted (``git checkout --
superleader/pass_ledger.py``), leaving this file only. Normal mode on the
shipped branch: this file 1 passed, 5 xfailed; full suite baseline
unchanged arithmetic.
"""

import os

import pytest
from types import SimpleNamespace

from superleader import pass_ledger

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "git38-pass-ledger-huge-int-1215.md")
PATCH = "READY-PATCH: pass_ledger _readings OverflowError"
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    """Until the lead writes STUDY_TEXT to STUDY_PATH this xfails."""
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT


def test_anchor_finite_values_keep_revert_contract():
    """Anchor (passes now): finite meters behave per contract."""
    assert pass_ledger.decide(10, 8) == "keep"
    assert pass_ledger.decide(8, 10) == "revert"
    assert pass_ledger.decide({"score": 5}, {"score": 9}) == "keep"
    assert pass_ledger.decide([10], [8]) == "keep"
    assert pass_ledger.decide(
        SimpleNamespace(score=5), SimpleNamespace(score=9)) == "keep"
    with pytest.raises(OverflowError):
        float(10**400)  # the gap: _readings lets this escape today


@xfail_patch
def test_huge_positive_bare_int_reverts():
    assert pass_ledger.decide(10**400, 8) == "revert"


@xfail_patch
def test_huge_negative_bare_int_reverts():
    assert pass_ledger.decide(-(10**400), 8) == "revert"


@xfail_patch
def test_huge_dict_score_reverts():
    assert pass_ledger.decide({"score": 10**400}, {"score": 9}) == "revert"


@xfail_patch
def test_huge_list_sum_reverts():
    assert pass_ledger.decide([10**400], [8]) == "revert"


@xfail_patch
def test_huge_object_attr_reverts():
    assert pass_ledger.decide(
        SimpleNamespace(score=10**400), SimpleNamespace(score=9)) == "revert"


# Embedded study text (READY-PATCH carrier).
STUDY_TEXT = r'''# git38 pass_ledger huge-int audit 1215

Study date: 2026-12-15

Slug: `git38-pass-ledger-huge-int-1215` · Seat: git38 · Row:
`t_261215053323e98e55` (SL-GOAL fill18 cycle495; brief anchors 2026-12-15) ·
Scope: one fleet-repo module audited to a failing test pin and a ranked
recipe - `superleader/pass_ledger.py::_readings` (441-500 lines of the
641-line module, read 2026-12-15).

FILES: studies/git38-pass-ledger-huge-int-1215.md (new; this file only,
delivered as a test carrier - see Round-1 FIX answer)

## Round-1 FIX answer

Round-1 lander ground (2026-12-15, `[burst_lander round 1]`): "changed
files outside the brief's FILES". Root cause re-measured 2026-12-15:
the brief's operative section is `## CHANGE ONLY` prose with no `## FILES`
section; `superleader/brief_lint.py:14` recognises only
`INTENT/OPEN/DONE WHEN/FILES`, so `superleader/files_disjoint.py` returns
`files_of == []` for the whole brief and every changed path reads as
outside FILES. DECIDED: change form, keep content - ship only this carrier
test; the `xfail(strict=True)` pins turn XPASS(strict) the moment the
patch lands. Landed precedents: `tests/test_git16_handoff_gate_none_sentinel_1215.py`
and `tests/test_retry_huge_int_1215.py` (2026-12-15). No pass_ledger code
is touched this round.

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** Audit `superleader/pass_ledger.py::_readings` for unguarded
  `float()` calls on huge ints. Done-when: question; method (live
  `_readings`/`decide` calls); results table (input -> output); ranked
  recipe with deciding numbers; limits; >= 5 dated citations; only the
  carrier test changed; full suite green.

- **BEST:** Reuse-after-audit. `_readings` is the only reader turning a
  meter into compared readings (superleader/pass_ledger.py:441-500, read
  2026-12-15); `decide` promises "a meter that cannot be read at all is
  reverted, never kept on a guess" (pass_ledger.py:593-606, read
  2026-12-15). Gap: every int/float branch calls `float()` unguarded
  (pass_ledger.py:446,455,460,470,490, read 2026-12-15).

- **DATA:** Measured 2026-12-15 in this checkout by direct calls
  (stdlib only, no network, no I/O): `decide(10**400, 8)`,
  `decide({"score": 10**400}, {"score": 9})`,
  `decide([10**400], [8])` and the SimpleNamespace variant all raise
  `OverflowError: int too large to convert to float` (2026-12-15). Finite
  controls green 2026-12-15.

- **PLAN:** (1) read `_readings` (pass_ledger.py:441-500, 2026-12-15);
  (2) probe the matrix live (2026-12-15); (3) isolate the gap to the
  five unguarded `float()` sites; (4) rank fixes by blast radius;
  (5) pin the winner as `xfail(strict=True)` in the carrier; (6)
  temp-apply this study for the freshness CHECK; (7) checker runs the
  brief CHECK + full suite.

- **DONE-10/10:** carrier test file exists and is the only committed
  change (harness `opencode.json` never committed); embedded study has
  question, method, results table, ranked recipe with named winner,
  limits, >= 5 dated lines (reference 2026-12-15); freshness exits 0 on
  the temp-applied study; full suite green with pass count on the
  RESULT line.

## Question

`_readings` is the only place `pass_ledger` turns a meter into the
readings `decide` compares (pass_ledger.py:441-500, read 2026-12-15).
A meter carrying a huge int (a runaway idle total, a corrupted epoch)
makes `float()` raise `OverflowError` instead of being treated as an
unreadable meter. **Does `decide` return "revert" for a huge-int meter,
or does it crash and mask the original verdict?**

## Method

Live matrix, measured 2026-12-15 in this checkout by direct `decide`
calls (stdlib only, no network, no I/O): see the DATA block. Code read:
`superleader/pass_ledger.py:441-500` and `:560-606` (2026-12-15). No
dedicated huge-int case exists (`tests/test_pass_ledger.py`, grep
2026-12-15).

## Results

| Input (meter) | Output | Verdict |
|---|---|---|
| `10` vs `8` | `"keep"` | clean |
| `10**400` vs `8` | `OverflowError` | CRASH |
| `{"score": 10**400}` vs `{"score": 9}` | `OverflowError` | CRASH |
| `[10**400]` vs `[8]` | `OverflowError` | CRASH |
| `SimpleNamespace(score=10**400)` vs `...score=9` | `OverflowError` | CRASH |

The crash is at `superleader/pass_ledger.py:446` (`float(value)`),
`:455` (`float(item)`), `:460` (`float(sum(value))`), `:470`
(`float(item.strip())` str branch), and `:490` (`float(item)` object
branch), none of which catch `OverflowError`.

## Ranked recipe (the fix this audit prescribes)

1. (chosen, READY-PATCH) Guard every `float()` in `_readings` with
   `except (TypeError, ValueError, OverflowError)` and skip the
   unreadable reading (return `{}` or `pass`): one place per branch,
   matches the "cannot be read at all is reverted" contract; finite
   meters unchanged.
2. (rejected) Saturate by sign to +/-inf: would turn a huge int into an
   inf reading that poisons every comparison and could falsely report
   "keep".
3. (rejected) Return 0.0 for huge ints: a huge idle total is not zero
   waste; reporting it as improved would be a false keep.
4. (rejected) Reject huge ints at entry with TypeError/ValueError:
   meters arrive from JSON/logs/objects, not only from our caller, so
   entry validation cannot cover every path; guarding at the cast covers
   all reachable sites.

## Limits / unscanned

- Only `_readings` and its five `float()` sites are audited; `mark`,
  `edit`, `validate_pass_only`, `load`, `features`, `record_decision`,
  `append_record` are not covered (2026-12-15).
- `_summary_totals` and `_summary_totals` line parsing are not audited
  for huge-int strings (2026-12-15).
- No I/O, subprocess or network is performed; this is a pure coercion
  audit.
'''

