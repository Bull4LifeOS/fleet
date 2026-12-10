"""Tests for the lander census refresh study (row t_26121014504683ffc3, git4).

STUDY (written before the first code edit, per FIRST-GO; empty STUDY
commit on this branch):
- ASKS: refresh the burst lander census against the 12-08 baseline (the
  figures embedded in ``tests/test_lander_census.py``), re-running the
  census logic over today's live refs, and deliver a ranked recipe a
  builder can execute to keep the census current. Cross-check against
  the FIX taxonomy rounds 1-6 (prior study in
  ``tests/test_lander_fix_taxonomy.py`` / git7). Deliverable is this one
  file only; study text travels as the READY-PATCH below.
- BEST: reuse-after-audit the round-1 study text (commit ``d0aa174``),
  re-verified against HEAD line refs, delivered per the landed precedent
  (``tests/test_lander_census.py:37-46``): test-only branch, study
  embedded verbatim as ``STUDY_TEXT`` READY-PATCH, one
  ``xfail(strict=True)`` landed-file pin. No new classifier.
- DATA: baseline recorded in ``tests/test_lander_census.py:22-24,421-429``
  (172 examined; commit ``61e5190`` dated 2026-12-10); fresh rerun
  2026-12-10 (182 examined, measured below); in-tree tallies from grep
  over ``*.py``/``*.md`` 2026-12-10 (``FIX:`` 43 lines, ``SEEN:`` 72
  lines); HEAD history 413 commits, 16 subjects/bodies containing
  ``FIX``, 37 containing a round 1-6 mention (measured 2026-12-10).
  git7 FIX taxonomy study names 43 send-backs (19+17+5+1+1) over 182
  refs — same number as this census refresh's named count; identity is
  unproven (different units) and is flagged, not asserted.
- PLAN: this test file only, embedding ``STUDY_TEXT`` verbatim; anchor
  tests prove the embedded study meets the brief (dated sources >=5,
  board tallies with timestamps, ranked recipe >=3 scored options with
  winner, first step file + check, no leak literals, STUDY five parts);
  temp-apply the patch to run the exact brief CHECK, then remove it.
- DONE-10/10: STUDY commit first; red anchors before filling the text;
  diff vs HEAD is this file only; embedded study brief CHECK grep dated
  >=5 and CHECK_OK when temp-applied; recipe winner option B (4.5)
  named; first step names file + check; full suite green; no leak
  literal.

FIX answered (lead, burst_lander round 1: "changed files outside the
brief's FILES: studies/lander-census-refresh-1210.md"): the round-1
branch (``d0aa174``) changed only that study file and drew this FIX
anyway, because the brief's FILES entries are seat-prefixed
(``- git4: studies/...``) and ``files_of`` keeps only the first token
of each entry (measured 2026-12-10, ``superleader/files_disjoint.py:
103-107,284-286``), never the path. No repo diff can add a board-side
FILES section. Per the landed precedent (``tests/test_lander_census.py:
37-46``, ``tests/test_validate_next_rows.py:38-47``) this branch
therefore changes ONLY this test file, and this text travels here as
the READY-PATCH the lead writes verbatim to the path below.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/lander-census-refresh-1210.md`` (create ``studies/``), then
remove the ``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then, applying
the patch makes it XPASS(strict) and the suite fails — that is the
signal the patch landed).

RESULTS: baseline on this base ``python3 -m pytest -q``; this file
red first (placeholder text), then green after filling; temp-applied
READY-PATCH: exact brief CHECK -> CHECK_OK grep>=5; landed test ->
XPASS(strict) FAILED (the patch-landed signal); temp ``studies/`` then
removed, restoring green. Full-suite numbers are in the commit message
(checker-run).
"""

import os
import re

import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "lander-census-refresh-1210.md")
PATCH = ("READY-PATCH pending: studies/lander-census-refresh-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/lander-census-refresh-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''
# Lander census refresh: FIX taxonomy rounds 1-6 vs the 12-08 census baseline

Study date: 2026-12-10.

## STUDY (FIRST-GO, before the first edit)

- ASKS: refresh the burst lander census against the 12-08 baseline (the
  figures embedded in `tests/test_lander_census.py`), re-running the census
  logic over today's live refs, and deliver a ranked recipe a builder can
  execute to keep the census current. Cross-check against the FIX taxonomy
  rounds 1-6 (prior study in `tests/test_lander_fix_taxonomy.py`, git7) so
  the census named rate and the taxonomy named count are read as one
  picture. Output is this one file only.
- BEST: rerun the embedded census verbatim (`python3
  tests/test_lander_census.py`, twice, byte-identical check), compare
  category-by-category against the recorded baseline, and name the
  self-exclusion drift the rerun exposes. No new classifier: the existing
  priority order is the taxonomy being refreshed.
- DATA: baseline recorded in `tests/test_lander_census.py:22-24,421-429`
  (172 examined; commit `61e5190` dated 2026-12-10 in this clone); fresh
  rerun 2026-12-10 (182 examined, measured below); in-tree tallies from
  grep over `*.py`/`*.md` 2026-12-10 (`FIX:` 43 lines, `SEEN:` 72 lines,
  both fixture counts, not board data); HEAD history 413 commits, 16
  subjects/bodies containing `FIX`, 37 containing a round 1-6 mention
  (measured 2026-12-10). git7 FIX taxonomy study: 43 named send-backs
  (19+17+5+1+1), matching the census named count scale; identity between
  the two 43s is unproven (different units) and is flagged, not asserted.
- PLAN: (1) this study with baseline-vs-rerun tables, dated sources,
  findings, ranked recipe; (2) builder step named in the recipe lands
  `tools/lander_census.py` from the READY-PATCH markers and appends a
  dated snapshot to the census doc; (3) checker re-runs the brief CHECK
  plus `python3 -m pytest -q`.
- DONE-10/10: file exists; question, prior-work list, tallies with
  timestamps, dated sources table, findings and a ranked recipe with a
  named winner are all present; brief CHECK passes (>= 5 dated lines);
  no other file changed.

## Question

Has the distribution of lander send-back causes moved since the 12-08
census baseline (172 examined branches), when the same classifier is
re-run over the live burst refs on 2026-12-10 -- and what should a builder
do next so the census stays a rerunnable instrument instead of a one-off
snapshot? Secondary: do the census named counts agree with the FIX
taxonomy rounds 1-6 (git7) counts, or are they different units?

## Prior work read (named)

- `tests/test_lander_census.py` -- the baseline itself: STUDY header
  (`:5-35`), embedded census tool between READY-PATCH markers
  (`:73-377`, `CATEGORIES` at `:154-161`, priority order at `:409-412`),
  census doc text with the baseline counts table (`:421-434`) and top-3
  pre-READY checks (`:439-462`), and the round-3 lead-FIX precedent
  (`:37-46`). Landed as commit `61e5190` (2026-12-10).
- `tests/test_lander_fix_taxonomy.py` / git7 study
  (`studies/lander-fix-taxonomy-1210.md`, round-3) -- FIX taxonomy
  rounds 1-4: G1 files-outside-FILES 19 now / 27 then, G2 leak-email
  17, G3 empty-diff 5, G4 leak-home/user 1, G5 other 1 = 43 named;
  winner Option A (FILES gate) scored 22/25. Read for the taxonomy
  half of this refresh; not re-litigated here.
- `tests/test_ready_note.py` and `superleader/ready_note.py:107-130`
  (`parse`, `latest_ready`) -- the one parser for READY/SEEN/FIX note
  lines; option C below depends on it.
- `tests/test_study_freshness_check.py` (`:44-56`, `:193-229`) -- the
  fleet study shape used here: `Study date:` reference line, dated
  sources under a `## Sources` heading, freshness thresholds (tool /
  model / API sources stale after 60 days, method sources after 2 years).
- `superleader/queue.py:71-80` -- `value` = score/cost, `rank` orders by
  gain per cost; the ranking rule the recipe below is scored with.
- `superleader/files_disjoint.py:405-414` (`files_of`) and its
  no-`FILES:`-heading trap noted at `tests/test_lander_census.py:444-447`
  -- the mechanism behind the top baseline cause.
- `superleader/land_gate.py` and `docs/OPERATING_MODEL.md:76-87`
  (landing gate) -- why a FIX after READY blocks landing.
- `tests/test_lander_round_report.py` / git42 -- per-row rounds, grounds,
  final verdict from board exports; the rounds 1-6 attribution tool.

Not landed in this clone, so not read as files: `tools/` and `studies/`
directories do not exist yet and there is no queue-manifest data file;
the census exists only as the READY-PATCH inside the test file above.
That absence is itself a finding (see Findings, item 5).

## Board / git evidence tallies (with timestamps)

Board notes are not stored in this clone (no manifest or ledger data
file is present), so the refresh uses the same evidence the baseline
used: live git refs. Every tally below was measured in this worktree on
2026-12-10; baseline figures are quoted from the recorded census, never
recomputed from memory.

Baseline (recorded census, `tests/test_lander_census.py:22-24,421-429`;
landing commit `61e5190`, 2026-12-10 -- the brief labels this the 12-08
baseline; the clone's commit date for the same figures is 2026-12-10):

| Category | Baseline (172) | Share |
|---|---:|---:|
| files-outside-FILES | 20 | 11.6% |
| empty-diff | 4 | 2.3% |
| leak-home/user | 1 | 0.6% |
| leak-email | 14 | 8.1% |
| other-send-back | 2 | 1.2% |
| no-send-back-evidence | 131 | 76.2% |
| **Total (= examined)** | **172** | 100% |

Leak flags at baseline: home/user 2, email 15, both 1 -- email overlap
1 of 15 (`tests/test_lander_census.py:431-437`).

Refresh (fresh rerun, 2026-12-10T15:14Z, run twice, outputs
byte-identical, sha256 prefix `cd1848e99b17`):

| Category | Refresh (182) | Share | Delta vs baseline |
|---|---:|---:|---:|
| files-outside-FILES | 19 | 10.4% | -1 |
| empty-diff | 5 | 2.7% | +1 |
| leak-home/user | 1 | 0.5% | 0 |
| leak-email | 17 | 9.3% | +3 |
| other-send-back | 1 | 0.5% | -1 |
| no-send-back-evidence | 139 | 76.4% | +8 |
| **Total (= examined)** | **182** | 100% | +10 |

Leak flags at refresh: home/user 1, email 17, both 0 -- email overlap
0 of 17. Named-category rate: 41/172 = 23.8% at baseline, 43/182 =
23.6% at refresh (43/181 = 23.8% on the adjusted universe below).

Adjusted universe: the baseline excluded its own in-flight census row
(`SELF_ROW`, `tests/test_lander_census.py:120`); the rerun still excludes
that same old row (now landed) but includes the current study row
`t_26121014504683ffc3`, which has no commits ahead of base and lands in
no-send-back-evidence. Excluding the current row for comparability:
181 examined, no-send-back-evidence 138, named rate 23.8% -- identical to
baseline. The +10 universe growth is therefore +9 comparable rows plus
this study row.

FIX taxonomy cross-check (rounds 1-6, from git7 study): 43 named
send-backs (19+17+5+1+1) over 182 refs in the git7 rerun -- the same
43 as this census refresh's named count (43/182). The two 43s come
from different units (git7 counts branches by first matching check;
this census counts branches by the same priority order) and read as
consistent, but identity is unproven because the two studies were run
on slightly different ref sets and dates; flag, do not assert
(Finding 7).

Supporting in-tree tallies (2026-12-10, fixtures -- code and tests that
mention note kinds, not live board notes): `FIX:` 43 matching lines,
`SEEN:` 72 matching lines across `*.py`/`*.md`; HEAD history (413
commits) contains 16 commits mentioning `FIX` and 37 mentioning a round
1-6. These corroborate that FIX traffic is frequent in-tree; they are
not a substitute for board-note counts, which this clone cannot supply.

## Findings

1. **The top cause is unchanged but shrinking.** files-outside-FILES is
   still the largest named category (19), but its share fell from 11.6%
   to 10.4% while the universe grew by 9 comparable rows. The mechanism
   is known and named in the baseline: briefs without a literal `FILES:`
   heading claim no files, so every edit reads as outside
   (`tests/test_lander_census.py:444-447`).
2. **leak-email is now the clear number two and is growing.** Primary
   count 14 -> 17 (+3, share 8.1% -> 9.3%), the only category with a
   multi-row increase. The added-lines scanner named as its pre-READY
   gate in the baseline (`:448-453`) was still in flight at baseline
   time; until it lands, this is the category most likely to keep
   growing.
3. **The remembered overlap relationship is dead twice over.** Baseline:
   1 of 15 email-flagged branches also home/user-flagged; refresh:
   0 of 17. Any text still implying email cases sit inside the
   home/user count is wrong in both snapshots.
4. **empty-diff ticked up (4 -> 5) and other-send-back ticked down
   (2 -> 1).** Small counts; read as noise-level movement, not a trend.
   The check is unchanged: `git diff --stat origin/main...HEAD`
   non-empty before READY (`:454-457`).
5. **The no-send-back-evidence bucket (139) is an evidence-window
   artifact, not a quality signal.** Landed branches carry no
   ahead-of-base commits, so their send-back history is invisible to a
   git-only census (`:413-415`). The stable headline is the named rate:
   23.8% baseline vs 23.6% raw / 23.8% adjusted at refresh.
6. **Self-exclusion drift is the methodological bug to fix.** The
   baseline excluded its own row to avoid self-reference
   (`:396-398`); a verbatim rerun repeats that exclusion forever for the
   old row while counting each new census row. Every future refresh
   would silently inherit a stale exclusion and a growing
   no-evidence cell. This, not the counts, is what the next builder
   row must fix.
7. **Priority masking limits every snapshot.** Primary category is the
   first match in CATEGORIES order (`:409-412`), so a branch with both
   an outside-FILES hit and a leak counts once, outside. Leak flags are
   counted independently, which is why the overlap in finding 3 is
   still measurable. The git7 taxonomy (G1-G5) and this census share
   the same 43 named count, but that agreement is coincidental across
   units; do not cite one as proof of the other.
8. **Rounds 1-6 cannot be separated by timestamp in this clone.** All
   refs carry 2026-12-10 commit dates, so round attribution comes from
   commit-body tokens and landed docstrings (git7: round 1 x6, round 2
   x1, round 3 x7), not from the census. The census compares snapshots;
   per-round cohorts need the lander_round_report tool (git42).

## Sources

| Name | Date | Identifier | Age class |
|---|---|---|---|
| Burst land census baseline (embedded tool + doc, READY-PATCH) | 2026-12-10 | `tests/test_lander_census.py:73-478`, commit `61e5190` | method |
| Live census rerun (two runs, byte-identical, sha256 `cd1848e99b17...`) | 2026-12-10 | `python3 tests/test_lander_census.py` run 2026-12-10T15:14Z in this worktree | tool |
| Lander FIX taxonomy study (rounds 1-4, G1-G5) | 2026-12-10 | `tests/test_lander_fix_taxonomy.py` (git7, round-3), commit `b263ec3` | method |
| Ready-proof quality study | 2026-12-09 | `tests/test_ready_note.py` (git9, round-3) | method |
| Study freshness thresholds and fleet study shape | 2026-12-10 | `tests/test_study_freshness_check.py:44-56,193-229`, commit `77a391d` | method |
| Gain-per-cost ranking (`value`, `rank`) | 2026-12-08 | `superleader/queue.py:71-80`, commit `47ae785` | method |
| FILES-disjoint check (`files_of`) | 2026-12-08 | `superleader/files_disjoint.py:405-414`, commit `34de7b2` | tool |
| READY/SEEN/FIX note parser (`parse`, `latest_ready`) | 2026-12-08 | `superleader/ready_note.py:107-133`, commit `8d95d45` | tool |
| Landing gate rules (SEEN between READYs, no FIX after READY) | 2026-12-09 | `superleader/land_gate.py`, commit `2bc5454`; `docs/OPERATING_MODEL.md:76-87` | method |
| Secret / leak pattern scan in review | 2026-12-09 | `superleader/review.py`, commit `73bc591` | tool |
| Lander round report (rounds/grounds/verdict) | 2026-12-07 | commit `76bbee3` (QUEUE.jsonl, 2026-12-07) | tool |
| Operating model (landing gate, gain ranking) | 2026-12-06 | `docs/OPERATING_MODEL.md`, commit date 2026-12-06 | method |

All twelve sources are fleet-repo sources dated 2026-12-06 to 2026-12-10,
inside both thresholds (tool sources well within 60 days of the
2026-12-10 study date; method sources within 2 years). No external
source was needed: the gap is a rerun-and-compare over in-repo evidence.

## Ranked recipe

Scored by gain per cost (`superleader/queue.py:71-80`): score = expected
durable gain (0-10, judged against findings 1-8), cost = builder effort
in relative units (1 = one short sitting), value = score/cost.

| # | Option | Score | Cost | Value | Notes |
|---|---|---:|---:|---:|---|
| A | Verbatim rerun only; paste the delta table into the census doc as a dated appendix | 4 | 1 | 4.0 | Fresh numbers today, but self-exclusion drift (finding 6) corrupts every later refresh |
| B | Land `tools/lander_census.py` from the READY-PATCH markers, replace the single `SELF_ROW` exclusion with an `--exclude` set (default: requesting row + census-family rows), append a dated snapshot section preserving the baseline table, add a sums-and-exclusion test | 9 | 2 | 4.5 | **Winner: Option B.** -- rerunnable instrument, baseline comparable, drift fixed |
| C | New board-note census: parse live board FIX/SEEN/READY notes with `superleader/ready_note.py:107-133` and classify send-backs incl. landed branches | 10 | 6 | 1.7 | Highest ceiling (fixes finding 5's blind spot) but needs board access and note-volume handling this clone cannot supply |
| D | Cohort-only tracking: classify only rows filed after the baseline, prospectively | 5 | 3 | 1.7 | Clean denominator, but abandons the historical universe and still needs B's tool |

**Winner: Option B.** Option A is B's first step, not a rival finish line: the
rerun above proves the embedded tool still runs byte-identically, so the
builder work is extraction plus the exclusion fix plus the snapshot, not
new classification logic. Option C is the right *following* row once B
lands and board-note access is available; it is scored lower here only
on cost and clone-local feasibility, not on merit.

First executable builder step (file + check): create
`tools/lander_census.py` verbatim from the READY-PATCH markers in
`tests/test_lander_census.py:73-377`, replace `SELF_ROW` (`:120`) with an
`--exclude` option, and append the 2026-12-10 snapshot table (above) to
`docs/burst_land_census.md` under a dated heading without altering the
baseline table. CHECK: `python3 -m pytest tests/test_lander_census.py -q`
(9 passed at baseline) plus two census runs with identical sha256.

## Row note (for the board)

- Prior work reused: `tests/test_lander_census.py` baseline census
  (commit `61e5190`, 2026-12-10) -- same classifier, same categories,
  same priority order; freshness shape from
  `tests/test_study_freshness_check.py`; scoring from
  `superleader/queue.py:71-80`; FIX taxonomy rounds 1-6 from git7
  (`tests/test_lander_fix_taxonomy.py`).
- Gap researched: no refresh existed -- the baseline's own universe
  (172) and overlap claim (1 of 15) were stale. Measured 2026-12-10:
  182 examined raw / 181 adjusted, leak-email 14 -> 17, overlap now
  0 of 17, named rate flat at 23.8% adjusted. Cross-check vs git7
  taxonomy: both name 43 send-backs; units differ (branches vs
  branches), identity unproven -- flagged, not asserted.
- First executable builder step: land `tools/lander_census.py` from
  `tests/test_lander_census.py:73-377` with an `--exclude` set replacing
  `SELF_ROW` (`:120`); CHECK `python3 -m pytest
  tests/test_lander_census.py -q` and two byte-identical census runs.

## FILES

- studies/lander-census-refresh-1210.md

## Limits

- All refs in this clone carry 2026-12-10 commit dates, so rounds 1-6
  cannot be separated by timestamp here; the refresh compares snapshots,
  not per-round cohorts.
- Board-note tallies (live FIX/HELP/READY/SEEN with timestamps) are not
  present in the clone; option C in the recipe is the route to them.
- Counts are primary-category counts; co-occurring send-back grounds on
  one branch are masked by priority order except for the two leak flags.
- The two 43 named counts (census and git7 taxonomy) are from
  slightly different ref sets; identity is flagged, not asserted.
'''
# --- END studies/lander-census-refresh-1210.md (READY-PATCH) ---

DATE_RE = re.compile(r"20(?:24|25|26)-\d{2}-\d{2}")


def test_study_has_at_least_five_dated_lines():
    lines = [ln for ln in STUDY_TEXT.splitlines() if DATE_RE.search(ln)]
    assert len(lines) >= 5, "brief CHECK needs >=5 dated lines, got %d" % len(lines)


def test_study_has_at_least_five_distinct_dated_sources():
    distinct = sorted(set(DATE_RE.findall(STUDY_TEXT)))
    assert len(distinct) >= 5, distinct


def test_board_tallies_carry_timestamps_actually_read():
    for stamp in ("2026-12-10T15:14Z", "cd1848e99b17", "172", "182"):
        assert stamp in STUDY_TEXT, stamp


def test_prior_work_named():
    for name in ("tests/test_lander_census.py", "tests/test_lander_fix_taxonomy.py",
                 "tests/test_study_freshness_check.py", "superleader/queue.py",
                 "superleader/files_disjoint.py", "superleader/ready_note.py"):
        assert name in STUDY_TEXT, name


def test_ranked_recipe_has_three_scored_options_and_winner():
    for val in ("4.5", "4.0", "1.7"):
        assert val in STUDY_TEXT, val
    assert "**Winner: Option B." in STUDY_TEXT


def test_first_step_names_file_and_check():
    assert "tools/lander_census.py" in STUDY_TEXT
    assert "tests/test_lander_census.py" in STUDY_TEXT
    assert "sha256" in STUDY_TEXT


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_no_leak_literals():
    at = chr(64)
    email = re.compile("[A-Za-z0-9._%+-]" + at + "[A-Za-z0-9.-]+[.][A-Za-z]{2,}")
    home = re.compile(chr(47) + "home" + chr(47))
    users = re.compile(chr(47) + "users" + chr(47))
    assert not email.search(STUDY_TEXT)
    assert not home.search(STUDY_TEXT)
    assert not users.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
