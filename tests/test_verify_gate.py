"""Tests for superleader.verify_gate: independent passing checks only."""

import pytest

from superleader import verify_gate


def _n(text, by=None, **extra):
    note = {"note": text}
    if by is not None:
        note["by"] = by
    note.update(extra)
    return note


def _ready(by="builder"):
    return _n("READY feature/thing abcdef1234567", by=by)


def _check(by="verifier", text="CHECK exit=0 pytest -q", **extra):
    return _n(text, by=by, **extra)


# --- refusal: no independent check ---------------------------------------- #

def test_no_notes_refused():
    for notes in (None, []):
        verdict = verify_gate.verdict(notes)
        assert verdict[0] == "refuse"
        assert "different actor" in verdict[1]


def test_no_check_note_refused():
    verdict = verify_gate.verdict([_ready()])
    assert verdict[0] == "refuse"
    assert "no CHECK" in verdict[1]


def test_author_alone_refused_with_reason():
    notes = [_ready(), _check(by="builder")]
    verdict = verify_gate.verdict(notes)
    assert verdict[0] == "refuse"
    assert isinstance(verdict[1], str) and verdict[1]
    assert "author" in verdict[1]
    assert "builder" in verdict[1]


def test_author_alone_without_ready_refused():
    # With no READY, the earliest actor on the row is the author.
    notes = [_n("WIP: half done", by="builder"), _check(by="builder")]
    verdict = verify_gate.verdict(notes)
    assert verdict[0] == "refuse"
    assert "author" in verdict[1]


def test_plain_strings_cannot_prove_a_different_actor():
    notes = ["READY b abcdef1234567", "CHECK exit=0 pytest -q"]
    verdict = verify_gate.verdict(notes)
    assert verdict[0] == "refuse"
    assert "different actor" in verdict[1]


# --- allowance: an independent passing check ------------------------------ #

def test_independent_passing_check_allows():
    notes = [_ready(), _check()]
    status, reason = verify_gate.verdict(notes)
    assert status == "allow"
    assert "verifier" in reason
    assert "exit 0" in reason


def test_independent_check_without_ready_allows():
    notes = [_n("claimed the row", by="builder"), _check()]
    assert verify_gate.verdict(notes)[0] == "allow"


def test_ready_author_decides_not_earliest_actor():
    # The verifier looked early, but the READY author is still the builder.
    notes = [
        _n("looking at this row", by="verifier"),
        _ready(),
        _check(),
    ]
    assert verify_gate.verdict(notes)[0] == "allow"


def test_earliest_actor_not_author_when_ready_says_so():
    # A lead opened the row; a builder CHECK is still the author's own.
    notes = [
        _n("opened the row", by="lead"),
        _ready(),
        _check(by="builder"),
    ]
    verdict = verify_gate.verdict(notes)
    assert verdict[0] == "refuse"
    assert "author" in verdict[1]


# --- FIX notes invalidate an earlier check -------------------------------- #

def test_fix_after_check_refused():
    notes = [_ready(), _check(), _n("FIX: broken case", by="lead")]
    verdict = verify_gate.verdict(notes)
    assert verdict[0] == "refuse"
    assert "FIX after CHECK" in verdict[1]


def test_fix_before_check_allows():
    notes = [_ready(), _n("FIX: broken case", by="lead"), _check()]
    assert verify_gate.verdict(notes)[0] == "allow"


def test_recheck_after_fix_allows():
    notes = [
        _ready(),
        _check(),
        _n("FIX: broken case", by="lead"),
        _check(),
    ]
    assert verify_gate.verdict(notes)[0] == "allow"


def test_fixed_word_is_not_a_fix_note():
    notes = [_ready(), _check(), _n("FIXED a typo in the docs", by="builder")]
    assert verify_gate.verdict(notes)[0] == "allow"


# --- what counts as a passing check --------------------------------------- #

def test_failing_check_refused():
    notes = [_ready(), _check(text="CHECK exit=1 pytest -q")]
    verdict = verify_gate.verdict(notes)
    assert verdict[0] == "refuse"
    assert "passing CHECK" in verdict[1]


def test_check_without_exit_evidence_refused():
    notes = [_ready(), _check(text="CHECK: ran the suite")]
    assert verify_gate.verdict(notes)[0] == "refuse"


def test_pass_and_fail_words():
    passed = [_ready(), _check(text="CHECK passed")]
    failed = [_ready(), _check(text="CHECK failed")]
    assert verify_gate.verdict(passed)[0] == "allow"
    assert verify_gate.verdict(failed)[0] == "refuse"
    checks = [_ready(), _check(text="CHECKS passed")]
    assert verify_gate.verdict(checks)[0] == "allow"


def test_tuple_notes_and_author_field_on_check():
    notes = [("builder", "READY b abcdef1234567"),
             ("verifier", "CHECK exit=0 pytest -q")]
    assert verify_gate.verdict(notes)[0] == "allow"
    by_author = [{"by": "verifier", "author": "builder",
                  "note": "CHECK exit=0 pytest -q"}]
    assert verify_gate.verdict(by_author)[0] == "allow"


def test_later_passing_check_supersedes_earlier_failure():
    notes = [
        _ready(),
        _check(text="CHECK exit=1 pytest -q"),
        _check(text="CHECK exit=0 pytest -q"),
    ]
    assert verify_gate.verdict(notes)[0] == "allow"


def test_structured_exit_code_field():
    notes = [_ready(), _n("CHECK pytest -q", by="verifier", exit_code=0)]
    assert verify_gate.verdict(notes)[0] == "allow"
    notes = [_ready(), _n("CHECK pytest -q", by="verifier", exit_code=3)]
    assert verify_gate.verdict(notes)[0] == "refuse"


def test_structured_kind_and_passed_field():
    notes = [_ready(),
             _n("pytest -q", by="verifier", kind="CHECK", passed=True)]
    assert verify_gate.verdict(notes)[0] == "allow"


def test_actor_and_text_field_aliases():
    notes = [
        {"actor": "builder", "text": "READY b abcdef1234567"},
        {"actor": "verifier", "text": "CHECK exit=0 pytest -q"},
    ]
    assert verify_gate.verdict(notes)[0] == "allow"


def test_actors_named_in_text():
    notes = ["READY b abcdef1234567 by builder",
             "CHECK exit=0 pytest -q by verifier"]
    assert verify_gate.verdict(notes)[0] == "allow"


# --- explicit author and row-shaped input --------------------------------- #

def test_explicit_author_argument():
    notes = [_ready(), _check(by="builder")]
    assert verify_gate.verdict(notes, author="builder")[0] == "refuse"
    assert verify_gate.verdict(notes, "builder")[0] == "refuse"
    # The same notes pass when someone else is named as the author.
    assert verify_gate.verdict(notes, author="other")[0] == "allow"


def test_row_dict_input():
    row = {"author": "builder", "notes": [_ready(), _check()]}
    assert verify_gate.verdict(row)[0] == "allow"
    row["notes"] = [_ready(), _check(by="builder")]
    assert verify_gate.verdict(row)[0] == "refuse"


# --- the verdict value itself --------------------------------------------- #

def test_verdict_shape_and_aliases():
    allowed = verify_gate.verdict([_ready(), _check()])
    refused = verify_gate.verdict([_ready()])
    assert allowed == "allow"
    assert refused == "refuse"
    assert allowed.status == "allow" and allowed.allowed and not allowed.refused
    assert refused.status == "refuse" and refused.refused and not refused.allowed
    assert allowed.reason == allowed[1] == allowed.why
    assert bool(allowed) and not bool(refused)
    notes = [_ready(), _check()]
    assert verify_gate.decide(notes)[0] == "allow"


def test_check_note_formatter():
    assert verify_gate.check_note(0, "pytest -q") == "CHECK exit=0 pytest -q"
    assert verify_gate.check_note(2) == "CHECK exit=2"
    with pytest.raises(TypeError):
        verify_gate.check_note(True)
    notes = [_ready(), _n(verify_gate.check_note(0, "pytest -q"), by="verifier")]
    assert verify_gate.verdict(notes)[0] == "allow"
