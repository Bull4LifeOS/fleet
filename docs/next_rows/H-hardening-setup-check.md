# H: hardening for the setup meter

## INTENT
Add edge-case and bad-input tests for superleader.setup_check covering missing roots, unreadable files, symlinked paths, empty directories, huge inputs and Windows-style separators so the seven-check meter still answers on a broken setup instead of raising.

## OPEN ROWS
Builds only on superleader.setup_check, which already exists; no code changes are expected, and this row only adds tests/test_setup_check_edge.py. It touches no module claimed by the other briefs in this set.

## DONE WHEN
- tests/test_setup_check_edge.py passes
- python3 -m pytest -q is green
- run returns seven booleans for a missing or unreadable root without raising
- no network call is made by any test in the file

## FILES
- tests/test_setup_check_edge.py (new)

## CHECK
`python3 -m pytest tests/test_setup_check_edge.py -q`
