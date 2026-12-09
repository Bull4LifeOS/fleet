# H-setup-check-edge: harden setup_check inputs

## INTENT
Add tests-only hardening for superleader/setup_check.py that pins how run treats missing files, unreadable files, malformed JSON and Windows-style paths, so the seven-check setup meter never crashes on hostile repository data. Standard library only.

## OPEN ROWS
superleader/setup_check.py has tests/test_setup_check.py but no edge test file; Windows paths and unreadable files are untested. This row changes no source file.

## DONE WHEN
- tests/test_setup_check_edge.py passes
- setup_check.run handles missing and unreadable files without raising
- `python3 -m pytest -q tests/test_setup_check_edge.py` passes

## FILES
- tests/test_setup_check_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_setup_check_edge.py`