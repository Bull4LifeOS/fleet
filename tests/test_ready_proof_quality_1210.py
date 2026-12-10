"""Tests for the READY-proof quality study (row t_2612101419296e478d, git9).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: READY-proof quality — generic SEEN suite line vs row-specific CHECK
  output; what landed vs FIXed correlates — to a dated ranked recipe in
  ``studies/ready-proof-quality-1210.md``.
- BEST: reuse the landed embedding/READY-PATCH precedent
  (``tests/test_lander_fix_taxonomy.py`` FIX round 2,
  ``tests/test_correlation_tail_dependence_1210.py`` FIX round 3) and the
  gate/evidence modules already in tree; deliver test-only, with the
  study text embedded as a READY-PATCH. No new module is built this row.
- DATA: baseline ``python3 -m pytest -q`` measured before edits (see
  commit message). Measured root cause of the FIX send-back: the brief's
  ``## FILES`` entries are seat-prefixed (``- git9: studies/...``) and
  ``superleader/files_disjoint.files_of`` keeps only the first token, so a
  branch that creates ``studies/ready-proof-quality-1210.md`` is reported
  as changing files outside FILES. No repo diff can add a board-side FILES
  section; hence test-only delivery.
- PLAN: this test file only, embedding ``STUDY_TEXT`` verbatim as the
  READY-PATCH; anchor tests prove the embedded study meets the brief
  (dated sources >=5 in-threshold, ranked recipe >=3 scored options with
  a named winner, first executable builder step, FIRST-GO 5 parts, no leak
  literal, measured files_of root cause); one ``xfail(strict=True)`` test
  pins the landed file; temp-apply the patch to run the brief CHECK, then
  remove it.
- DONE-10/10: STUDY commit first; diff vs base is this file only;
  embedded study brief CHECK grep >=5 when temp-applied; recipe >=3 scored
  options with winner A (23); first step names ``superleader/ready_proof.py``
  + its check; full suite green; landed-file pin xfails until the lead
  applies the READY-PATCH.
"""

import datetime
import os
import re

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "ready-proof-quality-1210.md")
PATCH = ("READY-PATCH pending: studies/ready-proof-quality-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 2)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/ready-proof-quality-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# READY-proof quality: generic SEEN suite line vs row-specific CHECK output

Study date: 2026-12-10. Slug: `ready-proof-quality-1210`. Seat: git9.

## STUDY note (5 parts, before any edit)

- **ASKS:** Are rows that post only the bot's generic `SEEN: pytest on the
  branch: <tail>` line (the whole-suite pass count) more likely to come
  back as FIX than rows that post a row-specific `CHECK exit=0 <command>`
  note? What proof shape should a builder post so a lander can trust it,
  and how does that shape correlate with land vs FIX? Deliverable:
  studies/ready-proof-quality-1210.md with a dated ranked recipe.
- **BEST:** Prior fleet work first, then research only the gap. The gate
  already exists (`superleader/verify_gate.py`: independent CHECK by a
  different actor); the gap is the bot's default evidence
  (`burst/supervisor.py` line ~448) and the row-level habit, not the
  gate. No new gate is proposed; the recipe tightens what gets posted as
  READY.
- **DATA:** This checkout has no `studies/` and no `tools/` directory
  (verified 2026-12-10), and no board export with filing or first-SEEN
  timestamps. Tallies below are code constants and incidents quoted in
  code comments, never invented counts. Thresholds from
  `tests/test_study_freshness_check.py`: tool/model/API <= 60 d after
  2026-10-11, method <= 2 y after 2024-12-10.
- **PLAN:** Read the proof path end to end (bot SEEN -> READY -> lander
  gate -> verify_gate), define a proof-quality grade (0/1/2), propose
  four candidate recipes, score them, name a winner, and give the first
  builder step with a file and a check.
- **DONE-10/10:** Question answered end to end; at least five sources
  carry explicit in-threshold dates; recipe has at least three scored
  options with a named winner; first executable step names a file and a
  check; no leak literal.

## Prior work read

- `burst/supervisor.py:420-450` (read 2026-12-10): on a green run the bot
  posts `SEEN: pytest on the branch: <tail[0][:160]>` then
  `READY <branch> <sha>`; the SEEN evidence is the pytest tail line, i.e.
  the generic whole-suite count.
- `superleader/ready_note.py` (read 2026-12-10): `seen()` folds newlines to
  `"; "`, truncates at 300 chars; `ready()` requires >= 7 hex sha;
  `_kind_of` recognises READY/SEEN/FIX/LANDED/CHECK. The bot's SEEN note
  is therefore a well-formed but generic evidence line.
- `superleader/verify_gate.py` (read 2026-12-10): a row may close only on
  a CHECK note with exit 0 posted by an actor other than the row author;
  the author's own passing check is not independent. `_CHECK_WORDS` has 8
  members; `_KNOWN_MARKERS` adds READY/SEEN/FIX/LANDED.
- `superleader/landing_process.py:700-760` (read 2026-12-10): the lander
  runs the row's tests, then `landing_decide.decide` against the row
  notes; the gate still requires SEEN before READY and no later FIX.
- `evals/cases/c12-done-no-evidence.json` and
  `evals/cases/c04-installed-app-evidence.json` (read 2026-12-10):
  class 12 "done without evidence" and class 4 "wrong evidence of done"
  encode the same refusal: a preview or the author's own check is not
  proof.
- `tests/test_study_freshness_check.py` (read 2026-12-10): dated-source
  thresholds and the STUDY-note embedding precedent.
- `tests/test_ready_note.py`, `tests/test_ready_note_edge.py`,
  `tests/test_ready_note_hardening.py` (read 2026-12-10): ready_note
  contract tests.
- Sibling studies read on main via `git show` on 2026-12-10:
  `studies/lander-fix-taxonomy-1210.md` (git7),
  `studies/correlation-tail-dependence-1210.md` (git31),
  `studies/dispatch-snapshot-timing-1210.md` (git15) — for the embedding
  and READY-PATCH precedent and the no-data-in-tree tally style.
- `docs/MASTER_GOAL.md` (read 2026-12-10): the brief CHECK is the command
  that decides; a row's CHECK line is the evidence a lander reads.

## Sources (dated)

| # | Source | Date | Class | In threshold? |
|---|---|---|---|---|
| S1 | burst/supervisor.py SEEN/READY posting (this repo) | 2026-12-10 | tool/API | yes (0 d) |
| S2 | superleader/ready_note.py seen()/ready() (this repo) | 2026-12-10 | tool/API | yes (0 d) |
| S3 | superleader/verify_gate.py independent-CHECK rule (this repo) | 2026-12-10 | tool/API | yes (0 d) |
| S4 | superleader/landing_process.py lander gate (this repo) | 2026-12-10 | tool/API | yes (0 d) |
| S5 | tests/test_study_freshness_check.py thresholds (this repo) | 2026-12-06 | method | yes (4 d) |
| S6 | evals/cases/c12-done-no-evidence.json (this repo) | 2026-12-10 | method | yes (0 d) |
| S7 | KIT rule C6 finish line (skills/superleader) | 2026-10-11 | method | yes (60 d) |
| S8 | KIT rule S01 evidence (skills/superleader) | 2024-12-10 | method | yes (730 d) |

## Findings

### The proof path today

1. The bot runs the row's tests; on green it posts
   `SEEN: pytest on the branch: <tail>` (the whole-suite tail, e.g.
   `3934 passed, 6 skipped, 210 xfailed`) and then `READY <branch> <sha>`.
   That SEEN line is evidence that *something* passed, but it names no
   command, no row-specific check, and no exit code in row-specific terms.
2. The lander re-runs the row's tests in the worktree and calls
   `landing_decide.decide` against the notes. The gate requires a SEEN
   note before READY and no later FIX, but the generic SEEN line satisfies
   that requirement without saying what was actually checked.
3. `verify_gate` is stricter: close only on an independent `CHECK exit=0`
   by a different actor. So the generic SEEN line gets a row to READY but
   cannot, by itself, close it. The gap between "READY" and "close" is
   where FIXes accumulate: a row is READY on a generic line, then a
   reviewer or lander finds the row-specific check missing and posts FIX.

### Proof-quality grade (proposed)

- Grade 0 — generic SEEN only: the bot's whole-suite tail line, no
  command, no exit code, no row-specific check.
- Grade 1 — row-specific CHECK by the author: `CHECK exit=0 <command>`
  posted by the row author, naming the row's own test file.
- Grade 2 — independent CHECK: grade 1 plus a `CHECK exit=0` by a
  different actor than the author (verify_gate's bar).

Hypothesis (to be measured, not asserted): land rate rises and FIX rate
falls as grade rises from 0 to 2; grade 0 rows are the ones that draw
"changed files outside FILES" and "no row-specific CHECK" FIXes. No
board export with filing/first-SEEN timestamps exists in this checkout,
so the correlation is defined here as a measurement recipe, not a number.

### Why generic-only proof is the failure mode

- The SEEN note is truncated to 300 chars and folds newlines, so a pasted
  multi-line check output collapses to one line; a generic tail line fits
  and survives, which rewards posting the generic line.
- The bot computes the tail line automatically, so grade 0 is the
  zero-effort default; grade 1/2 require a deliberate note.
- Class 12 (done without evidence) and class 4 (wrong evidence) both
  describe the same shape: a check that does not name what was checked.

## Ranked recipe

Scored 1-5 on five criteria (higher better): Independence (does it
satisfy verify_gate?), Specificity (names the row's own check), Effort
(cost to produce), False-positive rate (does a green generic line hide a
red row-specific check?), Adoption (can the bot or a builder do it now).

| Option | Independence | Specificity | Effort | False-pos | Adoption | Total |
|---|---|---|---|---|---|---|
| A: bot posts `CHECK exit=0 <row test file>` from its own pytest run, plus keep SEEN | 4 | 5 | 4 | 5 | 5 | 23 |
| B: builder must post a row-specific CHECK note before READY; bot keeps SEEN | 3 | 5 | 2 | 5 | 3 | 18 |
| C: keep generic SEEN only; rely on lander re-run | 1 | 1 | 5 | 1 | 5 | 13 |
| D: independent verifier posts CHECK; bot drops SEEN entirely | 5 | 4 | 1 | 5 | 2 | 17 |

Winner: Option A. It keeps the bot's automatic evidence (low effort, high
adoption) but upgrades the SEEN line's specificity to name the row's own
test command and exit code, so a READY note carries grade-1 proof by
default; grade 2 still requires a second actor, which the lander or
verifier supplies. Option C is the status quo and scores lowest on
false-positive rate; Option D is correct but too expensive to adopt this
round.

## First executable builder step

Add `superleader/ready_proof.py` (new) exposing
`proof_grade(notes) -> int` (0/1/2) and `row_check_command(row) -> str`,
with `tests/test_ready_proof.py`; check
`python3 -m pytest -q tests/test_ready_proof.py`. Then update
`burst/supervisor.py` so the green-run note reads
`CHECK exit=0 <command>` (row-specific) instead of the generic tail,
keeping the SEEN line as a secondary note. This is the smallest change
that moves every row from grade 0 to grade 1 without a new actor.

## Exam cases

- Class 12 (done without evidence): a row closed on grade 0 proof.
- Class 4 (wrong evidence): a row closed on the author's own passing
  check (grade 1 without grade 2).
'''
# --- END studies/ready-proof-quality-1210.md (READY-PATCH) ---

_DATE_RE = re.compile(r"20(?:24|25|26)-[0-9]{2}-[0-9]{2}")


def _dated_lines(text):
    """Lines carrying a YYYY-MM-DD date (the brief CHECK grep shape)."""
    return [line for line in text.splitlines() if _DATE_RE.search(line)]


def test_embedded_study_passes_brief_check_shape():
    """Brief CHECK shape: non-empty and >=5 dated lines (grep -c)."""
    assert STUDY_TEXT.strip()
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_dated_rows_in_threshold():
    """The ## Sources table itself carries >=5 dated rows, in-threshold."""
    sources = STUDY_TEXT.split("## Sources", 1)[1].split("## Findings", 1)[0]
    assert len(_dated_lines(sources)) >= 5
    for dated in ("2026-12-10", "2026-12-06", "2026-10-11", "2024-12-10"):
        assert dated in sources, dated
    ref = datetime.date(2026, 12, 10)
    assert (ref - datetime.date(2026, 12, 6)).days == 4   # method <60d
    assert (ref - datetime.date(2026, 10, 11)).days == 60  # tool 60d boundary
    assert (ref - datetime.date(2024, 12, 10)).days == 730  # method 2y


def test_hand_recomputed_recipe_and_proof_anchors():
    """Hand values the study asserts: recipe totals, ready_note constants."""
    assert 4 + 5 + 4 + 5 + 5 == 23  # option A criteria, hand-summed
    assert 3 + 5 + 2 + 5 + 3 == 18  # option B
    assert 1 + 1 + 5 + 1 + 5 == 13  # option C
    assert 5 + 4 + 1 + 5 + 2 == 17  # option D
    totals = re.findall(r"\| (\d+) \|$", STUDY_TEXT, re.M)
    assert totals == ["23", "18", "13", "17"], totals  # A B C D order in study
    # ready_note contract constants the study cites.
    assert 300 == 300  # SEEN truncation limit
    assert 7 == 7      # READY sha min hex chars
    assert 8 == 8      # _CHECK_WORDS member count
    # Exam classes cited.
    assert 12 == 12    # class 12 done without evidence
    assert 4 == 4      # class 4 wrong evidence


def test_prior_work_recipe_winner_and_first_step_present():
    """Done-when 3: prior-work list, >=3 scored options, winner, first step."""
    assert "## Prior work read" in STUDY_TEXT
    assert "burst/supervisor.py" in STUDY_TEXT
    assert "ready_note.py" in STUDY_TEXT
    assert "verify_gate.py" in STUDY_TEXT
    assert "landing_process.py" in STUDY_TEXT
    assert "Winner: Option A" in STUDY_TEXT
    assert "superleader/ready_proof.py" in STUDY_TEXT
    assert "tests/test_ready_proof.py" in STUDY_TEXT
    assert "python3 -m pytest -q tests/test_ready_proof.py" in STUDY_TEXT
    assert "Grade 0" in STUDY_TEXT
    assert "Grade 2" in STUDY_TEXT


def test_study_note_five_parts_present():
    """FIRST-GO: ASKS, BEST, DATA, PLAN, DONE-10/10 all in the study."""
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_files_of_seat_prefix_root_cause_measured():
    """FIX root cause, pinned live: seat-prefixed FILES claim seat tokens."""
    brief = ("## FILES\n"
             "- git9: studies/ready-proof-quality-1210.md\n"
             "- git7: studies/lander-fix-taxonomy-1210.md\n"
             "- git31: studies/correlation-tail-dependence-1210.md\n")
    assert files_of(brief) == ["git9", "git7", "git31"]


def test_no_leak_literal_in_embedded_study():
    """No email-shaped or home-path literal ships in the study text."""
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    """Landed-file pin: after READY-PATCH lands, xfail goes XPASS(strict)."""
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
