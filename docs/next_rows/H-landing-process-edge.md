# Harden superleader/landing_process.py: edge cases and bad input

## INTENT
Harden `superleader/landing_process.py` so `process_queue` survives bad queue files, malformed records, missing worktrees, failing git commands and unusual board inputs instead of raising, matching the edge-case coverage already given to `landing_merge`, `landing_runner`, `landing_decide` and `landing_apply`. The queue is the entry point a lead calls each pass, so a single malformed row or a missing file must not abort the whole pass or corrupt main.

## OPEN ROWS
Changes only `superleader/landing_process.py` and adds `tests/test_landing_process_edge.py`; it imports the same helpers the base tests use and lands in any order with the other H briefs. Base behaviour and return shape stay unchanged, so `tests/test_landing_process.py` keeps passing and the CLI land command (if landed) still works.

## DONE WHEN
- `process_queue` on a missing, empty or non-JSON queue file returns zero counts and touches no file or branch
- a malformed queue record (missing id, branch or worktree, wrong types) is reported as an error outcome for that row and the pass continues with the remaining records
- a git command failure during merge, test run or apply is captured as a conflict or error outcome naming the row, with main left unchanged
- board and notes inputs that are None, empty or of the wrong type are handled without raising
- `python3 -m pytest -q tests/test_landing_process_edge.py tests/test_landing_process.py` passes, standard library only, with no network use

## FILES
- superleader/landing_process.py (changed)
- tests/test_landing_process_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_landing_process_edge.py tests/test_landing_process.py`