"""Edge-case tests for superleader.agent_prompt.build_prompt.

The prompt builder runs on whatever a user hands the kit -- empty boards,
rows from another store, unicode titles, odd types -- so bad input must
read as missing (or be skipped) instead of crashing the lead agent. This
module makes no I/O, subprocess or network calls itself, so injected
failures are faked at its input boundary: rows whose attribute, ``get`` or
``str()`` access raises. Tests that found a bug say so in their docstring;
the rest pin behaviour that was already correct.
"""

from collections.abc import Mapping
from types import SimpleNamespace

import pytest

from superleader.agent_prompt import build_prompt


class _BadStr:
    """A field value whose text conversion raises."""

    def __str__(self):
        raise RuntimeError("str boom")


class _NonStringStr:
    """A field value whose __str__ illegally returns a non-string."""

    def __str__(self):
        return 123


class _RecursiveStr:
    """A field value whose __str__ recurses until a counter stops it."""

    def __init__(self):
        self.calls = 0

    def __str__(self):
        self.calls += 1
        if self.calls > 20:
            raise RuntimeError("recursive boom")
        return str(self)


class _BrokenStripStr(str):
    """A str whose strip() raises, like a misbehaving subclass might."""

    def strip(self, *args, **kwargs):
        raise RuntimeError("strip boom")


class _BrokenDecodeBytes(bytes):
    """Bytes whose decode() raises."""

    def decode(self, *args, **kwargs):
        raise RuntimeError("decode boom")


def _final_lines(prompt):
    """Return the lines of ``prompt`` containing a RESULT marker."""
    return [line for line in prompt.splitlines() if "RESULT:" in line]


@pytest.mark.parametrize(
    "row",
    [
        "a bare string row",
        b"a bare bytes row",
        bytearray(b"a bare bytearray row"),
        123,
        3.5,
        True,
        [],
        (),
        {"a", "b"},
        object(),
    ],
)
def test_wrong_type_rows_have_no_fields(row):
    """Bug found: a string row built a prompt titled with the str.title
    method (``getattr("x", "title")`` finds it), and a bytes row likewise.
    Wrong-type rows now read as field-less, so they raise ValueError like
    an empty row instead of leaking a bound method into the prompt."""
    with pytest.raises(ValueError):
        build_prompt(row)


def test_callable_field_values_are_missing_not_text():
    """Bug found: a callable title/body (a method, say) was stringified into
    the prompt as ``<function ...>``. Callables are not text: they read as
    missing, other fields still build the prompt, and a row with only
    callable fields raises ValueError."""
    prompt = build_prompt(
        SimpleNamespace(id=lambda: "nope", title="Real title", body="Real body")
    )
    assert "Real title" in prompt
    assert "Real body" in prompt
    assert "<function" not in prompt
    assert "<built-in method" not in prompt
    assert len(_final_lines(prompt)) == 1

    with pytest.raises(ValueError):
        build_prompt({"id": lambda: "x", "title": str, "body": len})


def test_property_raising_oserror_falls_back_to_get():
    """Bug found: a property raising OSError (faked I/O failure at the row
    boundary) crashed build_prompt. The field now reads as missing and the
    row's get() fallback supplies it."""

    class FlakyRow:
        @property
        def id(self):
            raise OSError("disk gone")

        title = "Flaky title"

        def get(self, name, default=None):
            return {"id": "fallback-id"}.get(name, default)

    prompt = build_prompt(FlakyRow())
    assert prompt.index("fallback-id") < prompt.index("Flaky title")


def test_injected_getattr_failure_raises_value_error_not_oserror():
    """Bug found: an object whose __getattr__ raises OSError for every
    attribute (a faked network/store failure) propagated that error. With
    no usable field left, build_prompt raises its own ValueError."""

    class UnreachableRow:
        def __getattr__(self, name):
            raise OSError("network down")

    with pytest.raises(ValueError):
        build_prompt(UnreachableRow())


def test_mapping_get_failure_reads_as_missing():
    """Bug found: a mapping whose get() raises (or whose __getitem__ raises
    OSError through Mapping.get) crashed build_prompt. It now reads as a
    row with no fields and raises ValueError."""
    # .get() raising a non-TypeError is covered by the object-row test
    # below; here the failure comes through the Mapping.get mixin.

    class BadItemMapping(Mapping):
        def __getitem__(self, key):
            raise OSError("store down")

        def __iter__(self):
            return iter(["id"])

        def __len__(self):
            return 1

    with pytest.raises(ValueError):
        build_prompt(BadItemMapping())

    class BadGetDict(dict):
        def get(self, name, default=None):
            raise RuntimeError("get boom")

    with pytest.raises(ValueError):
        build_prompt(BadGetDict(id="x", title="t"))


def test_object_get_raising_non_type_error_is_missing():
    """Bug found: for attribute rows only TypeError from get(name, None)
    was caught, so a get() raising RuntimeError crashed the build even
    when another field was fine. The bad field reads as missing and the
    usable title still builds a prompt."""

    class Row:
        title = "Only usable field"

        def get(self, name, default=None):
            raise RuntimeError("get boom")

    prompt = build_prompt(Row())
    assert "Only usable field" in prompt
    assert len(_final_lines(prompt)) == 1


def test_one_argument_get_is_read():
    """Bug found: an object exposing only get(key) (one argument) lost its
    data -- get(name, None) raised TypeError, which was swallowed, and the
    row wrongly raised ValueError. The one-argument form is now retried."""

    class OneArgGetRow:
        def __init__(self):
            self._data = {"id": "one-arg-id", "title": "One-arg title"}

        def get(self, name):
            return self._data.get(name)

    prompt = build_prompt(OneArgGetRow())
    assert prompt.index("one-arg-id") < prompt.index("One-arg title")


def test_bad_str_field_is_missing_and_other_fields_survive():
    """Bug found: a field whose __str__ raises RuntimeError, returns a
    non-string, or recurses crashed build_prompt with that error. Such a
    field now reads as missing; usable fields still build the prompt, and
    a row whose only field is bad raises ValueError."""
    for bad in (_BadStr(), _NonStringStr(), _RecursiveStr()):
        prompt = build_prompt({"id": "r1", "title": bad, "body": "Body text"})
        assert "Body text" in prompt
        assert len(_final_lines(prompt)) == 1
        with pytest.raises(ValueError):
            build_prompt({"title": bad})


def test_broken_strip_and_decode_subclasses_are_missing():
    """Bug found: a str subclass whose strip() raises and a bytes subclass
    whose decode() raises crashed _text. Those fields now read as missing
    while neighbouring fields build the prompt normally."""
    prompt = build_prompt(
        {
            "id": "r2",
            "title": _BrokenStripStr("Broken title"),
            "body": _BrokenDecodeBytes(b"Broken body"),
            "prompt": "Alias body",
        }
    )
    assert "r2" in prompt
    # body bytes were broken, so the prompt alias is the body that survives
    assert "Alias body" in prompt
    assert len(_final_lines(prompt)) == 1


def test_bad_brief_is_skipped_and_prompt_still_builds():
    """Bug found: a brief whose str()/decode()/strip() raises (including a
    bare callable brief) crashed build_prompt even though the row alone was
    usable. The brief is now skipped and the prompt ends with the usual
    single RESULT line."""
    row = {"id": "r3", "title": "Title"}
    for brief in (_BadStr(), _BrokenDecodeBytes(b"brief"), _BrokenStripStr("b")):
        prompt = build_prompt(row, brief)
        assert "Title" in prompt
        assert len(_final_lines(prompt)) == 1

    prompt = build_prompt(row, lambda: "not a brief")
    assert "Title" in prompt
    assert "<function" not in prompt
    assert len(_final_lines(prompt)) == 1


@pytest.mark.parametrize(
    "row",
    [
        None,
        {},
        {"id": "  ", "title": "", "body": None, "prompt": " ", "message": "\n"},
        {"unknown": "present but not a known field"},
    ],
)
def test_empty_and_missing_input_raises_value_error(row):
    """Pins existing behaviour (no bug found): empty, whitespace-only and
    missing-field rows have no usable text and raise ValueError -- even
    when a brief is supplied, since a brief alone is not a row."""
    with pytest.raises(ValueError):
        build_prompt(row)
    with pytest.raises(ValueError):
        build_prompt(row, "INTENT: a brief cannot rescue an empty row")


@pytest.mark.parametrize("brief", [None, "", "   \n\t  ", b"", bytearray(b"  ")])
def test_empty_brief_variants_are_omitted(brief):
    """Pins existing behaviour (no bug found): empty and whitespace-only
    briefs of any supported type are omitted, leaving id/title/final line
    with no stray blank brief part."""
    prompt = build_prompt({"id": "r4", "title": "Title"}, brief)
    assert prompt.split("\n\n") == [
        "r4",
        "Title",
        _final_lines(prompt)[0],
    ]


def test_unicode_long_and_control_text_survives():
    """Pins existing behaviour (no bug found): unicode titles (accents,
    CJK, emoji, combining marks) and very long bodies survive intact, and
    unicode whitespace is stripped from the ends. NUL bytes and lone
    surrogates no longer pass through unchanged: since the prompt goes to a
    child process as one argv, the builder now drops NUL bytes and replaces
    lone surrogates with U+FFFD (see test_agent_prompt_safe_text.py)."""
    body = "é" * 50_000 + "漢字" * 25_000 + "tail"
    prompt = build_prompt(
        {"id": "r5", "title": "Café — 日本語 🎉 e\u0301", "body": body},
        "Brief — ünïcode ✓",
    )
    assert "Café — 日本語 🎉 e\u0301" in prompt
    assert body in prompt
    assert "ünïcode ✓" in prompt
    assert len(_final_lines(prompt)) == 1
    assert prompt.splitlines()[-1] == _final_lines(prompt)[0]

    odd = build_prompt({"id": "r6", "title": "a\x00b \ud800 c"})
    assert "\x00" not in odd
    assert "\ud800" not in odd
    assert "ab \ufffd c" in odd

    padded = build_prompt({"title": "\xa0Padded\xa0"})
    assert padded.split("\n\n")[0] == "Padded"


def test_windows_style_paths_are_preserved_verbatim():
    """Pins existing behaviour (no bug found): the builder does no path
    handling, so backslash paths, UNC paths and mixed separators in a
    title, body or brief survive exactly (only outer whitespace strips)."""
    title = r"C:\Users\me\repo\row title"
    body = r"Check \\server\share\repo\file.py and D:/work\repo mixed\seps"
    brief = r"CHECK: `python3 -m pytest -q D:\work\repo\tests`"
    prompt = build_prompt({"id": "r7", "title": title, "body": body}, brief)
    assert title in prompt
    assert body in prompt
    assert brief in prompt
    assert prompt.index(title) < prompt.index(body) < prompt.index(brief)


def test_boundary_and_wrong_type_field_values():
    """Pins existing behaviour (no bug found) for ordinary wrong types,
    plus one boundary bug: a huge int over the int-to-string digit limit
    raised ValueError out of str() and is now treated as a missing field.
    Falsy-but-present values such as 0 are real text, and non-string
    fields are stringified, as before."""
    assert build_prompt({"id": 0}).split("\n\n")[0] == "0"
    assert build_prompt({"title": 0}).split("\n\n")[0] == "0"
    assert "0.0" in build_prompt({"id": 0.0})
    assert "['a', 'b']" in build_prompt({"title": ["a", "b"]})
    assert "0" in build_prompt({"id": "r8"}, brief=0)

    # invalid utf-8 bytes decode with replacement instead of raising
    prompt = build_prompt({"title": b"\xff\xfe hi"})
    assert "hi" in prompt
    prompt = build_prompt({"id": "r9"}, brief=b"\xff brief")
    assert "brief" in prompt

    # boundary: 10**5000 exceeds the default 4300-digit int->str limit
    prompt = build_prompt({"id": "r10", "title": 10**5000, "body": "Body"})
    assert prompt.split("\n\n")[0] == "r10"
    assert "Body" in prompt
    with pytest.raises(ValueError):
        build_prompt({"title": 10**5000})


def test_self_referential_mapping_does_not_hang_or_crash():
    """Pins existing behaviour (no bug found): a mapping that refers to
    itself as a field value stringifies with the ``{...}`` recursion
    marker, without looping forever, and still ends with the RESULT line."""
    row = {"id": "r11"}
    row["title"] = row
    prompt = build_prompt(row)
    assert "{...}" in prompt
    assert len(_final_lines(prompt)) == 1
    assert prompt.splitlines()[-1] == _final_lines(prompt)[0]
    # the row itself was not mutated by the build
    assert row["id"] == "r11"
    assert row["title"] is row


def test_huge_string_title_and_brief_stay_fast_and_intact():
    """Pins existing behaviour (no bug found): a very long title/brief is
    joined in linear fashion and preserved, with the RESULT line last --
    guarding against any accidental quadratic rebuild."""
    title = "t" * 100_000
    brief = "b" * 100_000
    prompt = build_prompt({"id": "r12", "title": title}, brief)
    assert title in prompt
    assert brief in prompt
    assert prompt.splitlines()[-1] == _final_lines(prompt)[0]
    assert len(prompt) == len("r12") + 2 + len(title) + 2 + len(brief) + 2 + len(
        _final_lines(prompt)[0]
    )
