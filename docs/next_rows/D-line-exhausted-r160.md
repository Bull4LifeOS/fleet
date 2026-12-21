# SL-PLAN round 160 (areas D): line D disposition

INTENT
Line D of the kit modules (leaderboard.py, leaderboard_csv.py, ledger.py,
lesson_packet.py, memory_pages.py, model_filter.py, model_match.py,
model_pick.py, model_pipeline.py): git ls-files on main lists only
model_pick.py from this line, so the other eight are no longer on main and
each is skipped with no row (leaderboard, memory_pages, model_filter and
ledger are recorded as already retired in tests/retired_modules.txt). model_pick.py
is still on main but is KEPT, not planned: open row SL-26 names
superleader/model_pick.py, and evals exam case c11-invented-rule (class 11,
a new cap with no owner word and no self-test) names module model_pick and
function model_pick.rule_gate, with tests/test_exam_c11_invented_rule.py as
its executable check - retiring model_pick would delete that check. git grep
-w finds no caller of any line-D module in burst/, study/ or .github/, so
none is already live in the harness and no line-D module closes a measured
runner gap; no WIRE and no RETIRE row is filed for line D.

OPEN ROWS
SL-26 model_pick regression tests names superleader/model_pick.py; SL-27
model_filter regression tests names superleader/model_filter.py; SL-28
leaderboard regression tests names superleader/leaderboard.py; SL-35 ledger
regression tests names superleader/ledger.py - all four are open proposed
rows in tests/test_validate_next_rows.py, so none of those modules gets a
plan row in this round.

DONE WHEN
- every line-D module is listed in this commit's message with WIRE <row
file>, RETIRE <row file>, or no row: <one-line reason> - leaderboard no
row: no longer on main; leaderboard_csv no row: no longer on main; ledger
no row: no longer on main; lesson_packet no row: no longer on main;
memory_pages no row: no longer on main; model_filter no row: no longer on
main; model_match no row: no longer on main; model_pick no row: KEPT - open
row SL-26 names it and evals case c11 pins rule_gate as the executable
check of the admin no-new-cap rule; model_pipeline no row: no longer on main
- docs/next_rows carries no WIRE or RETIRE row file for line D; this
disposition brief is the only line-D file and no superleader/, tests/,
burst/, study/ or .github/ file changes
- python -m pytest -q passes for the whole suite with no change to
superleader/ or tests/
- the brief-lint CHECK over docs/next_rows/*.md prints only empty problem
lists

FILES
docs/next_rows/D-line-exhausted-r160.md (this disposition brief; no WIRE
or RETIRE row file is created for line D)

CHECK
python -m pytest -q tests/
