"""READY-PATCH carrier: a non-JSON numeric spelling is read as a score.

Row t_261215062327388d15 (SL-GOAL study git3, fill9 cycle500). Round 3 of
this row after the lander sent it back (FIX: changed files outside the
brief's FILES - ROW_NOTE.md, opencode.json, superleader/board.py,
burst_lander round 2): this brief carries no ``## FILES`` heading, so
``superleader.files_disjoint.files_of`` returns ``[]``
(``superleader/files_disjoint.py:284-286``, measured 2026-12-15) and
every changed path reads as outside FILES. DECIDED: change form, keep
content - ship the study as this single carrier file only, exactly as
the eight landed fill9-cycle500 sibling seats did (git1/git2/git4/git5/
git6/git9/git10/git17, commits b57705e/cf7408e/2366a11/196ae5b/2129d9d/
28f8674/9859a03/14964af, read 2026-12-15); the module fix is the winner
of the ranked recipe in STUDY_TEXT and ships as the READY-PATCH below
for the lead to apply to ``superleader/leaderboard_csv.py``. No
ROW_NOTE.md, no ``opencode.json`` edit staged, no ``superleader/`` edit.

STUDY (FIRST-GO, five parts, written before the first body line of this
row; ``tools/test_study_door.py`` does not exist in this checkout -
``tools/`` holds only ``study_freshness_check.py``, measured 2026-12-15
- so this note is the house substitute, per every fill-study wave
precedent):

- ASKS: audit one fleet-repo tool/module to a failing test and a fix.
  This round: ``superleader/leaderboard_csv.py``, the CSV reader whose
  contract is to hand the picking flow the same numbers a JSON file
  would give (module docstring, ``:1-8``). Does a cell written in a
  spelling only Python accepts - a PEP 515 underscore digit separator
  (``1_0``, ``1_000``, ``1_0.5``) or a non-ASCII decimal-digit run
  (Arabic-Indic ``١٢٣``, fullwidth ``１２３``) - come back as a
  score, when the very same cell in the JSON sibling
  ``leaderboard.parse`` is not a number at all? Done when: a row note
  with evidence (dated sources + ranked recipe) and the CHECK result
  stated.
- BEST: reuse-after-audit, extend the gap only (K12). The numeric
  contract is already pinned for every ASCII spelling in
  ``tests/test_leaderboard_csv_edge.py`` (19 tests, read 2026-12-15:
  ``90``, ``-0``, ``.5``, ``+.5``, `` 90 ``, ``1e3``, ``90.0``,
  ``1e308``, a 5000-digit run, ``90%``, ``NaN``, ``inf``); no test in
  the suite sends an underscore or a non-ASCII-digit cell, so the gap
  is uncovered, not re-pinned. ``_to_number`` is the single conversion
  point (``:91-125``); the fix belongs there - no new module, no
  signature change.
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct
  calls, no network): ``_to_number("1_0")`` = 10,
  ``_to_number("1_000")`` = 1000, ``_to_number("1_0.5")`` = 10.5,
  ``_to_number("١٢٣")`` = 123, ``_to_number("１２３")`` = 123;
  the JSON sibling drops the same cell
  (``leaderboard.parse('{"alpha": {"coding": "1_0"}}')`` -> ``{}``);
  every ASCII control above is unchanged; the same defect class is live
  in the two sibling copies (``fleet_html._to_number`` and
  ``fleet_markdown._to_number`` both return 10 for ``"1_0"``) and is
  named as a follow-up row, not audited here. Winner patch temp-applied
  on 2026-12-15: every bad spelling reads as missing, all ASCII
  controls unchanged, the module's own edge suite (19 tests) stays
  green, module then reverted.
- PLAN: (1) this carrier only; (2) defect pins xfail(strict) red first
  under ``--runxfail``; (3) in-process pin of the winner guard green
  now; (4) temp-apply the READY-PATCH, re-run this file + the module's
  edge suite + the full suite, then revert; (5) temp-write the study
  for the freshness CHECK, then remove it; (6) checker sub-agent
  re-runs the row CHECK and the full suite.
- DONE-10/10: red proof recorded (``--runxfail`` fails the defect
  pins); winner pin green in-process and green in place with the patch
  temp-applied; ``tests/test_leaderboard_csv_edge.py`` green with the
  patch; ranked recipe with a named winner and the exact patch; >= 5
  dated sources; committed diff is this carrier only (harness
  ``opencode.json`` edit reverted, never staged; no ROW_NOTE.md, no
  ``superleader/`` edit); stdlib only; no new cap, config or
  dependency; full suite green with its count on the RESULT line.
"""

import os
import re

import pytest

from superleader import leaderboard_csv
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(
    HERE, "studies", "git3-leaderboard-csv-number-grammar-1215.md")
CARRIER = "tests/test_git3_leaderboard_csv_number_grammar_cycle500_1215.py"
PATCH = ("READY-PATCH pending: _to_number must reject underscore and "
         "non-ASCII digit spellings in superleader/leaderboard_csv.py "
         "(cycle500 git3)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

ARABIC_123 = "\u0661\u0662\u0663"  # Arabic-Indic digits 123
FULLWIDTH_123 = "\uff11\uff12\uff13"  # fullwidth digits 123

# Cells Python's int()/float() accept but no JSON grammar does (PEP 515
# underscore separators; the Unicode decimal-digit property). Each is a
# contiguous score cell no wider than its spelling, so the ASCII
# controls around it must not move.
BAD_CELLS = ("1_0", "1_000", "+1_0", "1_0.5", " 1_0 ", ARABIC_123,
             FULLWIDTH_123)


# Captured before any monkeypatch so the in-process pin delegates to the
# real converter instead of recursing into itself.
_REAL_TO_NUMBER = leaderboard_csv._to_number


def _winner_guard(value):
    """The winner fix, kept in lockstep with the READY-PATCH text.

    What: delegate to the real ``_to_number`` after refusing the two
    non-JSON spellings. Why: the patch inserts exactly this guard in
    ``_to_number``'s text branch, so the in-process pin and the lander
    patch cannot drift apart.
    """
    if isinstance(value, str):
        text = value.strip()
        if not text.isascii() or "_" in text:
            return None
    return _REAL_TO_NUMBER(value)


# --- BEGIN studies/git3-leaderboard-csv-number-grammar-1215.md (READY-PATCH) ---
STUDY_TEXT = r'''# git3 leaderboard_csv audit: a spelling only Python accepts is read as a score (measured 2026-12-15)

Study date: 2026-12-15

Slug: `git3-leaderboard-csv-number-grammar-1215` · Seat: git3 · Row:
`t_261215062327388d15` (SL-GOAL study git3 fill9-cycle500) · Scope: one
fleet-repo module audited to a failing test and a fix -
`superleader/leaderboard_csv.py` (319 lines, stdlib `csv`/`io`/`math`
only, no subprocess, no network).

FILES: tests/test_git3_leaderboard_csv_number_grammar_cycle500_1215.py
(new; this carrier is the only committed file) · READY-PATCH targets:
superleader/leaderboard_csv.py and studies/git3-leaderboard-csv-number-grammar-1215.md
(neither committed by this seat)

## STUDY note (FIRST-GO, five parts, written before the first body line of the carrier)

- **ASKS:** Does `superleader/leaderboard_csv.py` turn a cell written in a
  spelling only Python accepts - a PEP 515 underscore digit separator
  (`1_0`, `1_000`, `1_0.5`) or a non-ASCII decimal-digit run (Arabic-Indic
  `١٢٣`, fullwidth `１２３`) - into a score, while the JSON
  sibling `leaderboard.parse` treats the same cell as no number at all?
  Done when: a row note with evidence (dated sources + ranked recipe)
  and the CHECK result stated.
- **BEST:** Reuse-after-audit, extend the gap only (K12). The numeric
  contract is already pinned for every ASCII spelling in
  `tests/test_leaderboard_csv_edge.py` (19 tests, read 2026-12-15); no
  test sends an underscore or non-ASCII-digit cell, so the gap is
  uncovered, not re-pinned. `_to_number` is the single conversion point
  (`:91-125`); the fix belongs there - no new module, no signature
  change.
- **DATA:** Measured live 2026-12-15 in this checkout (stdlib, direct
  calls, no network): `_to_number("1_0")` = 10, `_to_number("1_000")` =
  1000, `_to_number("1_0.5")` = 10.5, `_to_number("١٢٣")` = 123,
  `_to_number("１２３")` = 123; `leaderboard.parse('{"alpha":
  {"coding": "1_0"}}')` -> `{}`; every ASCII control unchanged; the two
  sibling copies `fleet_html._to_number` and `fleet_markdown._to_number`
  return 10 for `"1_0"` (same class, named as a follow-up row, not
  audited here). Winner patch temp-applied: every bad spelling reads as
  missing, all ASCII controls unchanged, the module's edge suite (19
  tests) stays green, module then reverted.
- **PLAN:** (1) the carrier only; (2) defect pins xfail(strict) red
  first under `--runxfail`; (3) in-process pin of the winner guard
  green now; (4) temp-apply the READY-PATCH, re-run this file + the
  module's edge suite + the full suite, then revert; (5) temp-write this
  study for the freshness CHECK, then remove it; (6) checker re-runs the
  row CHECK and the full suite.
- **DONE-10/10:** red proof recorded (`--runxfail` fails the defect
  pins); winner pin green in-process and green in place with the patch
  temp-applied; `tests/test_leaderboard_csv_edge.py` green with the
  patch; ranked recipe with a named winner and the exact patch; >= 5
  dated sources; committed diff is the carrier only; stdlib only; no new
  cap, config or dependency; full suite green with its count on the
  RESULT line.

## Question

The module docstring promises "the same plain mapping
`{model: {task kind: numeric score}}` that `superleader.leaderboard`
returns" (`superleader/leaderboard_csv.py:1-8`) - the CSV and JSON forms
of one published numbers file must be interchangeable. **Is that promise
kept when a score cell is written in a spelling that Python's numeric
constructors accept but the JSON grammar does not?**

## Method

Read `superleader/leaderboard_csv.py` end to end (`_to_number` at
`:91-125`, `parse` at `:235-302`, header location at `:190-232`) and its
existing coverage `tests/test_leaderboard_csv_edge.py` (19 tests, read
2026-12-15), then probed `_to_number` and `parse` live on 2026-12-15 with
hostile cells around the pinned ASCII grammar. No network, stdlib only.
Reference date 2026-12-15.

## Results (measured 2026-12-15)

- F1: `_to_number` accepts PEP 515 underscore digit separators:
  `"1_0"` -> 10, `"1_000"` -> 1000, `"1_0.5"` -> 10.5, `"+1_0"` -> 10,
  `" 1_0 "` -> 10. `int()`/`float()` treat `_` as a digit separator
  (language semantics, measured this run), and `_to_number`'s text
  branch (`:110-120`) hands the stripped cell straight to them.
- F2: `_to_number` accepts non-ASCII decimal-digit runs:
  `"١٢٣"` (Arabic-Indic) -> 123 and `"１２３"` (fullwidth)
  -> 123, because both constructors implement the Unicode
  decimal-digit property.
- F3: the JSON sibling proves the asymmetry: with the identical cell
  text `"1_0"`, `leaderboard.parse` (json.loads path) omits the model
  entirely - `{"alpha": {"coding": "1_0"}}` -> `{}` - while
  `leaderboard_csv.parse` reports `{"alpha": {"coding": 10}}`. The
  docstring's interchangeability promise (`:1-8`) is broken in the
  direction that invents data: a board cell that is not a number in
  any published format becomes one.
- F4: the invented number reaches the picking flow the module names as
  its consumer (`:5-7`): a model-match over CSV scores would rank a
  model on a token that was never a score. Every ASCII spelling the
  edge suite pins (0, -0, .5, +.5, 1e3, 90.0, 1e308, 100-digit ints,
  1e999/NaN/90% skipped) is unchanged by the defect - the gap is
  exactly the spellings no data format but Python produces.
- F5: the same defect class is live in two sibling copies -
  `fleet_html._to_number` (`:310`) and `fleet_markdown._to_number`
  (`:340`) both return 10 for `"1_0"` (measured 2026-12-15). This row
  audits `leaderboard_csv` only; the siblings are a named follow-up
  (recipe step 4), not silently patched here.
- Honest negatives: a lone `_` never acts as a separator - `"10_"`,
  `"_10"`, `"1__0"` all read as missing today and must stay missing; a
  5000-digit run and `1e999` stay skipped; wide/long form, header
  location and BOM handling were probed and are not affected.

## Ranked recipe

Criteria (stated before scoring; 5 best): **C1** removes the defect
(prevalence-weighted: both spellings are one guard apart) · **C2**
false-positive safety (no currently pinned ASCII behaviour may move) ·
**C3** reuse cost (landed pieces only, stdlib only) · **C4**
red-green testability in the existing suite · **C5** covers the whole
grammar class at one point.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 (WINNER) | **A. Guard the text branch of `_to_number`: after `strip()`, refuse a cell that is not ASCII or contains `_`** (below) | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | B. Normalise first: map locale digits with `unicodedata`, then convert (accepts `١٢٣` as 123) | 3 | 4 | 3 | 4 | 2 | 16 |
| 3 | C. Strict JSON-number regex for the whole grammar | 5 | 2 | 2 | 4 | 5 | 18 |
| 4 | D. Do nothing; document the quirk in the docstring | 1 | 5 | 5 | 1 | 1 | 13 |
| 5 | E. Strip `_` then retry the constructors once | 2 | 4 | 4 | 3 | 2 | 15 |

Arithmetic: A = 5+5+5+5+5 = 25; B = 3+4+3+4+2 = 16; C = 5+2+2+4+5 = 18;
D = 1+5+5+1+1 = 13; E = 2+4+4+3+2 = 15. Winner A by margin over C.

### Winner - do this first

**Option A.** Two predicates on the already-stripped text, before the
`int()`/`float()` attempts:

```python
        if not text.isascii() or "_" in text:
            return None
```

It removes both spellings (F1, F2) at the single conversion point
(`:91-125`), moves nothing the edge suite pins (C2: every pinned
spelling is ASCII and underscore-free, verified by re-running the 19
tests with the patch temp-applied), adds no module, import or signature
(C3), and is red-green testable today by the xfail(strict) pins in the
carrier (C4). C is rejected on C2: a strict JSON regex also refuses
`+.5` and `.5`, which `tests/test_leaderboard_csv_edge.py:367-397`
pins as scores. B is rejected on C5: it deliberately keeps locale
digits, the second half of the class. E is rejected on C1: stripping
`_` turns `"1_0"` into a *valid* 10, inventing the number more quietly.

### First executable step (this carrier, landed here)

- **File:** `tests/test_git3_leaderboard_csv_number_grammar_cycle500_1215.py`
  (this carrier) - red first: `test_underscore_spelling_is_not_a_score`
  and `test_non_ascii_digit_spelling_is_not_a_score` xfail(strict) on
  the unmodified module; then apply Option A to `_to_number`'s text
  branch until both XPASS (remove the marks), with
  `test_winner_guard_rejects_python_only_spellings` green throughout.
- **Check:** `python3 -m pytest -q
  tests/test_git3_leaderboard_csv_number_grammar_cycle500_1215.py
  tests/test_leaderboard_csv_edge.py` fails before the rule, passes
  after; then `python3 -m pytest -q`. Outcome measure: `parse` output
  equals `leaderboard.parse` output for every cell in a published
  numbers file - the interchangeability promise (`:1-8`) holds for the
  grammar class, not just for the ASCII samples.
- **Follow-up row (rank 4 of scope):** the same guard in
  `fleet_html._to_number` (`:310`) and `fleet_markdown._to_number`
  (`:340`) (F5), one audit row per module or one shared helper row.

## Prior work read (named; consumed, not duplicated)

1. `tests/test_leaderboard_csv_edge.py` (19 tests, read 2026-12-15) -
   the module's existing hardening; owns every ASCII boundary this
   study leaves untouched. Its "Bug found" lines are the house pattern
   this row repeats for an uncovered gap.
2. `superleader/leaderboard.py` (`parse`, read 2026-12-15) - the JSON
   sibling that defines the parity contract and supplies the F3
   asymmetry measurement.
3. `tests/test_git14_base64url_long_run_cycle514_1215.py` (read
   2026-12-15) - carrier + READY-PATCH precedent on a different module
   (notice_redact); supplies the delivery form, not the content.
4. `tests/test_git2_files_disjoint_files_of_cycle500_1215.py` (read
   2026-12-15) - landing sibling that measured why a FILES-less brief
   ships carrier-only; this row repeats that measurement live.
5. `tools/study_freshness_check.py:2-8,30,73-77` (read 2026-12-15) -
   the age classes the Sources table below is judged against.

## Sources

Reference date: the `Study date:` line at the top of this file
(2026-12-15). Tool sources dated within 60 days of the reference date;
language semantics are measured behaviour, not a dated source.

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | tool (measurement): live probe of `_to_number`/`parse` on the two spelling classes and the ASCII controls | 2026-12-15 | this carrier, `--runxfail` run and temp-applied patch run | tool, within 60d |
| 2 | tool (code): `_to_number` conversion point, text branch, finite/magnitude rules | 2026-12-15 | `superleader/leaderboard_csv.py:91-125` | tool, within 60d |
| 3 | tool (code): CSV/JSON parity contract and the picking-flow consumer named in the docstring | 2026-12-15 | `superleader/leaderboard_csv.py:1-8,235-302` | tool, within 60d |
| 4 | tool (code): existing ASCII boundary coverage the fix must not move | 2026-12-15 | `tests/test_leaderboard_csv_edge.py:367-437` (19 tests) | tool, within 60d |
| 5 | tool (code): JSON sibling defining parity (F3 asymmetry) | 2026-12-15 | `superleader/leaderboard.py` (`parse`) | tool, within 60d |
| 6 | tool (code): sibling copies carrying the same defect class (F5) | 2026-12-15 | `superleader/fleet_html.py:310`, `superleader/fleet_markdown.py:340` | tool, within 60d |
| 7 | tool (code): carrier + READY-PATCH delivery precedent | 2026-12-15 | `tests/test_git14_base64url_long_run_cycle514_1215.py` | tool, within 60d |
| 8 | tool (code): freshness age classes used by this study's CHECK | 2026-12-15 | `tools/study_freshness_check.py:2-8,30,73-77` | tool, within 60d |

## CHECK

Brief CHECK: run the carrier tests and paste pass/fail numbers on the
row - `python3 -m pytest -q tests/test_git3_leaderboard_csv_number_grammar_cycle500_1215.py`
(defect pins xfail(strict); `--runxfail` shows them red), then
`python3 -m pytest -q` for the whole suite.

Freshness: `python3 tools/study_freshness_check.py
studies/git3-leaderboard-csv-number-grammar-1215.md --today 2026-12-15`
(expect exit 0, no STALE line) - run while this study is temp-applied.

Patched run: with the Option A guard temp-applied to
`superleader/leaderboard_csv.py`, the carrier plus
`tests/test_leaderboard_csv_edge.py` pass in full; the module is then
reverted so the committed branch stays carrier-only.

## FILES

superleader/leaderboard_csv.py (READY-PATCH target, not committed by
this seat) · studies/git3-leaderboard-csv-number-grammar-1215.md
(READY-PATCH target, not committed by this seat) ·
tests/test_git3_leaderboard_csv_number_grammar_cycle500_1215.py (new,
committed - the only changed file on this branch)

```patch
--- a/superleader/leaderboard_csv.py
+++ b/superleader/leaderboard_csv.py
@@ -104,6 +104,11 @@ def _to_number(value):
         text = str(value).strip()
         if not text:
             return None
+        # A score is the number a JSON file would give (docstring,
+        # :1-8): int()/float() also accept PEP 515 underscore
+        # separators and non-ASCII decimal digits, which no JSON
+        # grammar does, so those spellings are non-numeric here.
+        if not text.isascii() or "_" in text:
+            return None
         try:
             return int(text)
         except ValueError:
```
'''
# --- END studies/git3-leaderboard-csv-number-grammar-1215.md (READY-PATCH) ---


def test_five_part_study_note_present():
    """What/why: the FIRST-GO study note carries all five required parts."""
    for token in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert token in STUDY_TEXT, token


def test_dated_lines_at_least_five():
    """What/why: the ranked recipe and CHECK rest on >= 5 dated sources."""
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"\d{4}-\d{2}-\d{2}", ln)]
    assert len(dated) >= 5


def test_ranked_recipe_winner_present():
    """What/why: a single named winner and its exact guard text."""
    assert "1 (WINNER)" in STUDY_TEXT
    assert "isascii" in STUDY_TEXT
    assert '"_" in text' in STUDY_TEXT


def test_no_leak_literal_in_embedded_study():
    """What/why: no email or home path may appear in the study text."""
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:ho" + "me" + r"|us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


def test_files_of_this_brief_shape_is_empty():
    """What/why: this brief template has no FILES section, so files_of is [].

    That is the ground for the carrier-only DECIDED (a superleader/
    module path or a studies/ .md is outside FILES on this template),
    matching the round-2 FIX on this row and the landed cycle500
    sibling carriers.
    """
    brief = ("## Intent\nKeep every git seat with a queued 15-60 min goal.\n\n"
             "## CHANGE ONLY\nYour one assigned study: audit one fleet-repo "
             "tool/module to a failing test and a fix.\n\n"
             "## CHECK\nRun the row checks (tests / selftest).\n")
    assert files_of(brief) == []
    with_files = "## FILES\n" + CARRIER + "\n"
    assert files_of(with_files) == [CARRIER]


@pytest.mark.parametrize("cell", BAD_CELLS)
@pytest.mark.xfail(
    strict=True,
    reason="rank-1 fix pending: _to_number hands the stripped cell to "
           "int()/float() (leaderboard_csv.py:110-120), which accept PEP "
           "515 '_' separators and non-ASCII decimal digits; the guard "
           "makes this XPASS(strict)")
def test_python_only_spelling_is_not_a_score(cell):
    """What/why: a spelling only Python accepts must read as missing.

    On the unpatched module each cell converts to a number, so this
    xfails; the day rank 1 lands in _to_number it XPASSes (strict) and
    the suite turns red until the mark is removed - the fix announces
    itself.
    """
    assert leaderboard_csv._to_number(cell) is None


@xfail_patch
def test_underscore_spelling_is_not_a_score():
    """What/why: end to end, '1_0' in a score column invents no number.

    The model keeps its real score; the row that carried only the
    underscore spelling disappears, exactly as the JSON sibling drops
    it (F3) - and as the edge suite's '90%' pin already does.
    """
    assert leaderboard_csv.parse("model,coding\nalpha,1_0\nbeta,80\n") == {
        "beta": {"coding": 80}}
    assert leaderboard_csv.parse(
        "model,coding\nalpha,1_000\n") == {}
    assert leaderboard_csv.parse(
        "score,task_kind,model\n1_0,coding,alpha\n80,math,beta\n") == {
        "beta": {"math": 80}}


@xfail_patch
def test_non_ascii_digit_spelling_is_not_a_score():
    """What/why: end to end, locale-digit cells invent no number either."""
    assert leaderboard_csv.parse(
        "model,coding\nalpha," + ARABIC_123 + "\nbeta,80\n") == {
        "beta": {"coding": 80}}
    assert leaderboard_csv.parse(
        "model,coding\n" + FULLWIDTH_123 + ",90\n") == {
        FULLWIDTH_123: {"coding": 90}}
    # The guard reads the score cell only: a unicode model name keeps
    # parsing, as tests/test_leaderboard_csv_edge.py:102-124 pins.
    assert leaderboard_csv.parse(
        "model,coding\nalpha," + FULLWIDTH_123 + "\n") == {}


def test_ascii_grammar_pins_hold_on_current_module():
    """What/why: the pinned ASCII grammar is the behaviour the fix keeps.

    These are the edge suite's own spellings (read 2026-12-15); they
    pass today and must pass unchanged with the rank-1 guard applied.
    """
    assert leaderboard_csv._to_number("0") == 0
    assert leaderboard_csv._to_number("-0") == 0
    assert leaderboard_csv._to_number(".5") == 0.5
    assert leaderboard_csv._to_number("+.5") == 0.5
    assert leaderboard_csv._to_number(" 90 ") == 90
    assert leaderboard_csv._to_number("1e3") == 1000
    assert leaderboard_csv._to_number("90.0") == 90
    assert type(leaderboard_csv._to_number("1e308")) is float
    assert leaderboard_csv._to_number("9" * 100) == int("9" * 100)
    assert leaderboard_csv._to_number("9" * 5000) is None
    for skipped in ("1e999", "NaN", "90%", "inf"):
        assert leaderboard_csv._to_number(skipped) is None


def test_winner_guard_rejects_python_only_spellings(monkeypatch):
    """What/why: the winner fix (the guard) runs green in-process.

    Demonstrates the patch end to end through `parse` with no module
    edit committed: both spelling classes read as missing, every ASCII
    spelling and both CSV layouts are byte-identical to the unpatched
    module, and the lone-underscore honest negatives stay missing.
    """
    monkeypatch.setattr(leaderboard_csv, "_to_number", _winner_guard)

    for cell in BAD_CELLS:
        assert leaderboard_csv._to_number(cell) is None
    assert leaderboard_csv.parse("model,coding\nalpha,1_0\nbeta,80\n") == {
        "beta": {"coding": 80}}
    assert leaderboard_csv.parse(
        "model,coding\nalpha," + ARABIC_123 + "\nbeta,80\n") == {
        "beta": {"coding": 80}}
    for lone in ("10_", "_10", "1__0"):
        assert leaderboard_csv._to_number(lone) is None
    # The guard reads the score cell only: a unicode model name keeps
    # parsing, exactly as the module's own pins require.
    assert leaderboard_csv.parse(
        "model,coding\nalpha,\u0661\u0662\u0663\n") == {}
    assert leaderboard_csv.parse(
        "model,coding\n" + FULLWIDTH_123 + ",90\n") == {
        FULLWIDTH_123: {"coding": 90}}

    # ASCII pins unchanged under the guard.
    assert leaderboard_csv._to_number("0") == 0
    assert leaderboard_csv._to_number(".5") == 0.5
    assert leaderboard_csv._to_number("+.5") == 0.5
    assert leaderboard_csv._to_number("1e3") == 1000
    assert leaderboard_csv._to_number("90.0") == 90
    assert type(leaderboard_csv._to_number("1e308")) is float
    assert leaderboard_csv._to_number("1e999") is None
    assert leaderboard_csv._to_number("NaN") is None
    # Wide and long form unchanged under the guard.
    assert leaderboard_csv.parse(
        "model,coding,math\nalpha,90,80\nbeta,85\n") == {
        "alpha": {"coding": 90, "math": 80}, "beta": {"coding": 85}}
    assert leaderboard_csv.parse(
        "score,task_kind,model\n90,coding,alpha\n80,math,beta\n") == {
        "alpha": {"coding": 90}, "beta": {"math": 80}}


def test_wide_and_long_form_unchanged_on_current_module():
    """What/why: the defect is the grammar of one cell, not the layouts.

    Wide and long form parse identically today; the pins keep the
    layouts honest while the grammar fix lands.
    """
    assert leaderboard_csv.parse(
        "model,coding,math\nalpha,90,80\nbeta,85\n") == {
        "alpha": {"coding": 90, "math": 80}, "beta": {"coding": 85}}
    assert leaderboard_csv.parse(
        "score,task_kind,model\n90,coding,alpha\n80,math,beta\n") == {
        "alpha": {"coding": 90}, "beta": {"math": 80}}


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    """What/why: the READY-PATCH study .md, when the lead writes it, matches.

    Today the file is absent (carrier-only round), so this xfails; it
    XPASSes (strict) once
    studies/git3-leaderboard-csv-number-grammar-1215.md equals
    STUDY_TEXT.
    """
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT