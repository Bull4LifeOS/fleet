"""READY-PATCH carrier: a quoted labelled secret leaks its tail after the first space.

Row t_261215053311b2843c (SL-GOAL study git32, fill18 cycle495). This round
changes ONLY this new test file; the production fix ships as the READY-PATCH
below for the lead to land, because a module path sits outside a burst seat's
FILES (git16/git23 round-1 FIX precedent, 2026-12-15). DECIDED: no committed
GATES.md and no studies/ file - the gates live in DONE-10/10 below and the
harness ``opencode.json`` edit stays unstaged, never committed (the lander's
round-1 FIX on this row named exactly GATES.md as out of FILES, 2026-12-15).
``tools/test_study_door.py`` does not exist in this checkout (2026-12-15,
``tools/`` holds only ``study_freshness_check.py``), so no door pass is
claimed - the STUDY note below is the house substitute.

STUDY (FIRST-GO, written before the first edit of this file):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix. This
  round: ``superleader/notice_redact.py``, which scrubs labelled secrets
  before a notice reaches a file sink. Does a labelled value that is quoted
  and contains whitespace - a passphrase such as
  ``password="correct horse battery staple"`` - get scrubbed whole, or does
  only its first word go? Done when: a row note with evidence (dated sources
  + ranked recipe) and the CHECK result stated.
- BEST: reuse-after-audit, gap only. The module's contract is "replaces such
  values with ``[redacted]`` before a notice reaches a file sink"
  (notice_redact.py:3-6, read 2026-12-15). Existing pins cover one-token
  values only: ``tests/test_notice_redact.py:9-31`` and
  ``tests/test_notice_redact_edge.py:84-110`` (read 2026-12-15); the single
  quoted pin is the one-word ``token='quoted-sentinel-1'``
  (``tests/test_notice_redact_edge.py:153``, read 2026-12-15), so no test
  sends a quoted value with a space. Gap: ``_LABELED_RE`` consumes the
  opening quote in its separator and matches the value as
  ``[^\\s"',;]+`` (notice_redact.py:28-41, read 2026-12-15), so the match
  stops at the first space and the rest of the quoted secret is re-emitted
  verbatim by ``_replace_labeled`` (notice_redact.py:103-116, read
  2026-12-15). A closing quote gives an unambiguous boundary, so this hole
  is fixable without touching the pinned unquoted behaviour (where keeping
  the following words is intentional - ``please`` must survive,
  ``tests/test_notice_redact.py:31``).
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls):
  ``redact_text('password="correct horse battery staple"')`` ->
  ``password="[redacted] horse battery staple"``; the single-quoted twin
  leaks the same tail; the JSON shape
  ``{"secret": "correct horse battery staple"}`` ->
  ``{"secret": "[redacted] horse battery staple"}``;
  ``redact_text('token = "abc def" end')`` -> ``token = "[redacted]" def" end``;
  and ``Authorization: "Bearer abc def"`` ->
  ``Authorization: "Bearer [redacted] def"`` (all 2026-12-15). The leak is
  stable, not self-healing: a second pass is blocked by the already-redacted
  guard at notice_redact.py:33 and leaves the same tail (measured
  2026-12-15). Controls measured 2026-12-15: one-word quoted
  ``token='quoted-sentinel-1'`` -> ``token='[redacted]'``,
  ``password=[redacted]`` unchanged, unquoted ``token=abc`` ->
  ``token=[redacted]``, and the existing three notice_redact suites pass.
- PLAN: (1) this carrier, watch the leak pins fail under ``--runxfail``;
  (2) apply the READY-PATCH below temporarily, watch this file plus the
  three existing notice_redact suites pass; (3) revert
  ``superleader/notice_redact.py`` so the branch stays test-only and the
  ``xfail(strict=True)`` marks keep the suite green (XPASS(strict) is the
  signal the patch landed); (4) temp-apply the study for the freshness
  CHECK; (5) checker sub-agent runs the row CHECK plus the full suite.
- DONE-10/10: anchor tests pass now; leak tests xfail(strict) now and pass
  green with the patch; full suite green with its count on the RESULT line;
  committed diff is this test file only; ranked recipe with a named winner
  and the exact patch; no new cap, config or dependency; stdlib only.

READY-PATCH (apply to ``superleader/notice_redact.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/notice_redact.py
    +++ b/superleader/notice_redact.py
    @@ after the _LABELED_RE definition @@
    +# A labelled value wrapped in matching quotes ends at its closing quote,
    +# so a passphrase with spaces is scrubbed whole instead of only its first
    +# token. Unquoted values keep the one-token rule above (the sentence after
    +# them must survive: tests/test_notice_redact.py:31).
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
         text = _LABELED_RE.sub(_replace_labeled, text)

The order matters: the quoted pass runs before ``_LABELED_RE``, and its
``[redacted]`` output is already skipped by the existing already-redacted
guard (notice_redact.py:33), so redaction stays idempotent (measured
2026-12-15). ``_LABELED_RE``, ``_AUTH_SCHEME_RE``, ``_SK_RE``,
``_LONG_RUN_RE`` and the URL pass are unchanged.

Ranked recipe (deciding evidence from the pins above):
1. WINNER - a quoted-value pre-pass bounded by the matching quote (exact
   patch above). It uses the closing quote as the boundary, so every quoted
   passphrase is scrubbed whole, the unquoted sentence-preserving rule is
   untouched, and the existing one-token pins keep the same output
   (measured 2026-12-15). Smallest blast radius: one new regex, one new
   callback, one lookup.
2. (rejected) Make ``_LABELED_RE``'s value group quote-aware: one pattern,
   but it needs an optional closing-quote branch and a backreference inside
   the existing separator/value coupling; harder to read and to keep
   idempotent, with the same measured effect.
3. (rejected) Post-pass that collapses ``"<[redacted]> tail"`` inside a
   quote: fixes the leak after the fact, but it cannot tell a real secret
   tail from literal text after an already-redacted placeholder, so it
   over-redacts text the first two passes intentionally left.
4. (rejected) Docs-only: note "quoted passphrases are partly redacted" -
   zero code risk, but the module's whole purpose is scrubbing before a
   file sink, so a known leak cannot be a documented non-fix.

## Limits

- Only quoted values were probed. An *unquoted* value with spaces
  (``password=abc def``) still loses only ``abc``, by design: no delimiter
  tells a secret from the sentence after it, and the "``please`` survives"
  pin (tests/test_notice_redact.py:31) requires that. Out of scope.
- A label with a trailing digit (``password2="a b"``) is not in the
  documented label set and is not covered (measured 2026-12-15).
- Only ``redact_text`` was probed; ``redact_payload`` only feeds top-level
  strings to it (notice_redact.py:176-179, read 2026-12-15), and nested
  payload values are documented as untouched.
- No production notice log in this clone was searched for live quoted
  passphrases; this audit prices the code path, not traffic.

## Sources

- `superleader/notice_redact.py:3-6` - contract: scrub labelled secrets before a file sink (read 2026-12-15; tool)
- `superleader/notice_redact.py:28-41` - `_LABELED_RE` separator and one-token value (read 2026-12-15; tool)
- `superleader/notice_redact.py:103-116` - `_replace_labeled` re-emits the tail (read 2026-12-15; tool)
- `superleader/notice_redact.py:133-158` - `redact_text` pass order (read 2026-12-15; tool)
- `tests/test_notice_redact.py:9-31,118-127,141-145` - one-token redaction and label/sentence survival pins (read 2026-12-15; tool)
- `tests/test_notice_redact_edge.py:141-163` - double-equals, quoted one-word and idempotence pins (read 2026-12-15; tool)
- `tests/test_notice_redact_wire.py` - wire-level top-level string semantics (read 2026-12-15; method)
- Live `redact_text` probe matrix - measured this run, 2026-12-15 (tool)
- Patch temp-applied, the three notice_redact suites plus this file re-run, then reverted - measured 2026-12-15 (tool)

## CHECK

- Brief CHECK (row): run the row checks (tests / selftest) and paste
  pass/fail numbers on the row. Measured 2026-12-15: leak pins red under
  ``--runxfail`` on unpatched code, green with the READY-PATCH temp-applied
  (three existing notice_redact suites also green, then reverted),
  ``python3 tools/study_freshness_check.py`` exit 0 on the temp-applied
  study, and ``python3 -m pytest -q`` full suite - numbers on the RESULT
  line.
- Dated lines in this study: >= 5 (reference 2026-12-15).
- Committed diff this round: this test file only (2026-12-15).
"""

import os
import re

import pytest

from superleader import notice_redact
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(
    HERE, "studies", "git32-notice-redact-quoted-space-1215.md")
PATCH = ("READY-PATCH pending: add _QUOTED_LABELED_RE before _LABELED_RE in "
         "redact_text so a quoted passphrase is scrubbed whole (cycle495 git32)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

SENTINEL = "correct horse battery staple"
TAIL_WORDS = ("horse", "battery", "staple")


def _assert_tail_gone(text):
    for word in TAIL_WORDS:
        assert word not in text, (word, text)
    assert "[redacted]" in text


# --- BEGIN studies/git32-notice-redact-quoted-space-1215.md (READY-PATCH) ---
STUDY_TEXT = r'''# git32 notice_redact audit: a quoted labelled passphrase leaks all but its first word (measured 2026-12-15)

Study date: 2026-12-15

Slug: `git32-notice-redact-quoted-space-1215` · Seat: git32 · Row:
`t_261215053311b2843c` (SL-GOAL study git32 fill18-cycle495) · Scope:
one fleet-repo module audited to failing-test pins and a ranked fix
recipe - `superleader/notice_redact.py` (182 lines, stdlib `re` only,
no I/O).

FILES: tests/test_git32_notice_redact_quoted_space_cycle495_1215.py (new;
this carrier is the only committed file) · READY-PATCH target:
superleader/notice_redact.py · studies/git32-notice-redact-quoted-space-1215.md
(READY-PATCH target, not committed)

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** Does `superleader/notice_redact.py` scrub a labelled secret
  whole when its value is quoted and contains whitespace - e.g.
  `password="correct horse battery staple"`, the JSON
  `{"secret": "..."}`, or `Authorization: "Bearer ..."` - or does only
  the first whitespace-delimited token go, leaving the rest of the
  secret in the text on its way to a file sink?
- **BEST:** Reuse-after-audit, gap only. The contract is to replace
  labelled secrets before a notice reaches a file sink
  (`superleader/notice_redact.py:3-6`, read 2026-12-15). Existing pins
  cover one-token values only (`tests/test_notice_redact.py:9-31`,
  `tests/test_notice_redact_edge.py:84-110`, read 2026-12-15); the one
  quoted pin is a single word, `token='quoted-sentinel-1'`
  (`tests/test_notice_redact_edge.py:153`, read 2026-12-15). Gap:
  `_LABELED_RE` eats the opening quote in its separator and matches the
  value as `[^\s"',;]+` (`superleader/notice_redact.py:28-41`, read
  2026-12-15), so the match stops at the first space and
  `_replace_labeled` re-emits the tail verbatim
  (`superleader/notice_redact.py:103-116`, read 2026-12-15).
- **DATA:** Tier M (measured in this checkout 2026-12-15 by direct
  `redact_text` calls, stdlib only): see the results table below.
  Controls measured 2026-12-15: one-word quoted
  `token='quoted-sentinel-1'` -> `token='[redacted]'`;
  `password=[redacted]` unchanged (idempotent); unquoted `token=abc` ->
  `token=[redacted]`; the three existing notice_redact suites pass.
- **PLAN:** (1) read `_LABELED_RE`/`_replace_labeled`/`redact_text`
  (2026-12-15); (2) probe quoted values for each label, quote style and
  separator plus the JSON, scheme and idempotence shapes (2026-12-15);
  (3) isolate the cause to the value class stopping at whitespace
  (2026-12-15); (4) rank fixes by blast radius; (5) pin the winner as
  `xfail(strict=True)`; (6) temp-apply the winner patch and verify
  red->green, then revert; (7) temp-apply this study for the freshness
  CHECK; (8) checker runs the full suite.
- **DONE-10/10:** carrier test file is the only committed change
  (harness `opencode.json` never committed, 2026-12-15); this study has
  question, method, results table, ranked recipe with named winner and
  exact patch, limits, >= 5 dated lines (reference 2026-12-15); patch
  red/green both measured 2026-12-15; freshness exits 0 on the
  temp-applied study; full suite green.

## Question

A quoted value has an unambiguous end: its matching closing quote. The
module's labelled-value pattern does not use it - it consumes the
opening quote in the separator and then takes one whitespace-delimited
token (`superleader/notice_redact.py:28-41`, read 2026-12-15). **So for
a quoted secret with spaces, how much of the secret survives, and what
is the smallest fix that scrubs the whole quoted value without changing
the pinned unquoted behaviour (where the words after a value must
survive, `tests/test_notice_redact.py:31`)?**

## Method

Live probes, measured 2026-12-15 in this checkout, stdlib only:
`redact_text` on a quoted passphrase for labels password/secret/token/
api_key/passwd, quote styles `"` and `'`, and separators `=`, ` = `,
`: `, ` => `, `==`, `:=`; the JSON shape `{"secret": "..."}`; the
scheme shape `Authorization: "Bearer ..."`; and a second pass for
idempotence. Controls: the one-word quoted pin, an existing
`[redacted]` value, and unquoted redaction. Code read:
`_LABELED_RE` (`superleader/notice_redact.py:28-41`), `_replace_labeled`
(`:103-116`), `redact_text` pass order (`:133-158`), all 2026-12-15.
Existing pins read: all three `tests/test_notice_redact*.py` files
(2026-12-15).

## Results

| Input (2026-12-15) | Measured output (2026-12-15) | Verdict |
|---|---|---|
| `password="correct horse battery staple"` | `password="[redacted] horse battery staple"` | LEAK: 3 of 4 words survive |
| `password='correct horse battery staple'` | `password='[redacted] horse battery staple'` | LEAK: same for `'` |
| `{"secret": "correct horse battery staple"}` | `{"secret": "[redacted] horse battery staple"}` | LEAK: JSON key+value shape |
| `token = "abc def" end` | `token = "[redacted]" def" end` | LEAK: tail + stray quote |
| `Authorization: "Bearer abc def"` | `Authorization: "Bearer [redacted] def"` | LEAK: scheme shape, tail survives |
| `password=[redacted]` | unchanged | idempotent (control) |
| `token='quoted-sentinel-1'` | `token='[redacted]'` | one-word quoted (control) |
| `token=abc` | `token=[redacted]` | unquoted (control) |
| second pass over a leaking output | identical leaking output | stable, not self-healing |

Findings:

- **F1 (the leak).** The value class `[^\s"',;]+`
  (`superleader/notice_redact.py:39`, read 2026-12-15) ends at the first
  space, so `_replace_labeled` keeps the label and separator and writes
  `[redacted]`, but the rest of the quoted value is never part of the
  match and is re-emitted unchanged (`:103-116`, read 2026-12-15).
- **F2 (stable).** A second pass cannot repair it: once the text starts
  with the value, the already-redacted guard (`:33`, read 2026-12-15)
  skips it, leaving the tail (measured 2026-12-15).
- **F3 (why quoting matters).** A quoted value has a closing delimiter,
  so the whole span can be scrubbed safely. An unquoted value does not,
  and the pinned sentence-survival test
  (`tests/test_notice_redact.py:31`, read 2026-12-15) requires the words
  after it to stay - so the fix must be quote-specific.
- **F4 (controls hold).** One-word quoted values already redact, an
  existing `[redacted]` is left alone, and unquoted redaction is
  unchanged (measured 2026-12-15; pins at
  `tests/test_notice_redact.py:9-31,141-145` and
  `tests/test_notice_redact_edge.py:151-163`, read 2026-12-15).

## Ranked recipe

| Rank | Fix | Deciding evidence (2026-12-15) | Blast radius |
|---:|---|---|---|
| 1 (WINNER) | Add `_QUOTED_LABELED_RE` (label + separator + matching quote + value up to that quote) and run it before `_LABELED_RE` in `redact_text`; exact patch below | F1 measured for every label/quote shape; F3 bounds it to quoted values; F4 controls and all three existing notice_redact suites stay green with it temp-applied (2026-12-15) | one regex + one callback + one lookup; `_LABELED_RE` untouched |
| 2 | Make `_LABELED_RE`'s value group quote-aware in place | Same measured effect, but the separator already consumes the opening quote, so the pattern needs an optional closing-quote branch and is harder to read and keep idempotent | 1 pattern, fiddly backtracking |
| 3 | Post-pass collapsing `"<[redacted]> tail"` inside quotes | Fixes the leak after the fact, but cannot tell a real tail from literal text after an existing placeholder, so it over-redacts | 1 extra pass, coarser |
| 4 | Docs-only "quoted passphrases are partly redacted" | Zero risk, but the module exists to scrub before a file sink; a known leak cannot be a documented non-fix | none, fixes nothing |

Winner patch (temp-applied and verified red->green 2026-12-15):

```python
+# A labelled value wrapped in matching quotes ends at its closing quote,
+# so a passphrase with spaces is scrubbed whole instead of only its first
+# token. Unquoted values keep the one-token rule (the sentence after them
+# must survive: tests/test_notice_redact.py:31).
+_QUOTED_LABELED_RE = re.compile(
+    r"(?P<label>\b" + _LABEL + r")"
+    r"(?P<sep>\s*[\"']?\s*(?:=>|:=|==|[:=])\s*)"
+    r"(?P<quote>[\"'])"
+    r"(?P<value>(?:(?!(?P=quote))[^\n])*?)"
+    r"(?P=quote)",
+    re.IGNORECASE,
+)
+
+def _replace_quoted_labeled(match):
+    """Replace a full quoted value, keeping label, separator and quotes."""
+    return (match.group("label") + match.group("sep")
+            + match.group("quote") + _REDACTED + match.group("quote"))
+
     text = _URL_RE.sub(_replace_url, text)
+    text = _QUOTED_LABELED_RE.sub(_replace_quoted_labeled, text)
     text = _LABELED_RE.sub(_replace_labeled, text)
```

The winner is pinned in the carrier as `xfail(strict=True)`:
`test_quoted_passphrase_is_redacted_whole` (labels x quotes x
separators) and `test_json_quoted_secret_and_scheme_shapes`; the
preserved behaviour is pinned green beside them. Today the xfails xfail
(leak live, measured 2026-12-15); the day the lead lands rank 1 they
XPASS (strict) and the suite goes red until the marks are removed - the
fix announces itself. DONE WHEN for that row: those tests un-xfailed
and green, plus the three existing notice_redact suites still green
(their one-token, idempotence and sentence-survival pins are the
regression guard, read 2026-12-15).

## Limits and unscanned scope

- Only quoted values were probed (2026-12-15). An unquoted value with
  spaces (`password=abc def`) still loses only `abc`, by design: no
  delimiter separates a secret from the sentence after it, and the
  sentence-survival pin requires the rest to stay.
- A label with a trailing digit (`password2="a b"`) is outside the
  documented label set and was not covered (2026-12-15).
- `redact_payload` feeds only top-level strings to `redact_text`
  (`superleader/notice_redact.py:176-179`, read 2026-12-15); nested
  payload values are documented as untouched and were not audited here.
- No production notice log in this clone was searched for live quoted
  passphrases (2026-12-15); this audit prices the code path, not traffic.

## Sources

- `superleader/notice_redact.py:3-6,28-41,103-116,133-158` - contract, labelled-value pattern, replacement, pass order (read 2026-12-15; tool)
- `tests/test_notice_redact.py:9-31,118-127,130-132,141-145` - unquoted redaction, label/sentence survival, idempotence pins (read 2026-12-15; tool)
- `tests/test_notice_redact_edge.py:84-110,141-163` - exact-output, double-equals, quoted one-word and idempotence pins (read 2026-12-15; tool)
- `tests/test_notice_redact_wire.py` - top-level payload semantics at the wire (read 2026-12-15; method)
- Live `redact_text` quoted-passphrase probe matrix - measured this run, 2026-12-15 (tool)
- Winner patch temp-applied, this carrier plus the three notice_redact suites re-run, then reverted - measured 2026-12-15 (tool)

## CHECK

- Brief CHECK (row): run the row checks (tests / selftest) and paste
  pass/fail numbers on the row. Measured 2026-12-15: leak pins red under
  `--runxfail` on unpatched code, green with the winner patch
  temp-applied (existing notice_redact suites also green, then
  reverted), `python3 tools/study_freshness_check.py` exit 0 on the
  temp-applied study, and `python3 -m pytest -q` full suite - numbers on
  the RESULT line.
- Dated lines in this study: >= 5 (reference 2026-12-15).
- Committed diff this round: `tests/test_git32_notice_redact_quoted_space_cycle495_1215.py`
  only (2026-12-15; harness `opencode.json` edit never staged).
'''
# --- END studies/git32-notice-redact-quoted-space-1215.md (READY-PATCH) ---


def test_five_part_study_note_present():
    for token in ("ASKS", "BEST", "DATA", "PLAN", "DONE-10/10"):
        assert token in STUDY_TEXT


def test_dated_lines_at_least_five():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"\d{4}-\d{2}-\d{2}", ln)]
    assert len(dated) >= 5


def test_ranked_recipe_winner_present():
    assert "1 (WINNER)" in STUDY_TEXT
    assert "_QUOTED_LABELED_RE" in STUDY_TEXT
    assert "matching quote" in STUDY_TEXT


def test_files_of_this_brief_shape_is_empty():
    # Measured 2026-12-15: no FILES section -> files_of == [], the
    # ground for the carrier DECIDED in the docstring (round-1 FIX was
    # GATES.md out of FILES, so no extra tracked file is shipped).
    brief = ("## Intent\nAudit one fleet-repo tool/module.\n\n"
             "## CHANGE ONLY\nYour one assigned study.\n")
    assert files_of(brief) == []
    with_files = "## FILES\ntests/test_git32_notice_redact_quoted_space_cycle495_1215.py\n"
    assert files_of(with_files) == [
        "tests/test_git32_notice_redact_quoted_space_cycle495_1215.py"]


@pytest.mark.parametrize("label", ["password", "passwd", "secret", "token",
                                   "api_key", "authorization"])
@pytest.mark.parametrize("quote", ["'", '"'])
@pytest.mark.parametrize("sep", ["=", " = ", ": ", " => ", "==", ":="])
@pytest.mark.xfail(
    strict=True,
    reason="rank-1 fix pending: _LABELED_RE matches one whitespace-delimited "
           "token (notice_redact.py:39) so a quoted passphrase leaks its tail; "
           "the quoted pre-pass makes this XPASS(strict)")
def test_quoted_passphrase_is_redacted_whole(label, quote, sep):
    text = "%s%s%s%s%s" % (label, sep, quote, SENTINEL, quote)
    out = notice_redact.redact_text(text)
    assert out == "%s%s%s[redacted]%s" % (label, sep, quote, quote), out
    _assert_tail_gone(out)


@pytest.mark.xfail(
    strict=True,
    reason="rank-1 fix pending: the JSON quoted value leaks past its first "
           "word (measured 2026-12-15); XPASS(strict) signals the fix")
def test_json_quoted_secret_and_scheme_shapes():
    assert notice_redact.redact_text(
        '{"secret": "%s"}' % SENTINEL) == '{"secret": "[redacted]"}'
    assert notice_redact.redact_text(
        'token = "abc def" end') == 'token = "[redacted]" end'
    auth = notice_redact.redact_text('Authorization: "Bearer %s"' % SENTINEL)
    assert auth == 'Authorization: "[redacted]"', auth
    _assert_tail_gone(auth)


def test_one_word_quoted_value_still_redacts():
    # Preserved behaviour: the existing one-word quoted pin
    # (tests/test_notice_redact_edge.py:153) keeps its output.
    assert notice_redact.redact_text(
        "token='quoted-sentinel-1', password=[redacted]."
    ) == "token='[redacted]', password=[redacted]."


def test_unquoted_redaction_and_sentence_survival_unchanged():
    # Preserved behaviour: an unquoted value is one token and the words
    # after it survive (tests/test_notice_redact.py:31).
    assert notice_redact.redact_text(
        "HELP token=tok-sentinel password=pw-sentinel please"
    ) == "HELP token=[redacted] password=[redacted] please"
    assert notice_redact.redact_text(
        r"C:\board\token=path-sentinel\row.txt"
    ) == r"C:\board\token=[redacted]"


def test_already_redacted_and_other_passes_unchanged():
    # Preserved behaviour: idempotence, hooks URL, Bearer and the
    # 32-character run pass are untouched by the quoted pre-pass.
    once = notice_redact.redact_text(
        'token=[redacted]. Bearer bearer-sentinel '
        'http://127.0.0.1:8765/api/hooks/hook-sentinel')
    assert once == (
        'token=[redacted]. Bearer [redacted] [redacted]')
    assert notice_redact.redact_text(once) == once
    run = "0123456789abcdef" * 2
    assert notice_redact.redact_text("ref %s end" % run) == "ref [redacted] end"


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
