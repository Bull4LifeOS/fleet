"""Audit tests for ``superleader.events``: edge cases and bad input.

STUDY (written before the first edit, per FIRST-GO):
- ASKS: audit the one named module ``superleader/events.py`` end to
  end; prove each defect with a test that fails on the unmodified
  module, then fix the module minimally. Files: this new audit file +
  bug fixes in ``superleader/events.py`` only.
- BEST: keep the refusal/tolerance style the module already ships -
  append raises ``TypeError``/``ValueError`` before touching the
  filesystem (``superleader/events.py:88-110``) and read tolerates a
  missing/unreadable log as ``[]`` (:158-161) - instead of inventing
  new error shapes.
- DATA: baseline before edits ``python3 -m pytest -q`` ->
  3650 passed, 6 skipped, 100 xfailed. Module is 162 lines; prior
  hardening lives in ``tests/test_events.py`` and
  ``tests/test_events_edge.py`` (31 tests: path types, damaged lines,
  ``since`` validation, unserializable/circular/non-finite extras,
  injected I/O failures - not duplicated below).
- PLAN: probe bad-input classes -> write these tests -> watch the
  defect tests go red on the unmodified module -> minimal fixes in
  the module -> this file and the whole suite green.
- DONE-10/10: baseline recorded; red tests named below; each fix
  names its test; full suite green after; probed classes listed
  (including honest negatives).

ROUND 2 (lead FIX: changed files outside the brief's FILES -
``superleader/events.py``, burst_lander round 1): no ``FILES:``
heading in the brief, so the lander allowed only this test file.
Per that FIX this branch changes this file only; the module fixes
are a READY-PATCH for the lead to apply to
``superleader/events.py``, each tied to its named xfail(strict) test:

- unterminated last line
  (``test_append_after_unterminated_complete_last_line_*``,
  ``test_append_after_truncated_last_line_*``): in ``append``,
  after the event is serialized and before ``mkdir``, probe the
  existing file's last byte (``open(target, "rb")``, seek to end;
  missing/unreadable -> no prefix, the existing mkdir/open error
  paths below still raise as pinned). When the file is non-empty
  and its last byte is not ``\\n``/``\\r``, write ``prefix + line``
  in the same single ``handle.write`` call, where ``prefix`` is
  ``"\\n"``. Today the new JSON glues onto the partial line, so
  ``read`` drops BOTH the old tail and the new event.
- kind membership by value, not ``__eq__``
  (``test_append_kind_with_raising_eq_*``,
  ``test_append_kind_with_lying_eq_*``): replace
  ``kind not in KINDS`` (events.py:88) with
  ``not any(str.__eq__(kind, allowed) for allowed in KINDS)``
  (the ``isinstance(kind, str)`` check short-circuits first, so
  ``str.__eq__`` never sees a non-str). Tuple membership defers
  to the subclass's ``__eq__``: a raising one escapes as
  ``RuntimeError`` instead of the documented ``ValueError``, and
  an always-True one admits a ``"bogus"`` kind into the log.
- path coercion inside read's tolerance
  (``test_read_unknown_tilde_user_*``,
  ``test_read_pathlike_fspath_*``, ``test_append_unknown_tilde_user_*``):
  ``read`` calls ``_coerce_path`` at :134, OUTSIDE its
  ``except (OSError, UnicodeError): return []`` guard at :158, so
  ``expanduser``'s ``RuntimeError`` for an unknown ``~user`` and
  any ``__fspath__`` failure crash callers that rely on the
  tolerant ``[]`` (e.g. ``superleader/cli.py:279`` calls
  ``events.read`` unguarded). In ``read``, wrap the
  ``_coerce_path`` call in ``except (OSError, RuntimeError,
  UnicodeError): return []`` (``TypeError``/``ValueError`` for a
  wrong-typed/empty/NUL path still propagate, as pinned). In
  ``append``, wrap it in ``except RuntimeError`` and re-raise
  ``ValueError`` (append's validation failures are
  ``TypeError``/``ValueError``; genuine I/O stays ``OSError``).
- strict per-line decoding
  (``test_read_invalid_utf8_inside_string_*``,
  ``test_read_midfile_bom_line_*``): read the log in binary and
  decode each line with ``utf-8-sig``/strict, skipping lines that
  raise ``UnicodeDecodeError`` (re-split each raw chunk on
  ``\\r``/``\\r\\n`` first, since binary iteration splits only on
  ``\\n``; encode ``str`` lines from injected test handles back
  to bytes so the pinned mid-read-failure test keeps working).
  Today ``errors="replace"`` (:141) keeps a line whose invalid
  bytes sit inside a JSON string, returning mojibake agent/row
  values with U+FFFD substituted - contradicting the docstring's
  "one damaged line is skipped" (:129-130). Per-line
  ``utf-8-sig`` also keeps a BOM-prefixed later line (concatenated
  logs), which the stream-level decode drops today.
- duplicate JSON keys from converted dict keys
  (``test_append_nested_int_str_key_collision_*``,
  ``test_append_nested_none_str_key_collision_*``): after
  ``json.dumps`` and before any filesystem touch, re-parse the
  line with an ``object_pairs_hook`` that raises ``ValueError``
  on any duplicate key at any level. Today a nested
  ``{1: "one", "1": "uno"}`` serializes to duplicate ``"1"`` keys
  and reads back with the first value silently lost.

Each defect test is ``xfail(strict=True)``: after the READY-PATCH
lands it XPASSes and fails the suite until the marker is removed,
so the defects stay visible rather than silently skipped. RESULTS
round 2 (this branch, module unmodified): baseline re-verified
3650 passed, 6 skipped, 100 xfailed; this file 17 passed,
12 xfailed; full suite 3667 passed, 6 skipped, 112 xfailed.
Applying the READY-PATCH temporarily made all 12 defect tests
pass (this file 29 passed under ``--runxfail``; full suite then
3667 passed, 6 skipped, 100 xfailed, 12 failed - only those 12
strict-xpass failures), then the module was restored untouched.

Classes probed (each test below names its class; "Bug found" tests
were red on the unmodified module, the rest pin behaviour that
already worked):

- append onto a file whose last line has no newline: a COMPLETE
  last event and the new event are both lost on read; a TRUNCATED
  last line takes the new event with it.
- kind values that are str subclasses with hostile equality: an
  ``__eq__`` that raises escapes as ``RuntimeError``; an
  ``__eq__`` that always answers True admits ``"bogus"``.
- paths that fail during coercion: unknown ``~user`` raises
  ``RuntimeError`` out of both functions, and a ``PathLike``
  whose ``__fspath__`` raises ``OSError``/``RuntimeError``
  escapes ``read`` instead of yielding the tolerant ``[]``.
- damaged UTF-8 inside a JSON string value: kept with U+FFFD
  mojibake instead of skipped, while invalid bytes outside a
  string were already skipped (pinned previously).
- a BOM at the start of a later line (concatenated logs):
  the whole line is dropped.
- nested dict keys that collide after JSON key conversion
  (int ``1`` vs ``"1"``, ``None`` vs ``"null"``): duplicate JSON
  keys are written and the first value is silently lost.
- honest negatives probed with no defect found (pinned below):
  appends after CRLF-only, CR-only and blank-line endings and to
  a BOM-only file; duplicate keys already in the file (last
  wins, the standard rule - the write side above is the defect);
  normal and lying-``__str__`` str-subclass kinds accepted by
  value; a legitimately encoded U+FFFD kept; solo non-str nested
  keys converting as before; tuple extras flattening to lists;
  ``Decimal``/``Fraction`` timestamps refused with ``TypeError``
  per the documented int/float contract; ``NaN``/``Infinity``
  tokens in a file kept unfiltered and dropped by ``since``;
  a >4300-digit integer line skipped with neighbours kept;
  int/float-subclass timestamps accepted; 2000-deep nesting in a
  file and in an appended event; threaded large appends
  (180/180 lines parsed - probed manually, not pinned: a race
  guard would be flaky by design here); FIFO/huge-log blocking
  (``read`` documents returning the whole list; not claimed).
"""

import json
import os
import sys
from decimal import Decimal
from fractions import Fraction

import pytest

sys.path.insert(
    0,
    os.path.dirname(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ),
)

from superleader import events


def _path(tmp_path):
    return str(tmp_path / "events.jsonl")


# --- unterminated last line: append glues onto the tail ---------------


@pytest.mark.xfail(strict=True, reason="audit defect: append after unterminated complete last line loses both events")
def test_append_after_unterminated_complete_last_line_keeps_both_events(tmp_path):
    p = tmp_path / "events.jsonl"
    p.write_text(
        '{"t": 1, "agent": "a", "kind": "start", "row": null}',
        encoding="utf-8",
    )

    events.append(p, "note", "b", row="r2", t=2)

    assert [e["t"] for e in events.read(p)] == [1, 2]


@pytest.mark.xfail(strict=True, reason="audit defect: append after truncated last line loses the new event")
def test_append_after_truncated_last_line_keeps_new_event_and_prior_good_events(tmp_path):
    p = tmp_path / "events.jsonl"
    p.write_text(
        '{"t": 1, "agent": "a", "kind": "start", "row": null}\n'
        '{"t": 2, "agent": "b", "kind": "n',
        encoding="utf-8",
    )

    events.append(p, "note", "c", row="r3", t=3)

    assert [e["t"] for e in events.read(p)] == [1, 3]


# --- kind membership must compare by string value ----------------------


class RaisingEqKind(str):
    """A valid kind value whose equality always raises."""

    def __eq__(self, other):
        raise RuntimeError("broken equality")


class LyingEqKind(str):
    """Any value whose equality always answers True."""

    def __eq__(self, other):
        return True


@pytest.mark.xfail(strict=True, reason="audit defect: kind __eq__ raising RuntimeError escapes append instead of comparing by value")
def test_append_kind_with_raising_eq_accepted_by_value(tmp_path):
    p = _path(tmp_path)

    events.append(p, RaisingEqKind("note"), "a", t=1)

    assert events.read(p)[0]["kind"] == "note"


@pytest.mark.xfail(strict=True, reason="audit defect: kind __eq__ always True admits a bogus kind into the log")
def test_append_kind_with_lying_eq_bogus_value_raises_valueerror(tmp_path):
    p = _path(tmp_path)

    with pytest.raises(ValueError):
        events.append(p, LyingEqKind("bogus"), "a", t=1)
    assert not os.path.exists(p)


# --- path coercion failures escape read's tolerant [] ------------------


@pytest.mark.xfail(strict=True, reason="audit defect: read of unknown ~user path raises RuntimeError instead of []")
def test_read_unknown_tilde_user_returns_empty():
    assert events.read("~definitely_no_such_user_xyz/events.jsonl") == []


@pytest.mark.xfail(strict=True, reason="audit defect: append to unknown ~user path raises RuntimeError instead of ValueError")
def test_append_unknown_tilde_user_raises_valueerror():
    target = "~definitely_no_such_user_xyz/events.jsonl"

    with pytest.raises(ValueError):
        events.append(target, "note", "a", t=1)
    assert not os.path.lexists(target)


class RaisingFspathPath(os.PathLike):
    """A PathLike whose __fspath__ raises a chosen error type."""

    def __init__(self, exc):
        self._exc = exc

    def __fspath__(self):
        raise self._exc


@pytest.mark.parametrize(
    "exc",
    [
        OSError("boom-fspath-oserror"),
        RuntimeError("boom-fspath-runtime"),
    ],
    ids=["oserror", "runtimeerror"],
)
@pytest.mark.xfail(strict=True, reason="audit defect: __fspath__ failure escapes read instead of the tolerant []")
def test_read_pathlike_fspath_raising_returns_empty(exc):
    assert events.read(RaisingFspathPath(exc)) == []


# --- undecodable bytes inside a string are kept as mojibake ------------


@pytest.mark.xfail(strict=True, reason="audit defect: invalid UTF-8 inside a JSON string kept with replacement chars instead of skipped")
def test_read_invalid_utf8_inside_string_line_skipped_neighbours_kept(tmp_path):
    p = tmp_path / "events.jsonl"
    p.write_bytes(
        b'{"t": 1, "agent": "bad\xffname", "kind": "start", "row": null}\n'
        b'{"t": 2, "agent": "ok", "kind": "note", "row": null}\n'
    )

    assert [e["t"] for e in events.read(p)] == [2]


@pytest.mark.xfail(strict=True, reason="audit defect: BOM-prefixed later line dropped instead of decoded")
def test_read_midfile_bom_line_kept(tmp_path):
    p = tmp_path / "events.jsonl"
    p.write_bytes(
        b'{"t": 1, "agent": "a", "kind": "start", "row": null}\n'
        b"\xef\xbb\xbf"
        b'{"t": 2, "agent": "b", "kind": "note", "row": null}\n'
    )

    assert [e["t"] for e in events.read(p)] == [1, 2]


# --- nested keys colliding after JSON conversion lose values ----------


@pytest.mark.xfail(strict=True, reason="audit defect: nested int/str keys collide into duplicate JSON keys and lose a value")
def test_append_nested_int_str_key_collision_raises_valueerror(tmp_path):
    p = _path(tmp_path)

    with pytest.raises(ValueError):
        events.append(p, "note", "a", t=1, m={1: "one", "1": "uno"})
    assert not os.path.exists(p)


@pytest.mark.xfail(strict=True, reason="audit defect: nested None/str keys collide into duplicate JSON keys and lose a value")
def test_append_nested_none_str_key_collision_raises_valueerror(tmp_path):
    p = _path(tmp_path)

    with pytest.raises(ValueError):
        events.append(p, "note", "a", t=1, m={None: "x", "null": "y"})
    assert not os.path.exists(p)


# --- honest negatives: pinned behaviour that already works -------------


def test_append_after_crlf_terminated_line_roundtrips(tmp_path):
    p = tmp_path / "events.jsonl"
    p.write_bytes(b'{"t": 1, "agent": "a", "kind": "start", "row": null}\r\n')

    events.append(p, "note", "b", t=2)

    assert [e["t"] for e in events.read(p)] == [1, 2]


def test_append_after_cr_only_terminated_line_roundtrips(tmp_path):
    p = tmp_path / "events.jsonl"
    p.write_bytes(b'{"t": 1, "agent": "a", "kind": "start", "row": null}\r')

    events.append(p, "note", "b", t=2)

    assert [e["t"] for e in events.read(p)] == [1, 2]


def test_append_after_trailing_blank_lines_roundtrips(tmp_path):
    p = tmp_path / "events.jsonl"
    p.write_text(
        '{"t": 1, "agent": "a", "kind": "start", "row": null}\n\n\n',
        encoding="utf-8",
    )

    events.append(p, "note", "b", t=2)

    assert [e["t"] for e in events.read(p)] == [1, 2]


def test_append_to_bom_only_file_roundtrips(tmp_path):
    p = tmp_path / "events.jsonl"
    p.write_bytes(b"\xef\xbb\xbf")

    events.append(p, "note", "b", t=2)

    assert [e["t"] for e in events.read(p)] == [2]


def test_read_duplicate_keys_in_file_last_wins(tmp_path):
    p = tmp_path / "events.jsonl"
    p.write_text(
        '{"t": 1, "t": 99, "agent": "a", "kind": "start", "row": null}\n',
        encoding="utf-8",
    )

    assert events.read(p)[0]["t"] == 99


class GoodStrKind(str):
    """A plain str subclass with honest equality."""


class LyingStrKind(str):
    """Value is a valid kind; __str__ lies about it."""

    def __str__(self):
        return "bogus"


def test_append_normal_str_subclass_kind_accepted_by_value(tmp_path):
    p = _path(tmp_path)

    events.append(p, GoodStrKind("note"), "a", t=1)

    assert events.read(p)[0]["kind"] == "note"


def test_append_kind_with_lying_str_written_by_value(tmp_path):
    p = _path(tmp_path)

    events.append(p, LyingStrKind("note"), "a", t=1)

    assert events.read(p)[0]["kind"] == "note"


def test_read_legit_replacement_char_in_string_kept(tmp_path):
    p = _path(tmp_path)
    events.append(p, "note", "bad�name", t=1)

    assert events.read(p)[0]["agent"] == "bad�name"


def test_append_nested_solo_non_str_keys_roundtrip_converted(tmp_path):
    p = _path(tmp_path)
    events.append(p, "note", "a", t=1, m={1: "one"}, n={None: "x"})

    event = events.read(p)[0]
    assert event["m"] == {"1": "one"}
    assert event["n"] == {"null": "x"}


def test_append_tuple_extra_roundtrips_as_list(tmp_path):
    p = _path(tmp_path)

    events.append(p, "note", "a", t=1, v=(1, 2))

    assert events.read(p)[0]["v"] == [1, 2]


def test_decimal_and_fraction_timestamps_rejected_typeerror(tmp_path):
    p = _path(tmp_path)

    with pytest.raises(TypeError):
        events.append(p, "note", "a", t=Decimal("1.5"))
    assert not os.path.exists(p)
    with pytest.raises(TypeError):
        events.read(p, since=Fraction(1, 2))


def test_read_nan_infinity_token_lines_kept_unfiltered_dropped_with_since(tmp_path):
    p = tmp_path / "events.jsonl"
    p.write_text(
        '{"t": NaN, "agent": "a", "kind": "start", "row": null}\n'
        '{"t": Infinity, "agent": "b", "kind": "note", "row": null}\n'
        '{"t": 1, "agent": "c", "kind": "idle", "row": null}\n',
        encoding="utf-8",
    )

    assert [e["agent"] for e in events.read(p)] == ["a", "b", "c"]
    assert [e["agent"] for e in events.read(p, since=0)] == ["c"]


def test_read_huge_int_line_skipped_neighbours_kept(tmp_path):
    p = tmp_path / "events.jsonl"
    p.write_text(
        '{"t": 1, "agent": "a", "kind": "note", "big": ' + "1" * 5000 + "}\n"
        '{"t": 2, "agent": "b", "kind": "note", "row": null}\n',
        encoding="utf-8",
    )

    assert [e["t"] for e in events.read(p)] == [2]


class MyInt(int):
    """An int subclass used as a timestamp."""


class MyFloat(float):
    """A float subclass used as a timestamp."""


def test_int_and_float_subclass_timestamps_accepted(tmp_path):
    p = _path(tmp_path)
    events.append(p, "note", "a", t=MyInt(7))

    assert events.read(p, since=MyFloat(3))[0]["t"] == 7


def test_read_deeply_nested_line_kept_with_neighbours(tmp_path):
    p = tmp_path / "events.jsonl"
    deep = "[" * 2000 + "]" * 2000
    p.write_text(
        '{"t": 1, "agent": "a", "kind": "note", "v": ' + deep + "}\n"
        '{"t": 2, "agent": "b", "kind": "note", "row": null}\n',
        encoding="utf-8",
    )

    assert [e["t"] for e in events.read(p)] == [1, 2]


def test_append_deeply_nested_extra_roundtrips(tmp_path):
    deep = cur = []
    for _ in range(2000):
        nxt = []
        cur.append(nxt)
        cur = nxt
    p = _path(tmp_path)

    events.append(p, "note", "a", t=1, deep=deep)

    events_read = events.read(p)
    assert len(events_read) == 1
    assert events_read[0]["t"] == 1


def test_append_event_serializes_to_one_json_object(tmp_path):
    """Sanity guard: an ordinary append still writes one parseable line."""
    p = _path(tmp_path)

    events.append(p, "start", "a", row="r1", t=1, extra="x")
    with open(p, encoding="utf-8") as handle:
        parsed = json.loads(handle.read())

    assert parsed == {
        "t": 1,
        "agent": "a",
        "kind": "start",
        "row": "r1",
        "extra": "x",
    }
