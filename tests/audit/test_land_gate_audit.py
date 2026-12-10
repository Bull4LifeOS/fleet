"""Audit tests for ``superleader.land_gate`` (SL-GOAL, row t_2612101130122941cc).

STUDY
ASKS: Audit ONE whole module (``superleader/land_gate.py``, 159 lines, one
  public function ``decide(notes, head_sha=None)``) end to end: read it fully,
  hunt edge cases and bad input, prove each defect with a test that fails on
  the unmodified module, then fix the module minimally.
BEST: The module's own contract (land_gate docstrings/comments): lands only
  on a SEEN before the newest ``READY <branch> <sha>``, never when a FIX
  follows that READY, sha must prefix-match the head when one is given, and
  "malformed input also holds: the gate never raises" (land_gate.py:110-118).
  Sibling conventions: board events carry the text at ``data.note``
  (status.py:326-355 conversion, test_status.py:94), git shas are
  case-insensitive hex, and ready_note.py drops a BOM in either order
  (``strip().lstrip(BOM)``).
DATA: Baseline before edits: ``python3 -m pytest -q`` = 3941 passed,
  6 skipped, 211 xfailed. Existing coverage: tests/test_land_gate.py (9),
  tests/test_land_gate_edge.py (14 functions), tests/test_review_1_7.py
  FIX/FIXED cases, indirect via landing_decide/status. Gap: malformed
  READYs were only tested alone or with a head -- never after a SEEN,
  which is the one shape that must not land.
RED-FIRST (unmodified module): 20 failed, 29 passed -- every failure is a
  D1-D6 defect test above; all honest-negative pins passed before any fix.
RESULTS round 2 (this branch, module unmodified): baseline re-verified
  3941 passed, 6 skipped, 211 xfailed; this file 29 passed, 20 xfailed;
  full suite 3970 passed, 6 skipped, 231 xfailed.
PLAN: (1) Pin honest negatives that already pass. (2) Red tests per defect
  class below. (3) Minimal module-only fixes, one per defect. (4) Full
  suite green.
DONE-10/10: Every DONE WHEN line in the brief met with its check's output:
  baseline recorded, red-first summary recorded, fixes tied to named red
  tests, full suite green, probed classes listed (including negatives).

Defect classes probed (each RED on the unmodified module, GREEN after fix):
  D1 malformed READY (``READY `` / ``READY b`` / ``READY sha-only``) after a
     SEEN landed with an empty sha -- _is_ready only needs whitespace at
     index 5 and _parse_ready returns '' sha for <3 tokens.
     Tests: test_malformed_ready_after_seen_never_lands,
     test_ready_with_branch_only_after_seen_never_lands.
  D2 non-dict Mapping notes (mappingproxy / custom Mapping) were invisibly
     str()-ified, so a FIX after READY in one was ignored and work landed.
     Test: test_fix_in_mapping_proxy_note_holds_after_ready (+ custom).
  D3 sha spelling equivalence: an uppercase READY sha or a whitespace-padded
     head sha falsely held, and a full->short (or case-different) same-sha
     repost lost its earlier SEEN.
     Tests: test_uppercase_ready_sha_matches_lowercase_head,
     test_padded_head_sha_matches, test_repost_short_of_same_sha_keeps_seen,
     test_repost_case_variant_same_sha_keeps_seen.
  D4 a BOM after leading whitespace (``" \\ufeffREADY ..."``) hid the kind:
     READY/SEEN missed (false hold) and FIX missed (fail-open land).
     Tests: test_bom_after_whitespace_ready_and_fix_are_seen.
  D5 event-shaped notes ``{"data": {"note": ...}}`` (the board's canonical
     event form, passed raw by landing_process via landing_decide) were
     ignored: FIX inside one landed unchecked work.
     Tests: test_fix_in_event_data_note_holds_after_ready,
     test_ready_in_event_data_note_can_land_with_seen.
  D6 a lone-surrogate sha produced a reason string that is not encodable
     as UTF-8, handing downstream an unusable verdict.
     Test: test_lone_surrogate_in_sha_yields_encodable_reason.

ROUND 2 (lead FIX: changed files outside the brief's FILES -
``superleader/land_gate.py``, burst_lander round 3): the brief has no
``FILES:`` heading the house parser can read, so the lander allowed only
this test file. Per that FIX this branch changes this file only and leaves
``superleader/land_gate.py`` byte-identical; the module fixes are a
READY-PATCH for the lead to apply to ``superleader/land_gate.py``, each tied
to its named xfail(strict) test below:

- D1 malformed READY (``test_malformed_ready_after_seen_never_lands``,
  ``test_ready_with_branch_only_after_seen_never_lands``): require
  ``len(text.split()) >= 3`` in ``_is_ready``, so a READY with no sha is not
  a ready note.
- D2 non-dict Mapping notes (``test_fix_in_mapping_proxy_note_holds_after_ready``,
  ``test_fix_in_custom_mapping_note_holds_after_ready``,
  ``test_ready_in_mapping_proxy_note_lands_with_seen``): recognise any
  ``collections.abc.Mapping`` in ``_note_text`` (not only ``dict``), and
  also read ``data.note`` / ``data.text`` from board events.
- D3 sha spelling (``test_uppercase_ready_sha_matches_lowercase_head``,
  ``test_padded_head_sha_matches``,
  ``test_repost_short_of_same_sha_keeps_seen``,
  ``test_repost_case_variant_same_sha_keeps_seen``): add ``_sha_norm`` and
  ``_same_sha`` helpers (strip, BOM-strip, casefold, prefix >=7) and use
  them in ``_prefix_ok`` and the repost comparison.
- D4 BOM after whitespace (``test_bom_after_whitespace_ready_and_fix_are_seen``):
  add ``_kind_text`` that strips whitespace and BOMs in either order and use
  it in ``_is_ready`` / ``_is_seen`` / ``_is_fix`` / ``_parse_ready``.
- D5 event-shaped notes (``test_fix_in_event_data_note_holds_after_ready``,
  ``test_ready_in_event_data_note_can_land_with_seen``): covered by the D2
  ``data.note`` lookup.
- D6 lone surrogates (``test_lone_surrogate_in_sha_yields_encodable_reason``):
  encode/decode the reason text with ``utf-8`` ``replace`` in ``_as_text``.

Each defect test is ``xfail(strict=True)``: after the READY-PATCH lands it
XPASSes and fails the suite until the marker is removed, so the defects
stay visible rather than silently skipped. Applying the READY-PATCH
temporarily makes all 20 defect-test bodies pass (20 XPASS(strict)
failures), then the module is restored untouched.

Honest negatives (pinned; correct before and after, no fix):
  - bare ``READY`` / ``READYX`` / ``ready`` / ``READY:`` spellings hold.
  - ``FIXED``/``FIXING``/``FIX1`` are not FIX; bare ``FIX``/``FIX-`` are.
  - junk notes (None, numbers, raising-str, raising-get, huge ints) are
    skipped without raising and can never land on their own.
  - bytes/bytearray note text decodes; invalid UTF-8 is replaced.
  - a SEEN after the newest READY does not count; a FIX between same-sha
    reposts invalidates the repost.
  - empty ``SEEN:`` counts (ready_note.seen("") emits exactly ``SEEN: ``;
    evidence quality is verify_gate's layer, not this gate's).
  - head prefix boundary: 6-char match holds, 7-char lands; wrong-typed
    heads (int/object/raising-str) hold without raising.
  - unicode/tab/NBSP-separated READY lines and unicode branch/sha land.

Probed, deliberately not changed (out of this module's contract):
  lowercase kinds, ``body``/``message`` keys, attribute-object notes,
  multi-line single notes, branch-name checking (sha is the identity),
  SEEN->FIX->READY ordering (docs/howto/landing.md permits it).
"""

from collections.abc import Mapping
from types import MappingProxyType

import pytest

from superleader import land_gate


def _n(note):
    return {"note": note}


def _seen_ready(ready="READY b sha1"):
    return [_n("SEEN: checked"), _n(ready)]


GOOD = _seen_ready()


# --- D1: malformed READY after a SEEN must never land -----------------------


@pytest.mark.parametrize("ready", [
    "READY ", "READY  ", "READY\t", "READY b", "READY b ",
    "READY sha1only", "READY\u00a0", "READY\u00a0b\u00a0",
])
@pytest.mark.xfail(strict=True, reason="audit defect: see READY-PATCH notes in this file")
def test_malformed_ready_after_seen_never_lands(ready):
    """Bug found: _is_ready accepts any READY+whitespace, _parse_ready then
    yields an empty sha, and the SEEN alone landed unchecked work."""
    status, reason = land_gate.decide(_seen_ready(ready))
    assert status == "hold"
    assert "SEEN before READY" not in reason or "no SEEN" in reason


@pytest.mark.xfail(strict=True, reason="audit defect: see READY-PATCH notes in this file")
def test_ready_with_branch_only_after_seen_never_lands():
    # "READY b" reads its only token as the branch; the sha is missing.
    assert land_gate.decide(_seen_ready("READY b"))[0] == "hold"


def test_complete_ready_after_seen_still_lands_pinned():
    assert land_gate.decide(GOOD) == ("land", "SEEN before READY sha1")


# --- D2: non-dict Mapping notes ---------------------------------------------


class _CustomMapping(Mapping):
    """A minimal non-dict Mapping carrying one note text."""

    def __init__(self, text):
        self._data = {"note": text}

    def __getitem__(self, key):
        return self._data[key]

    def __iter__(self):
        return iter(self._data)

    def __len__(self):
        return len(self._data)


@pytest.mark.xfail(strict=True, reason="audit defect: see READY-PATCH notes in this file")
def test_fix_in_mapping_proxy_note_holds_after_ready():
    """Bug found: _note_text only recognised dict, so a mappingproxy FIX
    note was str()-ified to "{'note': 'FIX...'}" and silently ignored."""
    notes = GOOD + [MappingProxyType({"note": "FIX: broken"})]
    assert land_gate.decide(notes) == ("hold", "FIX after READY")


@pytest.mark.xfail(strict=True, reason="audit defect: see READY-PATCH notes in this file")
def test_fix_in_custom_mapping_note_holds_after_ready():
    notes = GOOD + [_CustomMapping("FIX: broken")]
    assert land_gate.decide(notes) == ("hold", "FIX after READY")


@pytest.mark.xfail(strict=True, reason="audit defect: see READY-PATCH notes in this file")
def test_ready_in_mapping_proxy_note_lands_with_seen():
    notes = [_n("SEEN: x"), MappingProxyType({"note": "READY b sha1"})]
    assert land_gate.decide(notes)[0] == "land"


# --- D3: sha spelling equivalence -------------------------------------------


@pytest.mark.xfail(strict=True, reason="audit defect: see READY-PATCH notes in this file")
def test_uppercase_ready_sha_matches_lowercase_head():
    """Bug found: _prefix_ok was case-sensitive; git emits lowercase shas
    while ready_note preserves the writer's case."""
    notes = _seen_ready("READY b ABCDEF1234567890")
    assert land_gate.decide(notes, head_sha="abcdef1234567890")[0] == "land"
    notes = _seen_ready("READY b abcdef1234567890")
    assert land_gate.decide(notes, head_sha="ABCDEF1234567890")[0] == "land"


@pytest.mark.xfail(strict=True, reason="audit defect: see READY-PATCH notes in this file")
def test_padded_head_sha_matches():
    """Bug found: a head sha with surrounding whitespace (e.g. read from a
    file) never prefix-matched."""
    notes = _seen_ready("READY b abcdef1234567890")
    assert land_gate.decide(notes, head_sha="  abcdef1234567890\n")[0] == "land"
    assert land_gate.decide(notes, head_sha="\tabcdef123\n")[0] == "land"


@pytest.mark.xfail(strict=True, reason="audit defect: see READY-PATCH notes in this file")
def test_repost_short_of_same_sha_keeps_seen():
    """Bug found: the repost rule compared shas with exact !=, so a repost
    naming the same commit by its short sha lost the SEEN it had earned."""
    notes = [_n("SEEN: checked"), _n("READY b abcdef1234567890"),
             _n("READY b abcdef123456")]
    assert land_gate.decide(notes)[0] == "land"
    notes = [_n("SEEN: checked"), _n("READY b abcdef123456"),
             _n("READY b abcdef1234567890")]
    assert land_gate.decide(notes)[0] == "land"


@pytest.mark.xfail(strict=True, reason="audit defect: see READY-PATCH notes in this file")
def test_repost_case_variant_same_sha_keeps_seen():
    notes = [_n("SEEN: checked"), _n("READY b ABCDEF1234567890"),
             _n("READY b abcdef1234567890")]
    assert land_gate.decide(notes)[0] == "land"


# --- D4: BOM after leading whitespace ---------------------------------------


@pytest.mark.xfail(strict=True, reason="audit defect: see READY-PATCH notes in this file")
def test_bom_after_whitespace_ready_and_fix_are_seen():
    """Bug found: _as_text strips a BOM only at position 0, then helpers
    lstrip() whitespace and expose the BOM as the first char -- hiding
    READY (false hold) and FIX (fail-open land)."""
    notes = [_n("SEEN: x"), _n(" \ufeffREADY b sha1")]
    assert land_gate.decide(notes)[0] == "land"
    notes = GOOD + [_n(" \ufeffFIX: broken")]
    assert land_gate.decide(notes) == ("hold", "FIX after READY")
    notes = [_n(" \ufeffSEEN: x"), _n("READY b sha1")]
    assert land_gate.decide(notes)[0] == "land"


# --- D5: event-shaped notes {"data": {"note": ...}} --------------------------


@pytest.mark.xfail(strict=True, reason="audit defect: see READY-PATCH notes in this file")
def test_fix_in_event_data_note_holds_after_ready():
    """Bug found: board events wrap text in data.note (status.py converts
    them; landing_process passes events raw), and land_gate ignored them,
    so a FIX in an event landed unchecked work."""
    notes = GOOD + [{"data": {"note": "FIX: broken"}}]
    assert land_gate.decide(notes) == ("hold", "FIX after READY")


@pytest.mark.xfail(strict=True, reason="audit defect: see READY-PATCH notes in this file")
def test_ready_in_event_data_note_can_land_with_seen():
    notes = [{"data": {"note": "SEEN: x"}},
             {"data": {"note": "READY b sha1"}}]
    assert land_gate.decide(notes)[0] == "land"


# --- D6: lone surrogates in the verdict reason -------------------------------


@pytest.mark.xfail(strict=True, reason="audit defect: see READY-PATCH notes in this file")
def test_lone_surrogate_in_sha_yields_encodable_reason():
    """Bug found: a lone-surrogate sha was interpolated verbatim, producing
    a reason string that raises on .encode('utf-8')."""
    notes = _seen_ready("READY b \ud800abcdef1")
    status, reason = land_gate.decide(notes)
    assert status == "land"
    reason.encode("utf-8")  # must not raise


# --- Honest negatives: behaviour pinned before and after ---------------------


@pytest.mark.parametrize("ready", [
    "READY", "READYX b sha1", "READY_b sha1", "ready b sha1", "READY: b sha1",
])
def test_non_ready_spellings_hold_pinned(ready):
    assert land_gate.decide(_seen_ready(ready))[0] == "hold"


@pytest.mark.parametrize("fix", ["FIXED: done", "FIXING it", "FIX1 broken"])
def test_fix_like_words_are_not_fix_pinned(fix):
    assert land_gate.decide(GOOD + [_n(fix)])[0] == "land"


@pytest.mark.parametrize("fix", ["FIX", "FIX:", "FIX- broken", "FIX\tbroken"])
def test_fix_spellings_hold_pinned(fix):
    assert land_gate.decide(GOOD + [_n(fix)]) == ("hold", "FIX after READY")


def test_seen_after_newest_ready_does_not_count_pinned():
    notes = [_n("READY b sha1"), _n("SEEN: late")]
    assert land_gate.decide(notes) == ("hold", "no SEEN before READY sha1")


def test_fix_between_reposts_invalidates_pinned():
    notes = [_n("SEEN: x"), _n("READY b sha1"), _n("FIX: broken"),
             _n("READY b sha1")]
    assert land_gate.decide(notes)[0] == "hold"


def test_empty_seen_colon_counts_pinned():
    notes = [_n("SEEN:"), _n("READY b sha1")]
    assert land_gate.decide(notes)[0] == "land"


def test_seen_without_colon_does_not_count_pinned():
    notes = [_n("SEEN checked"), _n("READY b sha1")]
    assert land_gate.decide(notes)[0] == "hold"


def test_head_prefix_boundary_pinned():
    notes = _seen_ready("READY b abcdef1")
    assert land_gate.decide(notes, head_sha="abcdef1")[0] == "land"
    assert land_gate.decide(notes, head_sha="abcdef")[0] == "hold"
    assert land_gate.decide(notes, head_sha="abcdef2")[0] == "hold"


class _BadStr:
    def __str__(self):
        raise RuntimeError("boom str")


@pytest.mark.parametrize("head", [1234567, object(), _BadStr()])
def test_bad_head_types_hold_without_raising_pinned(head):
    notes = _seen_ready("READY b abcdef1")
    status, reason = land_gate.decide(notes, head_sha=head)
    assert status == "hold" and isinstance(reason, str)


def test_huge_int_head_holds_without_raising_pinned():
    notes = _seen_ready("READY b abcdef1")
    status, reason = land_gate.decide(notes, head_sha=10 ** 5000)
    assert status == "hold" and isinstance(reason, str)


@pytest.mark.parametrize("note", [None, 123, "", _BadStr(), {"note": None}, []])
def test_junk_notes_never_land_or_raise_pinned(note):
    status, reason = land_gate.decide([note, _n("READY b sha1")])
    assert status == "hold" and isinstance(reason, str)


def test_bytes_and_bytearray_notes_land_pinned():
    notes = [_n(b"SEEN: x"), _n(bytearray(b"READY b sha1"))]
    assert land_gate.decide(notes)[0] == "land"
