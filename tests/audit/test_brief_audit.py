"""SL-GOAL audit tests for superleader.brief (row t_261210113012a529ea, git27).

Module audited: ``superleader/brief.py`` (confirmed in this clone, 328 lines,
two public functions ``build``/``parse`` plus private helpers; its only
production caller is ``superleader/files_disjoint.py`` parsing briefs to
extract FILES).

STUDY note (written before the first code edit, per FIRST-GO):
- ASKS: audit ``superleader/brief.py`` end to end; prove each defect with
  a test that is RED on the unmodified module; fix ``brief.py`` minimally,
  each fix tied to its red test; full suite green after. Files: this new
  audit file + bug fixes in ``superleader/brief.py``.
- BEST: probe hypotheses by execution (build/parse round-trips through the
  real consumer path) before calling anything a defect; respect the
  module's documented hardening (content-free parts raise, one-line slots
  fold newlines, falsy-but-present values are content); pin spec'd
  behavior with guard tests.
- DATA: baseline before edits ``python3 -m pytest -q`` ->
  3650 passed, 6 skipped, 100 xfailed. Existing coverage in
  ``tests/test_brief.py`` (7 tests) + ``tests/test_brief_edge.py``
  (17 tests) + brief_lint suites; the edge suite already caught the
  newline-in-one-line-slot spoof class, which this audit extends.
- PLAN: probe bad-input classes by execution -> write these tests ->
  watch the defect tests go red on the unmodified module (--runxfail) ->
  fixes (READY-PATCH below) -> this file and the whole suite green.
- DONE-10/10: baseline recorded; red tests named below; each fix names
  its test; full suite green after; probed classes listed (including
  honest negatives).

ROUND 2 (lead FIX: changed files outside the brief's FILES -
``superleader/brief.py``, burst_lander round 1): the brief has no
``FILES:`` heading the house parser can read, so the lander allowed
only this test file (the same disposition as the sibling audit rows
for ``meter``, ``verify_gate``, ``notify``, ``opencode_adapter`` and
``board_transfer``). Per that FIX this branch changes this file only
and leaves ``superleader/brief.py`` byte-identical; the module fixes
are a READY-PATCH for the lead to apply to ``superleader/brief.py``,
each tied to its named xfail(strict) test below:

- label-first title spoof
  (``test_title_that_starts_with_done_when_label_does_not_spoof_done``,
  ``test_title_that_starts_with_intent_label_does_not_spoof_intent``):
  ``build(title="DONE WHEN: - fake done item", ...)`` emits the title
  after ``#``, and ``_split_parts``/``_match_part`` strip the ``#`` and
  read it as a real DONE WHEN heading, so the fake item joins the real
  done list. In ``_split_parts``, skip the first non-blank ``#`` line
  when the part it matches appears again as a later heading (build
  always re-lists every real part); handwritten ``# INTENT:`` headings
  with no second occurrence keep parsing as headings.
- scalar label/sub-key spoof
  (``test_scalar_files_check_line_raises_instead_of_spoofing_check``,
  ``test_scalar_files_if_time_line_raises_instead_of_spoofing_if_time``,
  ``test_scalar_continuation_line_that_looks_like_part_raises``):
  scalar (non-list) values keep internal newlines, so a continuation
  line ``FILES: evil.py`` inside intent silently becomes the FILES
  part, and a ``CHECK:``/``IF TIME:`` line inside scalar files (first
  line included) is mined as the real check/if-time, first one wins.
  In ``build``, reject with ``ValueError`` naming the field any scalar
  continuation line that ``brief_lint._match_part`` recognises, and
  any scalar-files line (first included) that parse would mine as
  CHECK/IF TIME; plain multi-line scalars (a pinned behavior) are
  untouched, and list items already fold to one line.
- trailing-note heuristic drops plain files
  (``test_files_plain_path_after_blank_line_survives_parse``):
  ``_drop_trailing_note`` drops everything after the last blank line
  unless a tail line looks file-like, and a plain path ``b.py`` does
  not (only CHECK/IF TIME/bullet prefixes count), so
  ``files="a.py\\n\\nb.py"`` parses to just ``"a.py"`` -- the second
  file silently vanishes for the ``files_disjoint`` consumer. Treat a
  tail line with no whitespace as file-like (a single path token);
  prose notes with spaces are still dropped (pinned guard below and
  ``tests/test_brief.py``).
- scalar ``done="none"`` sentinel collision
  (``test_scalar_done_none_is_missing_not_empty_list``): build accepts
  scalar ``done="none"`` as content, renders ``DONE WHEN: none``, and
  parse maps the exact sentinel back to ``[]`` -- a brief that claims
  a done list yet parses to none. In ``build``, treat a scalar done
  whose text is exactly ``none`` (the sentinel ``_list_always`` maps
  to ``[]``) as missing, raising ``ValueError`` like every other
  content-free done; ``done=["none"]`` (bullet form) and
  ``done="None"`` keep working, as do ``intent``/``files``/``check``
  values of ``"none"`` (guards below).
- hostile str subclass / released memoryview
  (``test_parse_survives_str_subclass_with_raising_lstrip``,
  ``test_released_memoryview_counts_as_empty_intent``): ``_text``
  promises to render messy input "without ever raising", but its str
  branch dispatches an overridden ``lstrip`` (and downstream
  ``splitlines``), and ``bytes(value)`` on a released memoryview
  raises uncaught. Normalise str input to a plain ``str``
  (``str.__str__(value)``) before stripping, and treat a bytes-like
  value that cannot be read as empty.
- nested list/tuple reprs
  (``test_nested_lists_flatten_instead_of_repr``): flat list/tuple
  values are supported everywhere, but a nested ``[["pytest -q"]]``
  renders as the Python repr ``['pytest -q']`` in CHECK/done/files
  (and ``[[""]]`` counts as content). Flatten nested lists/tuples
  recursively in ``_scalar_text``, ``_render_list`` and ``_is_empty``
  (recursion precedent: ``files_disjoint``).
- mixed/numbered done lists collapse
  (``test_done_mixed_bullet_and_continuation_line_parses_to_items``,
  ``test_done_numbered_items_parse_to_items``): ``_bullets`` is
  all-or-nothing, so one plain continuation line collapses a whole
  bullet list into a single item, and numbered items (which
  ``brief_lint._checkable_items`` counts) parse as one string. Let a
  non-bullet line append to the previous item once a bullet has been
  seen, and accept ``N. `` markers in ``_bullet_text``.
- CHECK/IF TIME tab and en-dash separators
  (``test_check_and_if_time_tab_separator_mined``,
  ``test_check_if_time_en_dash_separator_mined``): parse only mines
  ``CHECK:``/``CHECK `` (and IF TIME twins), so ``CHECK\\tpytest -q``
  is lost *and* pollutes the files value downstream, and
  ``CHECK \\u2013 pytest -q`` keeps the dash in the value. Mine
  ``CHECK``/``IF TIME`` followed by whitespace, ``:``, ``-``, em-dash
  or en-dash, stripping one separator as today.
- whitespace inside the DONE WHEN label
  (``test_done_when_label_with_extra_whitespace_recognised``):
  ``DONE  WHEN:`` / ``DONE\\tWHEN:`` are not recognised (exact-prefix
  match in ``brief_lint._match_part``), so the done items are absorbed
  into the previous part. In ``_split_parts``, when the raw line does
  not match, retry matching on a whitespace-collapsed copy (the
  ``files_disjoint`` heading regex already tolerates ``\\s+``).

Each defect test is ``xfail(strict=True)``: after the READY-PATCH lands
it XPASSes and fails the suite until the marker is removed, so the
defects stay visible rather than silently skipped. RESULTS round 2
(this branch, module unmodified): baseline re-verified
3650 passed, 6 skipped, 100 xfailed; on the unmodified module this
file's defect tests fail red under ``--runxfail`` (15 tests, see the
run recorded on the row) while the guard tests pass; applying the
READY-PATCH temporarily made all 15 defect-test bodies pass (15
XPASS(strict) failures, guards still green) and the brief-related
existing suites stayed green (107 passed across test_brief,
test_brief_edge, the three brief_lint suites, test_files_disjoint
and test_handoff), then the module was restored untouched
(``git status`` clean apart from this file). Final counts with this
file on the unmodified module: this file 10 passed, 15 xfailed;
full suite 3660 passed, 6 skipped, 115 xfailed (baseline 3650
passed, 6 skipped, 100 xfailed; delta is exactly this file).

Defects proven RED on the unmodified module (READY-PATCH in
``superleader/brief.py``), each probed by execution first:
1. Label-first title spoofs a part heading.
2. Scalar continuation/sub-key lines spoof parts or CHECK/IF TIME.
3. Plain file after a blank line dropped as a "trailing note".
4. Scalar ``done="none"`` accepted by build, parses back to ``[]``.
5. ``_text`` raises on a str subclass overriding ``lstrip`` and on a
   released memoryview, despite its never-raise contract.
6. Nested list/tuple values render as Python reprs.
7. One plain line collapses a bullet list; numbered lists collapse.
8. ``CHECK``/``IF TIME`` with tab or en-dash separators not mined
   (tab form also pollutes the files value).
9. ``DONE  WHEN`` / ``DONE<TAB>WHEN`` label whitespace unrecognised.

Classes probed with NO defect claimed (honest negatives): hostile
list subclass whose ``__iter__`` raises still propagates
``RuntimeError`` from ``_is_empty``/``_render_list`` (the right
fallback -- empty vs. rendered text -- is a design choice, not
claimed here); dict/set/generator values coerce through ``str()``
(``{}``, set reprs, generator reprs) -- wrong-type scalar coercion is
pinned behavior for ``0``/``False`` and only the explicitly supported
nested list/tuple case is claimed (defect 6); a CHECK line before
FILES (out of build's order) is lost -- outside the emitted format,
left unclaimed; a bare ``CHECK`` line with no value falls into the
files body; duplicate CHECK lines are first-wins and an empty CHECK
does not block a later real one (pinned guards); duplicate part
headings merge; ``%``/``{}`` in values are format arguments, never
format strings; inputs are never mutated; the module does no I/O
(only ``re`` + ``brief_lint`` imports), so path-like strings are
inert here; word-boundary matching keeps ``INTENTION``/``CHECKPOINT``
from being read as labels (``brief_lint._match_part``); slice
arithmetic for CHECK/IF TIME/bullet offsets is correct; NUL and lone
surrogates round-trip in-process (a downstream-writer concern only).
"""

import os
import sys

import pytest

sys.path.insert(
    0,
    os.path.dirname(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ),
)

from superleader import brief

GOOD = {
    "title": None,
    "intent": "real intent",
    "open_rows": ["row one"],
    "done": ["real done"],
    "files": "real.py",
    "check": "pytest -q",
}


def _build(**kw):
    fields = dict(GOOD)
    fields.update(kw)
    return brief.build(**fields)


def _parse_built(**kw):
    return brief.parse(_build(**kw))


# ---------------------------------------------------------------------------
# Defect 1: a title starting with a part label spoofs that part.
# ---------------------------------------------------------------------------


@pytest.mark.xfail(strict=True, reason="READY-PATCH: label-first title spoof")
def test_title_that_starts_with_done_when_label_does_not_spoof_done():
    """Bug found: title "DONE WHEN: - fake done item" was read back as a
    DONE WHEN heading, so the fake item joined the real done list."""
    parsed = _parse_built(title="DONE WHEN: - fake done item")
    assert parsed["title"] == "DONE WHEN: - fake done item"
    assert parsed["done"] == ["real done"]


@pytest.mark.xfail(strict=True, reason="READY-PATCH: label-first title spoof")
def test_title_that_starts_with_intent_label_does_not_spoof_intent():
    """Bug found: title "INTENT: fake" was read back as an INTENT
    heading, prefixing the real intent with the fake one."""
    parsed = _parse_built(title="INTENT: fake")
    assert parsed["title"] == "INTENT: fake"
    assert parsed["intent"] == "real intent"


# ---------------------------------------------------------------------------
# Defect 2: scalar values whose lines look like parts/sub-keys spoof them.
# ---------------------------------------------------------------------------


@pytest.mark.xfail(strict=True, reason="READY-PATCH: scalar CHECK-line spoof in files")
def test_scalar_files_check_line_raises_instead_of_spoofing_check():
    """Bug found: scalar files "real.py\\nCHECK: spoofed" (or with the
    CHECK line first) parsed back with check="spoofed" and the real
    check dropped (first CHECK wins), silently corrupting the brief."""
    with pytest.raises(ValueError, match="FILES"):
        _build(files="real.py\nCHECK: spoofed")
    with pytest.raises(ValueError, match="FILES"):
        _build(files="CHECK: spoofed\nreal.py")


@pytest.mark.xfail(strict=True, reason="READY-PATCH: scalar IF TIME-line spoof in files")
def test_scalar_files_if_time_line_raises_instead_of_spoofing_if_time():
    """Bug found: scalar files "real.py\\nIF TIME: spoofed" parsed back
    with if_time="spoofed" instead of the build's if_time value."""
    with pytest.raises(ValueError, match="FILES"):
        _build(files="real.py\nIF TIME: spoofed", if_time="real if time")


@pytest.mark.xfail(strict=True, reason="READY-PATCH: scalar continuation line spoofs a part")
def test_scalar_continuation_line_that_looks_like_part_raises():
    """Bug found: a plain (non-label) continuation line is fine, but a
    continuation line starting with a part label switched the current
    part in _split_parts, moving the real content of later parts."""
    with pytest.raises(ValueError, match="INTENT"):
        _build(intent="real intent\nFILES: evil.py")
    with pytest.raises(ValueError, match="DONE WHEN"):
        _build(done="real done\nFILES: evil.py")
    with pytest.raises(ValueError, match="OPEN ROWS"):
        _build(open_rows="row one\nFILES: evil.py")


# ---------------------------------------------------------------------------
# Defect 3: _drop_trailing_note drops plain files after a blank line.
# ---------------------------------------------------------------------------


@pytest.mark.xfail(strict=True, reason="READY-PATCH: plain file after blank line dropped as note")
def test_files_plain_path_after_blank_line_survives_parse():
    """Bug found: files="a.py\\n\\nb.py" parsed back to just "a.py";
    the plain path b.py was dropped as a trailing note (a bullet tail
    survives, a plain tail does not)."""
    parsed = _parse_built(files="a.py\n\nb.py")
    assert "a.py" in parsed["files"]
    assert "b.py" in parsed["files"]


# ---------------------------------------------------------------------------
# Defect 4: scalar done="none" is accepted by build, parses to [].
# ---------------------------------------------------------------------------


@pytest.mark.xfail(strict=True, reason="READY-PATCH: scalar done='none' sentinel collision")
def test_scalar_done_none_is_missing_not_empty_list():
    """Bug found: build accepted scalar done="none" as content and
    rendered "DONE WHEN: none", which parse maps to [] -- a brief
    whose required done part is silently empty on read-back."""
    for value in ("none", "  none  ", b"none"):
        with pytest.raises(ValueError, match="DONE WHEN"):
            _build(done=value)


# ---------------------------------------------------------------------------
# Defect 5: _text raises on hostile str subclasses / released memoryview.
# ---------------------------------------------------------------------------


class _EvilLstripStr(str):
    """A str whose lstrip raises (damaged in-memory text)."""

    def lstrip(self, *args):
        raise RuntimeError("boom lstrip")


class _EvilSplitlinesStr(str):
    """A str whose splitlines raises (damaged in-memory text)."""

    def splitlines(self, *args, **kw):
        raise RuntimeError("boom splitlines")


@pytest.mark.xfail(strict=True, reason="READY-PATCH: _text dispatches overridden str methods")
def test_parse_survives_str_subclass_with_raising_lstrip():
    """Bug found: _text promises never to raise on messy input, but a
    str subclass overriding lstrip crashed parse (and one overriding
    splitlines crashed it downstream the same way)."""
    text = "INTENT: x\nDONE WHEN: d\nFILES: f.py\nCHECK: c\n"
    assert brief.parse(_EvilLstripStr(text))["intent"] == "x"
    assert brief.parse(_EvilSplitlinesStr(text))["intent"] == "x"


@pytest.mark.xfail(strict=True, reason="READY-PATCH: released memoryview raises in _text")
def test_released_memoryview_counts_as_empty_intent():
    """Bug found: bytes(released memoryview) raised "operation
    forbidden on released memoryview object" out of _text instead of
    treating the unreadable value as empty (build then reports the
    missing INTENT part by name)."""
    view = memoryview(b"intent text")
    view.release()
    with pytest.raises(ValueError, match="INTENT"):
        _build(intent=view)


# ---------------------------------------------------------------------------
# Defect 6: nested list/tuple values render as Python reprs.
# ---------------------------------------------------------------------------


@pytest.mark.xfail(strict=True, reason="READY-PATCH: nested list/tuple renders repr")
def test_nested_lists_flatten_instead_of_repr():
    """Bug found: check=[["pytest -q"]] rendered "CHECK: ['pytest -q']"
    (likewise nested done/files items), and [[""]] counted as content
    instead of flattening to nothing."""
    parsed = _parse_built(check=[["pytest -q"]], done=[["real done"]], files=[["real.py"]])
    assert "[" not in _build(check=[["pytest -q"]])
    assert parsed["check"] == "pytest -q"
    assert parsed["done"] == ["real done"]
    assert parsed["files"] == ["real.py"]
    with pytest.raises(ValueError, match="DONE WHEN"):
        _build(done=[[""]])


# ---------------------------------------------------------------------------
# Defect 7: mixed / numbered done lists collapse to a single item.
# ---------------------------------------------------------------------------


@pytest.mark.xfail(strict=True, reason="READY-PATCH: plain line collapses bullet list")
def test_done_mixed_bullet_and_continuation_line_parses_to_items():
    """Bug found: one plain line between bullets collapsed the whole
    DONE WHEN body into a single item, although brief_lint counts the
    two bullets as checkable items in the same text."""
    text = (
        "INTENT: i\nDONE WHEN:\n- done one\nnote line\n- done two\n"
        "FILES: f.py\nCHECK: c\n"
    )
    assert brief.parse(text)["done"] == ["done one note line", "done two"]


@pytest.mark.xfail(strict=True, reason="READY-PATCH: numbered done items collapse")
def test_done_numbered_items_parse_to_items():
    """Bug found: a numbered done list parsed as one item containing
    both lines, although brief_lint counts "1." lines as items."""
    text = "INTENT: i\nDONE WHEN:\n1. one\n2. two\nFILES: f.py\nCHECK: c\n"
    assert brief.parse(text)["done"] == ["one", "two"]


# ---------------------------------------------------------------------------
# Defect 8: CHECK / IF TIME with tab or en-dash separators not mined.
# ---------------------------------------------------------------------------


@pytest.mark.xfail(strict=True, reason="READY-PATCH: CHECK tab separator not mined")
def test_check_and_if_time_tab_separator_mined():
    """Bug found: "CHECK\\tpytest -q" was not mined as the check (and
    polluted the files value); likewise "IF TIME\\tlater"."""
    text = (
        "INTENT: i\nDONE WHEN: d\nFILES: f.py\n"
        "CHECK\tpytest -q\nIF TIME\tlater thing\n"
    )
    parsed = brief.parse(text)
    assert parsed["check"] == "pytest -q"
    assert parsed["if_time"] == "later thing"
    assert parsed["files"] == "f.py"


@pytest.mark.xfail(strict=True, reason="READY-PATCH: CHECK en-dash separator keeps dash")
def test_check_if_time_en_dash_separator_mined():
    """Bug found: "CHECK \\u2013 pytest -q" kept the en-dash in the
    mined check value (only ":", "-" and em-dash were separators)."""
    text = (
        "INTENT: i\nDONE WHEN: d\nFILES: f.py\n"
        "CHECK \u2013 pytest -q\nIF TIME \u2013 later thing\n"
    )
    parsed = brief.parse(text)
    assert parsed["check"] == "pytest -q"
    assert parsed["if_time"] == "later thing"


# ---------------------------------------------------------------------------
# Defect 9: extra whitespace inside the DONE WHEN label.
# ---------------------------------------------------------------------------


@pytest.mark.xfail(strict=True, reason="READY-PATCH: DONE WHEN label whitespace not recognised")
def test_done_when_label_with_extra_whitespace_recognised():
    """Bug found: "DONE  WHEN:" and "DONE\\tWHEN:" headings were not
    recognised, so the done items were absorbed into INTENT."""
    for label in ("DONE  WHEN:", "DONE\tWHEN:"):
        text = "INTENT: i\n" + label + "\n- a\n- b\nFILES: f.py\nCHECK: c\n"
        parsed = brief.parse(text)
        assert parsed["intent"] == "i"
        assert parsed["done"] == ["a", "b"]


# ---------------------------------------------------------------------------
# Guards: spec'd behavior probed by this audit, pinned against regression.
# ---------------------------------------------------------------------------


def test_guard_plain_title_round_trip():
    """Pin: an ordinary title and all fields round-trip unchanged."""
    parsed = _parse_built(title="My Title", if_time="later")
    assert parsed == {
        "title": "My Title",
        "intent": "real intent",
        "open_rows": ["row one"],
        "done": ["real done"],
        "files": "real.py",
        "check": "pytest -q",
        "if_time": "later",
    }


def test_guard_multiline_plain_scalar_intent_preserved():
    """Pin: multi-line scalar intent keeps internal lines/spacing
    (continuation lines that are not part labels are content)."""
    parsed = _parse_built(intent="line one\nline two")
    assert parsed["intent"] == "line one\nline two"


def test_guard_scalar_files_multiline_without_blank_preserved():
    """Pin: consecutive plain file lines (no blank separator) survive."""
    parsed = _parse_built(files="a.py\nb.py")
    assert parsed["files"] == "a.py\nb.py"


def test_guard_done_none_word_variants_are_content():
    """Pin: the bullet form ["none"] and other capitalisations of the
    word are real done items; only the exact scalar sentinel in
    defect 4 is special."""
    assert _parse_built(done=["none"])["done"] == ["none"]
    assert _parse_built(done="None")["done"] == ["None"]
    assert _parse_built(done="NONE")["done"] == ["NONE"]


def test_guard_none_word_in_other_scalar_fields_is_content():
    """Pin: intent/files/check values of "none" round-trip (the
    sentinel collision is scoped to done, defect 4)."""
    parsed = _parse_built(intent="none", files="none", check="none")
    assert parsed["intent"] == "none"
    assert parsed["files"] == "none"
    assert parsed["check"] == "none"


def test_guard_duplicate_check_first_wins_and_empty_does_not_block():
    """Pin: handwritten duplicate CHECK lines keep the first non-empty
    value; a later real CHECK fills an empty first one."""
    base = "INTENT: i\nDONE WHEN: d\nFILES: f.py\n"
    assert brief.parse(base + "CHECK: first\nCHECK: second\n")["check"] == "first"
    assert brief.parse(base + "CHECK:\nCHECK: real\n")["check"] == "real"


def test_guard_check_dash_and_if_time_space_forms_mined():
    """Pin: the handwritten "CHECK - ..." and "IF TIME ..." (space,
    no colon) forms are mined."""
    text = (
        "INTENT: i\nDONE WHEN: d\nFILES: f.py\n"
        "CHECK - pytest -q\nIF TIME later thing\n"
    )
    parsed = brief.parse(text)
    assert parsed["check"] == "pytest -q"
    assert parsed["if_time"] == "later thing"


def test_guard_trailing_prose_note_still_dropped():
    """Pin: a prose note (with spaces) after a blank line in FILES is
    still dropped as a note, the behavior defect 3 must preserve."""
    text = (
        "INTENT: i\nDONE WHEN: d\nFILES: foo.py\nCHECK: pytest -q\n"
        "\ntrailing note here\n"
    )
    parsed = brief.parse(text)
    assert parsed["files"] == "foo.py"
    assert parsed["check"] == "pytest -q"


def test_guard_format_chars_inert_and_inputs_not_mutated():
    """Pin: "%"/"{}" in values are data, not format strings, and build
    does not mutate a caller's list."""
    items = ["x", "y"]
    text = _build(intent="100% {x}", done=["d {}"], check="c %s", open_rows=items)
    assert "100% {x}" in text
    assert items == ["x", "y"]


def test_guard_duplicate_part_headings_merge():
    """Pin: repeated INTENT headings merge their bodies in order."""
    text = "INTENT: a\nINTENT: b\nDONE WHEN: d\nFILES: f.py\nCHECK: c\n"
    assert brief.parse(text)["intent"] == "a\nb"
