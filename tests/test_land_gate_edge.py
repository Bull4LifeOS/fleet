"""Edge-case tests for ``superleader.land_gate.decide``.

The gate is the last check before work lands, and lead or builder input reaches
it as whatever the board or a file handed back: missing note lists, wrong-typed
items, unicode notes and bad head shas. None of that may raise - an exception
is not a verdict - and none of it may land unchecked work: every malformed case
holds with a readable reason.
"""

import pytest

from superleader import land_gate


def _n(note):
    return {"note": note}


GOOD = [_n("SEEN: checked"), _n("READY b sha1")]


class _BadStr:
    """An object whose ``__str__`` raises, like a broken client payload."""

    def __str__(self):
        raise RuntimeError("boom str")


class _BadGet(dict):
    """A mapping whose ``get`` raises, like a damaged note record."""

    def get(self, *args, **kwargs):
        raise RuntimeError("boom get")


class _BadIterable:
    """A non-list that raises when iterated."""

    def __iter__(self):
        raise RuntimeError("boom iter")


class _BadList(list):
    """A list subclass that refuses to be copied."""

    def __iter__(self):
        raise RuntimeError("boom list")


def _assert_hold(result):
    """Assert the gate answered (status, reason) with a hold and a reason."""
    assert isinstance(result, tuple) and len(result) == 2
    status, reason = result
    assert status == "hold"
    assert isinstance(reason, str) and reason


@pytest.mark.parametrize("notes", [None, [], ()])
def test_missing_and_empty_notes_hold(notes):
    assert land_gate.decide(notes) == ("hold", "no READY")


@pytest.mark.parametrize("notes", [
    0, 123, 1.5, True, object(), "READY b sha1", b"READY b sha1",
    {"note": "READY b sha1"}, {"READY b sha1"}, (x for x in GOOD),
    _BadIterable(), _BadList(),
])
def test_non_list_notes_hold_with_a_reason(notes):
    """Bug found: decide(123) raised TypeError instead of holding."""
    _assert_hold(land_gate.decide(notes))


@pytest.mark.parametrize("note", [
    None, "", "   ", 0, 123, 1.5, True, [], ["READY b sha1"],
    {}, {"note": None}, {"note": 123}, {"note": _BadStr()}, _BadStr(),
    _BadGet(note="READY b sha1"), {"text": "SEEN: ok"},
])
def test_wrong_typed_notes_never_raise(note):
    """A junk note is skipped; the gate still answers with a text reason."""
    result = land_gate.decide([note])
    assert result[0] in ("land", "hold")
    assert isinstance(result[1], str)


def test_junk_before_a_ready_cannot_land():
    notes = [None, 123, _BadStr(), {"note": None}, _n("READY b sha1")]
    assert land_gate.decide(notes) == ("hold", "no SEEN before READY sha1")


def test_bytes_note_text_is_decoded():
    notes = [_n(b"SEEN: checked \xe2\x98\x95"), _n(b"READY b sha1")]
    assert land_gate.decide(notes)[0] == "land"


def test_empty_note_key_falls_back_to_text():
    notes = [{"note": None, "text": "SEEN: checked"},
             {"note": "", "text": "READY b sha1"}]
    assert land_gate.decide(notes)[0] == "land"


@pytest.mark.parametrize("ready", [
    "READY\u00a0b\u00a0sha1",       # no-break spaces
    "READY\u3000b\u3000sha1",       # ideographic spaces
    "READY\tb\tsha1",
    "READY\nb\nsha1",
])
def test_unicode_and_tab_separated_ready_lands(ready):
    assert land_gate.decide([_n("SEEN: café ☕"), _n(ready)])[0] == "land"


def test_unicode_branch_and_sha_land():
    notes = [_n("SEEN: café ☕"), _n("READY mäin shä123")]
    assert land_gate.decide(notes) == ("land", "SEEN before READY shä123")


def test_bom_prefixed_ready_is_read():
    notes = [_n("SEEN: x"), _n("\ufeffREADY b sha1")]
    assert land_gate.decide(notes)[0] == "land"


@pytest.mark.parametrize("malformed", [
    "READY", "READY ", "READY b", "READY\u00a0", "ready b sha1",
    "READYX b sha1", "READYé b sha1", "\ufeff", "\ud800",
])
def test_malformed_ready_lines_hold_without_raising(malformed):
    _assert_hold(land_gate.decide([_n(malformed)]))


@pytest.mark.parametrize("head", [
    0, 1234567, 1.5, True, object(), _BadStr(), [], ["abcdef1"],
    {"sha": "abcdef1"}, b"sha2", "",
])
def test_bad_head_sha_holds_and_never_raises(head):
    """Bug found: a wrong-typed head_sha raised TypeError in the gate."""
    notes = [_n("SEEN: checked"), _n("READY b abcdef1")]
    _assert_hold(land_gate.decide(notes, head_sha=head))


def test_head_check_on_malformed_ready_holds():
    _assert_hold(land_gate.decide([_n("READY b")], head_sha=1234567))


def test_bytes_head_sha_is_decoded():
    notes = [_n("SEEN: checked"), _n("READY b abcdef1")]
    assert land_gate.decide(notes, head_sha=b"abcdef1234567890")[0] == "land"


def test_head_sha_prefix_boundary():
    notes = [_n("SEEN: checked"), _n("READY b abcdef1")]
    assert land_gate.decide(notes, head_sha="abcdef1")[0] == "land"
    assert land_gate.decide(notes, head_sha="abcdef")[0] == "hold"
    assert land_gate.decide(notes, head_sha="abcdef2")[0] == "hold"
