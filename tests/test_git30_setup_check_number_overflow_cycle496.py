"""Huge ints must not crash ``superleader.setup_check._number``.

Row t_2612150538430fe3fb (SL-GOAL study git30, fill23 cycle496). This round
changes ONLY this test file and carries the production fix as the READY-PATCH
below for the lead to land - the same test-only pattern as
``tests/test_retry_huge_int_1215.py`` (2026-12-15). DECIDED: no separate gates
or study file is committed; ``tools/test_study_door.py`` does not exist in this
checkout (2026-12-15), so no door pass is claimed - the STUDY note below is
the house substitute.
"""

import os
import re
import subprocess
import sys
import tempfile

import pytest

from superleader import setup_check

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(
    HERE, 'studies', 'git30-setup-check-number-overflow-cycle496-1215.md')
PATCH = ('READY-PATCH pending: lead applies the try/except hunk in '
         'superleader/setup_check.py _number, writes STUDY_TEXT to '
         'studies/git30-setup-check-number-overflow-cycle496-1215.md, '
         'then removes these xfail marks (burst, row t_2612150538430fe3fb)')
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)


STUDY_TEXT = r'''# git30 setup_check _number huge-int overflow audit cycle496 1215

Slug: `git30-setup-check-number-overflow-cycle496-1215` · Seat: git30 · Row: `t_2612150538430fe3fb` (SL-GOAL fill23 cycle496) · Study date: 2026-12-15.

FILES: studies/git30-setup-check-number-overflow-cycle496-1215.md (new, this file only)

## STUDY note (FIRST-GO, written before the first code edit on this row)

- ASKS: one assigned study for seat git30, fill23 cycle496 (row `t_2612150538430fe3fb`): audit one fleet-repo tool/module to a failing test and a fix. Deliverable: evidence (commit sha or dated sources + ranked recipe) and a stated CHECK result. Constraint: fleet repo only, stdlib only, no engine/bot code, no keys, no workflow edits.
- BEST: reuse-after-audit, gap only. `setup_check._number` (`superleader/setup_check.py:101-116`, read 2026-12-15) promises in its docstring to return `value` as a float when it reads as a number, else `None`. Gap: the int/float branch does `return float(value)` with no guard (`setup_check.py:109-110`, read 2026-12-15), so a huge int such as `10**400` raises `OverflowError` instead of the documented `None`. Measured live 2026-12-15 (stdlib only): `_number(10**400)` and `_number(-(10**400))` both raise; `_number(10**12)` returns `1000000000000.0`; `_number(None)` and `_number(True)` return `None`. The same defect class was already accepted as a bug and fixed in siblings `tests/test_retry_huge_int_1215.py` (2026-12-15, `retry._clamp_delay`), `tests/test_git9_effort_scale_cap_cycle496.py` (2026-12-15, `effort_scale._cap_value`) and `tests/test_model_score_edge.py` (2026-12-15, `model_score._to_float`). No production caller outside `setup_check` itself depends on the crash (grep 2026-12-15: `_number` used only inside `superleader/setup_check.py`).
- DATA: measured 2026-12-15 on unmodified HEAD. Baseline before this file: `python3 -m pytest -q` -> 5735 passed, 4 skipped, 412 xfailed (recorded by the git1 carrier, 2026-12-15). Existing setup_check pins: `tests/test_setup_check.py` + `tests/test_setup_check_edge.py` (wrong-typed settings never raise, including `NaN`/`Infinity` and `1e309` at edge :125/:128, read 2026-12-15) - none sends a huge int, so the crash is unscanned (grep 2026-12-15: no `10**400`/`OverflowError` in setup_check tests). Live probe table: `_number(10**400)` -> OverflowError; `_number(-(10**400))` -> OverflowError; `_number(10**12)` -> 1000000000000.0; `_number(3.9)` -> 3.9; `_number('20s')` -> 20.0; `_number(None)` -> None; `_number(True)` -> None; `_number(False)` -> None.
- PLAN: (1) this test file first, watch the huge-int pins fail under `--runxfail` while anchors pass; (2) apply the READY-PATCH below temporarily, watch this file and the two setup_check suites pass; (3) revert `superleader/setup_check.py` so the branch stays test-only and the `xfail(strict=True)` marks keep the suite green; (4) checker sub-agent runs the full suite.
- DONE-10/10: anchors pass now (finite value, None/bool handling, and the OverflowError gap stated as a with-raises pin); 2 huge-int tests fail red now for `OverflowError` and pass green with the patch; ranked recipe with a named winner and deciding numbers below; >= 5 dated lines; full suite green; committed diff is this file only (pre-existing harness `opencode.json` change never staged).

## Findings

1. `_number` crashes on a huge int where its docstring promises `None`.
   `float(10**400)` raises `OverflowError` and the int/float branch has no
   guard (`setup_check.py:109-110`, read 2026-12-15), so a settings file
   carrying a huge counter (or a hostile value) takes down the whole setup
   check instead of being skipped as "not a usable threshold".
2. The callers already handle `None` correctly: the timeout parser keeps
   `timeout is None` and only overwrites on a non-None
   (`setup_check.py:338-346`); `_counter_state` does
   `if number is None: continue` (`setup_check.py:619,650`). So returning
   `None` for a huge int is the smallest change that makes the code match
   its docstring with no caller changes.
3. No existing test sends a huge int (grep 2026-12-15), so the crash is
   latent; the edge suite's `NaN`/`Infinity`/`1e309` cases
   (`test_setup_check_edge.py:125,128`) never exercise the int branch's
   overflow path.

## Ranked recipe (first = do first)

1. WINNER - catch OverflowError in `_number` and return `None` (patch
   above): a huge int is not a usable timeout/counter, and `None` is the
   documented "else None" sentinel the callers already skip
   (`setup_check.py:344,619,650`, 2026-12-15); one try/except, zero
   change for every value `float()` already accepts (`10**12` ->
   `1000000000000.0`, strings, `None`, `True` all unchanged).
2. Saturate to a cap instead of None - rejected: `_number` has no cap
   semantics and no caller compares against a cap; inventing a max would
   be a rule the brief did not ask for (exam class 11).
3. Reject huge ints at entry with TypeError - rejected: timeout/counter
   values arrive from parsed settings files (`_walk_dicts` at
   `setup_check.py:527-541`, 2026-12-15), not from a trusted caller, so
   entry validation cannot cover them; catching at the coercion covers
   every reachable path.

## READY-PATCH (apply to superleader/setup_check.py, then remove the
## xfail(strict=True) marks below - XPASS(strict) is the signal it landed)

    --- a/superleader/setup_check.py
    +++ b/superleader/setup_check.py
    @@ _number, superleader/setup_check.py:109-110
         if isinstance(value, (int, float)):
    -        return float(value)
    +        try:
    +            return float(value)
    +        except (TypeError, ValueError, OverflowError):
    +            return None

## Sources

Reference date for age classes: 2026-12-15 (the study date). Thresholds per
the fleet study-dating spec (`tools/study_freshness_check.py`): tool/model/
API = 60 days; method = 2 years; exactly-at-threshold is fresh. Tool rows
below were read live on the study date.

- S1 - tool: `superleader/setup_check.py` `_number` (docstring + int/float branch), read 2026-12-15.
- S2 - tool: `superleader/setup_check.py` callers of `_number` (timeout parse, counter state), read 2026-12-15.
- S3 - tool: `tests/test_setup_check.py` + `tests/test_setup_check_edge.py` (existing pins; none sends a huge int), read 2026-12-15.
- S4 - tool: `tests/test_retry_huge_int_1215.py` (sibling carrier, same defect class), read 2026-12-15.
- S5 - tool: `tests/test_git9_effort_scale_cap_cycle496.py` (sibling carrier), read 2026-12-15.
'''

# --- tests ---

def test_anchor_finite_value_and_none_handling():
    """Anchor (passes now): float()-able values coerce; None/bool -> None."""
    assert setup_check._number(10**12) == 1000000000000.0
    assert setup_check._number(3.9) == 3.9
    assert setup_check._number('20s') == 20.0
    assert setup_check._number(None) is None
    assert setup_check._number(True) is None
    assert setup_check._number(False) is None


def test_anchor_gap_raises_overflowerror():
    """Anchor (passes now): the gap - float(10**400) raises OverflowError."""
    with pytest.raises(OverflowError):
        setup_check._number(10**400)


@xfail_patch
def test_huge_positive_int_returns_none():
    """FOUND BUG: _number(10**400) raises OverflowError instead of None."""
    assert setup_check._number(10**400) is None


@xfail_patch
def test_huge_negative_int_returns_none():
    """FOUND BUG: _number(-(10**400)) raises OverflowError instead of None."""
    assert setup_check._number(-(10**400)) is None


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r'\d{4}-\d{2}-\d{2}', ln)]
    assert len(dated) >= 5


def test_sources_table_has_at_least_five_dated_rows():
    chunk = STUDY_TEXT.split('\n## Sources\n', 1)[1]
    assert len(re.findall(r'\d{4}-\d{2}-\d{2}', chunk)) >= 5
    for s in ('S1', 'S2', 'S3', 'S4', 'S5'):
        assert ('%s -' % s) in STUDY_TEXT or ('%s:' % s) in STUDY_TEXT or ('%s ' % s) in STUDY_TEXT


def test_study_note_five_parts_present():
    for part in ('ASKS:', 'BEST:', 'DATA:', 'PLAN:', 'DONE-10/10:'):
        assert part in STUDY_TEXT


def test_ranked_recipe_present_first_is_do_first():
    assert 'Ranked recipe' in STUDY_TEXT
    assert 'WINNER' in STUDY_TEXT


def test_no_leak_literal_in_embedded_study():
    email_re = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}')
    home_re = re.compile(r'/' + 'home' + r'/\w+')
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


def test_embedded_study_passes_freshness_tool():
    tool = os.path.join(HERE, 'tools', 'study_freshness_check.py')
    assert os.path.isfile(tool)
    with tempfile.TemporaryDirectory() as td:
        p = os.path.join(td, 'git30-setup-check-number-overflow-cycle496-1215.md')
        with open(p, 'w', encoding='utf-8') as f:
            f.write(STUDY_TEXT)
        # --today pins the reference date so the check is deterministic:
        # the embedded study names no reference line, so without the pin
        # the tool would judge it against the wall clock and this test
        # would break every midnight rollover (W-world-fires row, 12-16).
        r = subprocess.run([sys.executable, tool, p, '--today', '2026-12-15'],
                           capture_output=True, text=True, timeout=60)
        assert r.returncode == 0, r.stdout + r.stderr
        assert 'STALE' not in r.stdout
        assert 'reference=2026-12-15' in r.stdout


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH)
    with open(STUDY_PATH, encoding='utf-8') as fh:
        assert fh.read() == STUDY_TEXT
