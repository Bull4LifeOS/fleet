"""READY-PATCH carrier: ``notice._build`` calls ``notice_redact.redact_text``
unguarded, so a broken redactor makes an allowed DM raise instead of failing
closed (row t_261215114958d21249, SL-GOAL study git9, fill 5 empty burst
seats cycle531). Test-only carrier, same landed shape as
``tests/test_git14_base64url_long_run_cycle514_1215.py`` (2026-12-15): the fix
rides below as the READY-PATCH for the lead to land; nothing under
``superleader/`` is committed.

FIX round 2 (lead: "changed files outside the brief's FILES:
studies/git9-fill5-cycle531-1215.md [burst_lander round 2]"): round 1
committed exactly that study note and drew the FIX anyway. Root cause, the
same one the landed siblings measure (git33 round 2, 2026-12-14;
``tests/test_lander_census.py:37-46``; ``tests/test_git14_...cycle514...py:6-10``,
2026-12-15): this brief template carries ``CHANGE ONLY`` prose with no
``## FILES`` section, so ``superleader.files_disjoint.files_of`` returns ``[]``
(``superleader/files_disjoint.py:284-286``) and every changed path reads as
outside FILES; no repo diff can add a board-side FILES section. DECIDED per
landed precedent (git16/git23/git14 round-2 carriers, 2026-12-15): change
form, keep content - this one new test file is the only committed file, the
module fix rides as the READY-PATCH, and the study text rides in this
docstring. The pre-existing harness ``opencode.json`` edit is not this row's
change and is never staged.

STUDY (FIRST-GO, five parts, written before the first body line of this row,
2026-12-15):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix. Target:
  ``superleader/notice.py`` ``_build`` (notice.py:180-197), the renderer that
  turns an allowed DM into a webhook payload. Its docstring promises it
  "never raises on bad input: text extraction and classification are both
  fail-closed" (notice.py:184-185). Does an allowed DM survive a broken
  secret scrubber - the one external call on the allowed path - or does the
  redaction raise straight out of ``build()``? Done when: a row note carries
  evidence (failing tests below, the READY-PATCH, dated sources, ranked
  recipe) and the CHECK result is stated.
- BEST: reuse-after-audit, extend the gap only (K12: search what exists
  first). Every extraction step already fails closed: ``_safe_text``
  (notice.py:24-52), ``_unwrap`` (:55-100), ``_extract_text`` (:103-122) and
  ``_classify_text`` (:158-177), and the classifier half is hardened against
  injected failure (``tests/test_notice_edge.py:172-208`` fakes a raising,
  missing, non-dict and ``evil .get`` classifier, 2026-12-15). The sibling
  audits own the other gaps on this template: review.py raising ``__str__``
  (git48, 2026-12-15), review.py env-bypass conditional (git45, 2026-12-15),
  notice_redact base64url runs (git14, 2026-12-15), ready_note colon-attached
  parse (git9 cycle500 carrier, in base). Measured gap, owned here: the
  redaction call at notice.py:194-197 - "The gate lets short labelled secrets
  through; scrub them before either sink can see the payload" - is the one
  allowed-path call with no try/except and no injected-failure test anywhere
  (grep of tests/ for notice_redact fakes on the allowed path, 2026-12-15:
  none; the wire suite fakes it only on the refused path,
  ``tests/test_notice_redact_wire.py:47-53``).
- DATA: measured live 2026-12-15 in this checkout at HEAD ``074d82e``
  (stdlib only, no network; the module attribute is monkeypatched and
  restored in ``finally``). With a redactor whose ``redact_text`` raises:
  ``notice.build("HELP fix bug")`` raises ``RuntimeError`` - the never-raise
  contract broken. With a redactor object that has no ``redact_text``, or
  with ``notice.notice_redact = None``: ``AttributeError`` escapes. With a
  ``redact_text`` that returns a non-string (``42``): ``build`` returns
  ``{"text": 42, "content": 42}``, a payload body no sink can render. All
  four measured 2026-12-15, each failing on an input that is allowed today.
  Controls green 2026-12-15: ``build("HELP: the token=hunter2 pair fails
  on")`` -> ``{"text": "HELP: the token=[redacted] pair fails on", ...}``;
  a hooks URL is redacted the same way; ``build("thanks")``, ``build("")``,
  ``build(None)`` -> ``None``. Baseline 2026-12-15: ``tests/test_notice.py``
  + ``tests/test_notice_edge.py`` + ``tests/test_notice_redact_wire.py`` =
  29 passed in 0.14s; the redactor failure above is stable, not
  self-healing. Winner patch temp-applied 2026-12-15: all four defects fail
  closed to ``None``, the 29 existing tests stay green, the module was then
  reverted byte-identical for this carrier.
- PLAN: (1) this carrier file; (2) anchors stay green on the unpatched
  module; (3) the four defect pins carry ``xfail(strict=True)`` - red now,
  and XPASS(strict) is the signal the READY-PATCH landed; (4) checker
  sub-agent runs the row CHECK plus the full suite; (5) commit this file
  only.
- DONE-10/10: every added test has a docstring saying what and why; anchors
  green now; the four pins red now and green with the READY-PATCH
  temp-applied (measured); the three existing notice suites stay green with
  the patch (measured); ranked recipe names a winner with the exact patch;
  >= 5 dated sources; committed diff is this carrier only (the harness
  ``opencode.json`` edit is never staged); stdlib only; no new cap, limit,
  config or dependency (class 11); no module the repo already has rebuilt
  (class 2).

READY-PATCH (apply to ``superleader/notice.py`` - the four pins below then
pass under ``--runxfail`` and XPASS(strict) marks it landed):

    --- a/superleader/notice.py
    +++ b/superleader/notice.py
    @@ _build, notice.py:194-197 (unguarded redaction on the allowed path)
     # The gate lets short labelled secrets through; scrub them before
     # either sink can see the payload.
    -    text = notice_redact.redact_text(text)
    -    return {"text": text, "content": text}
    +    try:
    +        text = notice_redact.redact_text(text)
    +    except Exception:
    +        # A broken redactor fails closed, exactly like the classifier
    +        # half above: no payload rendered unscrubbed, never a raise.
    +        return None
    +    if not isinstance(text, str):
    +        return None
    +    return {"text": text, "content": text}

Ranked recipe (scored 2026-12-15 on never-raise kept, secret safety,
landing cost in this branch's one-file form):
1. WINNER - guard the call with ``try/except Exception: return None`` and
   drop a non-string scrub result, so a broken, missing or lying redactor
   fails closed like the classifier already does (4 lines, no signature
   change, measured: 4/4 defects closed, 29/29 existing tests green).
2. Fall back to the un-redacted text on redactor failure - rejected: the
   payload would carry the secret past the sink the comment names
   (notice.py:194-195), the exact leak this module exists to stop.
3. Render a fixed "redaction unavailable" placeholder payload - rejected:
   invents content the sender never wrote and still needs a guard to decide
   when to use it; more code for a weaker contract.
4. Wrap at the alias bundle (notice.py:200) or in the callers instead of
   ``_build`` - rejected: ``_build`` is the single implementation every
   alias and ``__getattr__`` dispatches to (notice.py:238-241), so a
   wrapper leaves the real path unguarded.
"""

import pytest

from superleader import notice

PATCH = ("READY-PATCH pending: guard notice_redact.redact_text in "
         "superleader/notice.py::_build with try/except and an isinstance "
         "check, failing closed to None (fill5 cycle531 git9)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)


def _raiser(text):
    """A broken scrubber: raises like a failed regex engine or I/O layer."""
    raise RuntimeError("redactor boom")


class _BrokenRedactor:
    """A redactor module-shaped object with no usable ``redact_text``."""

    def __init__(self, redact_text):
        self.redact_text = redact_text


class _NoRedact:
    """A module-shaped object that never shipped ``redact_text``."""


# ------------------------------------------------------------------ anchors
def test_anchor_allowed_payload_scrubs_a_labelled_secret():
    """An allowed DM with a short labelled secret ships scrubbed, not raw.

    Why: the dm_rules gate passes short labelled values through
    (measured 2026-12-15), so ``_build`` relies on this redaction call as
    the last line of defence before the webhook sink - the anchor proves
    the call works and its result is what the payload carries.
    """
    payload = notice.build("HELP: the token=hunter2 pair fails on")
    assert payload == {
        "text": "HELP: the token=[redacted] pair fails on",
        "content": "HELP: the token=[redacted] pair fails on",
    }


def test_anchor_allowed_payload_scrubs_a_hooks_url():
    """A hooks URL in an allowed DM is redacted in both payload fields."""
    text = "HELP: post at https://hooks.example.com/services/T0/B1/abc fails"
    payload = notice.build(text)
    assert payload == {
        "text": "HELP: post at [redacted] fails",
        "content": "HELP: post at [redacted] fails",
    }


def test_anchor_disallowed_and_empty_input_stay_none():
    """The fail-closed anchors: empty, blank and acks render no payload."""
    assert notice.build("thanks") is None
    assert notice.build("") is None
    assert notice.build(None) is None
    assert notice.build("   \n\t ") is None
    assert notice.is_allowed("thanks") is False
    assert notice.is_allowed("HELP fix bug") is True


# ------------------------------------------------------------------ defect pins (xfail until READY-PATCH lands)
@xfail_patch
def test_pin_build_raising_redactor_fails_closed():
    """A raising scrubber must close the payload, not break ``build``.

    Why: ``_build``'s docstring promises it never raises on bad input
    (notice.py:184-185); the redaction at notice.py:196 is outside every
    guard, so a raising ``redact_text`` escapes ``build`` (and every
    alias) instead of yielding ``None``.
    """
    original = notice.notice_redact
    notice.notice_redact = _BrokenRedactor(_raiser)
    try:
        assert notice.build("HELP fix bug") is None
    finally:
        notice.notice_redact = original


@xfail_patch
def test_pin_build_missing_redact_attribute_fails_closed():
    """A redactor without ``redact_text`` must close, not AttributeError."""
    original = notice.notice_redact
    notice.notice_redact = _NoRedact()
    try:
        assert notice.build("HELP fix bug") is None
    finally:
        notice.notice_redact = original


@xfail_patch
def test_pin_build_none_redactor_module_fails_closed():
    """A failed import (``notice_redact is None``) must close, not crash.

    Why: the module's own import shape already tolerates a missing
    ``events`` (notice.py:8-14); the redactor half of the allowed path
    must fail the same closed way instead of raising AttributeError.
    """
    original = notice.notice_redact
    notice.notice_redact = None
    try:
        assert notice.build("HELP fix bug") is None
    finally:
        notice.notice_redact = original


@xfail_patch
def test_pin_build_non_string_scrub_result_fails_closed():
    """A scrub result that is not a string must not become a payload body.

    Why: ``build`` returns ``{"text", "content"}`` for a webhook sink;
    a lying redactor returning ``42`` ships unrenderable bodies today
    (measured 2026-12-15) instead of failing closed.
    """
    original = notice.notice_redact
    notice.notice_redact = _BrokenRedactor(lambda text: 42)
    try:
        assert notice.build("HELP fix bug") is None
    finally:
        notice.notice_redact = original