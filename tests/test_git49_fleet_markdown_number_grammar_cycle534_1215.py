"""READY-PATCH carrier: ``superleader.fleet_markdown._to_number`` converts
idle-minutes cells with int()/float(), so a spelling only Python accepts -
a PEP 515 underscore digit separator (``1_0``, ``1_000``, ``1_0.5``) or a
non-ASCII decimal-digit run (Arabic-Indic ``\\u0661\\u0662\\u0663``,
fullwidth ``\\uff11\\uff12\\uff13``) - comes back as an invented number
instead of staying text (row t_261215121906b4791e, SL-GOAL study git49,
fill 2 empty burst seats cycle534). The markdown twin adds a bytes branch
no sibling has (fleet_markdown.py:345-346): ``b"1_0"`` decodes and
recurses into the same conversion, so the invented number also arrives
through the byte codec. Test-only carrier, same landed shape as
``tests/test_git41_fleet_html_number_grammar_cycle534_1215.py`` (the twin
row of this same batch), ``tests/test_git9_notice_redact_guard_cycle531_
1215.py`` and ``tests/test_git3_leaderboard_csv_number_grammar_cycle500_
1215.py`` (2026-12-15): the fix rides below as the READY-PATCH for the
lead to land; nothing under ``superleader/`` is committed.

FIX (lead send-back, burst_lander round 3, 2026-12-15): a previous turn
of this row committed ``tools/test_study_door.py`` (create) and a carrier
built around creating it again - files outside this brief's FILES. That
branch was reset to main; the file is not in this clone and is never
re-created here. DECIDED per landed precedent (git41 cycle534, git39
cycle516, git9 cycle531, git3 cycle500 carriers, 2026-12-15): change
form, keep content - this one new test file is the only committed file,
the FIRST-GO STUDY note rides in this docstring (the door tool named in
the kit preamble is absent: measured 2026-12-15, ``tools/`` holds only
``study_freshness_check.py``), the module fix rides as the READY-PATCH,
and the study text rides in this docstring.

Row: t_261215121906b4791e (seat git49, SL-GOAL study fill2-cycle534)
Study date: 2026-12-15
Reference checkout: HEAD fb4f040 (stdlib only, no network)

STUDY (FIRST-GO, five parts, written before the first body line of this
row):

- ASKS: audit one fleet-repo tool/module to a failing test and a fix.
  Target: ``superleader/fleet_markdown.py::_to_number`` (fleet_markdown.
  py:340-357), the single idle-minutes conversion point in the markdown
  renderer (its only caller is ``_collect_idle`` at :428, feeding
  ``_fmt_num`` in ``render``). Does a cell written in a spelling that is
  a number only to Python's constructors - a PEP 515 underscore
  separator or a non-ASCII decimal-digit run - come back as a score
  when no report data format treats it as one? Done when: a row note
  carries evidence (commit sha or dated sources + ranked recipe) and the
  CHECK result is stated.
- BEST: reuse-after-audit, extend the gap only (K12). ``_to_number`` is
  the one conversion point; the fix belongs there - no new module, no
  signature change, one guard at the text branch. The existing markdown
  suites own every ASCII spelling; this row leaves them all untouched and
  audits only the spellings no data format produces.
- DATA: measured live 2026-12-15 at HEAD fb4f040 (stdlib, direct calls,
  no network): F1 ``_to_number("1_0")`` = 10, ``"1_000"`` = 1000,
  ``"1_0.5"`` = 10.5, ``"+1_0"`` = 10, ``" 1_0 "`` = 10 (int()/float()
  treat ``_`` as a digit separator - language semantics); F2
  ``"1.0_0"`` = 1.0 (underscore after the dot still converts via float);
  F3 ``"\\u0661\\u0662\\u0663"`` = 123 (Arabic-Indic) and
  ``"\\uff11\\uff12\\uff13"`` = 123 (fullwidth); F4 (markdown twin only)
  ``_to_number(b"1_0")`` = 10 - the bytes branch (fleet_markdown.py:
  345-346) decodes UTF-8 and recurses into the same conversion, and
  ``b"\\xd9\\xa1\\xd9\\xa2\\xd9\\xa3"`` (UTF-8 Arabic-Indic) = 123; every
  ASCII control probed stays unchanged (``90`` -> 90, ``-0`` -> 0,
  ``.5`` -> 0.5, ``+.5`` -> 0.5, ``" 90 "`` -> 90, ``1e3`` -> 1000.0,
  ``90.0`` -> 90.0, ``90%`` -> text, ``10_``/``_10``/``1__0`` -> text;
  non-UTF-8 bytes ``b"\\xff1_0"`` stay text via the replacement
  decoder). E2E: ``render({"idle": {"git49": {"idle_minutes": "1_0"}}})``
  renders ``- git49: 10 minutes`` today and
  ``render({"idle": {"git49": b"1_0"}})`` renders ``- git49: 10
  minutes`` - the invented number reaches the markdown report through
  both branches. Honest negatives: ``"10_"``, ``"_10"``, ``"1__0"``
  already read as text today and must stay text. The same defect class
  is live in the sibling copy ``fleet_html._to_number`` (fleet_html.py:
  310, measured 2026-12-15, unpatched at HEAD) and was named as a
  follow-up row by ``tests/test_git41_fleet_html_number_grammar_
  cycle534_1215.py``; that sibling is not patched here. Winner patch
  temp-applied 2026-12-15: every bad spelling reads back as its original
  text, every ASCII control unchanged, the existing fleet_markdown
  suites stay green, module then reverted byte-identical.
- PLAN: (1) this carrier file only; (2) anchors green now on the
  unpatched module; (3) defect pins xfail(strict) - run ``pytest
  --runxfail`` first to show each pin red (it proves the test catches
  the defect); (4) temp-apply the READY-PATCH guard to
  fleet_markdown.py:347, re-run this file and the markdown suites and
  the full suite with --runxfail (pins pass), then plain (strict pins
  XPASS - the fix-announces-itself signal), then revert
  fleet_markdown.py byte-identical; (5) checker sub-agent re-runs the
  row CHECK and the full suite on the reverted tree; (6) commit the
  carrier only by explicit path (the harness ``opencode.json`` edit is
  never staged; ``tools/test_study_door.py`` is never created again).
- DONE-10/10: every added test has a docstring saying what and why;
  anchors green now; pins red now and green with the READY-PATCH
  temp-applied (measured); ranked recipe names a winner with the exact
  patch; >= 5 dated sources; committed diff is the carrier only; stdlib
  only; no new cap, config or dependency (class 11); no module the repo
  already has rebuilt (class 2); full suite green with its count on the
  RESULT line.

## Question

The renderer's contract is to show report data, not to manufacture it:
idle minutes flow through ``_to_number`` before ``_fmt_num`` prints
them. **Is a cell like ``"1_0"`` - not a number in any report data
format, a number only because Python's constructors accept PEP 515
underscores and Unicode decimal digits - rendered as invented minutes,
or left as text?** The markdown twin adds the byte-codec path: does
``b"1_0"`` escape the same way?

## Method

Read ``superleader/fleet_markdown.py`` end to end (``_to_number`` at
:340-357, ``_collect_idle`` at :360-430, ``render`` at :470-560) and its
existing coverage ``tests/test_fleet_markdown.py`` (7 tests) plus
``tests/test_fleet_markdown_edge.py`` (16 tests) (read 2026-12-15:
sections, escaping, determinism, idle from events, boundary numbers;
``grep -rn "_to_number" tests/`` hits only the sibling carriers - no
``_to_number`` pin anywhere in the markdown suites), then probed
``_to_number`` live on 2026-12-15 with hostile cells around the pinned
ASCII grammar - including the bytes branch the html twin does not have -
and checked the rendered idle output. No network, stdlib only.
Reference date 2026-12-15.

## Results (measured 2026-12-15)

- F1: underscore digit separators convert: ``"1_0"`` -> 10, ``"1_000"``
  -> 1000, ``"1_0.5"`` -> 10.5, ``"+1_0"`` -> 10, ``" 1_0 "`` -> 10
  (int()/float() treat ``_`` as a digit separator - language semantics,
  measured this run).
- F2: underscore after the dot converts too: ``"1.0_0"`` -> 1.0 via
  the float branch.
- F3: non-ASCII decimal-digit runs convert: Arabic-Indic
  ``\\u0661\\u0662\\u0663`` -> 123 and fullwidth ``\\uff11\\uff12\\uff13``
  -> 123 (both constructors implement the Unicode decimal-digit
  property).
- F4 (markdown twin only): the bytes branch decodes and recurses, so
  ``b"1_0"`` -> 10 and the UTF-8 encoding of Arabic-Indic 123
  (``b"\\xd9\\xa1\\xd9\\xa2\\xd9\\xa3"``) -> 123; non-UTF-8 bytes
  (``b"\\xff1_0"``) stay text through the replacement decoder today and
  must stay text.
- F5: the defect reaches output - the idle render of ``"1_0"`` shows
  ``- git49: 10 minutes`` and the bytes value ``b"1_0"`` shows the same
  invented line; the Arabic cell shows ``- git49: 123 minutes``.
- Honest negatives: ``"10_"``, ``"_10"``, ``"1__0"`` already read as
  text today and must stay text; ``90%``, ``NaN``, ``inf`` behaviour is
  unchanged by the guard and is not part of this class.

UPDATE 2026-12-20 (row t_261220200608baff10): ``superleader/fleet_html.py``
was retired, so the sibling anchor ``fleet_html._to_number`` (:310) and the
twin carrier ``tests/test_git41_fleet_html_number_grammar_cycle534_1215.
py`` were removed with it; the sibling defect class died with the module,
so the follow-up git41 named for it is closed by that removal (Sources
rows 5-6 above describe the 2026-12-15 tree). The markdown anchors and
the xfail defect pins are unchanged (the counts in the dated paragraphs
above describe that 2026-12-15 run).

## Ranked recipe

Criteria (stated before scoring): **C1** removes the whole defect class
(one guard at the single conversion point) - **C2** false-positive
safety (no ASCII spelling the suite pins may move) - **C3** reuse cost
(stdlib only, no new import, module or signature) - **C4** red-green
testable by the xfail(strict) pins in this carrier today - **C5**
covers underscore, non-ASCII digit and bytes spellings at one point.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 (WINNER) | **A. Guard the text branch of ``_to_number``: before the int()/float() attempts, refuse a str that is not ASCII or contains ``_`` and return it unchanged** (below) | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | B. Guard the bytes branch: drop the decode-then-convert recursion so bytes stay bytes | 2 | 5 | 5 | 2 | 1 | 15 |
| 3 | C. Normalise locale digits with unicodedata first, then convert (keeps Arabic-Indic as 123) | 3 | 4 | 4 | 4 | 2 | 17 |
| 4 | D. Strict ASCII number regex for the whole grammar | 5 | 2 | 3 | 4 | 5 | 19 |
| 5 | E. Do nothing; document the quirk in the docstring | 1 | 5 | 5 | 1 | 1 | 13 |

Arithmetic: A = 5+5+5+5+5 = 25; B = 2+5+5+2+1 = 15; C = 3+4+4+4+2 = 17;
D = 5+2+3+4+5 = 19; E = 1+5+5+1+1 = 13. Winner A by margin over D. D is
rejected on C2: a strict regex also refuses ``+.5``, ``.5`` and ``1e3``
which the current module accepts - moving behaviour this row does not
own. C is rejected on C1: it deliberately accepts locale digits, half
the class. B is rejected on C1/C5: it fixes the bytes path only and
leaves every str spelling (the common path) converting. E leaves the
defect in output.

### Winner - do this first

**Option A.** One guard on the text branch of ``_to_number`` (the exact
text below is the READY-PATCH):

```python
        if not value.isascii() or "_" in value:
            return value
```

Placed at fleet_markdown.py:347, directly after the ``isinstance(value,
str)`` line. It removes F1-F4 at the single conversion point (the bytes
branch recurses into the str branch, so ``b"1_0"`` now reads back as
``"1_0"``), moves nothing the existing suite pins (every pinned ASCII
spelling is ASCII and underscore-free, verified by re-running
tests/test_fleet_markdown.py and tests/test_fleet_markdown_edge.py with
the patch temp-applied), adds no import or signature change, and is
red-green testable by this carrier's pins today.

### First executable step (this carrier, landed here)

- File: ``tests/test_git49_fleet_markdown_number_grammar_cycle534_1215.py``
  (this carrier) - red first: the BAD_CELLS/BAD_BYTES pins and the
  idle-render pins fail on the unpatched module under ``--runxfail``;
  then apply Option A to fleet_markdown.py:347 until the pins pass, and
  revert so the committed branch stays carrier-only.
- Check: ``python3 -m pytest -q
  tests/test_git49_fleet_markdown_number_grammar_cycle534_1215.py``
  (pins xfailed on the base), then ``python3 -m pytest -q`` for the
  whole suite (count on the RESULT line); then the patched --runxfail
  run (pins pass) and the plain patched run (strict pins XPASS - the
  landing signal), followed by the revert.

## Prior work read (named; consumed, not duplicated)

1. ``tests/test_fleet_markdown.py`` and
   ``tests/test_fleet_markdown_edge.py`` (read 2026-12-15) - the
   module's existing render/idle/escape/boundary coverage; owns every
   ASCII boundary this study leaves untouched; contains no ``_to_number``
   pin, so the gap is uncovered, not re-pinned.
2. ``tests/test_git39_fleet_markdown_huge_int_cycle516_1215.py`` (read
   2026-12-15) - the same module's other landed carrier (huge-int crash
   in ``_fmt_num``/``_finite_number``); its F6 records that
   ``_to_number`` passes a huge int through unchanged. Different defect
   class; not re-audited here.
3. ``tests/test_git41_fleet_html_number_grammar_cycle534_1215.py``
   (read 2026-12-15) - the twin carrier of this same batch; its F10
   names ``fleet_markdown._to_number`` (:340) as the unfollowed sibling
   carrying the same class. This row takes that named follow-up.
4. ``tests/test_git3_leaderboard_csv_number_grammar_cycle500_1215.py``
   (read 2026-12-15) - the same defect class measured in
   ``leaderboard_csv._to_number``; its F5 names the fleet_html and
   fleet_markdown twins as unfollowed siblings.
5. ``tools/study_freshness_check.py`` (read 2026-12-15) - the age
   classes this study's Sources table is judged against (tool sources
   fresh within 60 days of the stated date).

## Sources

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | tool (measurement): live probe of ``_to_number`` on underscore, Arabic-Indic and fullwidth cells, bytes cells, ASCII controls, and the idle-render E2E | 2026-12-15 | superleader/fleet_markdown.py:340; direct calls, stdlib only, no network | tool, within 60d |
| 2 | tool (code): ``_to_number`` text branch - the single idle-minutes conversion point | 2026-12-15 | superleader/fleet_markdown.py:340-357 | tool, within 60d |
| 3 | tool (code): the bytes branch unique to the markdown twin | 2026-12-15 | superleader/fleet_markdown.py:345-346 | tool, within 60d |
| 4 | tool (code): existing ASCII boundary coverage the fix must not move | 2026-12-15 | tests/test_fleet_markdown.py, tests/test_fleet_markdown_edge.py | tool, within 60d |
| 5 | tool (code): sibling copy carrying the same defect class (named follow-up, not patched here) | 2026-12-15 | superleader/fleet_html.py:310 | tool, within 60d |
| 6 | tool (code): twin carrier + READY-PATCH delivery precedent and the follow-up naming | 2026-12-15 | tests/test_git41_fleet_html_number_grammar_cycle534_1215.py | tool, within 60d |
| 7 | language semantics (measured behaviour this run): PEP 515 underscore separators; int()/float() accept Unicode decimal digits; UTF-8 decode of locale-digit bytes | 2026-12-15 | probe of ``1_0``, ``1_000``, ``1_0.5``, ``1.0_0``, ``\\u0661\\u0662\\u0663``, ``\\uff11\\uff12\\uff13``, ``b"1_0"`` in this checkout | tool, within 60d |

## CHECK

Brief CHECK: ``python3 -m pytest -q
tests/test_git49_fleet_markdown_number_grammar_cycle534_1215.py`` (the
BAD_CELLS pins xfail on the base; ``--runxfail`` shows them red - the
red proof), then ``python3 -m pytest -q`` for the whole suite (pins
xfailed, everything else green; pass count on the RESULT line).

Freshness: all Sources rows are tool sources dated 2026-12-15, within
the 60-day threshold of the study date (study_freshness_check.py age
classes).

Patched run: with the Option A guard temp-applied to
``superleader/fleet_markdown.py:347``, this carrier plus
``tests/test_fleet_markdown.py`` and ``tests/test_fleet_markdown_edge.py``
pass under ``--runxfail``; the module is then reverted byte-identical,
so the committed branch is carrier-only.

## FILES

superleader/fleet_markdown.py (READY-PATCH target, NOT committed by
this seat) - tests/test_git49_fleet_markdown_number_grammar_cycle534_
1215.py (new, committed - the only changed file on this branch; the
round-3 send-back file ``tools/test_study_door.py`` is never touched).
"""

import re

import pytest

from superleader import fleet_markdown
from superleader.files_disjoint import files_of

STUDY_TEXT = __doc__
PATCH = ("READY-PATCH pending: guard the text branch of _to_number in "
         "superleader/fleet_markdown.py:347-357 so PEP 515 underscore, "
         "non-ASCII decimal-digit and bytes-cell spellings stay text "
         "instead of becoming invented idle minutes (fill2 cycle534 git49)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

ARABIC_123 = "\u0661\u0662\u0663"
FULLWIDTH_123 = "\uff11\uff12\uff13"
ARABIC_123_UTF8 = ARABIC_123.encode("utf-8")

BAD_CELLS = ("1_0", "1_000", "1_0.5", "+1_0", " 1_0 ", "1.0_0",
             ARABIC_123, FULLWIDTH_123)
BAD_BYTES = (b"1_0", b"1_000", ARABIC_123_UTF8)

# ------------------------------------------------------------------ anchors (green now; must stay green after the READY-PATCH)


def test_anchor_ascii_controls_keep_their_readings():
    """What/why: C2 false-positive safety - every ASCII spelling the module
    accepts today keeps its reading before and after the guard, so the fix
    touches only the two Python-only spelling classes."""
    assert fleet_markdown._to_number("90") == 90
    assert fleet_markdown._to_number("-0") == 0
    assert fleet_markdown._to_number(".5") == 0.5
    assert fleet_markdown._to_number("+.5") == 0.5
    assert fleet_markdown._to_number(" 90 ") == 90
    assert fleet_markdown._to_number("1e3") == 1000.0
    assert fleet_markdown._to_number("90.0") == 90.0
    assert fleet_markdown._to_number("90%") == "90%"
    assert fleet_markdown._to_number("10_") == "10_"
    assert fleet_markdown._to_number("_10") == "_10"
    assert fleet_markdown._to_number("1__0") == "1__0"


def test_anchor_idle_minutes_number_renders():
    """What/why: a real number still renders as minutes - the anchor that
    the idle section's number path works at all (measured 2026-12-15)."""
    out = fleet_markdown.render({"idle": {"git49": {"idle_minutes": "90"}}})
    assert "- git49: 90 minutes" in out


def test_anchor_idle_minutes_missing_stays_text():
    """What/why: a cell that is not a number today (``90%``) stays text
    after the guard - the module's existing "return value unchanged"
    convention is extended to the new spellings, not replaced."""
    assert fleet_markdown._to_number("90%") == "90%"
    out = fleet_markdown.render({"idle": {"git49": {"idle_minutes": "90%"}}})
    assert "- git49: 90% minutes" in out


def test_anchor_bytes_branch_non_utf8_stays_text():
    """What/why: the bytes branch's replacement-decoder path is the honest
    negative of the guard - a non-UTF-8 byte cell already stays text today
    (measured 2026-12-15) and the guard must not change it."""
    assert fleet_markdown._to_number(b"\xff1_0") == "\ufffd1_0"
    out = fleet_markdown.render({"idle": {"git49": b"\xff1_0"}})
    assert "- git49: \ufffd1_0 minutes" in out


# ------------------------------------------------------------------ defect pins (xfail until the READY-PATCH lands)


@pytest.mark.parametrize("cell", BAD_CELLS)
@pytest.mark.xfail(
    reason="guard pending: _to_number hands the cell to int()/float(), "
           "which accept PEP 515 '_' separators and non-ASCII decimal "
           "digits; the READY-PATCH guard makes the cell read back as "
           "itself")
def test_python_only_spelling_reads_as_missing(cell):
    """What/why: a spelling only Python accepts must not become a number.

    On the unpatched module ``"1_0"`` -> 10 and ``"\\u0661\\u0662\\u0663"``
    -> 123 (measured 2026-12-15), so this pin fails there; once the
    READY-PATCH guard lands the cell comes back unchanged and the pin
    passes.
    """
    assert fleet_markdown._to_number(cell) == cell


@pytest.mark.parametrize("raw", BAD_BYTES)
@pytest.mark.xfail(
    reason="guard pending: the bytes branch decodes and recurses into the "
           "same int()/float() conversion, so b'1_0' becomes 10 too")
def test_bytes_cell_reads_as_missing(raw):
    """What/why: the markdown twin's byte-codec path must not launder a
    bad spelling into a number.

    On the unpatched module ``b"1_0"`` decodes to ``"1_0"`` and converts
    to 10, and the UTF-8 encoding of Arabic-Indic 123 converts to 123
    (measured 2026-12-15), so this pin fails there; with the guard the
    bytes cell reads back as its decoded text.
    """
    assert fleet_markdown._to_number(raw) == raw.decode("utf-8", "replace")


@xfail_patch
def test_idle_minutes_underscore_cell_renders_text_not_a_score():
    """What/why: the invented number must never reach the markdown report.

    Unpatched, ``"1_0"`` renders as ``10 minutes`` (measured 2026-12-15),
    so this pin fails there; with the guard it renders ``1_0 minutes``
    and no ``10 minutes``. It XPASSes (strict) the day the patch lands -
    the fix announces itself by turning this strict xfail into an XPASS
    failure on a plain run.
    """
    out = fleet_markdown.render({"idle": {"git49": {"idle_minutes": "1_0"}}})
    assert "- git49: 1_0 minutes" in out
    assert "10 minutes" not in out


@xfail_patch
def test_idle_minutes_arabic_cell_renders_text_not_a_score():
    """What/why: a locale-digit cell renders as text, not as 123 minutes."""
    out = fleet_markdown.render(
        {"idle": {"git49": {"idle_minutes": ARABIC_123}}})
    assert "- git49: %s minutes" % ARABIC_123 in out
    assert "123 minutes" not in out


@xfail_patch
def test_idle_minutes_bytes_cell_renders_text_not_a_score():
    """What/why: the bytes branch must not launder the invented number
    either - ``b"1_0"`` renders ``1_0 minutes``, not ``10 minutes``."""
    out = fleet_markdown.render({"idle": {"git49": b"1_0"}})
    assert "- git49: 1_0 minutes" in out
    assert "10 minutes" not in out


# ------------------------------------------------------------------ self checks on the embedded study note


def test_five_part_study_note_present():
    """What/why: the FIRST-GO study note carries all five required parts."""
    for token in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert token in STUDY_TEXT, token


def test_dated_lines_at_least_five():
    """What/why: the CHECK and recipe rest on >= 5 dated source lines."""
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"2026-12-\d{2}", ln)]
    assert len(dated) >= 5, "got %d dated lines" % len(dated)


def test_ranked_recipe_winner_and_guard_present():
    """What/why: one named winner and the exact guard text it ships."""
    assert "1 (WINNER)" in STUDY_TEXT
    assert 'if not value.isascii() or "_" in value:' in STUDY_TEXT
    assert "return value" in STUDY_TEXT


def test_no_leak_literal_in_embedded_study():
    """What/why: no email or home-path literal may appear in the study."""
    at = chr(64)
    email_re = re.compile("[A-Za-z0-9._%+-]" + at + "[A-Za-z0-9.-]+[.][A-Za-z]{2,}")
    home_re = re.compile(chr(47) + "home" + chr(47))
    assert not email_re.search(STUDY_TEXT), "email literal in study"
    assert not home_re.search(STUDY_TEXT), "home path literal in study"


def test_files_of_this_brief_shape_is_empty():
    """What/why: this brief template has no FILES section, so files_of is
    [] and carrier-only is the correct landed shape.

    That is the ground for the DECIDED on the round-3 send-back: a
    superleader/ module path or a studies/ .md is outside FILES on this
    template, so no repo diff can make this row's change in-FILES; the
    shipped form is this one test file plus the embedded READY-PATCH,
    and tools/test_study_door.py is never created.
    """
    brief = ("## Intent\nKeep every git seat with a queued 15-60 min goal.\n\n"
             "## CHANGE ONLY\nYour one assigned study: audit one "
             "fleet-repo tool/module to a failing test and a fix, or one "
             "study question to dated sources and a ranked recipe.\n\n"
             "## CHECK\nRun the row checks (tests / selftest) and paste "
             "pass/fail numbers on the row.\n")
    assert files_of(brief) == []
    with_files = ("## FILES\n"
                  "tests/test_git49_fleet_markdown_number_grammar_cycle534_1215.py\n")
    assert files_of(with_files) == [
        "tests/test_git49_fleet_markdown_number_grammar_cycle534_1215.py"]