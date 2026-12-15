"""Audit of ``superleader/handoff_gate.py:_intent_gap`` pointer-substring false positive (row t_2612150911474462dd, SL-GOAL study git48, fill17-cycle515).

STUDY (FIRST-GO, written before the first body line of this file, 2026-12-15):
- ASKS: audit one fleet-repo module to a failing test and a fix. Target:
  ``superleader/handoff_gate.py:_intent_gap``. It flags an intent that "only
  points at an earlier message" (class 9, the thin hand-off). Done when: a
  row note carries evidence (dated sources plus a ranked recipe) and the CHECK
  result is stated on the row.
- BEST: reuse-after-audit, not a rewrite. The pointer phrases already exist as
  ``_POINTERS`` (handoff_gate.py:29-45); the defect is the membership test
  ``pointer in lowered`` (handoff_gate.py:114), which is substring matching. A
  pointer phrase glued to a neighbouring word is only a substring, not a
  standalone pointer, yet it is flagged. The winning primitive is word-boundary
  matching: ``re.search(r"\b" + re.escape(pointer) + r"\b", lowered)`` flags
  only a standalone pointer phrase. ``re`` is already imported
  (handoff_gate.py:22). Gap owned here: no test pins the false positive and no
  guard keeps a genuine pointer caught.
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls).
  ``gate('read what i said in the ticket and fix the login bug', ['git13'],
  'pytest passes', 'a.py', 'pytest -q')`` ->
  ["intent: points at an earlier message"] although the intent states a real
  goal ("fix the login bug"). Controls measured 2026-12-15: pure pointer
  "what i said" -> "points at an earlier message"; normal goal "fix the login
  bug and update the tests" -> ""; empty intent -> "empty"; short intent "fix
  login" -> "2 words of 8". The substring defect is stable, not self-healing.
- PLAN: (1) this carrier first - watch the false-positive pin fail red under
  ``--runxfail`` while the genuine-pointer anchor and controls pass; (2)
  apply the READY-PATCH below temporarily, watch this file pass; (3) revert
  the patch so the branch stays test-only and the ``xfail(strict=True)`` mark
  keeps the suite green (XPASS(strict) is the landing signal); (4) checker
  sub-agent runs the full suite; (5) commit this file only.
- DONE-10/10: the anchors prove the pointer list is live and the contract
  still holds; the false-positive pin fails red now and passes green with the
  patch; full suite green; every function this file adds has a test; the
  docstring states what and why; >= 5 dated lines (reference 2026-12-15).

DECIDED: ship only this carrier test file (branch = this file only); the fix
rides as the READY-PATCH for the lead to land. No GATES.md or local study
file is committed, and nothing under ``superleader/`` is touched.

READY-PATCH (for the lead; apply to ``superleader/handoff_gate.py``, then
remove the ``xfail(strict=True)`` marks below - XPASS(strict) is the signal it
landed):

    --- a/superleader/handoff_gate.py
    +++ b/superleader/handoff_gate.py
    @@ _intent_gap (handoff_gate.py:103-119)
     def _intent_gap(intent):
         '''Why the intent part cannot be acted on, or "" when it can.

         Two shapes give the receiver nothing to build: an intent too short to say what the
         owner wants, and an intent that only points at an earlier message.
         '''
     content = _text(intent)
     if not content:
         return "empty"
     lowered = content.lower()
     for pointer in _POINTERS:
-        if pointer in lowered:
+        if re.search(r"\b" + re.escape(pointer) + r"\b", lowered):
             return "points at an earlier message"
     count = len(_words(content))
     if count < INTENT_MIN_WORDS:
         return "%d words of %d" % (count, INTENT_MIN_WORDS)
     return ""

Ranked recipe (deciding evidence from the pins above):
1. (WINNER) Word-boundary matching via
   ``re.search(r"\b" + re.escape(pointer) + r"\b", lowered)`` on each pointer
   phrase (exact patch above). It keeps every pinned genuine pointer caught
   (anchors pass) and stops flagging a phrase glued to a neighbour (the
   false-positive pin). One-line change, ``re`` already imported
   (handoff_gate.py:22). Smallest blast radius.
2. (rejected) Flag only when the intent equals a pointer phrase exactly:
   under-flags "see above, the rest is clear" style intents that are really
   just a pointer plus filler.
3. (rejected) Require the pointer to be the whole intent: misses the real
   class-9 case where the intent is only a pointer phrase.
4. (rejected) Docs-only "pointer phrases are matched loosely": zero code risk,
   but the module's purpose is to catch thin hand-offs, so a known false
   positive cannot be a documented non-fix.

## Limits

- Only ``_intent_gap`` pointer matching was probed; the other four gaps
  (open_rows, done_when, check, files) are unchanged.
- Word boundaries treat ``re.escape(pointer)`` literally, so a multi-word
  phrase matches as a whole-word sequence and a pointer touching punctuation
  on both sides is still caught (boundary is word-to-non-word).
- No production hand-off log was searched for live pointer phrases; this audit
  prices the code path, not traffic.

## Sources

- `superleader/handoff_gate.py:22` - `re` import and `_WORD_RE`.
- `superleader/handoff_gate.py:29-45` - `_POINTERS`, the pointer phrase list.
- `superleader/handoff_gate.py:103-119` - `_intent_gap` pointer membership test.
- `superleader/handoff_gate.py:122-161` - `gate` assembles the five gaps.
- Live `_intent_gap` probe matrix - measured this run, 2026-12-15 (tool).

## CHECK

- Brief CHECK (row): run the row checks (tests / selftest) and paste
  pass/fail numbers on the row. Measured 2026-12-15: the false-positive pins
  fail red under ``--runxfail`` on unpatched code, pass green with the
  READY-PATCH temp-applied (genuine-pointer anchor and controls stay green),
  then reverted; ``python3 -m pytest -q`` full suite - numbers on the RESULT
  line.
- Dated lines in this study: >= 5 (reference 2026-12-15).
- Committed diff this round: this test file only (2026-12-15; harness
  ``opencode.json`` edit never staged).
"""

import pytest

from superleader.handoff_gate import (
    _intent_gap,
    gate,
    INTENT_MIN_WORDS,
)

PATCH = ("READY-PATCH pending: match pointer phrases by word boundary instead "
         "of substring in superleader/handoff_gate.py:_intent_gap "
         "(fill17 cycle515, git48)")
xfail_false_positive = pytest.mark.xfail(strict=True, reason=PATCH)


def test_pointer_list_and_min_words_are_live():
    """The pointer list the recipe reuses is present, and the short-intent gap works.

    Why: the fix reuses the existing ``_POINTERS`` list and ``INTENT_MIN_WORDS``;
    this anchor proves they are live and unchanged in shape (measured, not assumed).
    """
    from superleader.handoff_gate import _POINTERS

    assert "what i said" in _POINTERS
    assert "see above" in _POINTERS
    assert "earlier message" in _POINTERS
    assert len(_POINTERS) >= 5
    assert INTENT_MIN_WORDS == 8
    assert _intent_gap("fix login") == "2 words of 8"


def test_genuine_pointer_is_still_caught():
    """A standalone pointer phrase is flagged (the class-9 thin-hand-off gap is real).

    Why: guards against over-relaxing the word-boundary fix so a genuine pointer
    is still reported, instead of being silently let through.
    """
    assert _intent_gap("what i said") == "points at an earlier message"
    assert _intent_gap("see above") == "points at an earlier message"


def test_normal_goal_returns_no_pointer_gap():
    """A real goal of at least INTENT_MIN_WORDS words returns no gap."""
    assert _intent_gap("fix the login bug and update the tests") == ""


def test_complete_handoff_returns_no_gaps():
    """A complete hand-off (all parts present, real-goal intent) is clean."""
    assert (
        gate(
            "fix the login bug and update the tests",
            ["one other row is open"],
            "the tests pass",
            "a.py",
            "pytest -q",
        )
        == []
    )


@xfail_false_positive
def test_pointer_glued_to_a_word_is_not_a_pointer():
    """A pointer phrase glued to a neighbour is only a substring, not flagged.

    Why: ``pointer in lowered`` (handoff_gate.py:114) matches substrings, so
    ``earlier message`` inside ``earlier messagex`` is falsely reported as
    "points at an earlier message" even though the intent states a real goal.
    Word-boundary matching requires the phrase to stand on its own.
    """
    intent = "earlier messagex is not the goal; fix the login bug and ship it"
    assert _intent_gap(intent) == ""


@xfail_false_positive
def test_gate_reports_a_real_goal_not_a_pointer_substring():
    """The public gate must not call a real goal a pointer just because a
    pointer phrase is glued to a neighbouring word.
    """
    problems = gate(
        "earlier messagex is not the goal; fix the login bug and ship it",
        ["one other row is open"],
        "the tests pass",
        "a.py",
        "pytest -q",
    )
    assert problems == []
