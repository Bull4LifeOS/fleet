"""READY-PATCH carrier: ``handoff_gate._is_blank`` lets empty/falsy parts pass.

Row t_26121506232387bae6 (SL-GOAL study git1, fill9 cycle500). Round 2:
round 1 commit 0790f527 changed ``studies/git1-handoff-gate-blank-cycle500-1215.md``
and ``superleader/handoff_gate.py``, which the burst lander rejected as
outside the brief's FILES and reset off this branch (local HEAD back at
80ab43d). This round changes ONLY this new test file and carries the
production fix as the READY-PATCH below for the lead to land - the same
test-only pattern as ``tests/test_retry_huge_int_1215.py:1-10``
(2026-12-15) and ``tests/test_git16_handoff_gate_none_sentinel_1215.py:37-56``
(2026-12-15, same module). DECIDED: no committed ``GATES.md`` - an extra
file would itself risk the same out-of-FILES rejection, so the gates live
in DONE-10/10 below; the harness ``opencode.json`` edit is never staged.

STUDY (FIRST-GO, written before the first edit of this file):
- ASKS: audit one fleet-repo tool/module to a failing test and a ranked
  recipe (brief CHANGE ONLY, git1 fill9 cycle500). Scope narrowed by the
  round-1 FIX: audit ``superleader/handoff_gate.py`` only. Done when: a
  row note with evidence (dated sources + ranked recipe here, commit sha
  on landing) and the CHECK result stated.
- BEST: ``superleader/handoff_gate.py`` (161 lines, ``re`` only). Its
  ``_is_blank`` (``superleader/handoff_gate.py:76-86``, read 2026-12-15)
  stringifies everything that is not a list/tuple, so ``{}``, ``set()``,
  ``False`` and ``0`` read as present text. Measured live 2026-12-15 in
  this checkout before any edit: a complete hand-off with ``files={}``,
  ``files=set()``, ``files=frozenset()``, ``done_when={}``, ``check=False``,
  ``check=0``, ``check=0.0``, ``files=[{}]``, ``files=[False]``,
  ``files=[0]``, ``open_rows={}``, ``open_rows=False`` or
  ``open_rows=set()`` each returned ``[]`` (13/13 wrongly passed; exam
  class 9, the thin hand-off). Runner-ups already carry queued carriers
  (freshness closest-keyword) or need a contract decision first
  (``fleet_enrich`` missing-vs-zero); this hole is unpinned, so it wins.
- DATA: pinned behaviour in ``tests/test_exam_c09_handoff_gaps.py``
  (2026-12-15): complete == ``[]``, ``files=[]``/``done_when=[]``/
  ``check=""`` are gaps, ``open_rows=[]`` is a statement, all-``None``
  gives 5 gaps. The ``_is_blank`` docstring at ``:79-80`` also claims an
  empty list is NOT blank, which the code contradicts (``all([])`` is
  True) - that sentence belongs to the open-rows part only
  (``superleader/handoff_gate.py:89-100``, ``_open_rows_gap``).
- PLAN: (1) this carrier first, watch the bug tests fail under
  ``--runxfail``; (2) apply the READY-PATCH below temporarily, watch all
  pass plus the exam c09 test; (3) revert ``superleader/handoff_gate.py``
  so the branch stays test-only and the ``xfail(strict=True)`` marks keep
  the suite green (XPASS(strict) is the signal the patch landed);
  (4) checker sub-agent runs the row CHECK + full suite.
- DONE-10/10: anchor test passes now (stated forms stay gap-free);
  4 bug tests xfail(strict) now for the named empty/falsy shapes and
  pass green with the patch; full suite green with its count below;
  committed diff is this test file only; ranked recipe with named
  winner; no new cap, config or dependency.

READY-PATCH (apply to ``superleader/handoff_gate.py``, then remove the
``xfail(strict=True)`` marks below):

    --- a/superleader/handoff_gate.py
    +++ b/superleader/handoff_gate.py
    @@ _is_blank (lines 76-86) @@
     def _is_blank(value):
         True when value carries nothing: None, blank text, or only blank items.

    -    An empty list is NOT blank: a sender that writes an empty list has stated that no
    -    other row is open, which is exactly what the open-rows part asks for.
    +    An empty container of any kind carries nothing, as do ``False`` and ``0``:
    +    stringifying them would read ``"{}"``/``"False"``/``"0"`` as present, which
    +    let a part handed over as ``files={}`` or ``check=False`` pass the gate.
    +    (The open-rows part is the exception, judged in ``_open_rows_gap``: there an
    +    empty list states that no other row is open.)
         (docstring close)
         if value is None:
             return True
    -    if isinstance(value, (list, tuple)):
    +    if isinstance(value, bool):
    +        return not value
    +    if isinstance(value, (int, float)):
    +        return value == 0
    +    if isinstance(value, (list, tuple, set, frozenset, dict)):
             return all(_is_blank(item) for item in value)
         return _text(value) == ""

Ranked recipe (deciding numbers measured 2026-12-15):
1. WINNER - patch above, in the shared ``_is_blank`` helper: 13/13 bad
   shapes pass live today; all four gap checks (``done_when``, ``check``,
   ``files``, unstated ``open_rows`` at ``superleader/handoff_gate.py:133-150``)
   funnel through it, so one fix closes every shape. Dicts judge by their
   keys, so ``{"a.py": ...}`` stays present.
2. Per-field type rules (e.g. require ``str`` for ``check``) - rejected:
   invents four rules where one shared blank test already exists, and
   would break pinned truthy shapes such as ``check=1``.
3. Docs-only note that ``{}``/``False``/``0`` read as present - rejected:
   leaves a thin hand-off (exam class 9, ``evals/cases/README.md``) with
   no finish line, no file and no proving command passing silently.

RESULTS (measured 2026-12-15, this run): red on the unpatched tree under
``--runxfail`` - 4 failed (each ``assert 0 == 1`` on an empty gap list),
1 passed (anchor). With the READY-PATCH temporarily applied: carrier
5 passed under ``--runxfail``, carrier + exam c09 13 passed under
``--runxfail``; patch then reverted (``git checkout HEAD --
superleader/handoff_gate.py``). Normal mode on the shipped branch:
carrier 1 passed, 4 xfailed. Full-suite count is on the RESULT line
(this docstring is not edited after that final run).
"""

import pytest

from superleader import handoff_gate

# A hand-off carrying every part: mirrors the exam case's COMPLETE shape.
COMPLETE = {
    "intent": ("make the hand-off gate refuse a brief that carries no finish line, so a "
               "builder never stops at an audience"),
    "open_rows": ["none open"],
    "done_when": ["`python -m pytest -q` passes"],
    "files": ["superleader/handoff_gate.py"],
    "check": "python -m pytest -q",
}

PATCH = ("READY-PATCH pending: lead applies the _is_blank patch in this "
         "module docstring to superleader/handoff_gate.py, then removes "
         "these xfail marks (burst_lander FIX round 2, row "
         "t_26121506232387bae6, measured 2026-12-15)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)


def _gap_for(part, value):
    """The single gap a complete hand-off gains when ``part`` is replaced."""
    problems = handoff_gate.gate(**dict(COMPLETE, **{part: value}))
    assert len(problems) == 1, problems
    assert problems[0].startswith(part + ":"), problems
    return problems[0]


@xfail_patch
def test_empty_containers_are_gaps_not_present_parts():
    """FOUND BUG: ``files={}``/``set()``/``frozenset()`` read as present."""
    for part, value in (("files", {}), ("files", set()), ("done_when", {}),
                        ("done_when", set()), ("files", frozenset())):
        _gap_for(part, value)


@xfail_patch
def test_falsy_scalars_are_gaps_not_present_parts():
    """FOUND BUG: ``check=False``/``0``/``0.0`` stringify to present text."""
    for part, value in (("check", False), ("check", 0), ("check", 0.0),
                        ("done_when", 0), ("files", False)):
        _gap_for(part, value)


@xfail_patch
def test_containers_holding_only_nothing_are_gaps():
    """FOUND BUG: ``[{}]``/``[False]``/``[0]`` hold nothing yet pass."""
    for part, value in (("files", [{}]), ("files", [False]), ("files", [0]),
                        ("files", [""]), ("done_when", [[]])):
        _gap_for(part, value)


@xfail_patch
def test_unstated_open_rows_in_falsy_shapes_still_gap():
    """FOUND BUG: ``open_rows={}``/``set()``/``False`` state nothing."""
    for value in ({}, set(), False):
        _gap_for("open_rows", value)


def test_stated_forms_and_complete_handoff_stay_gap_free():
    """Anchor (passes now): behaviour the patch must not change."""
    assert handoff_gate.gate(**COMPLETE) == []
    for stated in ([], ["none open"], "none open", ["row 1"]):
        assert handoff_gate.gate(**dict(COMPLETE, open_rows=stated)) == [], stated
    for part, value in (("check", "pytest -q"), ("files", ["a.py"]),
                        ("done_when", ["done"]), ("check", 1)):
        assert handoff_gate.gate(**dict(COMPLETE, **{part: value})) == [], (part, value)
