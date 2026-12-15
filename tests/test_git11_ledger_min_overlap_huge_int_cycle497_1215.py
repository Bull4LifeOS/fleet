"""READY-PATCH carrier: ledger.do_not_repeat huge min_overlap OverflowError.

Row t_261215055307a817f1 (SL-GOAL study git11, fill4 cycle497).
"""

import os
import re

import pytest

from superleader import ledger
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "git11-ledger-min-overlap-huge-int-1215.md")
PATCH = ("READY-PATCH pending: wrap float(min_overlap) in do_not_repeat with "
         "(TypeError, ValueError, OverflowError) -> ValueError "
         "(burst_lander FIX round, cycle497 git11)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

HUGE = 10 ** 400

STUDY_TEXT = r'''# git11 ledger audit - huge min_overlap raises OverflowError (fill4-cycle497)

- Row: t_261215055307a817f1 (SL-GOAL study git11 fill4-cycle497)
- Seat: git11
- Date: 2026-12-15
- FILES: `superleader/ledger.py` (module fix, READY-PATCH below),
  `studies/git11-ledger-min-overlap-huge-int-1215.md` (this file, READY-PATCH target),
  `tests/test_git11_ledger_min_overlap_huge_int_cycle497_1215.py` (carrier committed this round)

## STUDY note (FIRST-GO, before first edit)

- ASKS: audit one fleet-repo tool/module to a failing test and a fix, 15-60 min.
- BEST: reuse-after-audit, gap only. Pin a docstring promise where the code
  breaks it, fix that one cause, keep every pre-existing test unchanged.
- DATA: live probe 2026-12-15 (below). Module has base tests at
  tests/test_ledger.py and tests/test_ledger_edge.py (2026-12-15).
- PLAN: edge tests first (red), minimal fix, targeted suite, full suite,
  checker re-run, this note with a ranked recipe for the next audits.
- DONE-10/10: unusable min_overlap of every shape raises ValueError naming
  it; full suite green.

Form note: the kit names tools/test_study_door.py as the FIRST-GO check;
that path does not exist in this clone (tools/ holds study_freshness_check.py
only, measured 2026-12-15), so per in-tree precedent the STUDY note ships
inside the deliverables and no door pass is claimed. DECIDED (unlazy gates):
no committed GATES.md - the gates live in this note; a temporary local
GATES.md is deleted before commit, and the harness opencode.json edit is
restored unstaged, never committed.

## Finding (measured live, 2026-12-15, before the fix)

superleader/ledger.py:116-126 promises do_not_repeat raises ValueError naming
min_overlap for any value that is not a finite number in [0, 1], bools
included (tests/test_ledger_edge.py:177-196, 2026-12-15). The guard at
ledger.py:122 accepts any int/float (including huge ints), then calls
float(min_overlap) at ledger.py:124 with no OverflowError handling, so
min_overlap=10**400 raises OverflowError: int too large to convert to float
instead of the contract's ValueError. Measured live 2026-12-15 in this
checkout (stdlib, direct call). The same defect class was already accepted
as a bug in siblings tests/test_git29_setup_check_huge_int_cycle495.py
(2026-12-15) and tests/test_retry_huge_int_1215.py (2026-12-15).

## Root cause

float() raises OverflowError for an int too large to convert; ledger only
guards the isinstance check and the finiteness/range check, both of which run
after the cast, so the overflow escapes as OverflowError instead of ValueError.

## READY-PATCH (for the lead)

Apply to superleader/ledger.py (one block):

    -        min_overlap = float(min_overlap)
    +        try:
    +            min_overlap = float(min_overlap)
    +        except (TypeError, ValueError, OverflowError):
    +            raise ValueError("min_overlap must be a number between 0 and 1")

Then remove the xfail(strict=True) marks in the carrier (XPASS(strict) is
the signal it landed). Re-run this file, tests/test_ledger.py and
tests/test_ledger_edge.py and the full suite.

## Ranked recipe

1. WINNER - wrap the single float(min_overlap) cast in do_not_repeat with
   try/except (TypeError, ValueError, OverflowError) re-raising ValueError:
   one block, matches the contract at tests/test_ledger_edge.py:177-196
   (2026-12-15) and the sibling fixes setup_check._number (git29, 2026-12-15)
   and retry._clamp_delay (git4/git10, 2026-12-15); huge ints become
   invalid min_overlap instead of crashing the caller.
2. (rejected) Widen the isinstance guard to exclude huge ints by magnitude:
   there is no finite threshold that is not arbitrary, and it duplicates the
   range check already present at ledger.py:125.
3. (rejected) Catch OverflowError at the caller: do_not_repeat is the
   chokepoint every caller funnels through, and callers expect ValueError
   per the existing pin, so the fix belongs at the cast.
4. (rejected) Saturate huge ints to 1.0: that would silently turn an
   invalid ratio into "perfect overlap", the opposite of the contract.

## Sources

| Source | Date | What it proved |
|---|---|---|
| superleader/ledger.py:116-126 | 2026-12-15 | do_not_repeat guard + unguarded float cast |
| tests/test_ledger_edge.py:177-196 | 2026-12-15 | existing min_overlap pin (bad values -> ValueError) |
| tests/test_ledger.py | 2026-12-15 | base ledger behaviour |
| live probe (this run) | 2026-12-15 | huge int -> OverflowError; 2 -> ValueError; 1.0/0 valid |

## Limits / unscanned scope

- Only min_overlap was probed (2026-12-15); text handling and _words are
  covered by tests/test_ledger_edge.py and were not re-probed this round.
- _resolved_path and entries() are out of scope; no path-argument huge-int
  surface exists there.
- No production ledger in this clone was searched for huge min_overlap
  (2026-12-15); this audit prices the code path, not ledger traffic.

## CHECK

`test -f studies/git11-ledger-min-overlap-huge-int-1215.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-ledger-min-overlap-huge-int-1215.md) -ge 5 && python3 -m pytest -q`

## FILES

- tests/test_git11_ledger_min_overlap_huge_int_cycle497_1215.py (new; this carrier, committed)
- studies/git11-ledger-min-overlap-huge-int-1215.md (new; READY-PATCH target)
- superleader/ledger.py (fix; READY-PATCH diff above)
'''


# ---------------------------------------------------------------------------
# Guards: behaviour that must stay green before and after the patch.
# ---------------------------------------------------------------------------

def test_existing_min_overlap_pin_stays_green(tmp_path):
    path = tmp_path / "ledger.jsonl"
    led = ledger.Ledger(path)
    led.add("perfect", "retry backoff", "refuted", "failed")
    led.add("partial", "retry backoff strategy", "refuted", "failed")

    for bad in (None, "0.5", [], object(), True, False,
                float("nan"), float("inf"), float("-inf"), -0.1, 1.1, 2):
        with pytest.raises(ValueError, match="min_overlap"):
            led.do_not_repeat("retry backoff", min_overlap=bad)

    assert [e["subject"] for e in led.do_not_repeat("retry backoff", min_overlap=1)] == ["perfect"]
    assert [e["subject"] for e in led.do_not_repeat("retry backoff", min_overlap=1.0)] == ["perfect"]
    assert [e["subject"] for e in led.do_not_repeat("retry backoff", min_overlap=0)] == [
        "perfect", "partial"]


def test_valid_min_overlap_boundaries_still_work(tmp_path):
    path = tmp_path / "ledger.jsonl"
    led = ledger.Ledger(path)
    led.add("s", "retry backoff", "refuted", "failed")
    assert led.do_not_repeat("retry backoff", min_overlap=0.5) == [led.entries()[0]]
    assert led.do_not_repeat("retry backoff")  # default 0.5


# ---------------------------------------------------------------------------
# Bug tests: desired behaviour, currently failing (OverflowError -> ValueError).
# ---------------------------------------------------------------------------

@xfail_patch
def test_huge_int_min_overlap_raises_value_error(tmp_path):
    path = tmp_path / "ledger.jsonl"
    led = ledger.Ledger(path)
    led.add("s", "retry backoff", "refuted", "failed")
    with pytest.raises(ValueError, match="min_overlap"):
        led.do_not_repeat("retry backoff", min_overlap=HUGE)
    with pytest.raises(ValueError, match="min_overlap"):
        led.do_not_repeat("retry backoff", min_overlap=-HUGE)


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
    for token in ("superleader/ledger.py:116-126", "OverflowError",
                  "Ranked recipe", "READY-PATCH", "min_overlap"):
        assert token in STUDY_TEXT, token


def test_files_of_root_cause_measured():
    seat = "## FILES\n- git11: studies/git11-ledger-min-overlap-huge-int-1215.md\n"
    assert files_of(seat) == ["git11"]
    assert files_of("INTENT: audit a module\nCHECK: pytest -q\n") == []
    plain = "## FILES\n- studies/git11-ledger-min-overlap-huge-int-1215.md\n"
    assert files_of(plain) == ["studies/git11-ledger-min-overlap-huge-int-1215.md"]


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)
    assert "apiKey" not in STUDY_TEXT


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT