"""git16 fill17-cycle515: the open-rows list branch of ``handoff_gate._open_rows_gap``.

Row t_2612150910481003d6 (SL-GOAL study git16 fill17 cycle515). The brief's CHANGE ONLY names
"audit one fleet-repo tool/module to a failing test and a fix"; the fix landed here is the
rank-1 winner measured and left pinned by the git16 fill23-cycle496 carrier
``tests/test_git16_handoff_gate_none_sentinel_1215.py:316-326,362-371`` (2026-12-15).

The bug (measured 2026-12-15, before the fix): ``_open_rows_gap`` returned ``False`` for any
list or tuple, so a non-empty list whose every item is blank - ``[None]``, ``[""]``,
``[None, None]``, ``(None,)`` - passed the gate as a stated open-rows part, while scalar
``None`` on the same field gapped. That is the shape a board round-trip emits (``null``
inside a list), so exam class 9 (the thin hand-off, ``evals/cases/c09-handoff-gaps.json``)
could pass with the open rows never stated.

This file pins the fix: every blank-item shape reads as unstated (red before the fix, green
after), and the pinned statement forms - ``[]``, ``["none open"]``, a real row list - stay
gap-free. Written test-first: the four shape tests failed on the unpatched tree.
"""

import pytest

from superleader.handoff_gate import gate, _open_rows_gap

#: A hand-off carrying every part a receiver needs; the intent is 8 words, the
#: ``INTENT_MIN_WORDS`` floor at ``superleader/handoff_gate.py:25`` (read 2026-12-15).
COMPLETE = dict(
    intent="fix the handoff gate none sentinel leak today",
    open_rows=["none open"],
    done_when="the carrier suite is green today",
    files=["superleader/handoff_gate.py"],
    check="python3 -m pytest -q",
)

#: Non-empty list/tuple shapes whose every item is blank: the FIXED shapes.
BLANK_ITEM_SHAPES = ([None], [""], [None, None], (None,), [None, ""])

#: open-rows forms that state "no other row is open" and must stay gap-free.
STATED_FORMS = ([], ["none open"], ["row 1", "row 2"], "none open")

#: open-rows forms that say nothing and must gap.
UNSTATED_FORMS = (None, "", "   ")


@pytest.mark.parametrize("shape", BLANK_ITEM_SHAPES)
def test_a_list_of_blank_items_reads_as_unstated(shape):
    # Red before the fix: the list branch returned False for any list/tuple.
    problems = gate(**dict(COMPLETE, open_rows=shape))
    assert len(problems) == 1, problems
    assert problems[0].startswith("open_rows:"), problems


@pytest.mark.parametrize("has", [True, False])
def test_open_rows_gap_helper_agrees_with_the_gate(has):
    # The gap line must come from _open_rows_gap, not from a coincidence of ordering.
    shape = [None] if has else ["row 1"]
    assert _open_rows_gap(shape) is bool(has)
    assert _open_rows_gap([]) is False  # an empty list states "none open"


@pytest.mark.parametrize("form", STATED_FORMS)
def test_a_stated_open_rows_stays_gap_free(form):
    # Anchor (green before and after): [] is the pinned explicit statement,
    # tests/test_exam_c09_handoff_gaps.py:123-130 (read 2026-12-15).
    assert gate(**dict(COMPLETE, open_rows=form)) == [], form


@pytest.mark.parametrize("form", UNSTATED_FORMS)
def test_an_unstated_open_rows_field_gaps(form):
    # Anchor: the scalar unstated field gaps, as the exam case's open_rows: null does.
    problems = gate(**dict(COMPLETE, open_rows=form))
    assert len(problems) == 1, problems
    assert problems[0].startswith("open_rows:"), problems


def test_a_complete_handoff_answers_an_empty_list():
    assert gate(**COMPLETE) == []


def test_the_other_four_fields_are_unchanged_by_the_fix():
    # Regression guard: only the open-rows list branch moved. Each other field, set to a
    # list whose only item is None, still gaps once for itself.
    for field in ("intent", "done_when", "files", "check"):
        problems = gate(**dict(COMPLETE, **{field: [None]}))
        assert len(problems) == 1, (field, problems)
        assert problems[0].startswith(field + ":"), (field, problems)


def test_all_none_is_five_gaps_in_fixed_order():
    # The gap order at superleader/handoff_gate.py:133-159 (read 2026-12-15).
    problems = gate(None, None, None, None, None)
    assert [p.split(":")[0] for p in problems] == [
        "open_rows", "done_when", "check", "files", "intent"]