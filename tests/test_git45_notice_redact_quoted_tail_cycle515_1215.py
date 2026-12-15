"""Quoted-secret tail audit: a labelled secret with spaces leaks its tail.

Row t_26121509114289a616 (SL-GOAL study git45, fill17 cycle515, 2026-12-15).
This branch changes ONLY this new test file; the production fix ships as the
READY-PATCH below for the lead to land, because module paths sit outside a
burst seat's FILES (git16/git23 round-1 FIX precedent, 2026-12-15). DECIDED:
no separate gates file and no studies/ md - that studies file was rejected as
out of FILES (burst_lander round 1); the gates live in DONE-10/10 and the
harness ``opencode.json`` edit stays unstaged, never committed. ``tools/`` holds
only ``study_freshness_check.py`` (no ``test_study_door.py``), so no door pass
is claimed - the STUDY note below is the house substitute.

STUDY (FIRST-GO, written before the first edit of this file):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix, or one
  study question to dated sources and a ranked recipe; 15-60 min; row note
  with evidence and a stated CHECK result. Blocked HELP rows on other seats
  are lander-side escapes: not touched.
- BEST: reuse-after-audit, gap only. ``superleader/notice_redact.py`` (read in
  full 2026-12-15) scrubs labelled secrets before a notice reaches a file
  sink; its contract is "replaces such values with ``[redacted]``"
  (notice_redact.py:1-7, read 2026-12-15). git32's cycle495 study surfaced
  this defect class (tests/test_git32_notice_redact_quoted_space_cycle495_1215.py,
  read 2026-12-15) and pinned one-token quoted values. Gap that remains open:
  a quoted value that CONTAINS whitespace is redacted only up to the first
  space - ``_LABELED_RE`` matches the value as ``[^\\s"',;]+``
  (notice_redact.py:39, read 2026-12-15), so the rest of the quoted secret is
  re-emitted verbatim by ``_replace_labeled`` (notice_redact.py:103-116,
  read 2026-12-15). Probed live 2026-12-15 (this run):
  ``redact_text('token="alpha beta gamma"')`` ->
  ``token="[redacted] beta gamma"`` - the tail `` beta gamma`` is leaked;
  ``redact_text('password="one two three"')`` ->
  ``password="[redacted] two three"``. One-word quoted values are unaffected
  (control), so the hole is fixable without touching the pinned unquoted
  behaviour.
- DATA: dated sources read 2026-12-15: ``superleader/notice_redact.py``
  (:28-41 ``_LABELED_RE``, :103-116 ``_replace_labeled``),
  tests/test_git32_notice_redact_quoted_space_cycle495_1215.py (git32's
  cycle495 pins that surfaced this class). No existing pin sends a multi-word
  quoted secret (grep 2026-12-15).
- PLAN: (1) this test file first, watch the leak pins fail under ``--runxfail``
  (red proof); (2) temp-apply the READY-PATCH below, watch this file plus the
  existing notice_redact suites pass; (3) revert ``superleader/notice_redact.py``
  so the branch stays test-only and the ``xfail(strict=True)`` marks keep the
  suite green (XPASS(strict) is the signal the patch landed); (4) checker
  sub-agent runs the row CHECK plus the full suite.
- DONE-10/10: anchors pass now; leak pins fail red now (tail leaked) and pass
  green with the patch; full suite green with its count on the RESULT line;
  committed diff is this test file only; ranked recipe with a named winner and
  exact patch; no new cap, config or dependency; stdlib only.

READY-PATCH (apply to ``superleader/notice_redact.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/notice_redact.py
    +++ b/superleader/notice_redact.py
    @@ after the _LABELED_RE definition @@
    +# A labelled value wrapped in matching quotes ends at its closing quote, so
    +# a secret with spaces is scrubbed whole instead of only its first token.
    +# Unquoted values keep the one-token rule (the following words survive,
    +# e.g. ``please`` must stay: tests/test_notice_redact.py:31).
    +_QUOTED_LABELED_RE = re.compile(
    +    r"(?P<label>\\b" + _LABEL + r")"
    +    r"(?P<sep>\\s*[\\"']?\\s*(?:=>|:=|==|[:=])\\s*)"
    +    r"(?P<quote>[\\"'])"
    +    r"(?P<value>(?:(?!(?P=quote))[^\\n])*?)"
    +    r"(?P=quote)",
    +    re.IGNORECASE,
    +)
    @@ after _replace_labeled @@
    +def _replace_quoted_labeled(match):
    +    '''Replace a full quoted value, keeping label, separator and quotes.'''
    +    return (match.group("label") + match.group("sep")
    +            + match.group("quote") + _REDACTED + match.group("quote"))
    @@ redact_text, between the URL and labelled passes @@
         text = _URL_RE.sub(_replace_url, text)
    +    text = _QUOTED_LABELED_RE.sub(_replace_quoted_labeled, text)

Ranked recipe (deciding evidence from the live probe 2026-12-15):
1. WINNER - add a quoted-labelled pass ahead of the generic labelled pass so a
   quoted value ends at its closing quote (patch above): today
   ``redact_text('token="alpha beta gamma"')`` leaks `` beta gamma``; the patched
   pass scrubs the whole quoted value to ``token="[redacted]"`` while one-word
   quoted values (already redacted whole) and unquoted values keep their
   current handling. Smallest change, matches the documented contract.
2. Apply the closing-quote rule to the unquoted branch too - REJECTED: unquoted
   values intentionally keep trailing words (``token=abc please`` must keep
   ``please``); changing that is beyond the asked fix (class 11). No test pinned.
3. Make redaction idempotent for quoted tails - already handled: the existing
   ``[redacted]`` negative lookahead (notice_redact.py:33) blocks re-matches.

RESULTS (measured 2026-12-15, this run): red with --runxfail on the
unpatched tree - the leak pins fail (tail re-emitted), the anchors pass.
Full suite (checker sub-agent re-run): PENDING.
"""

import pytest

from superleader import notice_redact


# --- anchors: pass now, must keep passing after the patch ---------------------


def test_anchor_one_word_quoted_redacted_whole():
    """Anchor: a one-word quoted secret is scrubbed whole (pinned control)."""
    assert notice_redact.redact_text("token='sentinel-1'") == "token='[redacted]'"


def test_anchor_unquoted_one_token_redacted():
    """Anchor: an unquoted one-token value is scrubbed, trailing words survive."""
    assert notice_redact.redact_text("token=abc please") == "token=[redacted] please"


def test_anchor_none_and_non_string_never_leak():
    """Anchor: None becomes empty; a non-string is coerced with str, never raising."""
    assert notice_redact.redact_text(None) == ""
    assert notice_redact.redact_text(5) == "5"


# --- defects: red now, green with the READY-PATCH -----------------------------


@pytest.mark.xfail(strict=True, reason="quoted multi-word secret leaks its tail")
def test_quoted_multi_word_secret_scrubbed_whole():
    """Defect: a quoted secret with spaces must be scrubbed whole, tail and all."""
    assert notice_redact.redact_text('token="alpha beta gamma"') == 'token="[redacted]"'


@pytest.mark.xfail(strict=True, reason="quoted multi-word secret leaks its tail")
def test_quoted_secret_tail_not_re_emitted():
    """Defect: nothing after the first quoted space may survive redaction."""
    out = notice_redact.redact_text('password="one two three"')
    assert out == 'password="[redacted]"'


if __name__ == '__main__':
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith('test_')]
    passed = 0
    for name, fn in tests:
        try:
            fn()
            print('ok', name)
            passed += 1
        except Exception as exc:
            print('FAIL', name, type(exc).__name__, exc)
    print('%d of %d passed' % (passed, len(tests)))
