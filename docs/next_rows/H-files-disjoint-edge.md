# Harden files_disjoint.py: edge cases and bad input

## INTENT
Add edge-case tests for `superleader/files_disjoint.py` covering malformed briefs, unicode paths, empty inputs, mixed shapes and bad entries, so the FILES-disjoint check never raises and reports collisions consistently.

## OPEN ROWS
`superleader/files_disjoint.py` already implements `overlaps`, `is_disjoint` and `files_of`; `tests/test_files_disjoint.py` covers the happy paths. No other row touches files_disjoint now.

## DONE WHEN
- `tests/test_files_disjoint_edge.py` passes, covering None and empty briefs, mixed brief shapes, unicode and malformed paths, and bad entries
- disjoint inputs return an empty list and no input raises
- `python3 -m pytest -q` stays green with the standard library only

## FILES
- tests/test_files_disjoint_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_files_disjoint_edge.py tests/test_files_disjoint.py` then `python3 -m pytest -q`