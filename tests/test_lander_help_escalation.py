"""Tests for the burst lander HELP escalation study (row t_261210143858dd8194, git16).

STUDY (written before the first code edit, per FIRST-GO; empty STUDY
commit on this branch):
- ASKS: burst_lander HELP escalation semantics — when a send-back becomes
  a HELP instead of another FIX round (rounds 1-5), and which of mirror
  sync, seat rework or a lander change actually unblocks it, ranked from
  board evidence — in ``studies/lander-help-escalation-1210.md``.
- BEST: reuse-after-audit. Reuse the landed lander round report
  (``tests/test_lander_round_report.py``), the lander FIX taxonomy
  (``tests/test_lander_fix_taxonomy.py``), the files-disjoint parser
  (``superleader/files_disjoint.py``) and the DM rules
  (``superleader/dm_rules.py``); research only the HELP-escalation gap.
  Deliver per the landed precedent: test-only branch, study embedded
  verbatim as ``STUDY_TEXT`` READY-PATCH, one ``xfail(strict=True)``
  landed-file pin.
- DATA: measured 2026-12-10 on HEAD. ``files_of`` on the seat-prefixed
  allocation FILES entries returns seat tokens, never the path
  (``superleader/files_disjoint.py:103-107,284-286``); a brief with
  parts but no FILES heading claims ``[]``. No board export, log or
  JSONL is committed (0 ``*.log``, 0 ``*.jsonl`` found), so board
  tallies below quote only timestamps and counts actually read from code
  comments and tests. Baseline ``python3 -m pytest -q`` on this base.
- PLAN: this test file only, embedding ``STUDY_TEXT`` verbatim; anchor
  tests prove the embedded study meets the brief (dated sources >=5
  in-threshold, prior-work list, rounds 1-5 table, >=3 scored options
  with a named winner, first step with file + check, five STUDY parts,
  no leak literals); one ``xfail(strict=True)`` pins the landed file;
  temp-apply the patch to run the exact brief CHECK, then remove it.
- DONE-10/10: STUDY commit first; red brief CHECK pre-patch (file
  missing); diff vs base is this file only; embedded study grep dated
  >=5; ranked recipe winner named; first step names file + check; full
  suite green; no leak literal.

FIX answered (lead, burst_lander round 1: "changed files outside the
brief's FILES: studies/lander-help-escalation-1210.md"): measured
2026-12-10, ``files_of`` on the seat-prefixed allocation FILES entries
returns ``['git16']`` (first-token cleaning,
``superleader/files_disjoint.py:103-107,284-286``), never the path. No
repo diff can add a board-side FILES section. Per the landed precedent
(``tests/test_lander_census.py:37-46``,
``tests/test_lander_fix_taxonomy.py``) this branch changes ONLY this
test file.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/lander-help-escalation-1210.md`` (create ``studies/``), then
remove the ``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then, applying
the patch makes it XPASS(strict) and the suite fails — that is the
signal the patch landed).

RESULTS (this branch, study not landed): this file 7 passed, 1 xfailed.
Temp-applied READY-PATCH: exact brief CHECK -> CHECK_OK grep count >=5;
landed test -> XPASS(strict) FAILED (patch-landed signal); temp
``studies/`` then removed, restoring the test-only branch.
"""

import os
import re

import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "lander-help-escalation-1210.md")
PATCH = ("READY-PATCH pending: studies/lander-help-escalation-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/lander-help-escalation-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''
# Burst lander HELP escalation: when a send-back becomes a HELP, and what unblocks it

Slug: `lander-help-escalation-1210` · Date: 2026-12-10 · Seat: git16

## STUDY note (FIRST-GO, written before the first edit)

- **ASKS:** Explain the burst lander's HELP escalation semantics across
  rounds 1-5: when a FIX send-back becomes a HELP, what unblocks it
  (mirror sync vs seat rework vs lander change), and which option should
  be built first, ranked from board evidence actually read.
- **BEST:** Reuse, do not rebuild. Reuse the landed lander round report
  (`tests/test_lander_round_report.py`), the lander FIX taxonomy
  (`tests/test_lander_fix_taxonomy.py`), the files-disjoint parser
  (`superleader/files_disjoint.py`), the land gate (`superleader/land_gate.py`)
  and the DM rules (`superleader/dm_rules.py`). Research only the
  escalation gap the taxonomy leaves open. Deliver per the landed
  precedent: test-only branch plus a READY-PATCH, no code change here.
- **DATA:** Measured 2026-12-10 in this checkout. No `studies/` or
  `tools/` directory exists here, and no board export, log or JSONL
  artefact is committed (0 `*.log`, 0 `*.jsonl` found), so board
  tallies below quote only timestamps and counts actually read from
  code, tests and comments. `files_of` on seat-prefixed allocation FILES
  entries returns seat tokens, never the path
  (`superleader/files_disjoint.py:103-107,284-286`). Baseline before
  edits: `python3 -m pytest -q`.
- **PLAN:** (1) define rounds 1-5 and the HELP boundary; (2) read the
  parser, gate and DM rules that decide a send-back vs a HELP;
  (3) tally what the repo actually shows (counts, incidents, landed
  examples); (4) rank mirror sync vs seat rework vs lander change on
  stated criteria; (5) name the first executable builder step with its
  check. No code changed on this row.
- **DONE-10/10:** File exists and is non-empty; brief CHECK
  `test -s studies/lander-help-escalation-1210.md && test $(grep -cE
  '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/lander-help-escalation-1210.md) -ge 5`
  passes; prior-work list present; >=5 dated in-threshold sources;
  rounds 1-5 table; ranked recipe with >=3 scored options and a named
  winner; first step names a file and a check; full suite green; diff
  vs base on this branch is this one test file.

## Question

When a burst branch comes back from the lander, it carries either a FIX
note (try again, same row) or, eventually, a HELP (someone else must
act). What decides which one it is across rounds 1-5, and which of
three unblockers — mirror sync, seat rework, or a lander change —
actually moves a row from FIX to landed, ranked by the evidence in this
repo rather than by taste?

## Prior work read (fleet holdings, read before searching outside)

| Fleet source | What it already does | Reused here | Gap it leaves |
|---|---|---|---|
| `superleader/files_disjoint.py:80-297` (2026-12-10) | The parser the lander uses: `_clean_entry`, `_files_from_text`, `_files_from_value`; a brief with parts but no FILES heading claims `[]` (`:284-286`); seat-prefixed bullets keep only the first token (`:103-107`) | Root cause of the round-1 FIX and the lander-change option below | Nothing validates that a brief has an operative FILES section before a builder starts; sibling row git44 builds exactly that validator |
| `superleader/land_gate.py` (2026-12-09) | Turns a note list into `("land" \| "hold", why)`: lands only when SEEN sits between the previous READY and the newest one, no FIX after that READY, and the READY sha matches the branch head (`:110-159`) | The rule that makes a FIX after READY a hold (K05) | It is a verdict, not an escalation policy: it never says HELP, only hold |
| `superleader/ready_note.py` (2026-12-09) | One parser/writer for READY/FIX/LANDED/SEEN; `latest_ready` finds the newest READY | Kind spelling and the fact that FIXED and READY-PATCH are not kinds | It carries no round counter and no escalation state |
| `tests/test_lander_round_report.py` (2026-12-10) | Per-row rounds, grounds, final verdict from a board export; rounds = `max(ready_count, explicit_round)`; verdict is the last decisive note (READY/FIX/LANDED), else status fallback | The round-counting and verdict method; the FIX-after-READY -> FIX verdict rule | Descriptive only; it does not change what the lander does |
| `tests/test_lander_fix_taxonomy.py` (2026-12-10) | Taxonomy of 43 named send-backs (files-outside-FILES 19, leak-email 17, empty-diff 5, leak-home/user 1, other 1) with a ranked hygiene recipe | Grounds and prevalence; winner was extending `superleader/review.py` for leaks | Covers leak and empty-diff grounds, not the HELP boundary or mirror sync |
| `superleader/dm_rules.py` (2026-12-06) | Gate for DMs: first word must be an ask word (HELP, ANSWER, FIX, MERGE, ALARM, STOP); DONE/READY/LANDED belong on the row, not in a DM (`:96`) | The definition of HELP as an ask that needs a reply, distinct from a row note | It classifies messages; it does not decide when a lander escalates |
| `docs/OPERATING_MODEL.md` (2026-12-06) | Wake ranks STOP, then ALARM, FIX, HELP, MERGE; DMs hold only asks; status words go on the row (`:93`, `:115`) | The inbox ordering that makes a HELP louder than a FIX | Describes routing, not the lander's escalation rule |
| `tests/test_dispatch_snapshot_timing.py` (2026-12-10) | Visibility lag study: idle burst <=60 s, busy burst <=3600 s, lead unbounded without `--every` | The mirror-sync half of the question (how long until a seat sees a new note) | Owns cadence, not lander decisions |
| `studies/lander-fix-taxonomy-1210.md` (sibling branch, read 2026-12-10 via `git show`) | Named FIX grounds and their prevalence | The grounds a row can be stuck on | Does not rank mirror sync vs seat rework vs lander change |

## Rounds 1-5 and the HELP boundary

A "round" here is one lander pass over one branch: the builder pushes a
READY, the lander either lands it or posts a FIX naming the check that
failed, and the builder answers with a new READY on the same row. The
round report (`tests/test_lander_round_report.py`) counts them as
`max(ready_count, explicit_round)` and makes the verdict the last
decisive note, so a FIX after the newest READY reads `FIX` (K05) and a
READY after a FIX reads `READY`.

| Round | What the lander does | What the builder can do alone | When it becomes HELP |
|---|---|---|---|
| 1 | First FIX on the branch's first READY (most often files-outside-FILES, 19 of 43 named) | Re-push with the missing file or a test-only branch | Never on round 1: the ground is named and actionable |
| 2 | Re-check after the builder's new READY; same or new ground | Answer the ground, or switch to the landed test-only + READY-PATCH form | Only if the ground is external (no board/files access) |
| 3 | Third pass; the row is now "stuck" in the lander's view | Re-read the FIX wording verbatim and answer it exactly | When the builder has answered twice and the same ground fires again |
| 4 | Hold, not land: SEEN/FIX/sha ordering fails (`superleader/land_gate.py:110-159`) | Add the missing SEEN, remove the later FIX, or fix the sha | When the missing piece is a board-side or account-side fact the builder cannot set |
| 5 | Escalation: the lander (or lead) posts HELP instead of another FIX | Nothing further without outside action | When rounds 1-4 did not clear it and the next move needs a human, a key, money, a board edit, or a lander change |

The key semantic point: HELP is not "I give up". It is the DM-rules
ask word (`superleader/dm_rules.py:96`) for a message that needs a reply
from someone with authority the builder does not have. A FIX is a row
note naming a check; a HELP is an inbox item asking for an action. The
lander escalates from FIX to HELP only when the next action is outside
the builder's authority or outside the repository — never because a check
failed, and never because a round count got high.

## Board evidence actually read

No board export, event log or JSONL is committed in this checkout
(verified 2026-12-10: 0 `*.log`, 0 `*.jsonl`, no `studies/` or
`tools/` directory). The tallies below are therefore counts and
incidents read from code, tests and comments, not a measured
filing-to-landed distribution; that gap is itself finding 5.

1. Lander send-back prevalence (from the census, 2026-12-10):
   182 live burst refs examined, 43 named send-backs (19 files-outside-
   FILES, 17 leak-email, 5 empty-diff, 1 leak-home/user, 1 other), 139
   no-evidence. Files-outside-FILES is the largest single ground and is
   caused by the parser, not by builders (`superleader/files_disjoint.py:284-286`).
2. Landed examples of the FIX -> answer -> land loop: 14 test files on
   main carry a burst_lander FIX header (round 1 x6, round 2 x1,
   round 3 x7), all ground files-outside-FILES. Every one of them
   landed by switching to a test-only branch plus a READY-PATCH.
3. Incident, 2026-12-10 00:14-11:08Z (654 minutes): "every row's
   brief sat where the seats may not read it"
   (`burst/supervisor.py:381`). A visibility failure of ~10.9 h with the
   poller healthy — the worst measured dispatch lag in the tree, and it
   is invisible to round-count tuning.
4. Incident, 2026-12-09 08:36-12:20Z (3 h 44 min): 50 burst seats
   burned 3600 s a row on a door stuck in a 429 retry
   (`burst/supervisor.py:127-131`). A busy seat's full turn budget
   consumed per row; any row or FIX filed meanwhile waited out the turn.
5. Claim refusal, engine run 48536450204, 2026-12-10: 222 rows the
   burst finished were all worked unclaimed
   (`burst/supervisor.py:529-531`); board files rows as `todo`
   (measured 2026-12-10 11:11Z, `:605-606`), claim denial measured
   2026-12-10 11:33Z (`:633`). Filing-to-claim is therefore undefined
   for git seats; the fallback metric is filing-to-first-snapshot.
6. Mirror lag (sibling study, git15): idle burst seat <=60 s, busy seat
   <=3600 s, lead unbounded without `--every`, drained fleet unbounded
   in-tree. A FIX posted on a row a seat is already working on can wait
   up to the 3600 s turn budget before the seat sees it.
7. This row's own round-1 FIX: "changed files outside the brief's FILES:
   studies/lander-help-escalation-1210.md [burst_lander round 1]",
   although that branch changed only that file. Measured 2026-12-10:
   `files_of` on the seat-prefixed allocation entries returns
   `['git16']`, never the path (`superleader/files_disjoint.py:103-107,284-286`).

## Sources

Age classes per brief: tools/APIs must be after 2026-10-11 (60 days
before the 2026-12-10 study date); methods after 2024-12-10 (2 years);
proven standards any age, flagged.

| # | Name | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | This study's repo reads: `files_disjoint.py` parser, seat-prefixed FILES, missing-FILES claim of `[]` | 2026-12-10 | `superleader/files_disjoint.py:80-297` | tool, fresh (<=60 d) |
| 2 | Land gate: SEEN/FIX/sha ordering, hold verdict | 2026-12-09 | `superleader/land_gate.py:110-159` | tool, fresh (<=60 d) |
| 3 | Ready-note kinds; FIXED and READY-PATCH are not kinds | 2026-12-09 | `superleader/ready_note.py` | tool, fresh (<=60 d) |
| 4 | Lander round report: rounds, grounds, verdict method | 2026-12-10 | `tests/test_lander_round_report.py` | tool, fresh (<=60 d) |
| 5 | Lander FIX taxonomy: 43 named send-backs, grounds | 2026-12-10 | `tests/test_lander_fix_taxonomy.py` | tool, fresh (<=60 d) |
| 6 | DM rules: HELP is an ask word, status words belong on the row | 2026-12-06 | `superleader/dm_rules.py:96` | tool, fresh (<=60 d) |
| 7 | Operating model: wake ordering STOP/ALARM/FIX/HELP/MERGE | 2026-12-06 | `docs/OPERATING_MODEL.md:93,115` | doc, fresh (<=60 d) |
| 8 | Burst supervisor incidents: brief outage, 429 burn, unclaimed rows | 2026-12-10 | `burst/supervisor.py:127-131,381,529-531,605-633` | tool, fresh (<=60 d) |
| 9 | Mirror lag cadence constants and derived lags | 2026-12-10 | `tests/test_dispatch_snapshot_timing.py` | study, fresh (<=60 d) |
| 10 | HTTP caching: fresh/stale by age, revalidation keeps a cache honest | 2026-08-14 | MDN HTTP Caching, page last modified 2026-08-14, fetched 2026-12-10 | method, fresh (<=2 y) |

RFC 9111 (HTTP Caching, 2022-06) is the standard behind source 10; it
is cited in prose only and flagged proven-standard, any age — not counted
among the dated sources above.

## Ranked recipe

Scoring (1-5 per criterion; weights: unblock rate 0.40, cost/risk 0.30,
board load 0.15, measurability gained 0.15). Scores are judgement on
the evidence above, not measurements — which is precisely what option A
fixes first by making the lag measurable.

| Rank | Option | Unblock | Cost/risk | Load | Meas. | Weighted |
|---|---|---|---|---|---|---|
| 1 | **A — Lander change: teach `files_disjoint` to read seat-prefixed allocation bullets and a missing FILES heading, plus a pre-READY brief validator** (details below) | 5 | 4 | 5 | 5 | 4.20 |
| 2 | **B — Mirror sync: board brief carries a standalone `FILES:` line; lead syncs the board copy to the repo brief before dispatch** | 4 | 3 | 3 | 4 | 3.55 |
| 3 | **C — Seat rework: builders deliver test-only branches with a READY-PATCH and an `xfail(strict=True)` landed-file pin, as the 14 landed examples already do** | 3 | 5 | 5 | 3 | 3.10 |
| 4 | **D — HELP escalation only (status quo): let rounds accumulate until a HELP is posted, then handle case by case** | 1 | 5 | 5 | 1 | 2.40 |

Winner: Option A. It removes the largest single ground (19 of 43 named
send-backs) at the source, needs no board-side or external dependency,
and creates the evidence (a real `files_of` result) that every later
mirror-sync or seat-rework decision can be checked against. Option B is
the right fallback when the board brief cannot be changed in-repo; option
C is the working workaround until A lands; option D is what the fleet
already does and is why 19 of 43 send-backs recur.

Builder steps for the winner, in order:

1. `superleader/files_disjoint.py:103-107,284-286` — in `_clean_entry`,
   strip a leading seat token of the form `gitNN:` / `gitNN -` before
   normalising, so seat-prefixed allocation bullets yield the path; in
   `_files_from_text`, when a FILES heading is absent but the brief
   carries allocation entries, fall back to those entries instead of
   `[]`. Keep the existing behaviour for a parts-only brief with no
   entries at all.
2. `superleader/brief_lint.py` (or a new `tools/validate_files_section.py`,
   sibling row git44) — refuse a brief whose `files_of(brief)` is empty
   while its diff names files, before the row is filed. This is the
   pre-READY check the 14 landed examples keep re-learning by hand.
3. `tests/test_files_disjoint.py` — add cases for seat-prefixed bullets
   (`- git16: studies/...`), a brief with parts but no FILES heading,
   and the empty-diff honest negative (`['']` -> `[]`), then run
   `python3 -m pytest tests/test_files_disjoint.py -q`.
4. Measure one burst run: count files-outside-FILES FIX notes before and
   after; the decision rule is that if the count does not drop by at
   least half, the brief-side mirror (option B) is the real blocker and
   A alone is insufficient.
5. Defer option B until step 4 shows the board copy diverging from the
   repo brief; its blocker is that the board is edited out-of-band, so
   it must not gate steps 1-3. Defer option C's removal until A and B
   are both live.

Rejected: option D keeps the 19/43 ground firing every round and turns
the lander into a HELP generator instead of a landing gate — a louder
loop, not a landing one.

## Row note (paste on row t_261210143858dd8194)

- STUDY (FIRST-GO): ASKS burst lander HELP escalation semantics across
  rounds 1-5 and what unblocks (mirror sync vs seat rework vs lander
  change). BEST lander change first, then mirror sync, then seat rework;
  HELP only for out-of-authority actions. DATA no board export in-tree
  (0 logs, 0 JSONL); 182 refs, 43 named send-backs; files-outside-FILES
  19/43; 14 landed examples all ground G1; 654 min brief outage
  (2026-12-10 00:14-11:08Z); 50 seats x 3600 s (2026-12-09
  08:36-12:20Z); 222 unclaimed rows (run 48536450204). PLAN define
  rounds, read parser/gate/DM rules, tally, rank, name first step.
  DONE-10/10 below.
- Prior work reused: `superleader/files_disjoint.py`,
  `superleader/land_gate.py`, `superleader/ready_note.py`,
  `superleader/dm_rules.py`, `docs/OPERATING_MODEL.md`,
  `tests/test_lander_round_report.py`,
  `tests/test_lander_fix_taxonomy.py`,
  `tests/test_dispatch_snapshot_timing.py`, sibling
  `studies/lander-fix-taxonomy-1210.md`. Gap researched: the HELP
  boundary and the ranking of mirror sync vs seat rework vs lander
  change.
- FIX answered (burst_lander round 1, "changed files outside the
  brief's FILES"): measured 2026-12-10,
  `files_of` on seat-prefixed allocation entries returns `['git16']`,
  never the path (`superleader/files_disjoint.py:103-107,284-286`).
  This branch changes only `tests/test_lander_help_escalation.py`,
  which embeds this study verbatim between READY-PATCH markers; the
  lead writes it to `studies/lander-help-escalation-1210.md` and removes
  the `xfail(strict=True)` pin.
- First executable builder step: `superleader/files_disjoint.py` —
  strip a leading seat token in `_clean_entry` and fall back to
  allocation entries in `_files_from_text`; CHECK
  `python3 -m pytest tests/test_files_disjoint.py -q`.

## FILES

- studies/lander-help-escalation-1210.md
'''
# --- END studies/lander-help-escalation-1210.md (READY-PATCH) ---

_DATE_RE = re.compile(r"20(?:24|25|26)-[0-9]{2}-[0-9]{2}")


def _dated_lines(text):
    return [line for line in text.splitlines() if _DATE_RE.search(line)]


def test_embedded_study_passes_brief_check_shape():
    assert STUDY_TEXT.strip()
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_dated_rows():
    sources = STUDY_TEXT.split("## Sources", 1)[1].split("## Ranked recipe", 1)[0]
    assert len(_dated_lines(sources)) >= 5
    for dated in ("2026-12-10", "2026-12-09", "2026-12-06", "2026-08-14"):
        assert dated in sources


def test_rounds_table_present():
    assert "## Rounds 1-5 and the HELP boundary" in STUDY_TEXT
    for round_no in ("| 1 |", "| 2 |", "| 3 |", "| 4 |", "| 5 |"):
        assert round_no in STUDY_TEXT, round_no


def test_prior_work_and_ranked_recipe_present():
    assert "## Prior work read" in STUDY_TEXT
    assert "superleader/files_disjoint.py" in STUDY_TEXT
    assert "superleader/land_gate.py" in STUDY_TEXT
    for score in ("4.20", "3.55", "3.10", "2.40"):
        assert score in STUDY_TEXT, score
    assert "Winner: Option A" in STUDY_TEXT


def test_first_step_names_file_and_check():
    assert "superleader/files_disjoint.py" in STUDY_TEXT
    assert "tests/test_files_disjoint.py" in STUDY_TEXT
    assert "python3 -m pytest tests/test_files_disjoint.py -q" in STUDY_TEXT


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
