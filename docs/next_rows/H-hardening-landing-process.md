# H: hardening for the landing processor

## INTENT
Add edge-case and bad-input tests for superleader.landing_process covering missing repositories, unreadable queue files, malformed records, bad branch names, empty worktrees and Windows-style paths so the landing processor reports a clean error or skips a bad row instead of raising a traceback.

## OPEN ROWS
Builds only on superleader.landing_process, which already exists; no code changes are expected, and this row only adds tests/test_landing_process_edge.py. It touches no module claimed by the other briefs in this set.

## DONE WHEN
- tests/test_landing_process_edge.py passes
- python3 -m pytest -q is green
- process_row and process_queue handle missing roots and malformed input without raising
- no network call is made by any test in the file

## FILES
- tests/test_landing_process_edge.py (new)

## CHECK
`python3 -m pytest tests/test_landing_process_edge.py -q`
