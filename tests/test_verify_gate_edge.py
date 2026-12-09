"""Edge-case tests for superleader.verify_gate with messy real-world input.

A verify gate feeds on board notes written by many hands, so it must answer
"refuse, because ..." for every shape it cannot read instead of raising.
Injected failures are faked with hostile objects (a value whose ``__str__``
raises, a dict whose ``get`` raises, an iterable that dies mid-scan, as a
failed board read would); the module makes no I/O, subprocess or network
calls of its own, so no real failure is involved. Tests that found a bug say
so in their docstring; the rest pin behaviour that already worked so a
refactor cannot silently change it.
"""

import pytest

from superleader import verify_gate


class BrokenStr:
    """An object whose string conversion always fails."""

    def __str__(self):
        raise RuntimeError("broken __str__")


class ExplodingDict(dict):
    """A dict whose lookup always fails, as a half-read board row would."""

    def get(self, key, default=None):
        raise RuntimeError("simulated failed lookup")


class ExplodingIterable:
    """Yields a few notes, then raises instead of finishing the scan."""

    def __init__(self, items, explode_after):
        self._items = items
        self._explode_after = explode_after

    def __iter__(self):
        for index, item in enumerate(self._items):
            if index == self._explode_after:
                raise RuntimeError("simulated failed board read")
            yield item


def _ready(by="builder", text="READY feature/thing abcdef1234567"):
    return {"by": by, "note": text}


def _check(by="verifier", text="CHECK exit=0 pytest -q", **extra):
    note = {"by": by, "note": text}
    note.update(extra)
    return note


def _assert_refuses(result):
    """Every bad-input answer is a refuse verdict carrying a reason."""
    assert result[0] == "refuse"
    assert isinstance(result[1], str) and result[1]
    assert "different actor" in result[1]


# --- missing, empty and wrong-typed notes ---------------------------------- #

def test_missing_empty_and_wrong_typed_notes_refuse_with_a_reason():
    """Pin: a gate with nothing to read refuses with a reason, never raises.
    Covers None, empty containers, and non-note values (numbers, bytes,
    objects, sets) standing where the notes should be."""
    for notes in (None, [], (), "", {}, 42, 3.5, b"CHECK exit=0 pytest -q",
                  object(), {"a", "b"}, [None], [[None]]):
        _assert_refuses(verify_gate.verdict(notes))


def test_wrong_typed_notes_mixed_with_real_ones_still_decide():
    """Pin: junk notes inside the list are skipped, not fatal, so the real
    READY/CHECK pair around them still proves the row."""
    notes = [None, _ready(), 42, "not a note", object(), _check(), []]
    verdict = verify_gate.verdict(notes)
    assert verdict[0] == "allow"
    assert "verifier" in verdict[1]


def test_note_that_cannot_be_stringified_is_skipped_not_fatal():
    """Bug found: a note (or container) whose ``__str__`` raises crashed
    verdict() with RuntimeError instead of being skipped as unreadable."""
    _assert_refuses(verify_gate.verdict([BrokenStr()]))
    good_pair = [_ready(), _check()]
    assert verify_gate.verdict([_ready(), BrokenStr(), _check()])[0] == "allow"
    assert verify_gate.verdict(good_pair + [BrokenStr()])[0] == "allow"


def test_note_fields_that_cannot_be_stringified_do_not_crash():
    """Bug found: a text/actor/exit field whose value cannot be stringified
    raised out of verdict(); an unreadable field carries no evidence, and an
    unreadable auxiliary field (kind, author hint, nested payload) simply
    counts as absent while the note's readable parts still decide."""
    # A broken text field carries no marker, so the note is not a check.
    verdict = verify_gate.verdict([_ready(), {"by": "verifier",
                                              "note": BrokenStr()}])
    assert verdict[0] == "refuse"
    assert "no CHECK" in verdict[1]
    # A broken actor names nobody: the check cannot be tied to an actor.
    verdict = verify_gate.verdict(
        [_ready(), {"by": BrokenStr(), "note": "CHECK exit=0 pytest -q"}])
    assert verdict[0] == "refuse"
    assert "independence cannot be verified" in verdict[1]
    # A broken exit code is no evidence: the check has no passing result.
    verdict = verify_gate.verdict(
        [_ready(), {"by": "verifier", "note": "CHECK pytest",
                    "exit_code": BrokenStr()}])
    assert verdict[0] == "refuse"
    assert "passing CHECK" in verdict[1]
    # Unreadable auxiliary fields degrade to absent; the note still reads.
    assert verify_gate.verdict(
        [_ready(), {"by": "verifier", "note": "CHECK exit=0 pytest",
                    "kind": BrokenStr()}])[0] == "allow"
    assert verify_gate.verdict(
        [_ready(), {"by": "verifier", "author": BrokenStr(),
                    "note": "CHECK exit=0 pytest -q"}])[0] == "allow"
    assert verify_gate.verdict(
        [_ready(), {"by": "verifier", "payload": ExplodingDict(),
                    "note": "CHECK exit=0 pytest -q"}])[0] == "allow"
    verdict = verify_gate.verdict(
        [_ready(), {"by": "verifier", "note": "pytest",
                    "result": BrokenStr()}])
    assert verdict[0] == "refuse"
    assert "no CHECK" in verdict[1]


def test_note_whose_lookup_fails_is_skipped_not_fatal():
    """Bug found: one note dict whose get() raised (a half-read board row)
    crashed the whole verdict; the other notes still decide."""
    _assert_refuses(verify_gate.verdict([ExplodingDict()]))
    assert verify_gate.verdict([_ready(), ExplodingDict(), _check()])[0] == "allow"
    assert verify_gate.verdict([_ready(), _check(), ExplodingDict()])[0] == "allow"


def test_iterable_that_fails_midway_keeps_the_notes_already_read():
    """Bug found: a notes iterable raising part-way crashed verdict() and
    lost the notes already scanned; the scan now stops gracefully and
    decides on what it read, as the kit's other note scanners do."""
    items = [_ready(), _check()]
    _assert_refuses(verify_gate.verdict(ExplodingIterable(items, 0)))
    partial = verify_gate.verdict(ExplodingIterable(items, 1))
    assert partial[0] == "refuse"
    assert "no CHECK" in partial[1]
    assert verify_gate.verdict(ExplodingIterable(items, 2))[0] == "allow"


def test_generator_that_dies_midway_keeps_what_it_yielded():
    """Bug found: a generator of notes raising after a yield crashed the
    gate; the note it already produced is kept and decides."""
    def dying_stream():
        yield _ready()
        raise RuntimeError("board read died")

    partial = verify_gate.verdict(dying_stream())
    assert partial[0] == "refuse"
    assert "no CHECK" in partial[1]


def test_single_note_and_row_shapes_are_read_as_one_row():
    """Pin: a lone note dict, a bare string, a row dict and the ``row``
    keyword are all accepted containers; a row dict that carries no notes
    at all refuses rather than raising."""
    assert verify_gate.verdict(_check())[0] == "refuse"
    assert verify_gate.verdict("CHECK exit=0 pytest -q")[0] == "refuse"
    row = {"author": "builder", "notes": [_ready(), _check()]}
    assert verify_gate.verdict(row)[0] == "allow"
    assert verify_gate.verdict([], row=row)[0] == "allow"
    assert verify_gate.verdict({"note_list": row["notes"]})[0] == "allow"
    assert verify_gate.verdict({"events": row["notes"]})[0] == "allow"
    assert verify_gate.verdict({"author": "builder"})[0] == "refuse"
    assert verify_gate.verdict(None, row=None)[0] == "refuse"


# --- structured and plain-string note shapes ------------------------------- #

def test_plain_string_notes_are_parsed_for_actors_and_markers():
    """Pin: plain strings carry their marker and their actor in the text,
    so two strings naming two actors allow, and strings naming no actor
    refuse because independence cannot be verified."""
    allowed = ["READY b abcdef1234567 by builder",
               "CHECK exit=0 pytest -q by verifier"]
    assert verify_gate.verdict(allowed)[0] == "allow"
    actorless = ["READY b abcdef1234567", "CHECK exit=0 pytest -q"]
    partial = verify_gate.verdict(actorless)
    assert partial[0] == "refuse"
    assert "independence cannot be verified" in partial[1]


def test_structured_note_shapes_are_parsed_without_crashing():
    """Pin: dict notes read their evidence from structured fields
    (exit_code / passed / result / kind, at the top level or nested in
    data/payload/detail) as well as from note text."""
    shapes = [
        {"by": "verifier", "note": "CHECK pytest -q", "exit_code": 0},
        {"by": "verifier", "note": "pytest -q", "kind": "CHECK", "passed": True},
        {"by": "verifier", "note": "pytest -q", "result": "ok"},
        {"by": "verifier", "payload": {"exit_code": 0, "note": "CHECK pytest"}},
        {"by": "verifier", "detail": {"exit_code": 0, "note": "CHECK pytest"}},
        {"by": "verifier", "data": "CHECK exit=0 pytest -q"},
    ]
    for note in shapes:
        assert verify_gate.verdict([_ready(), note])[0] == "allow", note
    # A kind of CHECK without any run evidence is not a check at all.
    _assert_refuses(verify_gate.verdict(
        [_ready(), {"by": "verifier", "note": "looked at it", "kind": "CHECK"}]))


def test_tuple_and_attribute_note_shapes_are_parsed():
    """Pin: (actor, text) pairs in either order and attribute-style note
    objects are read as notes, not iterated into junk."""
    pairs = [("builder", "READY b abcdef1234567"),
             ("verifier", "CHECK exit=0 pytest -q")]
    assert verify_gate.verdict(pairs)[0] == "allow"
    reversed_pairs = [("READY b abcdef1234567", "builder"),
                      ("CHECK exit=0 pytest -q", "verifier")]
    assert verify_gate.verdict(reversed_pairs)[0] == "allow"

    class Note:
        by = "verifier"
        note = "CHECK exit=0 pytest -q"

    class Ready:
        by = "builder"
        note = "READY b abcdef1234567"

    assert verify_gate.verdict([Ready(), Note()])[0] == "allow"


def test_bytes_and_unreadable_text_shapes_refuse_without_crashing():
    """Pin: a lone bytes note keeps its repr spelling (so no actor can be
    named in it), a bytes pair carries no readable string, and a note whose
    text is itself a dict names no actor: all refuse because independence
    cannot be verified. Odd characters inside a readable note decide
    normally, and nothing raises."""
    unreadable = [
        [b"CHECK exit=0 pytest -q"],
        [("builder", b"READY b abcdef1234567"),
         ("verifier", b"CHECK exit=0 pytest -q")],
        [{"note": {"deep": "CHECK exit=0"}}],
    ]
    for notes in unreadable:
        _assert_refuses(verify_gate.verdict([_ready()] + notes))
    for odd in ("\ud800", "\x00", "caf\u00e9 \u2610 " * 10):
        notes = [_ready(), _check(text="CHECK exit=0 pytest -q " + odd)]
        assert verify_gate.verdict(notes)[0] == "allow"


def test_very_long_and_unicode_note_text_is_decided_normally():
    """Pin: huge and non-ASCII note text parses without truncation or error,
    and the verdict is the ordinary one."""
    notes = [_ready(text="READY " + "b" * 100_000),
             _check(text="CHECK exit=0 " + "x" * 100_000)]
    assert verify_gate.verdict(notes)[0] == "allow"
    notes = [_ready(text="READY café ünïcode abcdef1234567"),
             _check(text="CHECK exit=0 pytest -q")]
    assert verify_gate.verdict(notes)[0] == "allow"


# --- unusual exit-code spellings -------------------------------------------- #

def test_passing_exit_code_spellings_all_allow():
    """Pin: the documented spellings of a zero exit code (``exit=0``,
    ``exit code: 0``, ``exitcode=0``, ``rc=0``, ``return code 0``,
    ``code: 0``, ``CHECK 0``, lower case, spaced separators) all read as a
    passing check by an independent actor."""
    spellings = [
        "CHECK exit=0 pytest -q",
        "CHECK exit = 0 pytest -q",
        "CHECK exit:0 pytest -q",
        "CHECK exit_code=0 pytest -q",
        "CHECK exitcode=0 pytest -q",
        "CHECK exit code: 0 pytest -q",
        "CHECK EXIT_CODE = 0 pytest -q",
        "CHECK rc=0 pytest -q",
        "CHECK return code 0 pytest -q",
        "CHECK code: 0 pytest -q",
        "CHECK 0 pytest -q",
        "check exit=0 pytest -q",
        "CHECK: exit=0 pytest -q",
    ]
    for text in spellings:
        verdict = verify_gate.verdict([_ready(), _check(text=text)])
        assert verdict[0] == "allow", text
        assert "verifier" in verdict[1]


def test_failing_and_unreadable_exit_code_spellings_refuse():
    """Pin: a non-zero exit code (1, +1, 007, -1), an unparseable code
    (``exit=abc``) and a missing one all refuse with the no-passing-check
    reason instead of being read as a pass."""
    spellings = [
        "CHECK exit=1 pytest -q",
        "CHECK exit=+1 pytest -q",
        "CHECK exit=007 pytest -q",
        "CHECK exit=-1 pytest -q",
        "CHECK exit=abc pytest -q",
        "CHECK: ran the suite",
    ]
    for text in spellings:
        verdict = verify_gate.verdict([_ready(), _check(text=text)])
        assert verdict[0] == "refuse", text
        assert "passing CHECK" in verdict[1], text


def test_exit_code_field_variants_are_read_or_ignored_safely():
    """Pin: an exit_code field is read from integers and integer strings
    (``"0"``, ``" 3 "``), booleans count as 0/1, and anything unparseable
    (``"abc"``, a list, a dict, None, ``"0.0"``) carries no evidence."""
    assert verify_gate.verdict(
        [_ready(), _check(note="CHECK pytest", exit_code="0")])[0] == "allow"
    for bad in (" 3 ", "abc", [], {}, None, "0.0", 3.7):
        verdict = verify_gate.verdict(
            [_ready(), _check(note="CHECK pytest", exit_code=bad)])
        assert verdict[0] == "refuse", bad
    # A boolean exit code reads as its integer (True is a run of 0).
    assert verify_gate.verdict(
        [_ready(), _check(note="CHECK pytest", exit_code=True)])[0] == "allow"
    assert verify_gate.verdict(
        [_ready(), _check(note="CHECK pytest", exit_code=False)])[0] == "refuse"


def test_passed_and_result_fields_decide_without_an_exit_code():
    """Pin: ``passed``/``result`` fields carry the verdict when no exit code
    is written; only a boolean ``passed`` counts, and only known status
    words read from ``result``."""
    assert verify_gate.verdict(
        [_ready(), _check(note="pytest", passed=True)])[0] == "allow"
    assert verify_gate.verdict(
        [_ready(), _check(note="pytest", passed=False)])[0] == "refuse"
    assert verify_gate.verdict(
        [_ready(), _check(note="pytest", result="ok")])[0] == "allow"
    assert verify_gate.verdict(
        [_ready(), _check(note="pytest", result="fail")])[0] == "refuse"
    for junk in ("yes", "banana", 1, None):
        verdict = verify_gate.verdict(
            [_ready(), _check(note="pytest", passed=junk)])
        assert verdict[0] == "refuse", junk


def test_pass_and_fail_word_spellings_read_from_text():
    """Pin: passing words allow and failing words refuse; "0 failed" is a
    pass, and a count of passed tests is not mistaken for an exit code."""
    assert verify_gate.verdict(
        [_ready(), _check(text="CHECK passed")])[0] == "allow"
    assert verify_gate.verdict(
        [_ready(), _check(text="CHECK failed")])[0] == "refuse"
    assert verify_gate.verdict(
        [_ready(), _check(text="CHECK 3 passed, 0 failed")])[0] == "allow"
    assert verify_gate.verdict(
        [_ready(), _check(text="CHECK 12 passed")])[0] == "allow"


def test_preview_and_say_so_notes_are_not_proof():
    """Pin: a preview or a say-so without a run result is never a check,
    but the same note carrying a real exit code is."""
    for text in ("CHECK preview looks good", "CHECK trust me it passes"):
        verdict = verify_gate.verdict([_ready(), _check(text=text)])
        assert verdict[0] == "refuse", text
        assert "no CHECK" in verdict[1], text
    assert verify_gate.verdict(
        [_ready(), _check(text="CHECK trust me exit=0")])[0] == "allow"
    assert verify_gate.verdict(
        [_ready(), _check(note="screenshot attached", exit_code=0)])[0] == "allow"


# --- author detection fallbacks --------------------------------------------- #

def test_author_falls_back_to_the_earliest_actor_without_a_ready():
    """Pin: with no READY note the earliest actor on the row is the author,
    so their own check refuses and a later actor's check allows."""
    own = [{"by": "builder", "note": "WIP: half done"}, _check(by="builder")]
    verdict = verify_gate.verdict(own)
    assert verdict[0] == "refuse"
    assert "author" in verdict[1]
    independent = [{"by": "builder", "note": "claimed the row"}, _check()]
    assert verify_gate.verdict(independent)[0] == "allow"


def test_no_named_actor_cannot_verify_independence():
    """Pin: a passing check by nobody in particular refuses because
    independence cannot be verified, not because the check failed."""
    verdict = verify_gate.verdict(["CHECK exit=0 pytest -q"])
    assert verdict[0] == "refuse"
    assert "independence cannot be verified" in verdict[1]


def test_wrong_typed_actors_coerce_to_text_without_crashing():
    """Pin: a wrong-typed actor value (a number, a bool, a list, a dict) is
    coerced to its text spelling and compared as an actor name, so the same
    spelling on READY and CHECK is still the author's own check; an actor
    that cannot be stringified at all names nobody."""
    notes = [{"by": 123, "note": "READY b abcdef1234567"},
             {"by": 123, "note": "CHECK exit=0 pytest -q"}]
    verdict = verify_gate.verdict(notes)
    assert verdict[0] == "refuse"
    assert "123" in verdict[1]
    bool_actor = [{"by": False, "note": "READY b abcdef1234567"},
                  {"by": False, "note": "CHECK exit=0 pytest -q"}]
    assert verify_gate.verdict(bool_actor)[0] == "refuse"
    # A list- or dict-spelled actor is just another name than the author's.
    for spelling in (["a"], {"a": 1}):
        verdict = verify_gate.verdict(
            [_ready(), {"by": spelling, "note": "CHECK exit=0 pytest -q"}])
        assert verdict[0] == "allow", spelling
    verdict = verify_gate.verdict(
        [_ready(), {"by": BrokenStr(), "note": "CHECK exit=0 pytest -q"}])
    assert verdict[0] == "refuse"
    assert "independence cannot be verified" in verdict[1]


def test_actor_names_compare_case_insensitively():
    """Pin: actor comparison ignores case, so a differently-cased spelling
    of the author's own name is still the author."""
    notes = [_ready(by="Builder"), _check(by="builder")]
    assert verify_gate.verdict(notes)[0] == "refuse"
    assert verify_gate.verdict(notes, author="BUILDER")[0] == "refuse"


def test_author_named_on_the_row_or_the_check_note_wins():
    """Pin: the author is read from the row dict (author/owner/builder/
    assignee/created_by) or from an ``author`` field on the check note
    itself, so a check by that named author refuses as the author's own."""
    for key in ("author", "author_actor", "owner", "builder", "assignee",
                "created_by"):
        row = {key: "builder", "notes": [_check(by="builder")]}
        verdict = verify_gate.verdict(row)
        assert verdict[0] == "refuse", key
        assert "author" in verdict[1], key
    hinted = [{"by": "verifier", "author": "builder",
               "note": "CHECK exit=0 pytest -q"}]
    assert verify_gate.verdict(hinted)[0] == "allow"
    # An author field that only restates the poster is not a row author,
    # so the READY/earliest-actor fallback still decides.
    hinted_own = [_ready(), {"by": "builder", "author": "builder",
                             "note": "CHECK exit=0 pytest -q"}]
    verdict = verify_gate.verdict(hinted_own)
    assert verdict[0] == "refuse"
    assert "author" in verdict[1]


def test_explicit_author_wrong_types_fall_back_to_the_notes():
    """Bug found: an author argument whose ``__str__`` raises crashed
    verdict(); an unreadable or blank author is ignored and the author is
    read from the notes instead."""
    notes = [_ready(), _check()]
    for author in (BrokenStr(), "", None, "   "):
        verdict = verify_gate.verdict(notes, author)
        assert verdict[0] == "allow", author
    # A row-shaped author dict names its author, like a row input does: the
    # verifier's check then becomes the author's own.
    assert verify_gate.verdict(notes, {"author": "verifier"})[0] == "refuse"
    # A usable explicit author decides on its own, against the notes.
    assert verify_gate.verdict(notes, author="other")[0] == "allow"


# --- FIX notes and staleness ------------------------------------------------- #

def test_fix_after_the_check_makes_it_stale_whatever_its_shape():
    """Pin: a FIX note after the check refuses the row, in dict, string,
    lower-case and structured shapes alike; a FIX before it does not."""
    fix_shapes = [{"by": "lead", "note": "FIX: broken case"},
                  "FIX: broken case",
                  {"by": "lead", "note": "broken case", "kind": "fix"}]
    for fix in fix_shapes:
        verdict = verify_gate.verdict([_ready(), _check(), fix])
        assert verdict[0] == "refuse", fix
        assert "FIX after CHECK" in verdict[1], fix
    # "FIXED" is a past-tense description, not a new FIX note.
    worded = [_ready(), _check(), {"by": "builder", "note": "FIXED a typo"}]
    assert verify_gate.verdict(worded)[0] == "allow"
    before = [_ready(), {"by": "lead", "note": "FIX: broken case"}, _check()]
    assert verify_gate.verdict(before)[0] == "allow"


# --- check_note formatting --------------------------------------------------- #

def test_check_note_formats_and_rejects_bad_exit_codes():
    """Bug found: an unrepresentable exit code (infinity) raised
    OverflowError instead of the documented TypeError, and a command
    whose ``__str__`` raises crashed the formatter."""
    assert verify_gate.check_note(0, "pytest -q") == "CHECK exit=0 pytest -q"
    assert verify_gate.check_note(2) == "CHECK exit=2"
    assert verify_gate.check_note(0, None) == "CHECK exit=0"
    assert verify_gate.check_note(0, "a\nb") == "CHECK exit=0 a; b"
    assert verify_gate.check_note(0, BrokenStr()) == "CHECK exit=0"
    for bad in (True, False, None, [], {}, "abc", "1e3", float("inf"),
                float("-inf"), float("nan")):
        with pytest.raises(TypeError):
            verify_gate.check_note(bad)


def test_formatted_check_notes_decide_a_row():
    """Pin: notes written by check_note() are read back by verdict(), and
    a failing formatted check refuses."""
    notes = [_ready(), _check(note=verify_gate.check_note(0, "pytest -q"))]
    assert verify_gate.verdict(notes)[0] == "allow"
    bad = [_ready(), _check(note=verify_gate.check_note(1, "pytest -q"))]
    verdict = verify_gate.verdict(bad)
    assert verdict[0] == "refuse"
    assert "passing CHECK" in verdict[1]


# --- the alias entry points -------------------------------------------------- #

def test_aliases_and_gate_shape_survive_bad_input():
    """Pin: decide/check are verdict, and gate() returns a plain
    (status, reason) pair for bad input instead of raising."""
    for notes in (None, 42, [BrokenStr()], [ExplodingDict()], ""):
        result = verify_gate.gate(notes)
        assert result[0] == "refuse"
        assert isinstance(result[1], str) and result[1]
    assert verify_gate.decide(None)[0] == "refuse"
    assert verify_gate.check(None)[0] == "refuse"
    assert verify_gate.gate([_ready(), _check()]) == ("pass", "")
    assert verify_gate.gate([_ready()])[0] == "refuse"