"""Audit tests for ``superleader.verify_gate``: edge cases and bad input.

STUDY (written before the first edit, per FIRST-GO):
- ASKS: audit the one named module ``superleader/verify_gate.py`` end
  to end; prove each defect with a test that fails on the unmodified
  module, then fix the module minimally. Files: this new audit file +
  bug fixes in ``superleader/verify_gate.py`` only.
- BEST: keep the house refusal style the module already ships - an
  unreadable shape degrades to ``refuse``, never raises
  (``superleader/verify_gate.py:19-22``) - and mirror it in each fix
  instead of inventing new error shapes.
- DATA: baseline before edits ``python3 -m pytest -q`` ->
  3598 passed, 6 skipped. Module is 665 lines; prior hardening lives
  in ``tests/test_verify_gate.py`` and
  ``tests/test_verify_gate_edge.py``.
- PLAN: probe bad-input classes -> write these tests -> watch the
  defect tests go red on the unmodified module -> minimal fixes in
  the module -> this file and the whole suite green.
- DONE-10/10: baseline recorded; red tests named below; each fix
  names its test; full suite green after; probed classes listed
  (including honest negatives).

ROUND 2 (lead FIX: changed files outside the brief's FILES -
``superleader/verify_gate.py``, burst_lander round 1): the brief has
no ``FILES:`` heading the house parser can read, so the lander
allowed only this test file. Per that FIX this branch changes this
file only; the module fixes are a READY-PATCH for the lead to apply
to ``superleader/verify_gate.py``, each tied to its named
xfail(strict) test below:

- huge-digit exit codes (``test_huge_*``): a ``_code_from_digits``
  helper - ``int()`` refuses strings past Python's 4300-digit limit,
  so an all-zeros code reads 0 and any other overlong code reads
  non-zero; used by ``_text_passing`` and ``_structured_passing``.
- fractional codes (``test_check_note_rejects_nonintegral_numbers``,
  ``test_decimal_or_glued_exit_code_text_is_not_passing``): reject a
  non-integral ``check_note`` argument instead of truncating it to a
  passing ``exit=0``; add a ``(?![\\w]|\\.\\d)`` tail guard to the
  exit-code patterns so ``exit=0.5`` / ``exit=0abc`` cannot claim
  their leading digit.
- bad-int objects (``test_check_note_bad_int_object_raises_typeerror``):
  convert any ``__int__`` failure in ``check_note`` to the documented
  ``TypeError``.
- hostile containers (``test_hostile_row_dict_refuses_without_raising``):
  read ``row=`` through the guarded ``_get`` and test dict membership
  via ``_get`` with a sentinel instead of ``in`` / ``row.get``.
- actor whitespace (``test_actor_whitespace_variants_are_the_author``):
  collapse internal whitespace runs in ``_clean_actor`` so doubled or
  tabbed spellings still compare as the same actor.
- preview gerunds (``test_preview_gerunds_are_not_a_check``): drop the
  trailing word boundary from the preview/say-so stems so
  ``glancing`` / ``looking`` / ``eyeballing`` are filtered.
- hostile dict equality (``test_verdict_equality_with_hostile_dict_does_not_raise``):
  answer ``False`` when the dict side of ``Verdict.__eq__`` raises.

Each defect test is ``xfail(strict=True)``: after the READY-PATCH
lands it XPASSes and fails the suite until the marker is removed, so
the defects stay visible rather than silently skipped. RESULTS
round 2 (this branch, module unmodified): baseline re-verified
3598 passed, 6 skipped; this file 3 passed, 11 xfailed; full suite
3601 passed, 6 skipped, 11 xfailed. Applying the READY-PATCH module
temporarily made all 11 defect tests XPASS(strict) (assertions pass,
markers bite; full suite then 3601 passed, 6 skipped, only those 11
strict-xpass failures), then the module was restored untouched.

Classes probed (each test below names its class; "Bug found" tests
were red on the unmodified module, the rest pin behaviour that
already worked):

- oversized exit codes: ``int()`` refuses digit strings past Python's
  4300-digit limit; a >5000-digit ``exit=`` in check text must not
  raise out of ``verdict()`` (its docstring promises refuse, never
  raise), and an all-zeros mega-code is still the code 0.
- fractional numbers handed to ``check_note`` / written after
  ``exit=``: a non-integral code must not truncate into a passing
  ``exit=0`` note, whether it arrives as a float/Fraction/Decimal or
  as decimal text (``exit=0.5``, glued ``exit=0abc``). The structured
  field already refuses ``"0.0"``; the text spellings must agree.
- a number-like object whose ``__int__`` raises a non-standard error:
  ``check_note`` documents ``TypeError`` for a non-integer code.
- hostile containers: a ``row=`` dict (or lone-note dict) whose ``get``
  or ``__contains__`` raises must degrade to refuse, not crash,
  matching the module's other unreadable-input handling.
- actor identity spellings: the same name written with doubled/tabbed
  internal whitespace is still the author, so it cannot verify itself.
- preview/say-so stems in gerund form (``glancing``, ``looking``,
  ``eyeballing``): the stem list was written for those forms, so they
  must be filtered like ``looked``/``glance``.
- hostile dict compared against a ``Verdict``: equality must answer
  ``False``, not raise.
- honest negatives probed with no defect found (pinned below):
  an ``exit=`` code takes precedence over a conflicting ``rc=`` in
  either order; a sentence period after ``exit=0`` still counts;
  integral floats still format through ``check_note``.
"""

from decimal import Decimal
from fractions import Fraction

import pytest

from superleader import verify_gate
from superleader.verify_gate import Verdict


def _ready(by="builder"):
    return {"by": by, "note": "READY feature/thing abcdef1234567"}


def _check(text="CHECK exit=0 pytest -q", by="verifier", **extra):
    note = {"by": by, "note": text}
    note.update(extra)
    return note


class BadInt:
    """An object whose ``__int__`` raises a non-standard error."""

    def __int__(self):
        raise RuntimeError("boom")


class GetRaisesDict(dict):
    """A dict whose ``get`` always fails (a half-read board row)."""

    def get(self, key, default=None):
        raise RuntimeError("simulated failed lookup")


class ContainsRaisesDict(dict):
    """A dict whose membership test always fails."""

    def __contains__(self, key):
        raise RuntimeError("simulated failed membership test")


# --- oversized exit codes -------------------------------------------------- #

@pytest.mark.xfail(strict=True, reason="audit defect: huge exit code raises ValueError out of verdict()")
def test_huge_nonzero_exit_code_in_text_refuses_without_raising():
    """Bug found: ``CHECK exit=<5000 digits>`` raised ValueError out of
    verdict() (Python's int-string digit limit) instead of refusing."""
    verdict = verify_gate.verdict(
        [_ready(), _check(text="CHECK exit=" + "9" * 5000 + " pytest -q")])
    assert verdict[0] == "refuse"
    assert "passing CHECK" in verdict[1]


@pytest.mark.xfail(strict=True, reason="audit defect: all-zeros mega exit code raises ValueError")
def test_huge_zero_exit_code_in_text_allows():
    """Bug found: an all-zeros mega exit code raised ValueError instead
    of reading as the code 0 it is."""
    verdict = verify_gate.verdict(
        [_ready(), _check(text="CHECK exit=" + "0" * 5000 + " pytest -q")])
    assert verdict[0] == "allow"


@pytest.mark.xfail(strict=True, reason="audit defect: >4300-digit bare CHECK number raises ValueError")
def test_huge_immediate_number_refuses_or_allows_without_raising():
    """Bug found: a >4300-digit bare ``CHECK <n>`` number raised
    ValueError; a non-zero one refuses and an all-zeros one allows."""
    verdict = verify_gate.verdict(
        [_ready(), _check(text="CHECK " + "9" * 5000 + " pytest -q")])
    assert verdict[0] == "refuse"
    verdict = verify_gate.verdict(
        [_ready(), _check(text="CHECK " + "0" * 5000 + " pytest -q")])
    assert verdict[0] == "allow"


@pytest.mark.xfail(strict=True, reason="audit defect: structured 5000-zero exit_code falls through as unreadable")
def test_huge_zero_structured_exit_code_allows():
    """Bug found: a structured exit_code of 5000 zeros fell through as
    unreadable (int digit limit) and refused, though it spells code 0."""
    verdict = verify_gate.verdict(
        [_ready(), _check(text="CHECK pytest -q", exit_code="0" * 5000)])
    assert verdict[0] == "allow"


# --- fractional exit codes ------------------------------------------------- #

@pytest.mark.xfail(strict=True, reason="audit defect: check_note(0.9) truncates to a passing exit=0")
def test_check_note_rejects_nonintegral_numbers():
    """Bug found: check_note(0.9) truncated to ``CHECK exit=0`` - a
    passing note manufactured from a fractional code; the docstring
    requires an integer code."""
    for bad in (0.9, 1.9, -0.9, 0.5, Fraction(1, 2), Decimal("0.9")):
        with pytest.raises(TypeError):
            verify_gate.check_note(bad)


def test_check_note_allows_integral_numbers():
    """Pin: integral values (including integral floats) still format."""
    assert verify_gate.check_note(0.0) == "CHECK exit=0"
    assert verify_gate.check_note(2.0) == "CHECK exit=2"
    assert verify_gate.check_note(0) == "CHECK exit=0"


@pytest.mark.xfail(strict=True, reason="audit defect: BadInt RuntimeError escapes check_note instead of TypeError")
def test_check_note_bad_int_object_raises_typeerror():
    """Bug found: an object whose __int__ raises RuntimeError escaped
    check_note as RuntimeError, not the documented TypeError."""
    with pytest.raises(TypeError):
        verify_gate.check_note(BadInt())


@pytest.mark.xfail(strict=True, reason="audit defect: exit=0.5 / exit=0abc text captures leading 0 and allows")
def test_decimal_or_glued_exit_code_text_is_not_passing():
    """Bug found: ``exit=0.5`` / ``exit=0.0`` / ``exit=0abc`` / bare
    ``CHECK 0.0`` captured the leading 0 and allowed, though the
    structured spelling "0.0" already refuses."""
    for text in ("CHECK exit=0.0 pytest -q",
                 "CHECK exit=0.5 pytest -q",
                 "CHECK exit 0.5 pytest -q",
                 "CHECK exit=0abc pytest -q",
                 "CHECK 0.0 pytest -q"):
        verdict = verify_gate.verdict([_ready(), _check(text=text)])
        assert verdict[0] == "refuse", text
        assert "passing CHECK" in verdict[1], text


def test_exit_zero_with_sentence_period_still_allows():
    """Pin: a period ending the note (``exit=0.``) is not a decimal."""
    verdict = verify_gate.verdict(
        [_ready(), _check(text="CHECK exit=0. pytest -q")])
    assert verdict[0] == "allow"


# --- hostile containers ---------------------------------------------------- #

@pytest.mark.xfail(strict=True, reason="audit defect: hostile row= dict get/__contains__ raises out of verdict()")
def test_hostile_row_dict_refuses_without_raising():
    """Bug found: verdict([], row=<dict whose get raises>) raised
    RuntimeError, and a lone-note dict whose __contains__ raises crashed
    the container scan; both must degrade to a refuse verdict."""
    verdict = verify_gate.verdict([], row=GetRaisesDict())
    assert verdict[0] == "refuse"
    assert isinstance(verdict[1], str) and verdict[1]
    row = GetRaisesDict({"notes": [_ready(), _check()]})
    assert verify_gate.verdict([], row=row)[0] == "refuse"
    lone = ContainsRaisesDict(
        {"note": "CHECK exit=0 pytest -q", "by": "verifier"})
    assert verify_gate.verdict(lone)[0] == "refuse"


@pytest.mark.xfail(strict=True, reason="audit defect: Verdict == hostile dict raises instead of answering False")
def test_verdict_equality_with_hostile_dict_does_not_raise():
    """Bug found: ``Verdict(...) == <dict whose __contains__ raises>``
    raised RuntimeError instead of answering False."""
    verdict = Verdict("allow", "some reason")
    assert (verdict == ContainsRaisesDict()) is False
    assert (verdict != ContainsRaisesDict()) is True


# --- actor identity spellings ---------------------------------------------- #

@pytest.mark.xfail(strict=True, reason="audit defect: doubled/tabbed whitespace author name self-verifies")
def test_actor_whitespace_variants_are_the_author():
    """Bug found: the author spelled "Builder  Smith" (doubled space, or
    a tab) verified their own work as "builder smith" - the names
    compared unequal, so the self-check allowed."""
    notes = [_ready(by="Builder  Smith"),
             _check(by="builder smith")]
    verdict = verify_gate.verdict(notes)
    assert verdict[0] == "refuse"
    assert "author" in verdict[1]
    notes = [_ready(by="builder\tsmith"),
             _check(by="builder smith")]
    assert verify_gate.verdict(notes)[0] == "refuse"
    notes = [_ready(by="someone else"), _check(by="builder smith")]
    assert verify_gate.verdict(notes, author="Builder  Smith")[0] == "refuse"


# --- preview / say-so stems ------------------------------------------------ #

@pytest.mark.xfail(strict=True, reason="audit defect: glancing/looking/eyeballing evade the preview filter")
def test_preview_gerunds_are_not_a_check():
    """Bug found: "glancing"/"looking"/"eyeballing" evaded the preview
    filter (the stems "glanc"/"eyeball" were written for these forms,
    but a trailing word boundary defeated them), so a say-so passed."""
    for text in ("CHECK passed, just glancing at it",
                 "CHECK passed, looking at the output",
                 "CHECK passed, eyeballing it"):
        verdict = verify_gate.verdict([_ready(), _check(text=text)])
        assert verdict[0] == "refuse", text
        assert "no CHECK" in verdict[1], text


# --- honest negatives: precedence that already worked ---------------------- #

def test_exit_code_takes_precedence_over_rc_either_way():
    """Pin: when exit= and rc= disagree, the exit= spelling decides in
    both orders (the pattern order is the precedence order)."""
    assert verify_gate.verdict(
        [_ready(), _check(text="CHECK rc=1 exit=0 pytest -q")])[0] == "allow"
    assert verify_gate.verdict(
        [_ready(), _check(text="CHECK exit=1 rc=0 pytest -q")])[0] == "refuse"
