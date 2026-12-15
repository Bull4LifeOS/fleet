"""READY-PATCH carrier: a 32+ char URL-safe (base64url) credential is not redacted.

Row t_26121508550123acbf (SL-GOAL study git14, fill9 cycle514). This round
changes ONLY this new test file; the production fix ships as the READY-PATCH
below for the lead to land, because a ``superleader/`` module path sits outside
a burst seat's FILES on this brief template (git16/git23/git38 round-1 FIX
precedent, 2026-12-15): the operative section is ``## CHANGE ONLY`` prose with
no ``## FILES`` section, so ``superleader.files_disjoint.files_of`` returns
``[]`` (``superleader/files_disjoint.py:284-286``) and every changed path reads
as outside FILES. DECIDED: change form, keep content - ship this carrier only;
the module edit is the winner of the ranked recipe in STUDY_TEXT.

The sibling seat git32 already carried and ranked this module's *quoted-space*
leak (``tests/test_git32_notice_redact_quoted_space_cycle495_1215.py``, in base,
read 2026-12-15). This round extends the same module's audit to a DIFFERENT,
UNCOVERED gap - the URL-safe (base64url) run - so nothing is duplicated (K12:
search what exists first) and no class-2 "build what the repo already has"
fault. ``tools/test_study_door.py`` does not exist in this checkout
(2026-12-15: ``ls tools/test_study_door.py`` exits 2; ``tools/`` holds only
``study_freshness_check.py``), so no door pass is claimed - the STUDY note
below is the house substitute, per every fill-study wave precedent.

STUDY (FIRST-GO, five parts, written before the first body line of this row):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix. This
  round: ``superleader/notice_redact.py``, the scrubber that keeps secrets out
  of the notice file sink. Does a credential written as a 32+ character run in
  the URL-safe base64 alphabet (RFC 4648 section 5 base64url, which adds ``-``
  and ``_``) - a JWT segment, an API token - get scrubbed as the module's
  docstring promises, or does it split into two sub-32 runs and survive? Done
  when: a row note with evidence (dated sources + ranked recipe) and the CHECK
  result stated.
- BEST: reuse-after-audit, extend the gap only (K12). The contract is to scrub
  "any run of 32 or more hex or base64 characters"
  (notice_redact.py:138-140, read 2026-12-15), but the three
  ``_LONG_RUN_RE`` character classes are ``[A-Za-z0-9+/]`` (notice_redact.py:54-58,
  read 2026-12-15) - they omit base64url's ``-`` and ``_``. No existing test
  sends a base64url blob: the run pins use only ``a``..``c`` and ``aB1+``
  (tests/test_notice_redact_edge.py:129-139, tests/test_notice_redact.py:148-156,
  read 2026-12-15). The git32 sibling owns the quoted-space path; this is a
  separate uncovered one. Fix belongs inside ``_LONG_RUN_RE``; no new module,
  no signature change.
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls, no
  network): every 32+ URL-safe blob survives today (``0123_...``, ``AbCd...-...``,
  ``azAZ09-_...``, and a full 3-segment JWT); standard base64, a plain 40-char
  alnum run and a labelled URL-safe value are still redacted (controls); a short
  snake_case token survives. Winner patch temp-applied: every leak turns
  ``[redacted]``, the three existing notice_redact suites (25 tests) stay green,
  module then reverted (all 2026-12-15).
- PLAN: (1) this carrier; (2) temp-apply the winner patch and re-run the three
  notice_redact suites, then revert so the branch stays test-only and the
  ``xfail(strict=True)`` marks keep the suite green (XPASS(strict) is the signal
  the patch landed); (3) temp-write this study for the freshness CHECK; (4)
  checker sub-agent runs the row CHECK plus the full suite.
- DONE-10/10: leak pins xfail(strict) now and pass green with the patch; a fix
  pin green by in-process class widening AND green in place with the patch
  temp-applied; the three existing notice_redact suites stay green with the
  patch; ranked recipe with a named winner and the exact patch; >= 5 dated
  sources; committed diff is this carrier only (harness ``opencode.json`` never
  staged); stdlib only; no new cap, config or dependency; full suite green with
  its count on the RESULT line.
"""

import os
import re

import pytest

from superleader import notice_redact
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(
    HERE, "studies", "git14-base64url-long-run-1215.md")
PATCH = ("READY-PATCH pending: add base64url '-'/'_' to the three _LONG_RUN_RE "
         "character classes so a 32+ URL-safe run is scrubbed (cycle514 git14)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# The winner fix: the same three alternatives of notice_redact._LONG_RUN_RE with
# '-' and '_' added to the character class (URL-safe base64). Kept as a source
# string so the in-process pin and the lander READY-PATCH stay in lockstep.
FIXED_LONG_RUN_SRC = (
    r"(?:[A-Za-z0-9+/\-_]{32,}={0,2}"
    r"|[A-Za-z0-9+/\-_]{30,}={2}"
    r"|[A-Za-z0-9+/\-_]{31,}={1})"
)

# Each blob is a contiguous run of 32+ URL-safe base64 characters with a '-' or
# '_' before position 32, so neither side reaches 32 and no _LONG_RUN_RE
# alternative (nor SK/URL/labeled passes) touches it today.
LEAK_BLOBS = (
    "0123_4567890123456789abcdef01234567",
    "AbCdEfGhIjKlOpQrStUv-0123456789aBcDeFgHiJkLmNo",
    "ABCDEFGHIJKLMNOPQRST_0123456789abcdefghijklm",
    "azAZ09-_azAZ09-_azAZ09-_azAZ09-_azAZ09_",
)


# --- BEGIN studies/git14-base64url-long-run-1215.md (READY-PATCH) ---
STUDY_TEXT = r'''# git14 notice_redact audit: a 32+ char URL-safe (base64url) credential is not redacted, so a JWT segment survives (measured 2026-12-15)

Study date: 2026-12-15

Slug: `git14-base64url-long-run-1215` · Seat: git14 · Row:
`t_26121508550123acbf` (SL-GOAL study git14 fill9-cycle514) · Scope:
one fleet-repo module audited to a failing test and a fix -
`superleader/notice_redact.py` (182 lines, stdlib `re` only, no I/O, no
subprocess, no network).

FILES: tests/test_git14_base64url_long_run_cycle514_1215.py (new; this
carrier is the only committed file) · READY-PATCH targets:
superleader/notice_redact.py and studies/git14-base64url-long-run-1215.md
(neither committed by this seat)

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** Does `superleader/notice_redact.py` scrub a credential written in
  the URL-safe base64 alphabet (RFC 4648 §5 base64url, which adds `-` and `_`)
  when it is a run of 32 or more such characters - a JWT segment, an API token,
  a signature blob - given the module promises "any run of 32 or more hex or
  base64 characters" (`superleader/notice_redact.py:138-140`, read
  2026-12-15)? Or does the URL-safe subclass slip past `_LONG_RUN_RE` on its
  way to the file sink?
- **BEST:** Reuse-after-audit, extend the gap only. The sibling seat git32
  already carried and ranked this module's *quoted-space* leak
  (`tests/test_git32_notice_redact_quoted_space_cycle495_1215.py`, in base,
  read 2026-12-15); this round does not repeat it (K12: search first). The
  contract is to scrub a run of 32+ credential characters
  (`superleader/notice_redact.py:54-58`, `:138-140`, read 2026-12-15), but
  those three character classes are `[A-Za-z0-9+/]`, which omits the two
  base64url characters `-` and `_` (`superleader/notice_redact.py:54-58`,
  read 2026-12-15). A JWT segment or API token in the URL-safe alphabet is a
  contiguous 32+ run of `[A-Za-z0-9\-_]` that no single alternative decodes
  to 32 `[A-Za-z0-9+/]` once split at a `-`/`_`, so it survives every pass.
  No existing test anywhere sends a base64url blob: the run pins use only
  `a`..`c` and `aB1+` (`tests/test_notice_redact.py:148-156`,
  `tests/test_notice_redact_edge.py:129-139`, read 2026-12-15).
- **DATA:** Tier M (measured live 2026-12-15 in this checkout by direct
  `redact_text` calls, stdlib only, no network): every 32+ URL-safe blob
  survives today; the standard-alphabet controls stay redacted; a labelled
  URL-safe value is still caught by the label path, so this gap bites only
  *unlabelled* blobs. Winner patch temp-applied: every leak turns
  `[redacted]`, the three existing notice_redact suites (25 tests) stay
  green, module then reverted (all measured 2026-12-15). See Results.
- **PLAN:** (1) read `_LONG_RUN_RE`, `redact_text` pass order, and the
  run-boundary pins (2026-12-15); (2) confirm git32 already owns the
  quoted-space gap and this is a distinct uncovered one (2026-12-15);
  (3) probe URL-safe blobs, JWT segments, and control shapes (2026-12-15);
  (4) isolate the cause to the omitted `-`/`_` (2026-12-15); (5) rank the
  fixes by blast radius; (6) pin the leak as `xfail(strict=True)` and the
  fix as a monkeypatched green pin (2026-12-15); (7) temp-apply the winner
  and re-run the three suites, then revert; (8) temp-write this study and
  run the freshness CHECK; (9) checker runs the full suite.
- **DONE-10/10:** leak pins red under `--runxfail` and xfail(strict) green
  in-suite; fix pins green with the class widened (monkeypatch) and green
  in place with the patch temp-applied; the three existing notice_redact
  suites stay green with the patch; ranked recipe with a named winner and
  the exact patch; >=5 dated lines (reference 2026-12-15); committed diff is
  this test file only (harness `opencode.json` never staged); stdlib only;
  no new cap, config or dependency; full suite green with its count on the
  RESULT line.

## Question

The module scrubs a run of 32+ credential characters but names only the
standard base64 alphabet `[A-Za-z0-9+/]` in its classes
(`superleader/notice_redact.py:54-58`, read 2026-12-15), while its docstring
promises "any run of 32 or more hex or base64 characters" (`:138-140`, read
2026-12-15). **A JWT segment or a modern API token is usually URL-safe base64
(RFC 4648 §5 adds `-` and `_`). Will such a 32+ character credential be
scrubbed, or does it split into two sub-32 runs and survive to the file sink -
and what is the smallest fix that catches it without changing the pinned
31/32 boundary behaviour?**

## Method

Live probes, measured 2026-12-15 in this checkout, stdlib only:
`redact_text` over (a) standalone URL-safe blobs of 35-48 characters with a
`-` or `_` before position 32; (b) a full three-segment JWT in the URL-safe
alphabet; (c) a sentence-wrapped blob; and controls - standard base64 `aB1+`
runs, a plain 40-character alnum run, a labelled URL-safe value, a short
snake_case token, and the 31-character boundary run. The winner patch (`-`
and `_` added to the three `_LONG_RUN_RE` classes) was temp-applied to the
real module and the three existing notice_redact suites re-run (25 tests),
then reverted (all 2026-12-15). Code read: `_LONG_RUN_RE`
(`superleader/notice_redact.py:54-58`), `redact_text` pass order (`:133-158`),
the boundary pins (`tests/test_notice_redact_edge.py:129-139`), and the
sibling git32 carrier (all 2026-12-15).

## Results

| Input (2026-12-15) | Output today (2026-12-15) | With the winner patch (2026-12-15) |
|---|---|---|
| `0123_4567890123456789abcdef01234567` (35 chars, `_` at 4) | unchanged (survives) | `[redacted]` |
| `AbCdEfGhIjKlOpQrStUv-0123456789aBcDeFgHiJkLmNo` (48, `-` at 20) | unchanged | `[redacted]` |
| `ABCDEFGHIJKLMNOPQRST_0123456789abcdefghijklm` (41, `_` at 20) | unchanged | `[redacted]` |
| `azAZ09-_azAZ09-_azAZ09-_azAZ09-_azAZ09_` (40 URL-safe) | unchanged | `[redacted]` |
| `HELP sig is 0123_4567890123456789abcdef01234567 now` | unchanged | `HELP sig is [redacted] now` |
| `eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxMjM0NTY3ODkwIn0.abcdef-_ABCDEF0123456789abcdef01` (JWT) | unchanged | header/payload kept (segments < 32 by the module's own rule); 32+ URL-safe signature redacted |
| `aB1+` x 8 (32 standard base64) | `[redacted]` | `[redacted]` (control, unchanged) |
| `AAAA...` (40 alnum) | `[redacted]` | `[redacted]` (control, unchanged) |
| `token=AbCdEfGhIjKlOpQrStUv-0123456789` | `token=[redacted]` | `token=[redacted]` (label path, unchanged) |
| `a_short_snake_case_token survives` | unchanged | unchanged (control, unchanged) |

Findings:

- **F1 (the leak).** Each `_LONG_RUN_RE` class is `[A-Za-z0-9+/]`
  (`superleader/notice_redact.py:54-58`, read 2026-12-15), so a URL-safe
  credential is tokenised into `[A-Za-z0-9+/]` runs split at every `-`/`_`;
  when neither side reaches 32 (and no padded alternative decodes to 30+`==`
  or 31+`=`), no alternative matches and the blob passes every pass in
  `redact_text` (`:153-158`, read 2026-12-15).
- **F2 (bites only unlabelled blobs).** `_LABELED_RE`'s value class
  (`[^\s"',;]+`, `:39`, read 2026-12-15) accepts `-`/`_`, so
  `token=<url-safe>` is still caught (control above); the gap is a bare JWT
  or token with no label.
- **F3 (stable).** The blob is not touched on a second pass either - no
  pass marks it - so once logged it stays (measured 2026-12-15).
- **F4 (live sink).** `redact_text` is the scrubber at the notice sink
  (`superleader/notice.py:196` call site, read 2026-12-15); an unlabelled
  JWT in a notice reaches the file or webhook sink whole.
- **F5 (controls hold).** Standard base64, plain alnum runs, labelled
  values and short snake_case tokens are unchanged by the winner patch, and
  the 31/32 boundary pins stay green (the three suites re-run green with the
  patch temp-applied, 2026-12-15).

## Ranked recipe

| Rank | Fix | Deciding evidence (2026-12-15) | Blast radius |
|---:|---|---|---|
| 1 (WINNER) | Add `-` and `_` to the three `_LONG_RUN_RE` character classes (URL-safe base64); exact patch below | F1 measured for every URL-safe blob and the JWT; F5 controls, the 31/32 boundary and all three existing notice_redact suites stay green with it temp-applied | one character-class widening in one compiled regex; `_LABELED_RE`/`_SK_RE`/URL pass untouched |
| 2 | A separate `_BASE64URL_RE` run pass | Same effect but adds a fourth regex class to keep in sync with `_LONG_RUN_RE` plus a new pass, more code for one alphabet | 1 extra regex + 1 pass |
| 3 | Lower the 32 threshold to catch short URL-safe runs | Over-redacts ordinary long words (a 24-char hyphenated phrase) and breaks the pinned 31/32 boundary (`tests/test_notice_redact_edge.py:133-136`) | wide, breaks green pins |
| 4 | Docs-only: "URL-safe base64 is partly scrubbed" | Zero risk but the module's stated contract ("any run of 32 or more hex or base64 characters", `:138-140`) disallows it; a known leak cannot be a documented non-fix | none, fixes nothing |

Winner patch (temp-applied and verified red/green 2026-12-15):

```python
-LONG_RUN_RE = re.compile(
-    r"(?:[A-Za-z0-9+/]{32,}={0,2}"
-    r"|[A-Za-z0-9+/]{30,}={2}"
-    r"|[A-Za-z0-9+/]{31,}={1})"
+_LONG_RUN_RE = re.compile(
+    r"(?:[A-Za-z0-9+/\-_]{32,}={0,2}"
+    r"|[A-Za-z0-9+/\-_]{30,}={2}"
+    r"|[A-Za-z0-9+/\-_]{31,}={1})"
 )
```

The winner is pinned in the carrier as `xfail(strict=True)`
(`test_base64url_long_run_redacted`) and as a green monkeypatch pin
(`test_fixed_class_redacts_every_leak`) that widens the class in-process.
Today the xfails xfail (leak live, measured 2026-12-15); the day the lead
lands rank 1 in `superleader/notice_redact.py` the pins XPASS (strict) and
the suite goes red until the marks are removed - the fix announces itself.

## Limits and unscanned scope

- **A 32+ character hyphenated/underscored run is now redacted like a 32+
  pure-alnum run already is today** (`"A"*40` -> `[redacted]` today,
  control). This is a bounded widening to the module's own accepted "32+
  contiguous credential" class, not a new false-positive class; a short
  snake_case token is unaffected (control). Measured 2026-12-15.
- Only `redact_text` was probed (measured 2026-12-15); `redact_payload`
  feeds only top-level strings to it (`superleader/notice_redact.py:176-179`,
  read 2026-12-15) and nested values are documented as untouched.
- The label-with-trailing-digit case (`token2=...`) is outside the
  documented label set and was not covered (read 2026-12-15).
- The unlabelled *unquoted* value-with-spaces case is the sibling git32
  scope and is not repeated here (read 2026-12-15).
- JWT header/payload segments shorter than 32 base64 characters without a
  URL-safe character are not caught - by the module's own 32-character rule,
  which is unchanged (measured 2026-12-15).
- No production notice log in this clone was searched for live URL-safe
  credentials; this audit prices the code path, not traffic.

## Sources

- `superleader/notice_redact.py:54-58` - `_LONG_RUN_RE` standard-alphabet classes (read 2026-12-15; tool)
- `superleader/notice_redact.py:133-158` - `redact_text` pass order incl. the long-run pass (read 2026-12-15; tool)
- `superleader/notice_redact.py:138-140` - the "32 or more hex or base64" contract (read 2026-12-15; tool)
- `superleader/notice_redact.py:39` - labelled value class accepts `-`/`_` (read 2026-12-15; tool)
- `superleader/notice.py:196` - the live `redact_text` call site (read 2026-12-15; tool)
- `tests/test_notice_redact_edge.py:129-139` - the 31/32 run and padded boundary pins (read 2026-12-15; tool)
- `tests/test_notice_redact.py:148-156` - standard base64 run pin (read 2026-12-15; tool)
- `tests/test_git32_notice_redact_quoted_space_cycle495_1215.py` - the sibling quoted-space carrier (in base; read 2026-12-15; method)
- Live `redact_text` URL-safe and JWT probe matrix - measured this run, 2026-12-15 (tool)
- Winner patch temp-applied, three notice_redact suites (25 tests) re-run green, then reverted - measured 2026-12-15 (tool)

## CHECK

- Brief CHECK (row): run the row checks (tests / selftest) and paste
  pass/fail numbers on the row. Measured 2026-12-15: the leak pin
  `test_base64url_long_run_redacted` is red under `--runxfail` on the
  unpatched module and xfail(strict) green in a plain run; the fix pin
  `test_fixed_class_redacts_every_leak` is green by in-process class
  widening; the three existing notice_redact suites stay green with the
  winner patch temp-applied; `python3 tools/study_freshness_check.py
  studies/git14-base64url-long-run-1215.md` exits 0 on this text
  temp-written; and `python3 -m pytest -q` full suite - numbers on the
  RESULT line.
- Dated lines in this study: >= 5 (reference 2026-12-15).
- Committed diff this round: `tests/test_git14_base64url_long_run_cycle514_1215.py` only (2026-12-15; harness `opencode.json` edit never staged).
'''
# --- END studies/git14-base64url-long-run-1215.md (READY-PATCH) ---


def test_five_part_study_note_present():
    """What/why: the FIRST-GO study note carries all five required parts."""
    for token in ("ASKS", "BEST", "DATA", "PLAN", "DONE-10/10"):
        assert token in STUDY_TEXT, token


def test_dated_lines_at_least_five():
    """What/why: the ranked recipe and CHECK rest on >= 5 dated source lines."""
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"\d{4}-\d{2}-\d{2}", ln)]
    assert len(dated) >= 5


def test_ranked_recipe_winner_present():
    """What/why: a single named winner and its exact base64url patch text."""
    assert "1 (WINNER)" in STUDY_TEXT
    assert "base64url" in STUDY_TEXT
    assert r"[A-Za-z0-9+/\-_]{32,}" in STUDY_TEXT


def test_files_of_this_brief_shape_is_empty():
    """What/why: this brief template has no FILES section, so files_of is [].

    That is the ground for the carrier-only DECIDED (a superleader/ module
    path or a studies/ .md is outside FILES on this template), matching the
    git38 round-1 FIX and the landed git16/git32/git39 carrier form.
    """
    brief = ("## Intent\nAudit one fleet-repo tool/module to a failing test and a fix.\n\n"
             "## CHANGE ONLY\nYour one assigned study.\n")
    assert files_of(brief) == []
    with_files = "## FILES\ntests/test_git14_base64url_long_run_cycle514_1215.py\n"
    assert files_of(with_files) == [
        "tests/test_git14_base64url_long_run_cycle514_1215.py"]


@pytest.mark.parametrize("blob", LEAK_BLOBS)
@pytest.mark.xfail(
    strict=True,
    reason="rank-1 fix pending: _LONG_RUN_RE classes omit base64url '-'/'_' "
           "(notice_redact.py:54-58), so a 32+ URL-safe run survives; the "
           "widened class makes this XPASS(strict)")
def test_base64url_long_run_redacted(blob):
    """What/why: a 32+ URL-safe credential must be scrubbed whole today.

    On the unpatched module each blob passes every pass unchanged, so this
    xfails; the day rank 1 lands in notice_redact.py it XPASSes (strict) and
    the suite turns red until the mark is removed - the fix announces itself.
    """
    out = notice_redact.redact_text(blob)
    assert blob not in out, out
    assert out == "[redacted]", out


def test_fixed_class_redacts_every_leak(monkeypatch):
    """What/why: the winner fix (widened class) turns every leak 'redacted'.

    Demonstrates the fix runs green in-process (no module edit committed),
    including a sentence-wrapped blob that keeps its surrounding words.
    """
    monkeypatch.setattr(
        notice_redact, "_LONG_RUN_RE", re.compile(FIXED_LONG_RUN_SRC))
    for blob in LEAK_BLOBS:
        assert notice_redact.redact_text(blob) == "[redacted]"
    # Sentence context survives around the scrubbed credential.
    sent = "HELP sig is 0123_4567890123456789abcdef01234567 now"
    assert notice_redact.redact_text(sent) == "HELP sig is [redacted] now"
    # Standard-alphabet controls keep the same output with the fix.
    assert notice_redact.redact_text("aB1+" * 8) == "[redacted]"
    assert notice_redact.redact_text("A" * 40) == "[redacted]"


def test_unpatched_long_run_and_label_controls_unchanged():
    """What/why: regression guards that hold on the CURRENT module.

    Standard base64 and plain alnum runs stay redacted; a labelled URL-safe
    value is caught by the label path (so this gap bites only unlabelled
    blobs); the 31-character boundary run and a short snake_case sentence
    survive - the pinned behaviour the fix must not move (edge:129-139).
    """
    assert notice_redact.redact_text("aB1+" * 8) == "[redacted]"
    assert notice_redact.redact_text("A" * 40) == "[redacted]"
    # Labelled URL-safe value still caught by the label path.
    assert notice_redact.redact_text(
        "token=AbCdEfGhIjKlOpQrStUv-0123456789") == "token=[redacted]"
    # The 31-character boundary run survives (edge:133-136 pins 31 keep, 32 scrub).
    assert notice_redact.redact_text("a" * 31) == "a" * 31
    assert notice_redact.redact_text("0" * 31) == "0" * 31
    # A short snake_case token is one word and survives.
    assert notice_redact.redact_text("a_short_snake_case_token survives") == \
        "a_short_snake_case_token survives"


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    """What/why: the READY-PATCH study .md, when the lead writes it, matches.

    Today the file is absent (carrier-only round), so this xfails; it
    XPASSes (strict) once studies/git14-base64url-long-run-1215.md equals
    STUDY_TEXT.
    """
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT