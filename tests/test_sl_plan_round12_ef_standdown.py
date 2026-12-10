"""Stand-down guard for the SL-PLAN round-12 reset copy, areas E and F.

STUDY (written before the first edit, per FIRST-GO):
- ASKS: plan next rows for areas E (case C6) and F (case C13) as a
  guarded duplicate of the original round-12 planner row, under a
  FIRST-CLAIM WINS rule: if the original row is claimed, running or
  done, write no planner file and stand down. Done when 0 (the
  stand-down check) decides which path this row takes.
- BEST: check the original's landing in this clone's own history
  before writing anything - the planner files it landed are the
  evidence, and the feeder removing them after filing them as board
  rows (``docs/next_rows/README.md``) is the done state.
- DATA: ``origin/main`` carries the original row's commit
  "SL-PLAN round 12 (areas E F): plan the next 20 rows" adding
  exactly ``docs/next_rows/E-c6-finish-line-endpoint.md`` and
  ``docs/next_rows/F-c13-one-goal-one-source.md``, and the Feed
  commit on top of it removes both after filing them. The reset
  copy's earlier planner commit held byte-identical copies of the
  same two files (empty diff against the landed pair).
- PLAN: record the stand-down, write zero planner files, and pin
  the stand-down with this guard test: red while either duplicate
  planner file sits in ``docs/next_rows/``, green once neither
  does. No code changes; the full suite must stay green.
- DONE-10/10: original status established from landed history and
  recorded below with its date; zero planner files written by this
  row; guard test seen red on a temporary duplicate and green
  without it; full ``python3 -m pytest -q`` green.

STAND-DOWN CHECK (Done when 0), 2026-12-10: original row
t_261210001912cf2e02 is done - its E/F planner briefs landed on
``origin/main`` and the feeder has filed and removed them. Per
FIRST-CLAIM WINS this reset row (t_261210104208e18ebd) stands
down: it writes no planner file for C6 or C13.

LANDER FIX (round 2: changed files outside the brief's FILES -
``docs/next_rows/E-c6-finish-line-endpoint.md`` and
``docs/next_rows/F-c13-one-goal-one-source.md``): the brief text
carries no ``FILES:`` heading the house parser can read
(``superleader/files_disjoint.py`` ``_files_from_text`` returns no
files for a parted brief with no FILES section), so the lander
allows only this row's own test file. Per that FIX this branch
changes this test file only; the stand-down above is the whole
deliverable, and no planner file is recreated.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# The exact planner files the landed original row wrote for areas
# E and F; a reset copy recreating either one duplicates landed work.
DUPLICATE_PLANNERS = (
    "docs/next_rows/E-c6-finish-line-endpoint.md",
    "docs/next_rows/F-c13-one-goal-one-source.md",
)


def test_reset_duplicate_writes_no_ef_planner_files():
    """Stand-down is real only if no duplicate E/F planner file exists."""
    present = [name for name in DUPLICATE_PLANNERS if (ROOT / name).exists()]
    assert present == [], (
        "original E/F planner row already landed; stand down instead "
        f"of recreating: {present}"
    )
